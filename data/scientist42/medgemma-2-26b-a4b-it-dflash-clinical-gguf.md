# Scientist42/medgemma-2-26B-A4B-it-dflash-clinical-GGUF

## Resumen

MedGemma-2-26B-A4B-it DFlash Clinical GGUF es un *drafter* especulativo de 5 capas publicado por el usuario Scientist42, pensado para acelerar la inferencia de `google/medgemma-2-26B-A4B-it` (un modelo medico derivado de la familia Gemma 4, 26B totales y 4B activos, con contexto de 262.144 tokens) en `llama.cpp`. No es un modelo generativo autonomo: es un componente auxiliar de decodificacion especulativa DFlash, de 253,89 MiB en cuantizacion Q4_K_M, con `block_size = 16` y 58 tensores.

La propuesta tecnica es la decodificacion especulativa sin perdida (`TVD = 0`): el drafter predice bloques de tokens futuros en una pasada paralela a partir de caracteristicas ocultas extraidas de seis capas del modelo objetivo, y el modelo objetivo verifica todas las posiciones en una unica pasada por lotes con muestreo de rechazo exacto. El resultado no altera la distribucion de salida del modelo base.

Es relevante ahora porque propone reducir la latencia de modelos medicos de 26B en GPU de consumo (24 GB) con una sobrecarga de pesos inferior a 0,3 GiB, logrando, segun el autor, 269,59 tok/s frente a 183,02 tok/s de decodificacion simple y 247,89 tok/s del drafter DFlash base de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFlash de 5 capas con atencion de ventana deslizante de 2.048 tokens en 4 de 5 capas; consume caracteristicas ocultas de las capas [2, 7, 12, 18, 23, 28] del modelo objetivo |
| Parametros totales | 429.689.088 (metadatos del Hub); peso del archivo Q4_K_M: 253,89 MiB / 0,3 GB de repo |
| Parametros activos | No aplica al drafter; el modelo objetivo `medgemma-2-26B-A4B-it` es 26B totales con 4B activos (MoE) |
| Longitud de contexto | 262.144 tokens (`dflash.context_length = 262,144`) |
| Tipos de cuantizacion | Q4_K_M en el drafter (destilacion con Q4_0-STE); el objetivo puede cuantizarse aparte (p. ej. UD-Q4_K_XL) |
| Idiomas soportados | Ingles y aleman |
| Licencia | `health-ai-developer-foundations` (licencia "other", enlazada a los terminos de Google) |
| Formato de pesos | GGUF (`medgemma-2-26B-A4B-it-dflash-Q4_K_M.gguf`, 58 tensores) |

## Arquitectura y entrenamiento

El drafter implementa decodificacion especulativa por bloques en paralelo (DFlash) con horizonte K: un pequeno modelo de 5 capas predice K tokens futuros en una unica pasada, alimentandose de caracteristicas ocultas tomadas de seis capas del objetivo. El objetivo verifica las K+1 posiciones en un solo *forward* por lotes y aplica muestreo de rechazo exacto, de modo que la distribucion final coincide con la del objetivo sin drafter (TVD = 0 segun el autor). El drafter reutiliza el vocabulario y el `lm_head` del objetivo, lo que explica su huella reducida.

El entrenamiento parte de pesos iniciales de `z-lab/gemma-4-26B-A4B-it-DFlash` y se destila mediante *quantization-aware training* con estimador STE sobre Q4_0, usando rollouts on-policy generados por el objetivo congelado `google/medgemma-2-26B-A4B-it`. El conjunto de datos cubre 10 dominios equilibrados (clinico, STEM, aleman/ingles, RAG, codigo, tool calling) con un 50 % de modos thinking activados y un 50 % desactivados, y suma 1.193 trayectorias greedy (638 con thinking activado y 555 desactivado). Se aplico recorte espectral por tensor (alfa medio de 0,9004, 0 de 36 tensores colapsados) y una fusion estatica en FP32 con diferencia maxima de 5,66e-6 y sin sobrecarga LoRA.

## Capacidades

