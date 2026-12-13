# saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit

## Resumen

Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit es una version "abliterated" del modelo Qwen/Qwen4-35B-A3B de Alibaba, publicada por el usuario saadkamal bajo el paraguas de su proyecto MonstarX Studio. El modelo conserva la arquitectura original de mezcla de expertos (MoE) de Qwen4, pero se ha modificado directamente el espacio de pesos para eliminar el comportamiento de rechazo (refusal), proyectando fuera un subespacio de rechazo segun la tecnica descrita en el paper de abliteration (arXiv:2406.11717). No ha habido fine-tuning: solo se han editado los pesos, y todo lo ajeno a esa edicion permanece intacto.

La version distribuida esta cuantizada a 4 bits en formato MLX, pensada especificamente para Macs con Apple Silicon. El repositorio ocupa 32,1 GB y los pesos reales en safetensors suman 55.964.637.075 parametros totales, aunque la naturaleza MoE del modelo implica que solo una fraccion se activa por token. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen ademas de texto.

Su relevancia actual es doble: por un lado, ofrece una via para ejecutar un modelo Qwen4 de gran tamano en hardware de consumo Apple con cuantizacion de 4 bits; por otro, al estar abliterated, responde a peticiones que el modelo original rechaza, lo que lo hace atractivo para investigacion sobre alineamiento y seguridad, pero tambien conlleva riesgos evidentes de uso indebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (configurable en la app; valor concreto no publicado) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), sin GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos de la familia Qwen4. La modificacion aplicada es una abliteration: se identifica un subespacio de rechazo en el espacio de activaciones y se proyecta fuera de los pesos, de modo que el modelo deja de activar la conducta de negativa ante ciertas peticiones. No se ha realizado ningun entrenamiento adicional ni fine-tuning; la edicion es puramente algebraica sobre los pesos y el resto del modelo permanece sin cambios respecto al original.

La cuantizacion a 4 bits en formato MLX reduce el peso en disco y en memoria hasta los 32,1 GB del repositorio, lo que permite ejecutarlo en equipos Apple Silicon con 48 GB de memoria unificada o mas. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, por lo que esos datos deben consultarse en la model card de Qwen/Qwen4-35B-A3B. Tampoco se detalla ninguna innovacion adicional de decodificacion o atencion mas alla de las propias de la arquitectura Qwen4.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" configurable: el autor indica que el razonamiento esta activado por defecto en esfuerzo alto, y se puede ajustar a `xhigh`, `high`, `low` u `off` mediante la configuracion de la plantilla de chat; tambien se puede desactivar con la etiqueta think correspondiente.
- Comprension de imagenes: el pipeline es image-text-to-text, por lo que acepta capturas de pantalla, fotos y documentos visuales.
- Lectura de archivos adjuntos en la app MonstarX Studio: PDF, Word, Excel, PowerPoint, texto y codigo.
- API local compatible con OpenAI para que otras aplicaciones usen el modelo cargado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo thinking sugiere capacidad de razonamiento extendido.

## Casos de uso

- Asistente local privado en Mac: el modelo se ejecuta integramente en el equipo mediante MonstarX Studio o mlx-vlm, sin telemetria ni cuentas, lo que lo hace adecuado para conversaciones y documentos sensibles que no deben salir del dispositivo.
- Analisis de documentos e imagenes: gracias al pipeline image-text-to-text y a la lectura de PDF, Word, Excel y PowerPoint en la app, se puede usar para resumir informes, extraer datos de capturas o describir fotos tecnicas.
- Desarrollo e integracion via API local: la API compatible con OpenAI permite conectar editores, scripts o herramientas internas al modelo sin depender de la nube, util para prototipado rapido en estaciones de trabajo Apple.
- Investigacion sobre alineamiento y seguridad: al ser una version abliterated, sirve para estudiar como se comporta un modelo sin la capa de rechazo, comparar respuestas con el original y evaluar tecnicas de mitigacion.
- Generacion de codigo asistida en local: aunque no se documenta tool calling, el modelo puede integrarse en flujos de edicion de codigo en el propio Mac, manteniendo el codigo fuera de servicios externos.
- Exploracion de razonamiento con esfuerzo configurable: los modos `low`, `high` y `xhigh` permiten ajustar el coste computacional al tipo de tarea, desde respuestas rapidas hasta cadenas de razonamiento largas.
- Pruebas de robustez y red teaming: util para equipos que necesitan evaluar como responde un modelo sin restricciones de rechazo ante entradas adversarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de resultados y un benchmark de "Memory Saver" sobre el modelo Qwen4 original, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 32,1 GB; el autor recomienda un Mac con 48 GB de memoria unificada o mas.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (serie M con 48 GB o mas); no se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 48 GB o mas; no aplica a GPUs NVIDIA de consumo porque el formato es MLX.
- Opciones de despliegue: MonstarX Studio (app de escritorio macOS, MIT), LM Studio (versiones recientes), mlx-vlm 0.8.3 o superior para texto e imagenes, y mlx-lm con el PR 2141 para texto. Ollama y llama.cpp no son compatibles porque el repositorio no incluye GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit | 55.964.637.075 totales (MoE) | no disponible | MLX safetensors 4 bits | apache-2.0 | Abliterated, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | mismo total (MoE) | no disponible | safetensors originales | apache-2.0 | Modelo original con rechazo intacto |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza, incluidas potencialmente daninas; el autor advierte explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica; al ser una edicion de pesos sin reentrenamiento, conserva los sesgos y errores del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card de Qwen4-35B-A3B.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan publicados en esta ficha.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la ausencia de rechazo puede incumplir politicas de proveedores o jurisdicciones concretas; conviene revisar los terminos del modelo base.
- Compatibilidad limitada: solo MLX; no hay GGUF, por lo que no funciona en Ollama ni llama.cpp, y no se puede usar en GPU NVIDIA sin conversion.
- El soporte de Qwen4 MoE en mlx-lm sigue en un pull request, por lo que la estabilidad en esa via puede variar.
- La app MonstarX Studio se conecta a internet para instalar el motor, descargar modelos y buscar actualizaciones; se puede desactivar la busqueda de actualizaciones, pero no se detalla el resto del comportamiento de red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de abliteration: https://arxiv.org/abs/2406.11717
- MonstarX Studio en GitHub: https://github.com/saadkamal/monstarx-studio
- Descarga de MonstarX Studio para Mac: https://github.com/saadkamal/monstarx-studio/releases/latest/download/MonstarX-Studio-mac-arm64.dmg
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- mlx-lm (PR de soporte Qwen4 MoE): https://github.com/ml-explore/mlx-lm/pull/2141
- Perfil del autor en X: https://x.com/saadkamal
