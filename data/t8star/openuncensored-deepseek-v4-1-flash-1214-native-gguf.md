# t8star/OpenUncensored-DeepSeek-V4.1-Flash-1214-native-GGUF

## Resumen

OpenUncensored-DeepSeek-V4.1-Flash-1214-native-GGUF es un paquete de inferencia local empaquetado por el usuario t8star para el framework Strata-T8, derivado de una cuantización del modelo DeepSeek-V4.1-Flash-1214 en su variante "Uncensored" publicada por OpenUncensored. No es un GGUF monolítico estándar ni el modelo oficial de DeepSeek, sino un formato nativo propio que combina un peso principal GGUF con dos tablas Engram en safetensors y componentes opcionales de visión y decodificación especulativa.

El modelo está orientado a ejecución offline en Windows x64 con GPU NVIDIA (CUDA 13, controladores 580 o superiores) mediante la aplicación Strata-T8, que expone una API compatible con OpenAI y nodos para ComfyUI. Su propuesta diferencial es ofrecer un modelo de gran tamaño con pesos sin censura, capacidades multimodales (imagen y vídeo por fotogramas con marca de tiempo) y un contexto configurable de hasta 128K tokens, todo con licencia MIT.

El repositorio ocupa 511,6 GB y tiene 41.916 descargas, lo que indica un interés notable pese a los requisitos de hardware extremos. La relevancia actual radica en que permite desplegar localmente un modelo tipo DeepSeek V4.1 con ajustes de inferencia avanzados (selección de número de expertos, borrador DSpark) sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tablas Engram; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (el paquete permite seleccionar 6 expertos en modo Full o 5 en modo Faster) |
| Longitud de contexto | 8.192 tokens por defecto; configurable entre 512 y 131.072 (128K) tokens en Strata-T8 0.2.31-t8.5 o superior |
| Tipos de cuantización | Formato nativo mixto: expertos en MXFP4 y otros tensores en Q8_0; no es IQ3 ni Q4_K_M |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF nativo (299,08 GB) + dos safetensors Engram (101,54 GB cada uno) + vision.bin (971 MB) + dspark.bin (8,50 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214 desarrollado por DeepSeek-AI, sobre el que OpenUncensored publicó una variante sin censura y t8star realizó la conversión al formato nativo de Strata-T8. Se trata de una arquitectura Mixture-of-Experts con tablas Engram adicionales que actúan como memoria o índice externo y que, en este paquete, se distribuyen como dos ficheros safetensors separados (los shards 47 y 48 del modelo original). El peso principal emplea un formato híbrido con expertos cuantizados en MXFP4 y otros tensores en Q8_0.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. El paquete incorpora tres innovaciones de inferencia destacables: selección dinámica del número de expertos activos (6 en modo Full, 5 en modo Faster), decodificación especulativa opcional mediante un borrador DSpark de 8,50 GB, y un modo "calidad prioritaria" limitado a texto y a GPUs SM 8.9 y SM 12.0 (incluida RTX 5090). La visión se resuelve con una torre visual de 971 MB y análisis de vídeo por extracción de fotogramas con marca de tiempo, no mediante codificación temporal nativa.

## Capacidades

- Generación de texto en chino e inglés con contexto largo configurable hasta 128K tokens.
- Razonamiento y conversación multi-turno con historial compartido dentro de la ventana de contexto.
- Capacidad multimodal de imagen y vídeo (análisis de fotogramas con marca de tiempo) si se descarga el directorio `vision/`.
- API local compatible con OpenAI, con Base URL e ID de modelo configurables (`deepseek-v4.1-flash-1214-openuncensored` por defecto).
- Integración con ComfyUI mediante nodos específicos del proyecto Strata-T8.
- Decodificación especulativa opcional con el borrador DSpark para acelerar la generación.
- Modo sin censura ("uncensored") heredado de los pesos de OpenUncensored.
- No incluye modelo ASR: la transcripción de audio requiere configuración externa.

## Casos de uso

- Asistente conversacional local sin conexión: el modelo puede gestionar diálogos multi-turno en chino o inglés con hasta 128K tokens de contexto compartido entre entrada, historial y salida, útil en entornos con requisitos de privacidad donde no se permite enviar datos a servicios en la nube.
- Análisis de imágenes y vídeo en flujos creativos: con el directorio `vision/` activado y el modo Full, se pueden describir imágenes o analizar secuencias de vídeo mediante fotogramas con marca de tiempo, por ejemplo para etiquetado automático de material audiovisual en pipelines de postproducción.
- Generación asistida dentro de ComfyUI: los nodos oficiales permiten invocar el modelo como paso de texto o análisis visual dentro de grafos de generación de imagen, facilitando la creación de prompts descriptivos a partir de imágenes de referencia.
- Servicio de API local para equipos de desarrollo: al exponer un endpoint compatible con OpenAI, el modelo puede sustituir llamadas a APIs externas en prototipos internos, con control de acceso mediante API Key para entornos de red local.
- Investigación sobre modelos sin censura: al estar basado en los pesos de OpenUncensored, es adecuado para estudiar el comportamiento de modelos con restricciones de seguridad relajadas y evaluar riesgos de contenido sensible en entornos controlados.
- Experimentación con decodificación especulativa: la inclusión del borrador DSpark permite medir ganancias de velocidad frente a la generación estándar en distintos tipos de tarea, útil para investigar técnicas de aceleración de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima de arranque: 12 GB según la comprobación del motor DeepSeek en Strata-T8, aunque es un umbral de inicio y no garantiza un funcionamiento fluido.
- Memoria del sistema: al menos 46 GB de RAM como requisito de arranque.
- GPU compatibles: NVIDIA con CUDA 13 y controladores 580 o superiores; el modo de calidad prioritaria está restringido a SM 8.9 y SM 12.0 (incluida RTX 5090).
- Almacenamiento: SSD rápido con al menos 550 GB libres para el paquete completo; no usar FAT32.
- Despliegue: exclusivamente mediante la aplicación Strata-T8 (versión 0.2.31-t8.5 o compatible para contextos superiores a 8K); no está verificado en cargadores GGUF genéricos como llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles; el rendimiento depende del hardware, del número de expertos activos (Full con 6 o Faster con 5) y del uso opcional del borrador DSpark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenUncensored-DeepSeek-V4.1-Flash-1214-native-GGUF (este) | no disponible | hasta 128K configurable | MIT | Paquete nativo Strata-T8 | Incluye visión y borrador DSpark; requiere Windows y CUDA 13 |
| DeepSeek-V4.1-Flash-1214 (oficial) | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) | Modelo base oficial; sin variante sin censura |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Pesos fuente sin censura antes de la conversión a Strata-T8 |