- Generacion de texto acelerada por decodificacion especulativa DFlash sin perdida de calidad (`TVD = 0` declara el autor).
- Prediccion de bloques de hasta K = 15 tokens con `block_size = 16`.
- Soporte de contextos largos de hasta 262.144 tokens, alineado con el modelo objetivo.
- Cobertura de dominios variada gracias al entrenamiento multi-dominio: clinico, STEM, RAG de contexto largo, codigo (refactorizacion y parches git), matematicas, JSON para agentes, prosa en ingles y aleman y chat con Markdown.
- Compatibilidad con tool calling y flujos de agentes, segun los dominios incluidos en el entrenamiento (`json_agent`, `git_diff_patch`, `code_refactor`).
- Soporte tanto de modos con thinking activado como desactivado (etiquetas think) en la destilacion.
- Integracion directa con `llama.cpp` mediante `--spec-type draft-dflash` y el flag `--spec-draft-n-max 15`.
- Reutilizacion del vocabulario y `lm_head` del modelo objetivo, sin cabecera propia adicional.
- Empaquetado como archivo GGUF independiente con verificacion SHA-256.

## Casos de uso

- Atencion clinica asistida en local: combinar el drafter con `medgemma-2-26B-A4B-it` en cuantizacion UD-Q4_K_XL para obtener respuestas medicas en GPU de 24 GB con aproximadamente 1,47x de aceleracion frente a la decodificacion simple (269,59 tok/s frente a 183,02 tok/s segun el autor), manteniendo la distribucion de salida del modelo objetivo intacta.
- Asistentes medicos sobre documentacion extensa: la ventana de contexto de 262.144 tokens permite procesar historiales o guias clinicas completas sin troceado, y el drafter mantiene la aceleracion en dominios de RAG de contexto largo (6,262 de longitud media de aceptacion frente a 3,905 del drafter base).
- Agentes que emiten JSON estructurado: el dominio `json_agent` mejora de 3,218 a 4,655 en longitud media de aceptacion, lo que resulta util en pipelines de extraccion de datos clinicos o tool calling con respuestas estructuradas.
- Generacion y revision de codigo sanitario: con el dominio de refactorizacion y parches git, la decodificacion especulativa aporta 287,03 tok/s frente a 181,92 tok/s de decodificacion simple (1,58x), adecuado para asistentes de codigo en entornos con GPU unica.
- Prosa bilingue ingles-aleman: documentos clinicos y notas tecnicas en aleman se benefician de forma notable (longitud media de aceptacion de 6,967 frente a 3,733 del drafter base), lo que reduce el coste por documento en resumenes largos.
- Despliegue en servidor `llama-server`: el flujo del ejemplo de la model card permite exponer una API en el puerto 8080 con `--jinja`, cuantizando cache KV con q8_0 y activando `-fa on`, listo para integrarse en aplicaciones web internas.
- Experimentacion en investigacion clinica: permite evaluar variantes del modelo objetivo con un coste de VRAM anadido inferior a 0,3 GiB, lo que deja margen para mayor longitud de contexto o mayor cuantizacion del modelo principal.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 202 *shards* de rollouts no vistos (K = 15), comparando la longitud media de aceptacion E[tau] del drafter base `z-lab` frente a este drafter:

| Dominio no visto | z-lab DFlash E[tau] | Este drafter E[tau] | Delta |
|---|---:|---:|---:|
| biomedical_clinical | 3,017 | 4,000 | +0,983 |
| de_prose | 3,733 | 6,967 | +3,233 |
| long_ctx_rag | 3,905 | 6,262 | +2,357 |
| json_agent | 3,218 | 4,655 | +1,437 |
| stem_science | 4,250 | 5,433 | +1,183 |
| git_diff_patch | 3,877 | 4,895 | +1,018 |
| math | 7,067 | 8,000 | +0,933 |
| en_prose | 2,917 | 3,617 | +0,700 |
| code_refactor | 4,067 | 4,550 | +0,483 |
| chat_markdown | 2,283 | 2,633 | +0,350 |
| Media 10 dominios (1 bloque) | 3,833 | 5,101 | +1,268 |
| Media 10 dominios (cadena de 2 bloques) | 3,736 | 5,575 | +1,839 |

Mediciones en una unica RTX 3090 (24 GB, sm_86), tres pasadas cronometradas por configuracion, con `medgemma-2-26B-A4B-it-UD-Q4_K_XL.gguf`:

