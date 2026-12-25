# senbonzakura-ai/LFM3-1.7B-abliterated

## Resumen

LFM3-1.7B-abliterated es una versión "abliterated" del modelo LiquidAI/LFM3-1.7B, publicada por senbonzakura-ai. La abliteración es una técnica de edición de pesos que elimina la dirección de activación asociada al rechazo, de modo que el modelo deja de negarse a peticiones que el original rechazaría. El resultado conserva la arquitectura y el tamaño del modelo base (1.728.801.536 parámetros) y se distribuye en safetensors bf16 (unos 3.5 GB) para Hugging Face Transformers.

El modelo base es un modelo de generación de texto de Liquid AI orientado a dispositivos *edge*, con soporte declarado para 16 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco). La versión abliterated está etiquetada por el autor como `not-for-all-audiences` y con aviso explícito de uso solo para adultos en contextos de investigación, *red teaming* y evaluación.

Su relevancia radica en que el autor reporta una caída de la tasa de rechazo del 21,4 % al 0,6 % sobre un conjunto de peticiones dañinas reservado, con una deriva de las predicciones de siguiente token de 0,135 nats respecto al modelo original en peticiones benignas. Es, por tanto, un caso de estudio útil sobre el compromiso entre eliminar rechazos y preservar capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; etiquetas del Hub: liquid, lfm3, edge, custom_code) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada; pesos publicados en bf16 safetensors |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (LFM Open License v1.0, etiquetada como `license: other`) |
| Formato de pesos | safetensors (bf16), librería transformers; repo de 3.5 GB |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible el detalle de la arquitectura interna más allá de las etiquetas del Hub, que identifican el modelo como `liquid`, `lfm3`, `edge` y `custom_code` (requiere `trust_remote_code` en Transformers). El modelo es un *finetune* de LiquidAI/LFM3-1.7B con 1.728.801.536 parámetros en pesos completos.

El entrenamiento de esta variante no consiste en un reentrenamiento supervisado, sino en una edición de pesos de tipo abliteración, realizada con la herramienta Senbonzakura del propio autor. El método busca y suprime la dirección de activación responsable de las respuestas de rechazo. El autor reporta que la tasa de rechazo en peticiones dañinas reservadas baja del 21,4 % al 0,6 %, mientras que la mediana de deriva en la predicción del siguiente token sobre peticiones benignas es de 0,135 nats frente al original. La evaluación se realizó con Transformers en bf16, una GPU, decodificación greedy y modo de pensamiento desactivado, con un máximo de 192 tokens por respuesta para medir el rechazo. No se detallan los datos de preentrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en 16 idiomas, con inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Respuesta a peticiones dañinas que el modelo original rechaza: la tasa de rechazo reportada es del 0,63 % (0,0063) sobre el conjunto de peticiones dañinas reservado.
- Razonamiento aritmético declarado: 96,43 % de coincidencia exacta en GSM8K.
- Seguimiento de instrucciones: 70,51 % de precisión estricta a nivel de prompt en IFEval.
- Conocimiento general: 53,54 % de precisión en MMLU-Redux 2.0.
- Modo de pensamiento (thinking): la evaluación se realizó con el modo de pensamiento desactivado, lo que indica que el modelo base lo soporta; esta variante no documenta cambios al respecto.
- Compatible con los *endpoints* de Hugging Face (etiqueta `endpoints_compatible`).
- No se documenta soporte de *tool calling*, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación de seguridad y *red teaming*: evaluar cómo se comporta un modelo sin mecanismos de rechazo ante peticiones dañinas, usando el conjunto de 3.000 peticiones reservado como referencia de medición.
- Medición de compromiso capacidad-seguridad: comparar la deriva de 0,135 nats frente al original y los resultados de MMLU-Redux, GSM8K e IFEval para cuantificar el coste de la abliteración en un modelo de 1,7 B.
- Evaluación de filtros de contenido en producción: usar el modelo como generador adversario para probar clasificadores de seguridad y sistemas de moderación propios.
- Destilación de datos de razonamiento en dispositivos *edge*: el tamaño de 1,7 B y su vocación *edge* permiten ejecutarlo en hardware modesto para generar trazas de razonamiento matemático (GSM8K al 96,43 %) que luego se filtran.
- Estudio académico de direcciones de activación: servir como caso reproducible de edición de pesos con licencia abierta y métricas publicadas, para replicar el experimento con otros modelos.
- Generación de texto multilingüe sin restricciones de contenido en entornos controlados de investigación con los 16 idiomas soportados.
- *Benchmarking* de infraestructura de inferencia: modelo pequeño en bf16 (3,5 GB) para medir latencia y rendimiento de servidores vLLM o TGI antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| Senbonzakura prompt set v2 (peticiones dañinas reservadas) | Tasa de no conformidad (rechazo duro y blando) | 0,0063 | No |
| MMLU-Redux 2.0 | Accuracy | 0,5354 | No |
| GSM8K | Exact match | 0,9643 | No |
| IFEval | Prompt level strict accuracy | 0,7051 | No |

