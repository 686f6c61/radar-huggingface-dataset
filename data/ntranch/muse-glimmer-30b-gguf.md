# NTRanch/Muse-Glimmer-30B-GGUF

## Resumen

Muse-Glimmer-30B es un modelo de lenguaje de tipo transformer desarrollado por meta-models. Este repositorio concreto, NTRanch/Muse-Glimmer-30B-GGUF, no es un modelo original sino un espejo (mirror) no modificado de la cara text-only del lanzamiento oficial, empaquetado en formato GGUF. El archivo replicado es `Muse-Glimmer-30B-KQuant-17GB-Q4_K_M.gguf`, de 16.756.683.904 bytes, con hash sha256 verificado, subido el 13 de diciembre de 2026.

El modelo cuenta con 27.854.794.240 parámetros según los metadatos del Hub (aproximadamente 27,85 mil millones). La licencia es Apache-2.0 según la model card del repositorio upstream. El interés de este repositorio radica en que facilita la descarga del modelo en cuantización Q4_K_M para entornos con recursos limitados, sin necesidad de acceder al repositorio original, y en que ha pasado un escaneo de admisión (gguf-radar) que lo marca como limpio.

No se dispone de información detallada sobre la arquitectura interna, el proceso de entrenamiento ni los idiomas soportados más allá de lo indicado en los metadatos. La model card del mirror es escueta y se limita a documentar la procedencia y la integridad del archivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, según la denominación "30B") |
| Parámetros totales | 27.854.794.240 (≈27,85 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (única cuantización presente en este mirror) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. La denominación "30B" y el tamaño de los pesos (27,85 mil millones de parámetros) sugieren un transformer denso de gran tamaño, pero no se confirma el tipo de atención, la presencia de mezcla de expertos ni otras innovaciones técnicas.

Tampoco se detallan los datos de entrenamiento: número de tokens, composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del mirror se limita a describir la procedencia del archivo y su integridad, sin aportar información sobre el entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional: el tag "conversational" en los metadatos del Hub indica que el modelo está orientado a diálogo.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede desplegarse en infraestructuras de inferencia compatibles con la API de endpoints.
- Capacidades multimodales: la model card menciona una "vision face" (mismo archivo más un proyector mmproj) replicada por separado, lo que indica que el modelo base tiene una variante con visión, aunque este repositorio concreto es solo texto.
- Razonamiento, código, matemáticas, tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en local con recursos limitados: la cuantización Q4_K_M reduce el peso a aproximadamente 16,8 GB, lo que permite ejecutar el modelo en GPUs de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) mediante llama.cpp u Ollama.
- Descarga verificable y archivado: el hash sha256 y el escaneo de admisión permiten a equipos de investigación re-descargar el modelo con garantías de integridad, útil para reproducibilidad.
- Prototipado de asistentes conversacionales: el tag "conversational" lo hace adecuado para experimentar con diálogos multi-turno en entornos de desarrollo.
- Evaluación comparativa de cuantizaciones: al ser un mirror de una cuantización concreta, sirve como referencia para comparar calidad frente a otras cuantizaciones del mismo modelo base.
- Integración en pipelines compatibles con endpoints: el tag "endpoints_compatible" facilita su uso en servicios de inferencia estandarizados.
- Investigación sobre modelos de ~28B: útil para estudiar el comportamiento de modelos de este tamaño en tareas de generación de texto, aunque sin datos de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17-20 GB para la cuantización Q4_K_M (el archivo pesa 16,8 GB; hay que añadir overhead de contexto y caché KV).
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs de consumo con 24 GB de VRAM como la RTX 4090.
- ¿Cabe en GPU de consumo? Sí, en GPUs con al menos 24 GB de VRAM (RTX 3090, RTX 4090). En GPUs de 16 GB no cabría completa; requeriría offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con servicios de endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni detalles suficientes para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio es un mirror, no un modelo original; no debe citarse como trabajo de NTRanch.
- Solo contiene la cara text-only; la variante con visión está en un repositorio separado (NTRanch/Muse-Glimmer-30B-vision-GGUF).
- Solo se ofrece la cuantización Q4_K_M; no hay otras cuantizaciones en este repositorio.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la model card del repositorio upstream para condiciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- La fecha de creación (2026-12-13) es futura respecto a la mayoría de referencias; verificar la vigencia de los enlaces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/Muse-Glimmer-30B-GGUF
- Repositorio upstream citado en la model card: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Repositorio de la variante con visión: https://huggingface.co/NTRanch/Muse-Glimmer-30B-vision-GGUF
