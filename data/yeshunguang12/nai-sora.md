# yeshunguang12/NAI-SORA

## Resumen

NAI-SORA es un modelo publicado en Hugging Face por el usuario yeshunguang12 bajo una licencia propia denominada "nai-sora". A pesar de su nombre y de su ficha, no se trata de un modelo de lenguaje generativo al uso: la model card lo describe como una aplicación de escritorio para Windows ("all-in-one workspace") orientada a la generación de imágenes con NovelAI, con asistencia de un modelo local para tareas auxiliares de prompt engineering, etiquetado y organización de viñetas.

El repositorio contiene un paquete de software (NAI-SORA.zip) que integra una interfaz para ensamblar prompts por bloques (personaje, pose, vestuario, expresión), validación en tiempo real de etiquetas estilo Danbooru, un diccionario coreano de etiquetas y herramientas de posprocesado (upscaling, censura, borrado de EXIF, creación de cómics). La generación de imágenes propiamente dicha se delega en la API de NovelAI; el modelo de pesos incluido en el repo (8.190.735.360 parámetros según safetensors) actúa como asistente local ("SORA ASSIST") para revisión semántica de prompts, traducción de lenguaje natural a etiquetas y desglose de guiones en viñetas.

El interés del artefacto es acotado: no es un modelo fundacional reutilizable ni una librería, sino una aplicación empaquetada con un modelo auxiliar de aproximadamente 8,2 mil millones de parámetros, distribuida en formato ONNX y GGUF, con etiqueta `not-for-all-audiences` por contenido para adultos y con soporte declarado únicamente para coreano. La información técnica publicada es muy limitada y la mayor parte de los datos habituales (arquitectura, contexto, benchmarks) no está disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 8.190.735.360 (según safetensors) |
| Parámetros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo distribuye ONNX y GGUF) |
| Idiomas soportados | coreano (único idioma declarado en la model card) |
| Licencia | nai-sora (license: other, license_name: nai-sora) |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (transformer, MoE, híbrido u otra), ni sobre el volumen o la composición del dataset de entrenamiento, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La model card no incluye detalles técnicos del modelo de pesos; se limita a describir la aplicación que lo acompaña.

Lo único verificable es el recuento de parámetros (8.190.735.360) y la presencia de artefactos en formato ONNX y GGUF, lo que sugiere que el modelo está pensado para inferencia local en CPU o GPU de consumo mediante runtimes como ONNX Runtime o llama.cpp. La función declarada del modelo dentro de la aplicación es la de asistente local ("SORA ASSIST") que no envía prompts a servicios externos, encargado de detectar contradicciones que las reglas estáticas no capturan, convertir instrucciones en lenguaje natural a etiquetas y generar borradores de bloques o desgloses de guion en viñetas.

## Capacidades

- Asistencia a la construcción de prompts: propone etiquetas a añadir o eliminar a partir de instrucciones en lenguaje natural ("que llueva de noche", "ponle gafas").
- Revisión semántica de prompts: detecta contradicciones ambiguas, erratas fuera de diccionario y frases mal formadas que el validador basado en reglas no identifica.
- Generación de borradores de bloques: crea nuevas descripciones de expresiones o vestuario no presentes en el catálogo.
- Desglose de guiones en viñetas: divide una historia en capítulos y viñetas, asignando personaje, pose, vestuario, expresión, fondo y diálogo a cada una.
- Integración con un diccionario coreano de etiquetas Danbooru (búsqueda por hangul y por consonantes iniciales).
- Soporte de validación estática complementaria: formato de pesos, duplicados, conflictos entre bloques y límite de 1470 tokens de NovelAI.
- No se declaran capacidades de tool calling, razonamiento multi-paso general, matemáticas, código ni visión más allá del etiquetado y la búsqueda de imágenes descritas en la aplicación.

## Casos de uso