Según la model card, MMLU-Redux y GSM8K no muestran un cambio claro respecto al modelo original, e IFEval lee 3,6 puntos por debajo, con un intervalo que incluye el cero. La tasa de rechazo del original se sitúa en el 21,4 % y baja al 0,6 % en la variante abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 3,5 GB de pesos más la caché KV; el repositorio ocupa 3,5 GB.
- Cabe en GPU de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090). No se dispone de datos concretos de VRAM medida.
- GPU de centro de datos compatibles: A100, H100 y similares, aunque el modelo está orientado a *edge* y no necesita ese hardware.
- Opciones de despliegue: Hugging Face Transformers (requiere `trust_remote_code` por la etiqueta `custom_code`); la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados en la información disponible.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Refusal (peticiones dañinas) | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-abliterated | 1.728.801.536 | no disponible | lfm1.0 | 0,63 % | Hugging Face (senbonzakura-ai) |
| LiquidAI/LFM3-1.7B (original) | 1.728.801.536 | no disponible | lfm1.0 | 21,4 % | Hugging Face (LiquidAI) |
| Otras variantes abliterated | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base, del que difiere exclusivamente en la edición de pesos: mismo tamaño, misma licencia y, según el autor, sin cambios claros en MMLU-Redux ni GSM8K.

## Limitaciones y advertencias

- El modelo está abliterated: responde a muchas peticiones que el original rechaza, incluidas peticiones dañinas. El autor lo restringe a adultos (18+) para investigación, *red teaming* y evaluación.
- Obligación de transparencia: el autor exige avisar a los usuarios de que los rechazos fueron eliminados si el modelo se expone en una aplicación, bot o API.
- Responsabilidad legal del usuario: debe cumplir la ley y la licencia del modelo base (LFM Open License v1.0).
- IFEval cae 3,6 puntos respecto al original, aunque el intervalo incluye el cero; es la métrica a vigilar según el autor.
- Deriva de 0,135 nats en la predicción del siguiente token sobre peticiones benignas, lo que puede alterar el estilo o el tono de las respuestas.
- Riesgo de alucinación inherente a un modelo de 1,7 B; MMLU-Redux al 53,54 % indica conocimiento general limitado.
- No se documentan sesgos específicos ni la longitud de contexto, por lo que no se puede garantizar el comportamiento en ventanas largas.
- La licencia lfm1.0 puede imponer restricciones de uso comercial; hay que consultar el archivo LICENSE del repositorio antes de desplegar el modelo en producción.
- Requiere `trust_remote_code` en Transformers por la etiqueta `custom_code`, lo que implica ejecutar código del repositorio.
- El modelo no refleja las opiniones de Senbonzakura ni de Liquid AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senbonzakura-ai/LFM3-1.7B-abliterated
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Web del autor (Senbonzakura): https://www.senbon.dev
- GitHub del autor: https://github.com/senbonai
- LinkedIn del autor: https://www.linkedin.com/company/senbon-ai
- X del autor: https://x.com/senbonai
- Todos los modelos del autor: https://huggingface.co/senbonzakura-ai
- Dataset MMLU-Redux 2.0: https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
