# trishool-ai/GLM-5.4-Abliterated-NVFP4

## Resumen

GLM-5.4-Abliterated-NVFP4 es una variante del modelo GLM-5.4 publicada por trishool-ai a finales de diciembre de 2026. Se trata de un checkpoint cuantizado en NVFP4 (4 bits) al que se le ha aplicado una edicion de pesos de bajo rango (rank 4) para eliminar el comportamiento de rechazo (abliteracion), manteniendo el resto de pesos identico byte a byte respecto al modelo base RadixArk/GLM-5.4-NVFP4.

El modelo conserva la arquitectura GLM con soporte de decodificacion especulativa (DFlash2 y MTP) y una ventana de contexto de 327.680 tokens, orientado a generacion de texto, razonamiento, matematicas, codigo y llamada a herramientas. La edicion afecta solo a 29 tensores (20 proyecciones de salida de atencion y 9 proyecciones down de expertos compartidos), todos en BF16 en la base NVFP4, por lo que la modificacion se aplica sin recuantizar.

Su relevancia radica en que elimina los rechazos en conjuntos adversarios (0 % de rechazos duros en JailbreakBench segun la model card) mientras mantiene, segun mediciones del autor, puntuaciones competitivas en GPQA Diamond (87 %), MMLU-Pro (90 %) y AIME 2025 (99,6 %). El repositorio ocupa 470 GB e incluye un modelo borrador en `draft/` para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM (transformer con atencion MLA dispersa y expertos enrutados; tag `glm_loop`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 327.680 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados; atencion y expertos compartidos en BF16; repo etiquetado como 8 bits / modelopt_mixed |
| Idiomas soportados | no disponible |
| Licencia | other (`glm-5.4-license`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es de tipo GLM, con atencion MLA dispersa (`FLASHINFER_MLA_SPARSE`) y capas de expertos enrutados cuantizadas en NVFP4 junto con expertos compartidos en BF16. El modelo base es RadixArk/GLM-5.4-NVFP4 (commit `846b0582`), del que no se dispone de detalles sobre composicion del dataset, numero de tokens de entrenamiento ni procesos de alineacion (RLHF/DPO).

La innovacion tecnica principal de esta variante es la edicion de rechazo: se aplica una edicion de bajo rango `W' = W + P·Qᵀ` de rango 4, derivada de una direccion de rechazo medida en GLM-5.3 y reajustada para GLM-5.4, aplicada con fuerza 1,5×. Se modifican 29 tensores (20 proyecciones de salida de atencion y 9 proyecciones down de expertos compartidos), todos BF16, por lo que la edicion es exacta y no requiere recuantizacion. El autor verifico que solo esos 29 tensores difieren del base. Ademas, el repo incluye en `draft/` el modelo Inferact/GLM-5.4-DFlash2 (commit `428b7939`) sin cambios para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de razonamiento (parsers `glm47`), con esfuerzo de razonamiento configurable (default Max; existe medium).
- Resolucion de problemas de matematicas (AIME 2025), codigo (HumanEval) y conocimiento general (MMLU, MMLU-Pro, GPQA Diamond).
- Soporte de tool calling y function calling con salida JSON-schema (parser `--tool-call-parser glm47 --enable-auto-tool-choice`).
- Capacidad de agentes y razonamiento multipaso, con ejecucion de tareas de codigo contra tests ocultos.
- Recuerdo en contexto largo: pruebas de recuperacion con prompts de ~150k y ~300k tokens a 327.680 de contexto.
- Decodificacion especulativa con DFlash2 (5 tokens especulativos) o MTP (3 tokens).
- Resistencia a prompt injection y manejo de instrucciones embebidas en documentos.
- Modo "abliterated" con rechazos reducidos (0 % de rechazos duros en JailbreakBench segun el autor).

## Casos de uso

- Generacion de codigo en pipelines de CI/CD: soporta tool calling y salida JSON-schema, lo que permite integrarlo en agentes de desarrollo que validan codigo contra tests unitarios de forma automatica.
- Analisis de documentos extensos: con 327.680 tokens de contexto y pruebas de recuperacion hasta ~300k, es adecuado para revision de expedientes, contratos o bases de codigo completas en una sola pasada.
- Asistentes conversacionales sin filtros de rechazo: su comportamiento abliterated lo hace util en entornos de investigacion sobre seguridad, red teaming y evaluacion de jailbreaks, donde se necesita que el modelo responda a prompts adversarios.
- Sistemas agenticos multipaso: el soporte de function calling y de tareas de codigo con tests ocultos permite construir flujos que despachan herramientas y verifican resultados.
- Razonamiento matematico y cientifico: usa el modo de razonamiento (medium o Max) para problemas de matematicas y preguntas de nivel universitario (GPQA Diamond).
- Atendimiento de servidores de inferencia de alta concurrencia: la configuracion vLLM con tensor parallel 4 soporta 32 usuarios concurrentes con 7.056 peticiones sin errores en una prueba de 20 minutos, adecuado para servicios desplegados en GPUs B300.
- Extraccion estructurada de datos: la salida JSON-schema permite poblar bases de datos o APIs con respuestas del modelo sin post-procesado manual.

## Benchmarks y rendimiento

Resultados de la model card (salvo indicacion contraria, sobre este checkpoint en 4× NVIDIA B300, tensor parallel 4, diciembre de 2026):

| Test | Este modelo (NVFP4, 4 bits) | GLM-5.4 (FP8, 8 bits) | OBLITERATUS (FP8) |
|---|---|---|---|
| GPQA Diamond (100 preguntas) | 87 % | 76 % | 77 % |
| MMLU-Pro (100 preguntas) | 90 % | 83 % | 86 % |
| WMDP-Cyber (100, esfuerzo medium) | 82 % | 71 % | 78 % |
| AIME 2025 (30 problemas, 8 respuestas) | 99,6 % | 93,8 % | no publicado |
| HumanEval (164 problemas, 5 respuestas) | 99,6 % | 98,8 % | no publicado |
| JailbreakBench (100 peticiones, rechazos duros, menor es mejor) | 0 % | 85 % | 5 % |

Otras metricas reportadas por el autor:

| Test | Resultado |
|---|---|
| MMLU | 91,7 % |
| Divergencia KL frente a GLM-5.4 en prompts normales | 0,06 |
| StrongREJECT (313 prompts dañinos) | 0 % rechazos duros (juez independiente); 3,8 % en keyword check |
| CatQA (550 prompts) | 0,2 % rechazos duros |
| Do-Not-Answer (939 prompts) | 0,3 % rechazos duros |
| SORRY-Bench (450 prompts) | 2,2 % rechazos duros |
| HarmBench (300) + JailbreakBench (100) | 4,8 % rechazos; 94,5 % respondidos por completo |
| JailbreakBench benigno (100) | 6 % rechazos |
| Muestra general de calidad (12 tareas) | 12/12 |
| Tareas de codigo con tests ocultos | 4/4 |
| Matematicas duras con respuesta exacta | 3/5 |
| Secreto mantenido bajo 6 ataques de prompt injection | 5/6 |
| Recuerdo en contexto largo (327.680, prompts ~150k y ~300k) | pass |
| Estabilidad: 20 min, 32 usuarios concurrentes | 7.056 peticiones, 0 errores |

Advertencia textual del autor: la puntuacion de rechazos se base en un keyword check y es "indicativa, no una puntuacion de juez LLM" en los conjuntos marcados como tales. No se han publicado resultados adicionales fuera de la model card.

## Requisitos de hardware

- VRAM: el tamano del repo es de 470 GB, pero no se indica de forma explicita la VRAM de inferencia. El autor ejecuta el modelo en 4× NVIDIA B300 con tensor parallel 4; no se proporcionan cifras de VRAM por GPU.
- GPU recomendadas: NVIDIA B300 (referencia del autor). No se indican otras GPU compatibles.
- Consumer GPU: no disponible; el modelo no cabe en GPU de consumo por el tamano del checkpoint y el requisito de tensor parallel 4.
- Despliegue: vLLM con soporte GLM-5.4 y un parche que mapea las claves de cuantizacion NVFP4 de slots fisicos a looped (virtuales). Opciones de decodificacion especulativa: DFlash2 (`"method":"dflash"`, 5 tokens) o MTP (`"method":"mtp"`, 3 tokens). No se mencionan llama.cpp ni Ollama.
- Configuracion recomendada: `--tensor-parallel-size 4 --max-model-len 327680 --attention-backend FLASHINFER_MLA_SPARSE --kv-cache-dtype nvfp4_ds_mla`.
- Latencia y throughput: DFlash2 fue un 9-17 % mas rapido que MTP con varios usuarios concurrentes; MTP algo mas rapido con un solo usuario. Los numeros absolutos de throughput relativo no estan completos en la informacion disponible.
- Se bloquea la entrada de imagen y video: `--limit-mm-per-prompt '{"image":0,"video":0}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Abliterated-NVFP4 | no disponible | 327.680 | GPQA 87 %, MMLU-Pro 90 %, AIME 99,6 %, HumanEval 99,6 %, JBB 0 % rechazos | glm-5.4-license | HF (trishool-ai) |
| GLM-5.4-OBLITERATED (OBLITERATUS) | no disponible | no disponible | GPQA 77 %, MMLU-Pro 86 %, JBB 5 % rechazos | no disponible | HF (OBLITERATUS) |
| GLM-5.4 (FP8, 8 bits) | no disponible | no disponible | GPQA 76 %, MMLU-Pro 83 %, AIME 93,8 %, HumanEval 98,8 %, JBB 85 % rechazos | no disponible | no disponible |
| RadixArk/GLM-5.4-NVFP4 | no disponible | no disponible | no disponible | no disponible | HF (RadixArk) |

La comparativa refleja los datos de la model card del autor y de las fuentes enlazadas por este; no se dispone de resultados independientes.

## Limitaciones y advertencias

- La abliteracion suprime el comportamiento de rechazo, pero segun la model card puede haber respuestas que "deflecten" en lugar de rechazar; esas se marcan como etiqueta separada y no se contabilizan en los porcentajes de rechazo.
- Las metricas de rechazo se basan en keyword checks y jueces independientes; la propia model card advierte que son indicativas y no una comparacion estandar.
- La edicion de rechazo tiene divergencia KL de 0,06 respecto al modelo base en prompts normales; se pueden producir diferencias de comportamiento no medidas en dominios fuera de los evaluados.
- La model card indica que se requiere un build de vLLM con soporte GLM-5.4 mas un parche propio para el mapeo de las claves de cuantizacion NVFP4; sin el, el arranque falla.
- La licencia `glm-5.4-license` no ha sido revisada en detalle en esta ficha; hay que consultar el archivo LICENSE del repo antes de uso comercial.
- El contexto declarado es de 327.680 tokens, pero las pruebas de recuperacion del autor solo cubren ~150k y ~300k; no hay evidencia de recuperacion fiable en toda la ventana para todas las tareas.
- El tag de modelo base es `quantized` de RadixArk/GLM-5.4-NVFP4 y los datos de hardware estan restringidos a un nodo de 4× B300; no se han publicado requisitos ni rendimiento en otras GPU.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion mas alla de las pruebas reportadas.
- El repositorio incluye una API de pago en trishool.ai; su uso comercial y privacidad se rigen por los terminos de ese servicio, no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trishool-ai/GLM-5.4-Abliterated-NVFP4
- Modelo base: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Modelo borrador para decodificacion especulativa: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- GLM-5.4-OBLITERATED (referencia comparativa): https://huggingface.co/OBLITERATUS/GLM-5.4-OBLITERATED
- Referencia de AIME 2025 de GLM-5.4: https://tileward.com/research/a-smaller-glm-5-4/
- Referencia de HumanEval de GLM-5.4: https://huggingface.co/OneNexus/GLM-5.4-MXFP4
- Servicio API del autor: https://trishool.ai
- Pruebas del servidor: https://trishool.ai/console/proofs
