# poisonxa/PXA-Qwen4-35B-A3B-GGUF

## Resumen

PXA-Qwen4-35B-A3B-GGUF es una cuantización del modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen) al formato propietario PXQN knap16, creada por el equipo PXA Labs y publicada bajo el usuario poisonxa. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parámetros totales, según el recuento real de safetensors del modelo original. Esta ficha cuantizada está pensada para ejecutarse exclusivamente en el motor PXA 5.0 o superior, lo que la aleja de los ecosistemas de inferencia convencionales como llama.cpp, vLLM u Ollama.

La relevancia de esta publicación es doble. Por un lado, demuestra la existencia de un formato de cuantización alternativo (PXQN) con su propio motor de inferencia, capaz de mapear el uso de expertos mediante un fichero CSV adjunto para optimizar la colocación de los expertos en memoria. Por otro, incluye cabezas de predicción multi-token (MTP) que habilitan decodificación especulativa, una técnica que puede reducir la latencia de generación en modelos MoE. El repositorio ocupa 37,7 GB y se distribuye bajo licencia Apache-2.0.

El modelo está etiquetado como conversacional y compatible con endpoints, pero la información disponible no detalla la longitud de contexto, los idiomas soportados ni los resultados de benchmarks. Cualquier evaluación de rendimiento real requerirá ejecutar el modelo en el motor PXA 5.0, ya que los pesos en formato PXQN no son cargables por herramientas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repositorio; detalles no disponibles |
| Parametros totales | 55.518.065.792 (recuento real de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PXQN knap16 (formato propietario PXA); cabezas MTP en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con cuantizacion PXQN knap16; requiere motor PXA 5.0 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE), tal como indican los tags del repositorio y la nomenclatura "A3B" (que sugiere aproximadamente 3.000 millones de parámetros activos por token, aunque este dato no está confirmado en la información disponible). La cuantización PXQN knap16 es una transformación de los pesos originales realizada por el equipo PXA Labs; no se trata de un reentrenamiento, sino de un cambio de formato de almacenamiento orientado a su motor de inferencia.

La innovación técnica más destacable de esta publicación es el uso de cabezas de predicción multi-token (MTP), que permiten decodificación especulativa. El repositorio incluye dos versiones de la cabeza MTP (una del 7 de diciembre y otra anterior), ambas en Q4_0, y el motor PXA selecciona automáticamente la adecuada según la GPU. Además, se adjunta un fichero CSV con el mapa de uso de expertos, que el motor lee para colocar los expertos en memoria de forma óptima. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Razonamiento y respuesta multi-turno: el modelo base Qwen4 está diseñado para tareas de razonamiento, aunque no se detallan capacidades específicas en la información disponible.
- Decodificación especulativa mediante cabezas MTP, que acelera la generación al predecir varios tokens por paso.
- Compatibilidad con endpoints, según la etiqueta "endpoints_compatible".
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en infraestructura con motor PXA 5.0: el modelo está diseñado exclusivamente para este motor, por lo que su caso de uso principal es la inferencia en entornos que ya utilicen PXA. La colocación optimizada de expertos mediante el CSV permite ajustar el uso de memoria según la GPU disponible.
- Generación de texto conversacional de alta capacidad: con 55.500 millones de parámetros totales y una arquitectura MoE, el modelo puede gestionar conversaciones complejas siempre que el motor PXA esté correctamente configurado con los ficheros MTP en la misma carpeta.
- Aceleración de inferencia mediante decodificación especulativa: las cabezas MTP incluidas permiten al motor PXA predecir múltiples tokens por paso, lo que resulta adecuado para aplicaciones interactivas donde la latencia es crítica.
- Evaluación comparativa de formatos de cuantización: investigadores interesados en estudiar el impacto del formato PXQN knap16 frente a cuantizaciones estándar (GGUF Q4_K_M, AWQ, etc.) pueden usar este repositorio como caso de estudio, aunque necesitarán el motor PXA para cargarlo.
- Investigación sobre mapeo de expertos en MoE: el fichero expert-counts.csv permite analizar qué expertos se activan con más frecuencia y cómo el motor los distribuye en memoria, lo que puede informar estrategias de poda o especialización de expertos.
- Pruebas de compatibilidad de endpoints: la etiqueta "endpoints_compatible" sugiere que el modelo puede servirse a través de endpoints, útil para prototipos de API conversacional en entornos PXA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 37,7 GB, lo que da una orientación del espacio en disco necesario; la VRAM dependerá de la configuración del motor PXA y del mapeo de expertos.
- GPU recomendadas: no disponible. El motor PXA selecciona la cabeza MTP adecuada "para tu tarjeta", lo que implica soporte de múltiples GPU, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. Con 55.500 millones de parámetros totales y un repositorio de 37,7 GB, es probable que requiera GPUs de gama alta o múltiples GPU, pero no hay confirmación.
- Opciones de despliegue: exclusivamente motor PXA 5.0 o superior. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato PXQN es propietario.
- Latencia y throughput estimados: no disponible. La presencia de cabezas MTP sugiere que el motor implementa decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| PXA-Qwen4-35B-A3B-GGUF | 55.518.065.792 | no disponible | Apache-2.0 | PXQN knap16 / PXA 5.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 | no disponible | Apache-2.0 | safetensors / ecosistema estándar | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | Apache-2.0 | GGUF estándar / llama.cpp, Ollama | Hugging Face |
| IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF | no disponible | no disponible | Apache-2.0 | GGUF estándar / llama.cpp, Ollama | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes. La diferencia clave es el formato: las variantes de Unsloth e IsValorum son compatibles con herramientas estándar, mientras que PXA requiere su motor propietario.

## Limitaciones y advertencias

- Dependencia total del motor PXA 5.0: los pesos en formato PXQN no pueden cargarse con llama.cpp, vLLM, Ollama, TGI ni transformers. Sin el motor PXA, el repositorio es inutilizable.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad, lo que aumenta el riesgo de problemas no documentados.
- Falta de datos sobre sesgos, alucinación y comportamiento en producción: no se ha publicado información sobre evaluaciones de seguridad, sesgos conocidos ni tasas de alucinación.
- Idiomas y contexto desconocidos: no se puede confirmar el soporte multilingüe ni la ventana de contexto máxima, lo que impide planificar su uso en tareas que dependan de contexto largo.
- Gestión manual de ficheros: es necesario descargar el modelo, el CSV de expertos y ambas cabezas MTP, y colocarlas en la misma carpeta. Un error en este paso puede impedir el arranque del motor o degradar el rendimiento.
- Licencia Apache-2.0: permite uso comercial, pero el fichero NOTICE del repositorio puede contener condiciones adicionales que conviene revisar antes de desplegar en producción.
- Fecha de creación futura (2026-12-08): el repositorio tiene marcas temporales que no coinciden con el momento actual, lo que puede indicar datos inconsistentes en la publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release comunitaria de IsValorum (origen de la cabeza MTP): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Cuantización GGUF de Unsloth (origen de la cabeza MTP del 7 de diciembre): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
