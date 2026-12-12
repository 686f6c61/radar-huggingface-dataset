# YUPOLEE/arveno-reader-qwen3-1.7b

## Resumen

Arveno Reader es un ajuste fino por LoRA del modelo Qwen3-1.7B de Alibaba, publicado por el usuario YUPOLEE y empaquetado en formato MLX cuantizado a 4 bits para su ejecución en dispositivos iOS. No se trata de un modelo de propósito general, sino de un componente especializado dentro de la aplicación Arveno, un asistente para iPhone que funciona íntegramente en el teléfono. Su única tarea es convertir lo que el usuario dice a su móvil, principalmente en chino tradicional de Taiwán, en un comando JSON reducido que la aplicación muestra en una tarjeta de confirmación antes de ejecutar cualquier acción.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con aproximadamente 1.720 millones de parámetros, y ha sido fusionado tras el entrenamiento LoRA y cuantizado a 4 bits para la librería MLX Swift. El repositorio ocupa alrededor de 1 GB y los pesos se distribuyen en safetensors compatibles con MLX. El modo de razonamiento (etiquetas think) está desactivado de forma permanente mediante la plantilla de chat, lo que reduce la latencia y el consumo en el dispositivo.

Su relevancia es acotada pero ilustrativa: demuestra un patrón de despliegue de modelos pequeños y especializados en hardware de consumo, con verificación de integridad de los ficheros mediante SHA-256 y tamaño antes de su uso, y sin enviar identificadores ni texto del usuario durante la descarga. No está pensado para conversación general ni para responder preguntas de conocimiento: ante ese tipo de entrada devuelve el comando `{"a":"none"}`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX), pesos cuantizados para MLX Swift |
| Idiomas soportados | Chino (zh, principalmente chino tradicional de Taiwan) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3, y se ha especializado mediante un ajuste fino con LoRA sobre una tarea concreta de extraccion de comandos. Tras el entrenamiento, el adaptador se ha fusionado con los pesos base y el conjunto se ha cuantizado a 4 bits para su uso con MLX Swift en iOS. El tamano final del repositorio es de aproximadamente 1 GB, con el modelo resultante en torno a 0,98 GB.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La plantilla de chat desactiva de forma explicita el modo de razonamiento (etiquetas think), de modo que el modelo genera directamente el JSON de comando sin cadena de pensamiento intermedia. La aplicacion descarga los ficheros listados en `manifest.json` y verifica el SHA-256 y el tamano de cada uno antes de utilizarlos, sin enviar cuenta, identificador ni texto del usuario durante la descarga.

## Capacidades

- Conversion de lenguaje natural a comandos JSON estructurados, orientada a instrucciones dictadas al telefono.
- Especializacion en chino tradicional con uso de Taiwan, con soporte secundario de ingles.
- Modo de razonamiento desactivado de forma permanente: no genera etiquetas think ni cadenas de pensamiento.
- Salida controlada: ante entradas conversacionales o preguntas de conocimiento devuelve `{"a":"none"}`.
- Ejecucion en dispositivo (on-device) mediante MLX Swift en iPhone, sin dependencia de servidores.
- Integracion con un flujo de confirmacion en la aplicacion: el comando se muestra en una tarjeta antes de ejecutarse.
- No soporta tool calling general, agentes multi-paso ni vision; su alcance es la extraccion de un unico comando.

## Casos de uso

- Dictado de comandos por voz en iPhone: el modelo recibe la transcripcion del habla del usuario y la convierte en un JSON de comando que la aplicacion interpreta; su tamano de 1,7 mil millones de parametros y su cuantizacion a 4 bits permiten ejecutarlo en el propio telefono.
- Asistente personal con confirmacion previa: al devolver una estructura JSON pequena, la aplicacion puede mostrar una tarjeta de confirmacion antes de ejecutar la accion, reduciendo el riesgo de acciones no deseadas.
- Privacidad en el procesamiento de voz: al ejecutarse integramente en el dispositivo y no enviar texto del usuario durante la descarga de pesos, es adecuado para escenarios donde la transcripcion no debe salir del telefono.
- Aplicaciones iOS con MLX Swift: sirve como ejemplo de integracion de un modelo Qwen3 ajustado y cuantizado en un pipeline nativo de Apple, con verificacion de integridad de los ficheros.
- Filtrado de entradas no accionables: el comportamiento de devolver `{"a":"none"}` ante preguntas de conocimiento permite descartar peticiones que no corresponden a comandos sin necesidad de un clasificador adicional.
- Prototipado de asistentes de comandos en chino tradicional: util como base para experimentar con extraccion de intenciones en variantes linguisticas de Taiwan dentro de aplicaciones moviles.
- Despliegue sin conectividad: al no requerir servidor, puede usarse en entornos con red intermitente o sin conexion, siempre que los pesos ya esten descargados y verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a 4 bits y empaquetado para MLX, el modelo ocupa aproximadamente 0,98 GB en disco; la memoria unificada necesaria en el dispositivo es del orden de 1 a 2 GB, aunque no se especifica una cifra oficial.
- GPU recomendadas: el modelo esta disenado para Apple Silicon mediante MLX Swift; no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: si, en iPhone y en equipos Apple Silicon con memoria unificada suficiente; no se detallan modelos concretos.
- Opciones de despliegue: MLX Swift en iOS; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Arveno Reader (Qwen3-1.7B, 4-bit MLX) | 1,72 B | No disponible | Apache 2.0 | Hugging Face, formato MLX | Ajuste LoRA especializado en comandos JSON para iOS |
| Qwen/Qwen3-1.7B | 1,72 B | No disponible | Apache 2.0 | Hugging Face | Modelo base de propósito general, sin especializar |
| Otros ajustes pequenos para on-device | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo altamente especializado: no mantiene conversacion ni responde preguntas de conocimiento; devuelve `{"a":"none"}` en esos casos.
- Cobertura linguistica limitada al chino (con enfasis en chino tradicional de Taiwan) y al ingles; no se documenta soporte de castellano.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de robustez.
- El modo de razonamiento esta desactivado de forma permanente, lo que limita la resolucion de comandos ambiguos o complejos.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- Dependencia del ecosistema MLX y de iOS: no es directamente portable a otros runtimes sin conversion adicional.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion externa de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YUPOLEE/arveno-reader-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
