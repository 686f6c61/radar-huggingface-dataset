# Yoyojojo/APEX-Qwen4-35B-A3B-Phone

## Resumen

APEX-Qwen4-35B-A3B-Phone es un paquete de despliegue, más que un modelo aislado, que empaqueta el modelo Qwen4-35B-A3B (un Mixture-of-Experts de 35.000 millones de parámetros totales y 3.000 millones activos por token) junto con el motor de inferencia APEX, compilado específicamente para Android. El autor del repositorio es Yoyojojo, y el modelo base es la cuantización GGUF de davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF. El objetivo es ejecutar un modelo de 35B completamente en un teléfono, sin conexión a internet ni servidor, con una ventana de contexto de 64K tokens.

La propuesta técnica se apoya en tres pilares: cuantización de 3 bits de los expertos con kernels escritos a medida para la GPU Adreno (Vulkan), reparto de trabajo entre la GPU y la NPU Hexagon para el procesamiento del prompt, y decodificación especulativa con dos modelos auxiliares (una cabeza MTP y un drafter DFlash2) que aceleran la generación sin alterar la salida del modelo principal. El sistema gestiona la memoria de forma elástica ("Phantom Fabric"), manteniendo en RAM los expertos más usados y transmitiendo el resto desde almacenamiento, lo que permite encajar los ~27 GB de pesos en teléfonos de 12-24 GB de RAM.

Es relevante ahora porque demuestra que la inferencia local de modelos de gran tamaño en dispositivos móviles es viable con velocidades utilizables (18-27 tokens/s en generación, 80-110 tokens/s de lectura de prompt en un Snapdragon 8 Elite Gen 5), y porque expone una API compatible con OpenAI en localhost, lo que habilita agentes y herramientas de terceros sin salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 64K tokens (32K o 16K en teléfonos con menos memoria, ajustado automáticamente) |
| Tipos de cuantizacion | 3 bits (expertos cuantizados con kernels propios para GPU Adreno) |
| Idiomas soportados | Inglés (en); multilingüe no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión propia para el motor APEX: "trunk + ...", listado incompleto en la model card) |
| Pipeline | image-text-to-text (visión + texto) |
| Tamaño del repositorio | 33,3 GB |
| Requisitos de dispositivo | Android 64 bits, 12 GB de RAM o más, ~40 GB de almacenamiento libre |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts de 35B con 3B parámetros activos por token, cuantizado a 3 bits y adaptado para ejecución en Android. No se dispone de información sobre la arquitectura interna exacta (número de capas, dimensión de las cabezas de atención, número de expertos por capa) ni sobre el proceso de entrenamiento (tokens de entrenamiento, composición del dataset, uso de RLHF o DPO), ya que la model card se centra en el motor de inferencia y no en el modelo base. La etiqueta "abliterated" sugiere que el modelo ha sido modificado para eliminar mecanismos de rechazo, aunque no se detalla el procedimiento.

Las innovaciones técnicas destacables están en el motor APEX, no en el modelo: decodificación especulativa con una cabeza MTP y un drafter DFlash2 que solo conservan los tokens que el modelo grande habría generado, kernels de GPU para expertos cuantizados a 3 bits ejecutados sobre las unidades enteras de la Adreno, reparto dinámico del procesamiento de prompt entre GPU y NPU Hexagon con fallback automático a GPU si la NPU falla, y un gestor de memoria ("Phantom Fabric") que mantiene en RAM los expertos calientes y transmite los fríos desde almacenamiento, devolviendo memoria al sistema operativo cuando Android la necesita. En el primer arranque el motor autocalibra sus kernels y elige el reparto NPU/GPU más rápido para el dispositivo concreto.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de pensamiento ("thinking mode") con presupuesto configurable.
- Generación de código (18-27 tokens/s en el dispositivo de referencia).
- Procesamiento de imágenes: el codificador de visión se ejecuta en la NPU, con ~1 segundo por imagen.
- Llamada a herramientas (tool calling) en formato OpenAI, con streaming.
- Soporte de agentes: la interfaz web APEX Agent incluye herramientas integradas de calculadora, ficheros, shell, búsqueda web, descarga de páginas y MCP.
- API compatible con OpenAI en `http://127.0.0.1:28744/v1` con el identificador de modelo `qwen4-35b-a3b`, lo que permite conectar cualquier cliente o framework compatible.
- Conversaciones concurrentes: 3 conversaciones simultáneas más 1 en cola.
- Ejecución completamente offline una vez instalado; la API escucha solo en localhost con su propia clave.
- Capacidades multilingües no disponibles; el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Asistente personal offline en el móvil: el modelo gestiona conversaciones multi-turno con hasta 64K tokens de contexto y visión, sin enviar datos a la nube, lo que resulta adecuado para uso en zonas sin cobertura o para información sensible.
- Agente local con acceso a herramientas: mediante la API compatible con OpenAI y la interfaz APEX Agent, el modelo puede ejecutar cálculos, leer ficheros, lanzar comandos de shell, buscar en la web y conectarse a servidores MCP, todo desde el propio teléfono.
- Generación y revisión de código en movilidad: a 18-27 tokens/s el modelo puede completar funciones, explicar fragmentos o revisar cambios desde un terminal Android, integrándose con clientes OpenAI-compatible.
- Análisis de imágenes en el dispositivo: el codificador de visión en la NPU procesa una imagen en ~1 segundo, útil para extraer texto de documentos, describir fotos o responder preguntas sobre capturas de pantalla sin subirlas a un servicio externo.
- Automatización de tareas personales con el shell integrado: el agente puede leer y escribir ficheros y ejecutar comandos en el entorno Termux, por ejemplo para organizar notas o procesar descargas.
- Prototipado de aplicaciones de IA en Android: los desarrolladores pueden apuntar sus propias apps o scripts a `http://127.0.0.1:28744/v1` para probar flujos de agentes, streaming y tool calling sin coste de API ni dependencia de red.
- Evaluación de modelos MoE de gran tamaño en hardware de borde: el paquete sirve como banco de pruebas para medir velocidades reales de un 35B/3B activo en Snapdragon, con métricas de lectura de prompt y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones del motor en un Red Magic 11 Pro (Snapdragon 8 Elite Gen 5, 24 GB de RAM):

