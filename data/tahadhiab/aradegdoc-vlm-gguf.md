# tahadhiab/aradegdoc-vlm-gguf

## Resumen

AraDegDoc-VLM-2B v2.1.1 (GGUF) es la version cuantizada para inferencia local de un modelo de vision-lenguaje de 2.000 millones de parametros orientado a OCR y extraccion de campos en documentos arabes. Lo publica Taha Mohammed Mohammed Saleh Dhiab (`tahadhiab`) sobre el modelo base `tahadhiab/aradegdoc-vlm`, a su vez un ajuste LoRA de `Qwen/Qwen3.5-2B` entrenado con Unsloth.

El modelo resuelve el problema de leer documentos administrativos y formularios en arabe y convertirlos en datos estructurados (JSON de campos) en entornos sin GPU de gran tamano. La distribucion en formato GGUF permite ejecutar el pipeline multimodal completo (pesos del LM mas proyector de vision `mmproj`) en CPU o GPU consumer mediante `llama.cpp`, LM Studio u Ollama.

Es relevante ahora porque la version GGUF ocupa solo 7,3 GB de repositorio, se distribuye bajo licencia Apache-2.0 y acumula 4.817 descargas desde su publicacion en diciembre de 2026, lo que indica un uso real en despliegues de extraccion documental en arabe sin infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje derivada de `Qwen/Qwen3.5-2B` con proyector multimodal (`mmproj`) y ajuste LoRA |
| Parametros totales | 2B segun el nombre del modelo (recuento de parametros sin verificar; no disponible la cifra exacta) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, proyector en f16, LoRA en f16 |
| Idiomas soportados | Arabe (`ar`) e ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`aradegdoc-vlm-2b-Q4_K_M.gguf`, `aradegdoc-vlm-2b-Q8_0.gguf`, `mmproj-aradegdoc-vlm-2b-f16.gguf`, `aradegdoc-vlm-2b-lora-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un vision-lenguaje de 2B, sobre el que se ha aplicado un ajuste LoRA con Unsloth para especializarlo en documentos arabes. En la version GGUF el LoRA se exporta como fichero independiente en f16 (`aradegdoc-vlm-2b-lora-f16.gguf`, 20,83 MB) y la parte de vision se separa en un proyector multimodal f16 (`mmproj-aradegdoc-vlm-2b-f16.gguf`, 637,27 MB), esquema habitual en `llama.cpp` para modelos multimodales.

No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La metainformacion referencia el dataset `tahadhiab/aradegdoc-bench` como conjunto asociado de evaluacion. La cuantizacion se realizo con `llama.cpp` en los niveles Q4_K_M y Q8_0.

## Capacidades

- Comprension de imagen y texto (`image-text-to-text`): lectura de documentos visuales y respuesta en lenguaje natural o JSON.
- OCR y extraccion de campos de documentos arabes en formato estructurado (JSON).
- Generacion de texto y respuestas guiadas por prompt sobre el contenido de la imagen.
- Soporte de procesamiento multimodal mediante `llama-mtmd-cli` y `llama-server` (API compatible con OpenAI).
- Capacidades en arabe e ingles.
- Compatibilidad con flujos de cuantizacion y despliegue GGUF (LM Studio, Ollama, `llama.cpp`).

## Casos de uso

- Extraccion de campos de formularios administrativos arabes: el modelo recibe una imagen del documento y devuelve un unico objeto JSON con los campos extraidos, tal como se ilustra en la model card con `-p "Extract the document fields from the image into a single JSON object."`.
- Digitalizacion de documentos de identidad o certificados en procesos de alta de clientes: al ejecutarse sobre GGUF en una maquina local, permite procesar datos sensibles sin enviarlos a un servicio externo.
- API interna de extraccion documental: `llama-server --mmproj mmproj-aradegdoc-vlm-2b-f16.gguf` expone un endpoint compatible con OpenAI que puede integrarse en microservicios backend.
- Procesado por lotes de expedientes escaneados en entornos con CPU o GPU consumer: el fichero Q4_K_M (1,197 GiB) puede cargarse en LM Studio o `llama-mtmd-cli` y aplicarse a carpetas de imagenes con temperatura 0 para respuestas deterministicas.
- Asistencia documental bilingue arabe-ingles: dado que el modelo cubre `ar` y `en`, puede utilizarse para resumir o transcribir documentos escaneados en cualquiera de los dos idiomas.
- Prototipado y pruebas de evaluacion sobre el banco `tahadhiab/aradegdoc-bench`: la version GGUF permite reproducir rapidamente las metricas del benchmark en local antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos del LM en Q4_K_M ocupan 1,22567 GB y en Q8_0 1,91881 GB; a ello se suma el proyector `mmproj` de 637,27 MB en f16.
- Un despliegue Q4_K_M tipico necesita en torno a 2-3 GB de memoria (pesos mas contexto y buffers de inferencia); la cifra exacta no esta publicada.
- No hay una lista oficial de GPU recomendadas en la model card. Dada la cuantizacion y el tamano, el modelo es apto para GPU consumer; el autor propone ejecucion local con `llama.cpp`, LM Studio y Ollama, sin especificar hardware concreto.
- Opciones de despliegue documentadas: `llama-mtmd-cli` (CLI multimodal), `llama-server` (API compatible con OpenAI), LM Studio (adjuntando `mmproj` como vision projector) y Ollama (`ollama create aradegdoc-vlm -f Modelfile`). El autor advierte de que el soporte multimodal de Ollama depende de la version y recomienda `llama-server`, `llama-mtmd-cli` o LM Studio para garantizar la modalidad visual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B v2.1.1 (GGUF) | 2B (sin verificar) | No disponible | Apache-2.0 | GGUF (Q4_K_M, Q8_0) | Especializado en OCR y extraccion de documentos arabes; base Qwen3.5-2B con LoRA |
| `tahadhiab/aradegdoc-vlm` (modelo base) | 2B (sin verificar) | No disponible | Apache-2.0 (segun el modelo GGUF derivado) | No disponible | Mismo modelo sin cuantizar; apto para GPU y para conversion a otros formatos |
| Qwen3.5-2B (base upstream) | 2B | No disponible | No disponible | No disponible | Modelo generalista de vision-lenguaje sin el ajuste LoRA especifico para documentos arabes |

No hay datos de rendimiento publicados para ninguno de los modelos listados en la informacion disponible, por lo que no es posible comparar metricas.

## Limitaciones y advertencias

- El recuento de 2B parametros se deriva del nombre del modelo; el recuento no esta verificado oficialmente.
- La model card no documenta la longitud de contexto maxima del modelo.
- El entrenamiento se limita a documentos arabes e ingles; no hay informacion sobre el comportamiento en otros idiomas o alfabetos.
- No hay resultados de benchmarks publicados, por lo que la calidad de extraccion frente a alternativas no puede contrastarse con datos.
- No se detalla la composicion del dataset de entrenamiento; sesgos derivados de los documentos arabes usados son posibles, aunque no documentados.
- El modelo es una adaptacion de tercero sobre Qwen3.5-2B; la licencia Apache-2.0 aplica al paquete GGUF, pero conviene verificar las condiciones de uso del modelo base upstream antes de produccion.
- El soporte multimodal en Ollama depende de la version instalada segun el propio autor; en produccion es mas seguro usar `llama-server` o `llama-mtmd-cli`.
- Como modelo generativo, existe riesgo de alucinacion de campos (por ejemplo, valores inventados en un JSON de extraccion). Se recomienda usar `--temp 0` y validar la salida contra el esquema esperado.
- El LoRA se publica como fichero f16 independiente (20,83 MB); algunas herramientas pueden no cargarlo automaticamente y requerir configuracion manual.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Modelo base: https://huggingface.co/tahadhiab/aradegdoc-vlm
- Dataset de benchmark: https://huggingface.co/datasets/tahadhiab/aradegdoc-bench
- Demo en Space: https://huggingface.co/spaces/tahadhiab/aradegdoc-demo
- Perfil de GitHub: https://github.com/tahadeab-ai
- Repositorio de benchmark: https://github.com/tahadeab-ai/aradegdoc-bench
- SDK AraDocKit: https://github.com/tahadeab-ai/aradockit
- Registro OTA: https://github.com/tahadeab-ai/edge-modelops-registry
- LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
