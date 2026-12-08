# oamna/money-book-350m

## Resumen

Money Book assistant es un ajuste fino (fine-tune) del modelo LiquidAI/LFM2.5-350M, desarrollado por el usuario oamna, diseñado específicamente como asistente on-device para la aplicación Money Book. Su función es interpretar mensajes de usuario y registrar gastos, ingresos, transferencias, préstamos y devoluciones mediante las herramientas (tools) propias de la aplicación, tanto en inglés como en roman urdu. No se trata de un modelo conversacional de propósito general, sino de un modelo especializado en una tarea acotada de extracción de intenciones y ejecución de acciones.

El modelo parte de la arquitectura LFM2.5 de LiquidAI (familia LFM, optimizada para despliegue en dispositivo) con 354.483.968 parámetros totales. Se distribuye en dos formatos orientados a inferencia local: GGUF Q4_K_M para llama.cpp y wllama, y ONNX de 4 bits para transformers.js y onnxruntime-web sobre WebGPU. El repositorio ocupa 1,9 GB e incluye el runtime web necesario para la aplicación.

La relevancia actual radica en su enfoque de despliegue 100% en cliente (navegador o dispositivo), sin dependencia de servidores, y en su metodología de evaluación sobre casos retenidos: el ajuste fino pasa el 89,4% de los casos frente al 13,5% del modelo base, lo que ilustra el impacto de la especialización en tareas estructuradas de herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 (transformer, modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) y 4 bits (ONNX) |
| Idiomas soportados | ingles y roman urdu (segun la model card) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF, ONNX, safetensors (repo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2.5 de LiquidAI, una familia de transformers compactos orientada a inferencia en dispositivo. El ajuste fino parte de LiquidAI/LFM2.5-350M y se especializa en la ejecucion de herramientas de la aplicacion Money Book, con entrenamiento orientado a su system prompt y conjunto de tools propios. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no reside en la arquitectura, sino en el pipeline de despliegue: se ofrecen pesos cuantizados en Q4_K_M para llama.cpp/wllama y en ONNX de 4 bits para transformers.js con onnxruntime-web sobre WebGPU, e incluso se incluye el runtime web (onnxruntime-web 1.31) en el directorio `web/` para que la aplicacion lo cargue directamente. La evaluacion se realiza sobre libros contables retenidos y casos límite nuevos, comparando versiones v2, v3 y v4 del fine-tune.

## Capacidades

- Interpretacion de mensajes de usuario para registrar gastos, ingresos, transferencias, prestamos y devoluciones mediante las tools de la app.
- Ejecucion de tool calling / function calling segun el esquema propio de Money Book.
- Comprension de mensajes realistas en ingles y roman urdu.
- Razonamiento de un solo paso orientado a extraccion de intenciones y parametros de herramienta.
- Inferencia on-device en navegador (WebGPU, transformers.js) y en local (llama.cpp, wllama).
- No esta disenado como modelo de chat general ni para tareas ajenas a la aplicacion.

## Casos de uso

- Asistente de registro de gastos en la app Money Book: el modelo recibe el mensaje del usuario y emite la llamada a la herramienta correspondiente para anotar un gasto, con los parametros extraidos del texto.
- Registro de ingresos y transferencias: interpreta frases como transferencias entre cuentas o ingresos puntuales y genera la accion estructurada adecuada.
- Gestion de prestamos y devoluciones: identifica operaciones de prestamo y su devolucion, mapeandolas a las tools de la aplicacion.
- Asistente en navegador sin backend: al ejecutarse con transformers.js y WebGPU, permite registrar operaciones sin enviar datos financieros a un servidor.
- Aplicacion movil o de escritorio offline con wllama/llama.cpp: el GGUF Q4_K_M permite integracion local en dispositivos con recursos limitados.
- Soporte bilingue ingles-roman urdu: atiende a usuarios que escriben en roman urdu, un caso poco cubierto por modelos generales.
- Evaluacion de pipelines de extraccion de intenciones: sirve como referencia de fine-tune compacto con metricas sobre casos retenidos.

## Benchmarks y rendimiento

| Modelo / version | Casos retenidos superados | Mensajes realistas | Casos limite nuevos (libros retenidos) |
|---|---|---|---|
| money-book-350m-v4 (GGUF Q4_K_M y ONNX q4) | 89,4% | 90% | 87/101 (v3: 47/101) |
| money-book-350m-v3 (GGUF Q4_K_M) | 91,2% | 83,3% | no disponible |
| money-book-350m-v2 (GGUF Q4_K_M) | 77,6% | 71,7% | no disponible |
| Modelo base (stock) | 13,5% | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 354 millones de parametros; en Q4 la huella de pesos ronda los 200-250 MB, mas overhead de runtime, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para el camino ONNX; para llama.cpp, GPUs de consumo como RTX 3060/4060 o superiores no son necesarias pero aceleran la inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp y wllama (GGUF), transformers.js y onnxruntime-web 1.31 sobre WebGPU (ONNX), y el runtime web incluido en `web/`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Money Book assistant (oamna) | 354,5 M | no disponible | lfm1.0 | Fine-tune especializado en tools de una app financiera |
| LiquidAI/LFM2.5-350M (base) | 350 M aprox. | no disponible | lfm1.0 | Modelo general on-device |
| Otros fine-tunes de 350M para tool calling | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base, que pasa el 13,5% de los casos retenidos frente al 89,4% del fine-tune.

## Limitaciones y advertencias

- Modelo especializado: no es un chat general; su rendimiento fuera del dominio de Money Book y de su system prompt/tools no esta garantizado.
- Idiomas limitados a ingles y roman urdu; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion en la extraccion de parametros de herramienta (importes, cuentas, fechas) si el mensaje es ambiguo.
- Sesgos: no se documentan sesgos conocidos, pero al ser un fine-tune pequeno sobre un modelo base, puede heredar sesgos del corpus original.
- Licencia lfm1.0: es necesario revisar las condiciones de uso comercial del modelo base LiquidAI/LFM2.5-350M antes de desplegarlo en produccion.
- El rendimiento reportado (89,4%) procede de la evaluacion del propio autor sobre casos retenidos; no hay validacion independiente.
- Longitud de contexto no documentada; mensajes muy largos o conversaciones multi-turno extensas pueden degradar el rendimiento.
- Dependencia del runtime y del esquema de tools de la aplicacion; cambios en el system prompt o en las tools requieren reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/oamna/money-book-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
