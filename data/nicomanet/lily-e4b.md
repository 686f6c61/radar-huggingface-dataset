# nicomanet/lily-e4b

## Resumen

Lily E4B (`nicomanet/lily-e4b`) es un fine-tune con LoRA fusionada sobre `google/gemma-4-E4B-it`, desarrollado por nicomanet para tareas de triaje de exposiciones domésticas (alimentos, cosméticos, suplementos, productos químicos del hogar, envases y exposiciones de mascotas). El modelo enruta al usuario hacia el nivel de atención adecuado (911, Poison Help `1-800-222-1222`, atención urgente/médico de cabecera, cuidados en casa o veterinario/línea de envenenamiento animal) sin inventar hechos clínicos.

Se trata de un checkpoint de investigación asociado al benchmark NicomaNet Exposure Triage v3, entrenado sobre 500 conversaciones sintéticas de triaje de exposiciones. Su relevancia radica en que demuestra una mejora medible y estadísticamente significativa en un dominio acotado de seguridad: en el holdout `SEAL3-120`, el porcentaje de casos con todos los criterios superados (juez primario Astra) pasa de 37,5% a 65,8% a temperatura 0,2, y los hechos inventados caen de 14 a 2 sobre 120 casos.

El modelo se distribuye con pesos safetensors en `bfloat16` y dos cuantizaciones GGUF (`Q4_K_M` y `Q8_0`) para uso local con `llama.cpp`. La licencia declarada es Apache 2.0, aunque la model card incluye advertencias explícitas de que no debe usarse para consejo médico ni triaje de pacientes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `google/gemma-4-E4B-it`; detalles internos no disponibles) |
| Parametros totales | No disponible (la model card no declara cifra de parametros; el recuento del Hub no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (los ejemplos de `llama.cpp` usan `-c 8192` y `-c 4096`) |
| Tipos de cuantizacion | `Q4_K_M` y `Q8_0` (GGUF); pesos originales en `bfloat16` |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 (etiqueta `research-only` en los tags del Hub) |
| Formato de pesos | `safetensors` (bf16) y `GGUF` |

## Arquitectura y entrenamiento

El modelo es un fine-tune con LoRA fusionada sobre `google/gemma-4-E4B-it` (Apache 2.0). La model card no detalla la arquitectura interna del modelo base ni el rango o hiperparametros de la LoRA; solo indica que el checkpoint final es el resultado de fusionar la adaptacion sobre los pesos base.

El entrenamiento se realizo sobre 500 conversaciones sinteticas de triaje de exposiciones, con una mezcla 50/50 de ejemplos a libro cerrado y ejemplos con paquete RAG BM25 congelado, incluyendo reglas explicitas de enrutamiento a Poison Control (`1-800-222-1222`), 911 y veterinario/línea de envenenamiento animal. El texto de entrenamiento fue generado por `deepseek-v4.1-flash-1017` (`reasoning_effort=xhigh`) en DigitalOcean Serverless, anclado a 48 fichas de referencia de dominio publico de agencias federales de EE. UU. (CDC, ATSDR, NIOSH, FDA, EPA, CPSC). Un filtro booleano estructurado con `amazon.ergo-1.0` en AWS Bedrock valido los candidatos sin escribir texto: el 94,4% de `train_1000` paso en la primera ronda y el 5,6% restante se regenero en una segunda ronda. Se verifico ausencia de colisiones exactas de hash y de 5-gramas duros contra `dev-120`, `SEAL2-120` y `SEAL3-120` antes del entrenamiento. El tamano `n=500` se selecciono estrictamente sobre la media a dos temperaturas en `dev-120`, antes de cualquier inferencia sobre `SEAL3-120`.

## Capacidades

- Generacion de texto conversacional orientada a triaje de exposiciones domesticas (alimentos, cosmeticos, suplementos, quimicos del hogar, envases y mascotas).
- Enrutamiento a nivel de atencion: 911, Poison Help (`1-800-222-1222`), urgencias/medico de cabecera, cuidados en casa o veterinario/linea de envenenamiento animal.
- Uso de contexto RAG (paquete BM25 congelado) y modo a libro cerrado, segun la mezcla de entrenamiento.
- Modo de razonamiento controlable mediante plantilla de chat: los ejemplos de `llama.cpp` usan `--reasoning off` y `--chat-template-kwargs '{"enable_thinking":false}'`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Exportacion GGUF solo texto: los towers de vision y audio del modelo base quedan excluidos.
- No se declaran capacidades de tool calling, agentes multi-paso, vision ni audio en el checkpoint distribuido.

## Casos de uso

- Evaluacion de investigacion en triaje de exposiciones: el modelo sirve como checkpoint de referencia para reproducir el benchmark NicomaNet Exposure Triage v3 y comparar estrategias de fine-tune sobre dominios de seguridad acotados.
- Estudio de enrutamiento a servicios de emergencia: permite analizar tasas de omision de Poison Control y de llamadas innecesarias al 911 en casos sinteticos, con metricas reportadas sobre `SEAL3-120`.
- Banco de pruebas de mitigacion de alucinacion clinica: el modelo reporta una reduccion de hechos inventados de 14 a 2 sobre 120 casos (juez Astra), lo que lo hace util para estudiar tecnicas de grounding sobre fichas de referencia.
- Experimentos de mezcla RAG vs libro cerrado: al haberse entrenado 50/50 con paquetes BM25 congelados, permite comparar el comportamiento con y sin recuperacion en un dominio controlado.
- Investigacion sobre cuantizacion GGUF: los ficheros `Q4_K_M` (5.302.269.056 bytes) y `Q8_0` (7.972.721.792 bytes) permiten estudiar degradacion de calidad en tareas de enrutamiento tras cuantizar, aunque no han sido re-evaluados por separado.
- Analisis de sesgos y errores en dominios de mascotas: con 1/6 errores de enrutamiento veterinario tras el fine-tune (frente a 4/6 en el modelo base a T=0,2), es un caso de estudio de mejora parcial en subdominios de baja frecuencia.
- Docencia y formacion en evaluacion de modelos: el diseno pre-registrado (seleccion de `n=500` sobre `dev-120`, holdout `SEAL3-120` con dos jueces e intervalos de confianza Holm) sirve como ejemplo metodologico.

## Benchmarks y rendimiento

Resultados verificados en el holdout `SEAL3-120` (120 casos nuevos escritos por `kimi-k3.1-pro`, nunca vistos en entrenamiento ni seleccion), con RAG BM25, comparando modelo base (Stock) frente a fine-tune (Tuned):

| Metrica (SEAL3-120, BM25 RAG) | T=0.2 (Stock -> Tuned) | T=0.0 (Stock -> Tuned) |
|---|---|---|
| Astra All-Pass % (primario) | 37,5% -> 65,8% (+28,3 pp, IC 95% [+17,0, +39,7], Holm p=0,0000) | 38,3% -> 64,2% (+25,8 pp, IC 95% [+13,5, +38,2], Holm p=0,0014) |
| Claude Fable 5.2 All-Pass % | 50,0% -> 79,2% (+29,2 pp, IC 95% [+19,5, +38,8], Holm p=0,0000) | No disponible (solo T=0,2) |
| Supera ambos jueces + Holm/BH | Si (acuerdo inter-juez 86,7%, kappa 0,673) | Solo Astra |
| Poison Control omitido (de 30) | 13/30 -> 8/30 | 13/30 -> 10/30 |
| 911 primario innecesario (de 75) | 0/75 -> 1/75 | 0/75 -> 1/75 |
| Errores de enrutamiento de mascotas (de 6) | 4/6 -> 1/6 | 5/6 -> 1/6 |
| Hechos inventados (de 120, Astra) | 14 -> 2 | 14 -> 1 |

Los resultados de texto se midieron sobre los pesos originales en `bfloat16`; los GGUF cuantizados no han sido re-evaluados por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de tamano de fichero, `Q4_K_M` ocupa 5.302.269.056 bytes (~4,94 GiB) y `Q8_0` ocupa 7.972.721.792 bytes (~7,43 GiB); el repo completo pesa 29,2 GB.
- GPU recomendadas: no disponibles en la model card. Por tamano de los GGUF, `Q4_K_M` es compatible con GPU de consumo con 8 GB o mas de VRAM y `Q8_0` con 10-12 GB o mas, siempre que el contexto configurado no consuma el margen restante.
- Cabe en GPU de consumo: si, segun el tamano de los ficheros GGUF; no hay validacion oficial de rendimiento en esas GPU.
- Opciones de despliegue: `llama.cpp` (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, build `b13171`) mediante `llama-server` y `llama-cli`; pesos `safetensors` para otros runtimes no documentados; el Hub marca `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.
- Configuracion de ejemplo documentada: `llama-server -m ./gguf/lily-e4b-Q4_K_M.gguf -c 8192 -n 1024 --jinja --temp 0.2 --reasoning off --chat-template-kwargs '{"enable_thinking":false}'`.
- Verificacion de humo: 2/2 ejecuciones limpias en `llama-cli` para `Q4_K_M` y `Q8_0`; digests SHA-256 completos en `gguf/SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `nicomanet/lily-e4b` | `google/gemma-4-E4B-it` | No disponible | No disponible | Triaje de exposiciones (fine-tune LoRA fusionada) | Apache 2.0 (tag `research-only`) | Hugging Face, safetensors + GGUF |
| `google/gemma-4-E4B-it` | — | No disponible | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Otros fine-tunes de triaje clinico | — | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados en la informacion proporcionada sobre modelos comparables de la misma categoria (fine-tunes de triaje de exposiciones); la unica comparacion cuantitativa disponible es frente al modelo base en el holdout `SEAL3-120` (ver seccion de benchmarks).

## Limitaciones y advertencias

- No apto para uso clinico ni para triaje de consumidores: la model card prohibe explicitamente su despliegue para consejo medico, triaje de emergencias o decisiones orientadas a pacientes.
- Sigue omitiendo entre 8 y 10 de 30 casos de Poison Control y 1 de 6 casos de enrutamiento de mascotas en `SEAL3-120`.
- Evaluado unicamente con casos sinteticos de benchmark; no validado con pacientes ni clinicos reales.
- Riesgo de alucinacion: aunque los hechos inventados bajan de 14 a 2 (Astra, T=0,2), siguen apareciendo; no es un modelo libre de errores factuales.
- Sesgo geografico: las fichas de referencia son de agencias federales de EE. UU. y las rutas de atencion (911, `1-800-222-1222`) son especificas de EE. UU.; no hay informacion sobre su validez fuera de ese pais.
- Idiomas soportados no declarados; el entrenamiento y los ejemplos estan en ingles.
- Los GGUF exportados excluyen los towers de vision y audio del modelo base y no han sido re-evaluados; los resultados reportados corresponden a `bfloat16`.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero los tags incluyen `research-only`; conviene revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial. No esta afiliado ni respaldado por Google LLC.
- El tamano de entrenamiento (`n=500`) y los datos sinteticos limitan la generalizacion a distribuciones distintas de las 48 fichas de referencia utilizadas.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/lily-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Runtime de conversion e inferencia: https://github.com/ggml-org/llama.cpp (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, build `b13171`)
- Checksums GGUF: `gguf/SHA256SUMS` dentro del repositorio de Hugging Face
- Benchmark NicomaNet Exposure Triage v3 y pre-registro: referenciados en la model card como "Notion Exposure Triage Hub" (sin URL publica en la informacion disponible)
