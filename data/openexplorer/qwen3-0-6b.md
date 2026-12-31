# OpenExplorer/Qwen3-0.6B

## Resumen

OpenExplorer/Qwen3-0.6B es una variante de despliegue del modelo Qwen3-0.6B de Qwen (Alibaba), publicada por el usuario OpenExplorer. El repositorio no aporta pesos propios: es un paquete de configuracion y metricas orientado a la ejecucion del checkpoint original en hardware BPU (procesadores con nucleos BPU, tipicos de plataformas Horizon), con cuantizacion W8A8.

El checkpoint de origen tiene 751,6 millones de parametros, un unico componente de lenguaje (sin vision), y se distribuye en un repositorio de 1,1 GB. El interes practico de esta ficha es que documenta latencias y consumo de memoria medidos: con secuencia de entrada de 512 tokens y contexto maximo de 1024 tokens sobre un chip S6P, reporta un TTFT de 29,636 ms, 17.570,021 token/s en prefill y 134,263 token/s en decode, con 0,92 GB de memoria BPU y 0,44 GB de memoria de CPU.

Es relevante porque muestra el coste real de servir un modelo de menos de 1.000 millones de parametros en un acelerador de borde, y porque advierte de que el modelo es una copia derivada del original con licencia "other", cuya condiciones de uso comercial dependen del repositorio de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | 751,6 M (checkpoint de origen Qwen3-0.6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens en la configuracion de despliegue reportada; contexto nativo del checkpoint original no disponible |
| Tipos de cuantizacion | W8A8 (activaciones y pesos en 8 bits) en las metricas de despliegue; no disponible para otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repo de 1,1 GB; el checkpoint de origen se distribuye como safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del checkpoint original ni de su version de despliegue: no se indican tipo de transformer, capas, atencion, ni detalles de entrenamiento (tokens, composicion de datos, RLHF/DPO). La model card solo declara el numero de parametros (751,6 M, contabilizados a partir de los tensores del checkpoint de origen) y que el pipeline del modelo es de solo lenguaje (escenario "LLM").

El unico detalle tecnico propio de este repositorio es el entorno de ejecucion: despliegue sobre BPU con cuatro nucleos dedicados (reparto 4/4 entre prefill y decode, sin ViT), cuantizacion W8A8, entrada de 512 tokens y contexto maximo de 1024 tokens. La nota de la model card indica que el TTFT incluye el preprocesado y la latencia de ViT, aunque en esta configuracion no se usa ViT (latencia 0,000 ms).

## Capacidades

- Generacion de texto en modo LLM puro; no se declaran capacidades de vision, audio ni multimodalidad en la configuracion reportada.
- Razonamiento, codigo y matematicas: no disponibles como afirmaciones verificadas en la informacion proporcionada; el repositorio no documenta evaluaciones de tareas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el contexto maximo de la configuracion de despliegue es de 1024 tokens, lo que limita trayectorias largas).
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y enrutado de consultas en dispositivos de borde: con 0,92 GB de memoria BPU y 0,44 GB de CPU, cabe en plataformas S6P sin GPU y permite etiquetar texto corto con un TTFT medido de unos 29,6 ms para 512 tokens.
- Autocompletado y resumen de campos en formularios locales: el contexto maximo de 1024 tokens encaja con entradas breves y el decode de 134,263 token/s da respuestas casi instantaneas en modo interactivo.
- Asistencia offline en equipos embebidos: el despliegue no requiere memoria de GPU ni servicios externos, por lo que sirve para funciones de lenguaje en dispositivos con conectividad intermitente.
- Prototipado de pipelines de inferencia en aceleradores BPU: el repositorio actua como plantilla con metricas de referencia (prefill TPS, TTFT, memoria) para medir regresiones al cambiar cuantizacion o longitud de secuencia.
- Filtrado y normalizacion de texto en tiempo casi real: con 17.570,021 token/s de prefill sobre 512 tokens, procesar lotes de entradas cortas resulta viable en una sola plataforma.
- Generacion de texto auxiliar en aplicaciones de escritorio con CPU y memoria limitadas: 751,6 M de parametros en W8A8 reducen el coste de almacenamiento y el consumo frente a modelos de mayor tamano.

## Benchmarks y rendimiento

Metricas de despliegue publicadas en la model card (chip S6P, escenario LLM, W8A8, secuencia de 512 tokens, contexto maximo 1024 tokens):

| Metrica | Valor |
|---|---|
| Nucleos BPU (ViT / Prefill / Decode) | 4 / 4 (sin ViT) |
| Latencia ViT | 0,000 ms |
| TTFT | 29,636 ms |
| Prefill TPS | 17.570,021 token/s |
| Decode TPS | 134,263 token/s |
| Memoria BPU (pico) | 0,92 GB |
| Memoria CPU (pico) | 0,44 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; la configuracion medida consume 0,92 GB de memoria BPU y 0,44 GB de CPU (picos) con W8A8.
- GPU recomendadas: no disponibles; las metricas corresponden a un chip S6P con nucleos BPU, no a GPU.
- Cabe en GPU de consumo: no disponible. Con 751,6 M de parametros, la huella de pesos en 8 bits es de aproximadamente 0,75 GB, pero no se ha publicado verificacion en GPUs concretas.
- Opciones de despliegue: ejecucion en BPU con cuantizacion W8A8 segun la model card; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: TTFT 29,636 ms, prefill 17.570,021 token/s, decode 134,263 token/s para secuencia de 512 tokens e contexto maximo de 1024 tokens en S6P.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenExplorer/Qwen3-0.6B | 751,6 M | 1024 tokens (config. de despliegue) | TTFT 29,636 ms; 134,263 token/s decode en S6P W8A8 | other | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-0.6B (origen) | 751,6 M | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | Hugging Face (repositorio enlazado) |
| Alternativas de <1B | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo de origen para el recuento de parametros; no se han proporcionado cifras de calidad para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La licencia figura como "other": no es una licencia estandar abierta y las condiciones de uso comercial deben verificarse en el repositorio de origen (Qwen/Qwen3-0.6B) antes de desplegar.
- La configuracion medida limita el contexto a 1024 tokens; entradas mas largas quedan fuera del escenario validado.
- Las metricas corresponden a un unico hardware (S6P, W8A8, secuencia de 512 tokens); no hay datos para otras cuantizaciones, longitudes o plataformas.
- No se documentan idiomas soportados ni evaluaciones de sesgo, alucinacion o robustez.
- El repositorio tiene 0 descargas y 0 likes y no declara pipeline: es un paquete derivado sin validacion de la comunidad.
- Erratas en la model card: la columna "BPU Cores (ViT / Prefill / Decode)" muestra "4 / 4" (dos valores para tres campos), por lo que el reparto exacto de nucleos no queda completamente determinado.
- El TTFT se declara incluyendo preprocesado y latencia de ViT, aunque en este escenario la latencia de ViT es 0,000 ms.
- No hay informacion sobre tool calling, agentes o modo de razonamiento extendido; no deben asumirse en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenExplorer/Qwen3-0.6B
- Repositorio del modelo original: https://huggingface.co/Qwen/Qwen3-0.6B
