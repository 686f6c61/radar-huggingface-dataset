# OrtariaCore/Glimmer-1.5-30B-GGUF

## Resumen

Glimmer-1.5-30B-GGUF es la redistribución en formato GGUF del modelo base Muse-Glimmer-1.5-30B, publicada por OrtariaCore el 29 de diciembre de 2026. Recoge conversiones de terceros (Unsloth, Ora Computing) y una cuantización propia de 16 GB, empaquetadas para el motor de inferencia OrtariaCore junto con un modelo borrador para decodificación especulativa y un proyector multimodal para imágenes.

El modelo pesa 27.854.794.240 parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0, pero hereda el Usage Policy del modelo original de Meta, que debe leerse antes de cualquier uso en producción. El repositorio ocupa 42,9 GB e incluye variantes de 24 GB, 16 GB y 12 GB pensadas para tarjetas de distintos tamaños.

Su relevancia práctica es que permite ejecutar un modelo de 30B con capacidades multimodales y decodificación especulativa en GPUs de consumo y semipro, sin depender de pesos en precisión completa. No obstante, la ficha del autor advierte que las versiones más comprimidas se alejan de los pesos originales y pierden parte de los límites de calidad fijados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse-Glimmer-1.5-30B de Meta; sin detalles de arquitectura en la información proporcionada) |
| Parámetros totales | 27.854.794.240 (~27,9B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: UD-Q4_K_XL (24 GB), Ortaria-16GB (16 GB, propia de OrtariaCore), Ora-2.5bpw (12 GB); borrador dflash Q4_K_M; proyector mmproj INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con Usage Policy del modelo base de Meta; licencia y aviso de Ora Computing en `ora/`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: la información facilitada no especifica si es un transformer denso, MoE o híbrido, ni la longitud de contexto, el número de tokens de entrenamiento, la composición del dataset o si se aplicaron etapas de RLHF o DPO.

Lo que sí documenta el repositorio es la infraestructura de inferencia. El paquete incluye un modelo borrador `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` (conversión de Unsloth, sin modificar) destinado a decodificación especulativa, y un proyector multimodal `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` de Meta para el procesamiento de imágenes. Las cuantizaciones GGUF se han generado a partir de conversiones previas: la de 24 GB proviene de Unsloth sin modificar, la de 12 GB de Ora Computing sin modificar, y la de 16 GB es una cuantización propia de OrtariaCore derivada de la conversión de Unsloth.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el campo `endpoints_compatible` indican uso en chat y en endpoints compatibles.
- Procesamiento de imágenes: el paquete incluye el proyector `mmproj-...-INT4.gguf`, lo que habilita entrada multimodal visual.
- Decodificación especulativa: el modelo borrador `dflash` está pensado para acelerar la generación.
- Razonamiento y uso de herramientas: no disponible (no confirmado en la información proporcionada).
- Soporte multilingüe: no disponible (no se listan idiomas).
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local: desplegando la cuantización de 24 GB en una GPU de 24 GB o superior, el modelo puede atender diálogos multi-turno sin salida de red, aprovechando el formato GGUF para integrarlo en motores locales.
- Aplicaciones con entrada de imágenes: el proyector INT4 permite tareas de descripción, OCR o preguntas sobre capturas y fotografías sin reconvertir el modelo.
- Inferencia acelerada con borrador especulativo: el archivo `dflash` permite reducir la latencia de decodificación en los motores que soportan esta técnica, útil para interfaces interactivas.
- Despliegue en hardware limitado: la variante de 16 GB y la de 12 GB (2,5 bits por peso) permiten servir el modelo en tarjetas de gama media o en estaciones de trabajo compartidas.
- Prototipado y evaluación en investigación: el repositorio reúne cuantizaciones de tres proveedores distintos, lo que facilita comparar la degradación de calidad frente al modelo original antes de adoptar una versión.
- Integración en pipelines compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere uso como servicio tras una API de chat para aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GB con `UD-Q4_K_XL`, 16 GB con `Ortaria-16GB` y 12 GB con `Ora-2.5bpw`. Los archivos del borrador y del proyector son pequeños y se suman a estas cifras.
- GPUs recomendadas: no se especifican modelos concretos en la información; por capacidad, las variantes requieren tarjetas de 12, 16 o 24 GB de VRAM respectivamente.
- Cabe en GPU de consumo: sí, en el límite, con tarjetas de 24 GB (gama XX90) para la cuantización Q4_K_XL y tarjetas de 16/12 GB para las versiones reducidas.
- Opciones de despliegue: los archivos están preparados para el motor OrtariaCore; al ser GGUF, son compatibles con ecosistemas GGUF como llama.cpp u Ollama (no confirmado en la información).
- Latencia y throughput: no disponibles.
- Entorno probado: NVIDIA bajo Linux; el autor indica que no se han medido resultados en Windows ni en Radeon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Glimmer-1.5-30B-GGUF (OrtariaCore) | ~27,9B | No disponible | Apache 2.0 + Usage Policy del base | 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B-GGUF (Unsloth) | ~27,9B | No disponible | Apache 2.0 | Repositorio de Unsloth |
| Muse-Glimmer-1.5-30B-Ora-GGUF (Ora Computing) | ~27,9B | No disponible | Apache 2.0 | Repositorio de Ora Computing |
| Muse-Glimmer-1.5-30B-GGUF (Meta, original) | ~27,9B | No disponible | Apache 2.0 + Usage Policy | Repositorio oficial |

Los tres primeros son cuantizaciones del modelo de Meta y comparten parámetros y licencia. Las diferencias documentadas se reducen a la cuantización: Q4_K_XL sin modificar de Unsloth, 2,5 bpw de Ora Computing y una conversión propia de 16 GB en OrtariaCore.

## Limitaciones y advertencias

- Calidad degradada en las versiones pequeñas: el autor indica que el archivo de 16 GB se aleja más de los pesos originales que el de 24 GB y no cumple algunos límites de calidad; el de 12 GB todavía más.
- Usage Policy del modelo base: aunque la licencia es Apache 2.0, el original de Meta incluye un `USAGE_POLICY.md` que debe leerse antes de aplicar el modelo en producción.
- Coexistencia de licencias: el código y avisos de Ora Computing tienen su propia licencia y aviso en el directorio `ora/`.
- Plataforma: solo probado en NVIDIA con Linux; comportamiento no verificado en Windows ni en GPUs Radeon.
- Riesgo de alucinación y sesgos: no disponible; no hay documentación al respecto en la información facilitada.
- Idiomas y contexto: no disponible; no se listan idiomas soportados ni longitud máxima de entrada.
- Madurez: el repositorio tiene 0 descargas y 0 likes y se actualizó el mismo día de su creación, por lo que no hay evidencia de uso ni de pruebas por parte de la comunidad.

## Enlaces

- Repositorio principal: https://huggingface.co/OrtariaCore/Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF de Ora Computing: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- GGUF de Meta (original): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