| Suite | Muestreo | Decodificacion simple (tok/s) | DFlash z-lab Q4_K_M (tok/s / E[tau]) | Este drafter Q4_K_M (tok/s / E[tau]) | Ganancia frente a DFlash base | Aceleracion frente a simple |
|---|---|---:|---:|---:|---:|---:|
| Clinical | Greedy (temp=0) | 183,02 | 247,89 (2,259) | 269,59 (2,462) | +8,75 % | 1,47x |
| Code | Greedy (temp=0) | 181,92 | 269,29 (2,560) | 287,03 (2,743) | +6,59 % | 1,58x |
| Prose | Greedy (temp=0) | 178,37 | 191,42 (1,979) | 200,93 (2,087) | +4,97 % | 1,13x |
| Prose | Muestreo por defecto | 179,20 | 218,81 (2,110) | 226,15 (2,182) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible: estos datos miden latencia y aceptacion, no capacidades del modelo objetivo.

## Requisitos de hardware

- VRAM del drafter: 253,89 MiB (menos de 0,3 GiB) en Q4_K_M; se suma a la huella del modelo objetivo (aproximadamente 15,6 GiB con UD-Q4_K_XL).
- GPU probada por el autor: una RTX 3090 de 24 GB (sm_86), con `VmSwap = 0 kB` en la puerta de validacion de tres pasadas.
- Cabe en GPU de consumo de 24 GB junto con el objetivo cuantizado; no se han publicado medidas para GPU de 16 GB o inferiores.
- Despliegue con `llama.cpp` en version stock superior o igual a b12377, servidor `llama-server` con `--spec-type draft-dflash --spec-draft-n-max 15`, `-ngl 99 -ngld 99`, `-fa on` y cache KV q8_0 (`-ctk`, `-ctv`, `-ctkd`, `-ctvd`).
- Latencia y rendimiento declarados: entre 200,93 y 287,03 tok/s segun suite y muestreo en RTX 3090, con aceleracion de 1,13x a 1,58x sobre decodificacion simple.
- En el ejemplo de arranque se sugiere `-c 32768` como contexto practico en esa configuracion de GPU, muy por debajo del maximo de 262.144 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (aceptacion / tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este drafter (medgemma-2-26B-A4B-it dflash clinical Q4_K_M) | 429.689.088 | 262.144 | E[tau] medio 5,101; 269,59 tok/s en Clinical | health-ai-developer-foundations | GGUF en este repo (0 descargas, 0 likes en el momento de la ficha) |
| `z-lab/gemma-4-26B-A4B-it-DFlash` | No disponible | No disponible | E[tau] medio 3,833; 247,89 tok/s en Clinical | No disponible | GGUF / pesos del drafter base |
| `google/medgemma-2-26B-A4B-it` (sin drafter) | 26B totales, 4B activos | 262.144 (segun el drafter) | 183,02 tok/s en Clinical (decodificacion simple) | health-ai-developer-foundations | GGUFs en `unsloth` y `ggml-org` |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter DFlash junto a `google/medgemma-2-26B-A4B-it` y requiere una version de `llama.cpp` con soporte de `--spec-type draft-dflash` (b12377 o superior).
- Solo cubre ingles y aleman segun la informacion disponible; no hay datos sobre otros idiomas.
- La licencia es `health-ai-developer-foundations`, no una licencia de codigo abierto estandar; el uso comercial y en productos sanitarios exige revisar los terminos de Google enlazados antes de desplegar.
- El caracter "medico" y "clinico" del nombre y del entrenamiento no implica validacion regulatoria ni ausencia de sesgos; cualquier uso sanitario requiere supervision humana.
- Los datos de rendimiento provienen de una unica RTX 3090, con tres pasadas y medianas, y de un conjunto de 202 *shards*; no hay validacion independiente ni medidas en otras GPU.
- El autor reconoce que los resultados de tok/s se midieron con una compilacion de `llama.cpp` optimizada para CUDA propia, distinta de la version stock de `llama.cpp`; el comportamiento exacto en la version upstream puede diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha, lo que reduce la evidencia de uso real en produccion.
- Riesgo de alucinacion heredado del modelo objetivo, no corregido por el drafter; la garantia de TVD = 0 solo afirma que la distribucion de salida coincide, no que el contenido sea correcto.
- El archivo debe verificarse con `sha256sum -c SHA256SUMS.txt` antes de usarlo, ya que es un unico GGUF de 253,89 MiB que se carga directamente en memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scientist42/medgemma-2-26B-A4B-it-dflash-clinical-GGUF
- Modelo base objetivo: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Drafter base DFlash: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- GGUFs del objetivo: https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF
- GGUFs del objetivo (alternativa): https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- `llama.cpp` y soporte DFlash: https://github.com/ggml-org/llama.cpp