No se dispone de datos suficientes para comparar parámetros, rendimiento o cuantizaciones con alternativas de la misma categoría fuera del linaje directo del modelo.

## Limitaciones y advertencias

- El paquete no funciona como GGUF independiente: requiere los tres ficheros de `weights/`, el directorio `tokenizer/` y la ejecución previa de `PREPARE.bat`; descargar solo el GGUF principal no es suficiente.
- Solo está verificado en Strata-T8; mezclar índices, tokenizadores, torres visuales o borradores de otras versiones (1017, oficial 1214 u otros GGUF) puede provocar fallos.
- La variante "uncensored" relaja las restricciones de seguridad del modelo original, por lo que puede generar contenido sensible o inapropiado; el propio autor advierte de que las respuestas pueden ser inexactas.
- El soporte multilingüe se limita a chino e inglés; no hay datos sobre otros idiomas.
- La ventana de contexto por defecto es de 8K tokens; ampliarla a 32K o 128K incrementa el consumo de VRAM y RAM y requiere la versión adecuada de Strata-T8.
- El análisis de vídeo se basa en fotogramas con marca de tiempo, no en codificación temporal nativa, y la transcripción de audio exige un modelo ASR externo no incluido.
- Los requisitos de hardware (12 GB de VRAM mínimos, 46 GB de RAM, 550 GB de disco) hacen inviable el despliegue en equipos de consumo convencionales.
- La licencia MIT permite uso comercial, pero se deben conservar las declaraciones de copyright y licencia de las obras derivadas.
- El repositorio ocupa 511,6 GB y la verificación SHA-256 inicial lee aproximadamente 500 GB, lo que implica tiempos de preparación considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t8star/OpenUncensored-DeepSeek-V4.1-Flash-1214-native-GGUF
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos derivados OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Strata-T8 (GitHub): https://github.com/T8mars/Strata-T8
- Strata-T8 Releases: https://github.com/T8mars/Strata-T8/releases/latest
- Nodos ComfyUI Strata-T8: https://github.com/T8mars/Comfyui-Strata-T8
- Framework Strata (Niko1221): https://github.com/Niko1221/Strata
- Documentación de ajustes DeepSeek en Strata-T8: https://github.com/T8mars/Strata-T8/blob/v0.2.31-t8.5/docs/DEEPSEEK-T8.zh-CN.md
- Perfil del autor en Hugging Face: https://huggingface.co/t8star
