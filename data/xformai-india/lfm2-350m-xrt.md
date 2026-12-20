# XformAI-india/LFM2-350M-xrt

## Resumen

LFM2-350M-xrt es un paquete de pesos cuantizados del modelo LiquidAI/LFM2-350M, distribuido en el formato propietario `.xrt` del runtime XformAI. Lo publica el usuario XformAI-india y no aporta un modelo nuevo: es una conversión del base model de LiquidAI a seis niveles de cuantización (q16, q8, q6, q5, q4 y q3) para su ejecución en el runtime XformAI.

El interés práctico reside en la reducción de tamaño: el paquete más ligero, `LFM2-350M-q3.xrt`, ocupa 187 MB, frente a los 711 MB del q16, lo que permite desplegar un modelo de 350 millones de parámetros en dispositivos con memoria muy limitada. El repositorio completo ocupa 2,1 GB.

La model card indica que el tokenizer, la plantilla de chat y las puntuaciones de siguiente token se verificaron frente a la librería `transformers` mediante el script `xrt/tests/family_check.py`. No se publican datos de arquitectura, entrenamiento ni benchmarks propios, por lo que esta ficha se apoya en los datos del paquete y en las especificaciones del modelo base de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada del modelo base LiquidAI/LFM2-350M) |
| Parametros totales | 350 millones (segun el nombre del modelo base) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q16, q8, q6, q5, q4 y q3 (formato .xrt) |
| Idiomas soportados | no disponible |
| Licencia | other (segun metadatos de Hugging Face; los pesos pertenecen al modelo base y quedan bajo su licencia) |
| Formato de pesos | .xrt (runtime XformAI); no se distribuyen safetensors ni GGUF en este repositorio |

Tabla de ficheros publicados:

| Fichero | Tamano |
|---|---|
| LFM2-350M-q16.xrt | 711 MB |
| LFM2-350M-q8.xrt | 357 MB |
| LFM2-350M-q6.xrt | 312 MB |
| LFM2-350M-q5.xrt | 268 MB |
| LFM2-350M-q4.xrt | 223 MB |
| LFM2-350M-q3.xrt | 187 MB |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica el modelo: empaqueta los pesos de LiquidAI/LFM2-350M en el formato `.xrt` para el runtime XformAI. La arquitectura, los datos de entrenamiento, el número de tokens y el posible uso de RLHF o DPO corresponden al modelo base de LiquidAI y no se detallan en la información proporcionada.

La única validación técnica documentada es la comprobación de equivalencia funcional: el tokenizer, la plantilla de chat y las puntuaciones de siguiente token se contrastaron con `transformers` antes de generar los paquetes, mediante el script `xrt/tests/family_check.py`. Esto sugiere que la cuantización busca preservar el comportamiento del modelo original, aunque no se publican métricas de degradación por nivel de cuantización.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base LFM2-350M.
- Conversación con plantilla de chat verificada frente a `transformers`.
- Ejecución en el runtime XformAI mediante ficheros `.xrt` con cuantización seleccionable entre q16 y q3.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Despliegue en dispositivos de borde con memoria restringida: el fichero `LFM2-350M-q3.xrt` ocupa 187 MB, por lo que puede cargarse en entornos embebidos o móviles donde un modelo de 350 M en precisión completa no cabría.
- Inferencia local en portátiles sin GPU dedicada: con q4 (223 MB) o q5 (268 MB) el modelo cabe holgadamente en RAM del sistema y permite generar texto sin depender de servicios en la nube.
- Prototipado rápido de aplicaciones de chat: la plantilla de chat verificada frente a `transformers` facilita integrar el modelo en un pipeline conversacional con el runtime XformAI sin reescribir el formateo de prompts.
- Evaluación comparativa de cuantizaciones: al publicarse seis niveles (q16 a q3), es posible medir el compromiso entre tamaño y calidad en una misma familia de pesos.
- Pruebas de regresión de runtime: el script `xrt/tests/family_check.py` y las comprobaciones de puntuaciones de siguiente token sirven como base para validar que una versión del runtime XformAI reproduce el comportamiento de `transformers`.
- Servicio de generación de texto de bajo coste en entornos con CPU: al tratarse de un modelo de 350 M, el throughput en CPU puede ser suficiente para tareas de completado corto o clasificación generativa, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación de equivalencia de tokenizer, plantilla de chat y puntuaciones de siguiente token frente a `transformers`, sin cifras de MMLU, HumanEval, GSM8K ni métricas de perplejidad por nivel de cuantización.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 187 MB (q3) y 711 MB (q16) solo para los pesos; hay que sumar la memoria del runtime, el tokenizer y el contexto KV, cuyo tamaño no se detalla.
- GPU recomendadas: no disponible; al tratarse de un modelo de 350 M, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) dispone de memoria sobrada para los pesos en cualquiera de los niveles de cuantización.
- Cabe en GPU consumer: sí, en todos los niveles publicados, dado que el fichero mayor (q16, 711 MB) queda muy por debajo de los 8 GB típicos de una GPU de gama media.
- Opciones de despliegue: runtime XformAI (formato `.xrt`). No se distribuyen pesos en GGUF, safetensors ni otros formatos, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables sin una conversión previa desde el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-350M-xrt (este) | 350 M | no disponible | .xrt (q16 a q3) | other (heredada del base) | Hugging Face, runtime XformAI |
| LiquidAI/LFM2-350M | 350 M | no disponible | safetensors (modelo base) | licencia del modelo base | Hugging Face |
| Alternativas de ~350 M en otros formatos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el propio modelo base LiquidAI/LFM2-350M: este repositorio no cambia pesos ni arquitectura, solo el formato y la cuantización. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de tamaño similar.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creación muy reciente; no hay evidencia de uso en producción.
- No se publican métricas de degradación por cuantización: no se sabe cuánto pierde q3 o q4 frente a q16 en tareas reales.
- La licencia figura como "other" y los pesos pertenecen al modelo base; es necesario revisar la licencia de LiquidAI/LFM2-350M antes de cualquier uso comercial.
- El formato `.xrt` es específico del runtime XformAI, lo que limita la portabilidad frente a GGUF o safetensors.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinación inherente a un modelo de 350 millones de parámetros; no hay evaluaciones publicadas que lo cuantifiquen.
- La model card no incluye instrucciones de uso, parámetros de generación recomendados ni ejemplos de código.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/LFM2-350M-xrt
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M
- Script de verificación citado en la model card: `xrt/tests/family_check.py` (no se proporciona URL)
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
