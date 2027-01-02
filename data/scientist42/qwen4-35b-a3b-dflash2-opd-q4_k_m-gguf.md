# Scientist42/Qwen4-35B-A3B-DFlash2-OPD-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-OPD-Q4_K_M-GGUF es un borrador (drafter) especulativo DFlash2 cuantizado en formato GGUF, publicado por Scientist42, que se utiliza como modelo auxiliar para acelerar la inferencia de Qwen/Qwen4-35B-A3B en llama.cpp. No es un modelo generativo autonomo: predice 7 tokens candidatos en una sola pasada paralela (block_size = 8) que el modelo objetivo verifica de forma batcheada mediante muestreo por rechazo exacto, con distancia de variacion total (TVD) igual a cero.

El borrador consta de 5 capas con atencion de ventana deslizante de 2.048 tokens, 81 tensores en total y un peso de fichero de 418,61 MiB, lo que mantiene la memoria KV del drafter constante (~10,6 MiB) incluso con contextos objetivo de hasta 1.048.576 tokens. Los 13 tensores de seleccion/enrutamiento se conservan en BF16 y el resto se cuantiza en Q4_K y Q6_K, lo que segun el autor preserva la fidelidad del enrutamiento MoE.

Su relevancia actual reside en que ofrece aceleraciones medidas de 1,16x a 2,03x sobre decodificacion plana en una RTX 3090 (24 GB) sin modificar los pesos ni la distribucion de salida del modelo objetivo, integrándose en llama.cpp stock (>= b12416) mediante `--spec-type draft-dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo DFlash2 de 5 capas, block-parallel, con atencion de ventana deslizante (SWA) de 2.048 tokens en las 5 capas; disenado para el MoE Qwen/Qwen4-35B-A3B (modelo base Qwen/Qwen4-35B-A3B, base intermedio incoai/Qwen4-35B-A3B-DFlash2) |
| Parametros totales | 395.158.784 (metadatos del Hub); el drafter contiene 81 tensores |
| Parametros activos | No disponible para el drafter; el modelo objetivo Qwen4-35B-A3B activa 3B segun su nomenclatura A3B |
| Longitud de contexto | 1.048.576 tokens (dflash.context_length); ventana deslizante de 2.048 tokens por capa |
| Tipos de cuantizacion | Q4_K_M (32 tensores Q4_K + 4 tensores Q6_K) con 13 tensores de selector/enrutamiento en BF16 |
| Idiomas soportados | en, de (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp stock >= b12416) |

## Arquitectura y entrenamiento

El drafter implementa decodificacion especulativa DFlash2 en bloque: en una unica pasada paralela predice `block_size - 1 = 7` tokens candidatos utilizando estados ocultos extraidos de 5 capas del modelo objetivo (capas [20, 24, 28, 32, 36]), y Qwen4-35B-A3B verifica las 8 posiciones en una pasada batcheada. Las 5 capas del drafter usan atencion de ventana deslizante de 2.048 tokens (`sliding_window_pattern = [true, true, true, true, true]`), lo que fija la memoria KV del drafter en ~10,6 MiB con independencia de que el contexto objetivo crezca hasta 1M. El muestreo por rechazo exacto garantiza TVD = 0: los pesos objetivo no se alteran y la distribucion de salida coincide con ejecutar Qwen4-35B-A3B en solitario.

El entrenamiento parte de un inicializacion en caliente sobre incoai/Qwen4-35B-A3B-DFlash2 y se destila mediante rollouts on-policy multi-bloque con cuantizacion consciente (STE sobre Q4_0) desde el modelo congelado Qwen/Qwen4-35B-A3B. Se utilizaron 863 trayectorias greedy on-policy reales en modo no-thinking, con mezcla WiSE-FT de alpha = 0,60 (0/36 tensores colapsados). Posteriormente se realizo una fusion estatica en IEEE FP32 con una diferencia maxima de 2,68e-6 y sin sobrecarga de LoRA en tiempo de ejecucion. El gate de calidad otorgo el veredicto PASS_EXPORT_APPROVED, con mejora en 7 de 9 dominios, un empate y una bajada menor de -0,083 en `long_ctx_rag`.

## Capacidades

- Prediccion especulativa de tokens para acelerar la decodificacion de Qwen/Qwen4-35B-A3B con block_size = 8 (7 tokens borrador por pasada).
- Verificacion sin perdida: la decodificacion especulativa garantiza TVD = 0 respecto al modelo objetivo.
- Gestion de contextos ultralargos: ventana deslizante de 2.048 tokens en las 5 capas permite operar con contextos objetivo de 128K a 1M con memoria KV constante (~10,6 MiB para el drafter).
- Integracion con llama.cpp stock (>= b12416) mediante `--spec-type draft-dflash2` y `--spec-draft-n-max 7`.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con el formato GGUF.
- Soporte de conversacion y generacion de texto delegada al modelo objetivo (pipeline text-generation, conversacional).
- Compatible con cuantizaciones de cache KV en q8_0 (ctk/ctv/ctkd/ctvd).
- Sin capacidad autonoma de generacion de texto, razonamiento o tool calling: todas las capacidades semanticas residen en el modelo objetivo Qwen4-35B-A3B.

## Casos de uso

- Aceleracion de servidores llama-server en produccion: sustituir la decodificacion plana de Qwen4-35B-A3B por decodificacion especulativa DFlash2 con `-md` y `--spec-type draft-dflash2`; en RTX 3090 se miden ganancias de 1,16x a 2,03x según el tipo de prompt.
- Generacion estructurada de JSON: el dominio JSON es el que mayor aceptacion muestra (E[tau] = 4,085 y 423,36 tok/s en RTX 3090 greedy, 2,03x frente a decodificacion plana), lo que lo hace adecuado para pipelines de salida estructurada y agentes.
- Refactorizacion de codigo y generacion de parches: los dominios `code_refactor` (E[tau] = 3,611) y `git_diff_patch` (E[tau] = 2,689) presentan mejoras sobre el drafter base, resultando en 1,36x de velocidad en prompts de codigo.
- Razonamiento matematico y cientifico: los dominios `math` (E[tau] = 3,467) y `stem_science` (E[tau] = 3,193) son los que mas mejoran, adecuados para asistentes de analisis cuantitativo con contexto largo.
- RAG sobre documentos extensos: aunque el dominio `long_ctx_rag` presenta una ligera bajada (-0,083), el drafter mantiene su ventana KV constante (~10,6 MiB) hasta 1M de contexto, lo que permite desplegar RAG de contexto muy largo con aceleracion especulativa.
- Sistemas conversacionales con markdown y prosa: los dominios `chat_markdown` (E[tau] = 2,378) y `en_prose` (E[tau] = 2,350) mejoran ligeramente, con ganancias de 1,16x-1,29x en inferencia interactiva.
- Despliegue en GPU consumer: el borrador de 418,61 MiB mas un objetivo cuantizado (por ejemplo UD-IQ4_XS) cabe en una RTX 3090 de 24 GB con VmSwap = 0 kB, permtiendo servir modelos MoE 35B en equipos de gama entusiasta.
- Evaluacion reproducible de metodos especulativos: el paquete incluye SHA256SUMS y resultados verificados por dominio, util como banco de pruebas para investigacion en decodificacion especulativa lossless.

## Benchmarks y rendimiento

### 3.1 Aceptacion OOD en 9 dominios (N = 133 shards no vistos, K = 7)

| Dominio no visto | Base incoai DFlash2 E[tau] | Este drafter E[tau] | Delta |
|---|---:|---:|---:|
| math | 3,000 | 3,467 | +0,467 |
| code_refactor | 3,407 | 3,611 | +0,204 |
| stem_science | 3,018 | 3,193 | +0,175 |
| chat_markdown | 2,222 | 2,378 | +0,156 |
| biomedical_clinical | 1,983 | 2,133 | +0,150 |
| en_prose | 2,217 | 2,350 | +0,133 |
| git_diff_patch | 2,644 | 2,689 | +0,044 |
| json_agent | 3,833 | 3,833 | 0,000 |
| long_ctx_rag | 3,333 | 3,250 | -0,083 |
| Media 9 dominios (1 bloque) | 2,851 | 2,989 | +0,138 |
| Media 9 dominios (cadena 2 bloques) | 3,076 | 3,237 | +0,162 |

### 3.2 Inferencia en RTX 3090 (24 GB, sm_86) con Qwen4-35B-A3B UD-IQ4_XS

| Suite de prompt | Muestreo | Decode plano (tok/s) | DFlash2 v4 previo (tok/s / E[tau]) | Este drafter (tok/s / E[tau]) | Speedup vs plano |
|---|---|---:|---:|---:|---:|
| Prose | Greedy (temp=0) | 203,33 | 256,56 (2,494) | 262,60 (2,560) | 1,29x |
| Prose | Default Sampling | 206,06 | 234,01 (2,259) | 239,06 (2,286) | 1,16x |
| Code | Greedy (temp=0) | 213,31 | 293,19 (2,630) | 289,87 (2,595) | 1,36x |
| JSON | Greedy (temp=0) | 208,66 | 423,74 (4,085) | 423,36 (4,085) | 2,03x |

Estas cifras se midieron con una build de llama.cpp optimizada para CUDA del autor; la guia incluye un aviso de que los tok/s absolutos en llama.cpp upstream stock no estan verificados (seccion truncada en la model card).

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible; el drafter no genera respuestas evaluables por si mismo.

## Requisitos de hardware

- VRAM del drafter: 418,61 MiB para el fichero GGUF completo, mas ~10,6 MiB de KV propio gracias a la ventana deslizante de 2.048 tokens, independiente de la longitud de contexto objetivo hasta 1M.
- VRAM total estimada: la suma del drafter con el modelo objetivo cuantizado; en el caso de Qwen4-35B-A3B UD-IQ4_XS cabe en los 24 GB de una RTX 3090 con VmSwap = 0 kB segun las mediciones del autor.
- GPU recomendadas: el autor verifica RTX 3090 (24 GB, sm_86); no se proporcionan datos para A100, H100 u otras RTX.
- Cabe en GPU consumer: si, en RTX 3090 con el objetivo en UD-IQ4_XS segun las mediciones publicadas; no hay datos de cuanto margen deja en tarjetas de 16 GB o inferiores.
- Opciones de despliegue: llama.cpp stock >= b12416 con soporte DFlash2 (`--spec-type draft-dflash2`, `--spec-draft-n-max 7`); llama-server; compatible con flags `-ngl 99 -ngld 99 -fa on -ctk q8_0 -ctv q8_0 -ctkd q8_0 -ctvd q8_0` como en el ejemplo de la model card.
- Latencia y throughput: 262,60 tok/s (prose greedy, 1,29x), 239,06 tok/s (prose sampling, 1,16x), 289,87 tok/s (code greedy, 1,36x) y 423,36 tok/s (JSON greedy, 2,03x) en RTX 3090 con la build CUDA del autor; los valores absolutos en llama.cpp upstream stock no se verifican en la ficha.
- Dependencia obligatoria: el modelo objetivo Qwen/Qwen4-35B-A3B debe cargarse en GGUF (por ejemplo desde unsloth/Qwen4-35B-A3B-GGUF) y el drafter no funciona sin el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este drafter (Scientist42 DFlash2-OPD Q4_K_M) | 395,16 M (81 tensores, 418,61 MiB) | 1.048.576 (SWA 2.048) | E[tau] OOD 2,989 (1 bloque) / 3,237 (2 bloques); 1,16x-2,03x en RTX 3090 | apache-2.0 | Hugging Face (repo GGUF) |
| incoai/Qwen4-35B-A3B-DFlash2 (base intermedio) | No disponible en la informacion | No disponible | E[tau] OOD 2,851 (1 bloque) / 3,076 (2 bloques); v4: 234,01-423,74 tok/s en RTX 3090 | No disponible | Hugging Face (base del anterior) |
| Qwen/Qwen4-35B-A3B (objetivo, no drafter) | 35B con 3B activos (MoE) | No disponible | Decodificacion plana: 203,33-213,31 tok/s en RTX 3090 | No disponible | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (cuantizaciones del objetivo) | Variante del objetivo 35B-A3B | No disponible | Depende de la cuantizacion | No disponible | Hugging Face |

Nota: la informacion disponible no incluye otros borradores especulativos comparables; la comparativa se limita a las variantes del mismo linaje Qwen4-35B-A3B.

## Limitaciones y advertencias

- No es un modelo autonomo: solo produce candidatos especulativos; sin Qwen/Qwen4-35B-A3B cargado y verificado, no puede generar texto.
- Requiere llama.cpp >= b12416 con soporte DFlash2; versiones anteriores no pueden cargar ni ejecutar el drafter con `--spec-type draft-dflash2`.
- Los tok/s de la seccion 3.2 se obtuvieron con una build CUDA optimizada del autor y no se han verificado en llama.cpp upstream stock; las cifras absolutas de produccion pueden diferir.
- Regresion en contexto largo: el dominio `long_ctx_rag` fue el unico con delta negativo (-0,083), por lo que la aceleracion en RAG extenso puede ser menor.
- Repo con 0 descargas y 0 likes y creado el 2027-01-01; se trata de un modelo recien publicado sin historial comunitario de uso ni validaciones independientes.
- Sesgos: no disponibles; el drafter hereda las limitaciones semanticas del objetivo Qwen4-35B-A3B, pero se verifica TVD = 0 frente a el, por lo que no anaden sesgos propias en la distribucion final.
- Riesgo de alucinacion: no aplica al drafter por si mismo, dado que el muestreo por rechazo exacto preserva la distribucion del modelo objetivo; el riesgo heredado es el de Qwen4-35B-A3B.
- Idiomas declarados: solo en y de en los metadatos, mucho mas restringidos que el objetivo 35B-A3B; para prompts en otros idiomas la aceptacion del drafter puede caer, aunque la salida seguira siendo correcta por la verificacion lossless.
- Licencia apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar la licencia del modelo objetivo Qwen/Qwen4-35B-A3B antes de produccion, ya que el uso combinado depende de ambas.
- Verificar el checksum (SHA256SUMS.txt) antes de desplegar; la fija incluye las sumas para el GGUF del drafter.

## Enlaces

- Hugging Face: https://huggingface.co/Scientist42/Qwen4-35B-A3B-DFlash2-OPD-Q4_K_M-GGUF
- Modelo base intermedio: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo objetivo (ficha referenciada): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF del objetivo: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Madison del drafter: incluido en el repo como `SHA256SUMS.txt`