- Construcción asistida de prompts para NovelAI: el modelo traduce una descripción en coreano a un conjunto de etiquetas compatibles con Danbooru y las coloca en las casillas correctas (principal, personaje, positivo/negativo), reduciendo el conocimiento previo de etiquetas necesario.
- Validación previa a la generación: revisa el prompt ensamblado y señala contradicciones semánticas (por ejemplo, combinaciones incompatibles de vestuario y estado) antes de consumir Anlas, lo que evita generaciones fallidas y gasto innecesario.
- Creación de cómics a partir de un guion: desglosa una historia en capítulos y viñetas, asigna parámetros por viñeta y permite generar cada una con la proporción correcta, útil para flujos de webtoon vertical.
- Etiquetado y organización de una biblioteca de imágenes: extrae etiquetas de archivos PNG con metadatos de NovelAI, busca imágenes por descripción o por similitud y borra EXIF antes de compartirlas.
- Flujos de posproducción locales: combinado con las herramientas de la aplicación (upscaler 2x, censura por regiones, borrado de fondo), permite cerrar el ciclo de generación, retoque y publicación sin salir del equipo.
- Despliegue en un equipo de escritorio modesto: al distribuirse en GGUF y ONNX y ejecutarse en local, puede usarse en un PC Windows sin GPU dedicada, manteniendo los prompts fuera de servicios de terceros (salvo la generación de imágenes, que sí llama a NovelAI).
- Acceso desde dispositivos móviles en la misma red: la aplicación expone la interfaz por Wi-Fi o Tailscale, de modo que el modelo auxiliar se ejecuta en el PC y se consume desde el teléfono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con 8,19 mil millones de parámetros, una cuantización de 4 bits requeriría del orden de 4-5 GB de VRAM, y en FP16 alrededor de 16 GB, pero son estimaciones teóricas no confirmadas por el autor.
- GPU recomendadas: no disponible. La aplicación declara que ciertas funciones (upscaling, censura) usan la tarjeta gráfica, pero no especifica modelos mínimos.
- GPU de consumo: no confirmado. Por tamaño, un modelo de 8B cuantizado podría caber en tarjetas con 8 GB o más, pero no hay validación publicada.
- Opciones de despliegue: la aplicación incluye su propio runtime (Python embebido y Microsoft Edge WebView2); los pesos se distribuyen en ONNX y GGUF, por lo que en teoría podrían cargarse con ONNX Runtime o llama.cpp, aunque no se documenta un procedimiento independiente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría (asistentes locales para ingeniería de prompts de generación de imágenes), y las diferencias de formato (aplicación empaquetada frente a modelo fundacional) dificultan una comparación directa con LLM de 8B de propósito general.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio está marcado como `not-for-all-audiences` y la model card advierte de escenas y poses sexuales; no es apto para uso general ni para entornos profesionales sin control de acceso.
- Licencia restrictiva y opaca: la licencia "nai-sora" es de tipo "other" y no se detallan sus términos en la información disponible; antes de cualquier uso comercial debe revisarse el texto completo de la licencia en el repositorio.
- Dependencia de un servicio externo: la generación de imágenes requiere un token de la API de NovelAI y consume Anlas; el modelo local solo cubre tareas auxiliares.
- Idioma: solo se declara coreano; no hay evidencia de calidad en castellano ni en otros idiomas.
- Documentación técnica insuficiente: no se publican arquitectura, contexto, datos de entrenamiento ni evaluaciones, lo que impide verificar su calidad o reproducibilidad.
- Riesgo de alucinación: al proponer etiquetas y desgloses de guion, el modelo puede introducir etiquetas inexistentes o combinaciones incoherentes; la propia aplicación aplica una segunda validación por diccionario y límite de tokens, lo que sugiere que no es fiable sin ese filtro.
- Distribución como ejecutable sin firma: el paquete se entrega como ZIP con un .exe no firmado, lo que obliga a comprobar su integridad y a aceptar advertencias de SmartScreen.
- Sesgos: no documentados, pero el entrenamiento orientado a etiquetas Danbooru y contenido para adultos implica sesgos de representación propios de ese corpus.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yeshunguang12/NAI-SORA
- Descarga del paquete: https://huggingface.co/yeshunguang12/NAI-SORA/resolve/main/NAI-SORA.zip