| Metrica | Valor medido |
|---|---|
| Generación de código | 18-27 tokens/s |
| Generación en inglés | ~18 tokens/s |
| Lectura de prompt (GPU + NPU) | ~80-110 tokens/s |
| Procesamiento de imagen (NPU) | ~1 s por imagen |
| Contexto por conversación | 64K tokens (32K/16K en teléfonos menores) |
| Conversaciones simultáneas | 3 activas + 1 en cola |
| Generación en teléfono de 12-14 GB | ~11 tokens/s |
| Tamaño de los pesos | ~27 GB |

## Requisitos de hardware

- RAM: mínimo 12 GB en el teléfono; con 24 GB el modelo corre con margen y con 12-14 GB responde a ~11 tokens/s gracias al streaming de expertos desde almacenamiento.
- Almacenamiento: ~40 GB libres para el runtime y los ~33 GB del repositorio.
- Dispositivo de referencia: Snapdragon 8 Elite Gen 5 (Red Magic 11 Pro, 24 GB), usando GPU Adreno (Vulkan) y NPU Hexagon conjuntamente.
- Otros Snapdragon recientes: deberían funcionar solo con GPU, aunque según la model card no están probados; hay soporte en preparación para Snapdragon 8 Gen 3 (por ejemplo Galaxy S24 Ultra).
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) en su formato original de ~27 GB de pesos; no se documenta despliegue en PC con vLLM, llama.cpp, Ollama o TGI, ya que el paquete está compilado exclusivamente para Android.
- Despliegue en Android: instalación con una línea (`install.sh`) sobre NewTermux o Termux; comandos `apex-api`, `apex-test`, `apex-stop` y `apex-update`.
- Latencia y throughput: los indicados en la tabla de benchmarks; no hay datos de latencia por token individual más allá de los tokens/s.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este paquete con alternativas equivalentes de ejecución de MoE en móvil, ya que la información proporcionada no incluye mediciones de otros modelos en el mismo hardware. Como referencia estructural del modelo subyacente:

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete) | 35B | 3B | 64K | Apache 2.0 | GGUF para Android vía APEX |
| Qwen4-35B-A3B-Cloudroom-GGUF (base) | 35B | 3B | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas de mismo tamaño en móvil | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está etiquetado solo para inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La etiqueta "abliterated" indica que se han eliminado los mecanismos de rechazo del modelo, lo que aumenta el riesgo de generar contenido inapropiado y debe tenerse en cuenta en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay benchmarks publicados que permitan estimar su fiabilidad.
- La decodificación especulativa y el reparto NPU/GPU están verificados token a token según el autor, pero no hay evaluación independiente publicada.
- Requiere Android de 64 bits con al menos 12 GB de RAM y ~40 GB libres; en teléfonos de 12-14 GB la velocidad baja a ~11 tokens/s.
- El soporte para Snapdragon distintos del 8 Elite Gen 5 no está probado; el soporte para Snapdragon 8 Gen 3 está anunciado pero no disponible.
- El motor está compilado solo para Android; no hay rutas de despliegue documentadas en servidores, GPU de escritorio ni contenedores.
- La licencia Apache 2.0 del repositorio permite uso comercial, pero la licencia y condiciones del modelo base (Qwen4-35B-A3B-Cloudroom-GGUF) no se detallan en la información disponible y conviene verificarlas antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del paquete.
- El listado de ficheros de la model card está truncado ("trunk + ..."), por lo que la composición exacta del directorio `model/` no está completa en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yoyojojo/APEX-Qwen4-35B-A3B-Phone
- Modelo base: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF
- Instalador: https://huggingface.co/Yoyojojo/APEX-Qwen4-35B-A3B-Phone/resolve/main/install.sh
- NewTermux (APK): https://github.com/The412Banner/NewTermux/releases/latest
- Termux en F-Droid: https://f-droid.org/packages/com.termux/
- Termux en GitHub: https://github.com/termux/termux-app/releases
- API local tras la instalación: http://127.0.0.1:28744 (interfaz web) y http://127.0.0.1:28744/v1 (API compatible con OpenAI)
