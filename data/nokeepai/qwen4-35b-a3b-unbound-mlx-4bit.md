# nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B-Unbound v2.0, publicada por nokeep labs (nokeepai) el 7 de diciembre de 2026. Se trata de una conversión autónoma de los pesos BF16 verificados del modelo base, pensada para ejecutarse en Apple Silicon con memoria unificada de 48 GB o más mediante `mlx-vlm`.

El modelo parte de la arquitectura Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, que nokeep labs ha reconstruido a partir de los pesos originales de Qwen mediante un pipeline propietario de edición de pesos y alineación post-entrenamiento. El resultado es una variante «uncensored» o «unbound» con baja tasa de rechazos, orientada a usos donde se requiere que el modelo siga instrucciones sensibles sin negativas por capas de seguridad.

La relevancia de esta publicación concreta radica en que permite ejecutar un modelo MoE multimodal de 35B en equipos Mac de gama alta sin GPU dedicada, manteniendo intacto el procesador multimodal `Qwen4Processor` y el módulo MTP (multi-token prediction) para decodificación especulativa. El repositorio ocupa 165,9 GB en total, aunque los pesos cuantizados suman 30,45 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen4, con módulo MTP y procesador multimodal |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX-4bit) |
| Idiomas soportados | en, zh, multilingüe (etiquetas de la model card); no disponibles en la metadata de Hugging Face |
| Licencia | Apache 2.0 (con requisito de conservar NOTICE) |
| Formato de pesos | safetensors en cuantización MLX-4bit (7 shards principales + `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso equivalente. Incluye un módulo MTP (multi-token prediction) distribuido en un fichero aparte (`model-mtp.safetensors`, 486,4 MiB) que habilita decodificación especulativa, y un procesador multimodal (`Qwen4Processor`) que permite entrada de imagen y vídeo junto con texto.

Sobre el modelo original de Qwen, nokeep labs aplicó un pipeline propietario de edición de pesos y alineación post-entrenamiento para producir la variante «Unbound», orientada a reducir los rechazos ante instrucciones sensibles. Los algoritmos internos de edición de pesos, las recetas de entrenamiento, el código y los conjuntos de datos propietarios no se han publicado. La model card indica que la versión v2.0 se reconstruyó «limpiamente» a partir de los pesos de stock de `Qwen/Qwen4-35B-A3B`, y que esta cuantización MLX-4bit se convirtió directamente desde los pesos BF16 verificados de la versión v2.0 (105,87 GiB). No se proporcionan detalles sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con procesador `Qwen4Processor` intacto y ficheros `preprocessor_config.json` y `video_preprocessor_config.json` incluidos.
- Generación de código y soporte de herramientas (la model card menciona rendimiento «coding/tool/vision/MTP intacto»).
- Razonamiento con módulo MTP para decodificación especulativa.
- Capacidad multilingüe: la model card reporta verificación en inglés, alemán y ruso (3/3 en pruebas en vivo), además de chino.
- Modo «unbound»: sigue instrucciones sensibles o dañinas sin rechazos por capas de seguridad.
- Compatibilidad con el ecosistema MLX (`mlx-vlm`) en Apple Silicon.

## Casos de uso

- **Investigación en alineación y seguridad de IA**: el modelo permite estudiar el comportamiento de modelos con baja tasa de rechazo, comparando sus respuestas con las del Qwen4-35B-A3B original para analizar el efecto de la edición de pesos. Su licencia Apache 2.0 facilita la publicación de resultados.
- **Evaluación de riesgos y red teaming**: al responder directamente a prompts sensibles, sirve como sujeto de pruebas en auditorías de seguridad de aplicaciones, siempre que los resultados se gestionen en un entorno controlado con moderación externa.
- **Asistencia a la generación de código en Mac**: con 3B parámetros activos y formato MLX-4bit, se puede integrar en flujos locales de desarrollo en Apple Silicon (48 GB de memoria unificada o más) para autocompletado y generación de código sin depender de la nube.
- **Prototipado multimodal en local**: gracias al procesador de imagen y vídeo, permite construir demos de descripción de imágenes, extracción de información de capturas o análisis de vídeo en un Mac de gama alta sin GPU dedicada.
- **Chat multi-turno con contexto conversacional**: la plantilla `chat_template.jinja` y el formato conversational permiten desplegar asistentes de conversación locales para documentos internos, con la advertencia de añadir moderación propia.
- **Servicios de inferencia autoalojados en Apple Silicon**: la licencia Apache 2.0 permite servir el modelo comercialmente en una API propia o en una flota de Mac Studio/Mac Pro con memoria unificada de 48 GB o más, conservando el fichero NOTICE.
- **Generación creativa sin filtros editoriales**: escritura de ficción, guiones o narrativa con temas adultos o controvertidos donde los modelos alineados suelen negarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta cuantización remite a la model card principal del modelo BF16 (`nokeepai/Qwen4-35B-A3B-Unbound`) para los 16 benchmarks emparejados, las tablas de chat en 10 idiomas y el desglose por categoría de `unboundBench v3`, pero esos datos no se incluyen en la información proporcionada. La única verificación de rendimiento reportada aquí es una prueba en vivo con `mlx-vlm` que superó 3/3 sondas en inglés, alemán y ruso.

## Requisitos de hardware

- **Memoria**: la model card indica que esta cuantización MLX-4bit es para Macs con 48 GB o más de memoria unificada. Los pesos suman 30,45 GiB (7 shards safetensors más el módulo MTP).
- **Hardware objetivo**: Apple Silicon (familias M con memoria unificada de 48 GB en adelante: Mac Studio, Mac Pro, MacBook Pro de gama alta).
- **GPU dedicadas**: no aplica; el formato MLX está diseñado para el framework MLX de Apple, no para CUDA. Para 2× H100 (80 GB), H200 o B200, la model card remite a la versión BF16 de 105,87 GiB.
- **Despliegue**: `mlx-vlm` (verificado en vivo con `python -m mlx_vlm.generate`). No hay indicios de soporte vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles. El repositorio dispone de `model-mtp.safetensors` para habilitar decodificación especulativa, aunque no se reportan cifras de aceleración.
- **Reducción de descarga**: los pesos cuantizados son 30,45 GiB frente a 105,87 GiB de la versión BF16, lo que reduce aproximadamente un 71 % el tamaño frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo | Rendimiento |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-4bit (este) | 35B totales / 3B activos | no disponible | MLX-4bit | Apache 2.0 | Apple Silicon 48 GB+ | Sin benchmarks publicados en esta ficha |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | 2× H100 80 GB / 1× H200 / B200 | 16 benchmarks en la model card principal (no incluidos aquí) |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | dispersa | no disponible | no disponible | no disponible |

La comparativa se limita al modelo cuantizado y su fuente BF16; no hay datos suficientes en la información proporcionada para comparar con otros modelos de 35B de otros autores.

## Limitaciones y advertencias

- **Falta de rechazos ante contenido dañino**: la model card advierte explícitamente de que el modelo sigue instrucciones dañinas y responde a prompts sensibles sin negativas por capas de seguridad. Es imprescindible añadir moderación y controles de aprobación independientes antes de exponerlo a usuarios finales o conectar herramientas.
- **Riesgo de alucinación**: no se han publicado tasas de alucinación ni evaluaciones de factualidad; trátese como un riesgo típico de un modelo MoE de este tamaño.
- **Sesgos**: no se proporcionan análisis de sesgos. La edición de pesos sobre el modelo base puede introducir comportamientos no documentados.
- **Riesgo de uso militar o ilegal**: el nombre comercial «Unbound» y el etiquetado «uncensored» facilitan usos contraindicados; conviene documentar el cumplimiento normativo (por ejemplo, reglamentos sobre IA de la UE) antes de cualquier despliegue.
- **Alcance del conteo de parámetros**: según la metadata de Hugging Face, el recuento de parámetros no está verificado; no conviene inferir tamaño de pesos ni VRAM a partir de las cifras 35B/3B.
- **Licencia**: Apache 2.0 permite uso comercial y redistribución, pero exige conservar el fichero NOTICE (sección 4(d)). La model card pide amablemente atribución a `Qwen4-35B-A3B-Unbound v2.0 by nokeep (https://nokeep.ai)` para APIs alojadas.
- **Hardware específico**: el formato MLX no es portable a CUDA; debe usarse exclusivamente en Apple Silicon. El requisito de 48 GB de memoria unificada excluye la mayoría de portátiles de gama media.
- **Idiomas**: los idiomas declarados son inglés, chino y multilingüe. Se verificaron tres sondas (inglés, alemán, ruso) en vivo, pero no hay evaluación sistemática de calidad por idioma.
- **Documentación incompleta**: no se publica longitud de contexto, ni receta de entrenamiento, ni benchmarks específicos de la versión 4bit; el repo de 165,9 GB incluye ficheros que no son pesos (tokenizers, configuraciones, sumas SHA-256), lo que puede confundir la estimación de requisitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Modelo base (BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://nokeep.ai/
- API de nokeep para Qwen4 Unbound: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Modelo de stock de referencia citado: Qwen/Qwen4-35B-A3B (enlace no incluido en la información proporcionada)
