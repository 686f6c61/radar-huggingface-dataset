# SajjadMajdi/facet-files-search

## Resumen

facet-files-search es un modelo de recuperación de imágenes por texto (*text-to-image retrieval*) en dispositivo, derivado de google/siglip2-base-patch16-224 de Google. Lo desarrolla Sajjad Majdi como componente de la aplicación Facet Files, una app de gestión de ficheros y fotos con búsqueda semántica de fotografías en persa e inglés. Resuelve el problema de buscar imágenes por descripción textual sin salir del teléfono, sin enviar las fotos a un servidor.

La arquitectura subyacente es SigLIP 2, un transformer bi-encoder visión-lenguaje con patch size 16 y resolución 224, en la variante base (B/16). Los cambios respecto al original consisten en almacenar los pesos en 8 bits, recortar el vocabulario del tokenizador a lo que necesitan el inglés y el persa, y empaquetar todo en un formato de fichero propio de 245 MB (`siglip2.facet`). La inferencia se realiza con un motor en C incluido en la app mediante JNI.

Es relevante porque demuestra un caso de uso real de compresión y reducción de vocabulario de SigLIP 2 para despliegue en móvil con licencia Apache 2.0, aunque su publicación es reciente y no existen métricas de evaluación ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder visión-lenguaje (SigLIP 2, patch 16, resolución 224) |
| Parametros totales | no disponible (pesos almacenados en 8 bits; fichero de 245 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en disco (formato propio `siglip2.facet`); no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | inglés y persa (vocabulario recortado a lo necesario para ambos) |
| Licencia | Apache 2.0 (pesos); motor C de la app bajo GPL-3.0 |
| Formato de pesos | formato propio `siglip2.facet` (245 MB, SHA-256 `d4139d04f8c2ca5d520b254b0a7186de1cf9abe5ef2bba172d966318830ff161`) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-224, que emplea una arquitectura SigLIP 2 de dos torres (codificador de imagen por parches de 16 px a 224 px y codificador de texto) entrenada originalmente por Google para alineamiento imagen-texto. No se documenta ningún reentrenamiento adicional por parte de Sajjad Majdi: los cambios son de transformación del modelo (cuantización a 8 bits, reducción del vocabulario del tokenizador y conversión al formato `siglip2.facet`).

La innovación técnica destacable es la ingeniería de despliegue: los pesos se almacenan en 8 bits, el vocabulario se recorta a lo necesario para inglés y persa, y se utiliza un motor propio en C (`sense.c`, `sense.h`, `sense_sdot.c`) con multiplicación de punto y coma en enteros, integrado en Android vía JNI. El convertidor de pesos es `sense_model.py`. No hay información sobre dataset de entrenamiento propio, RLHF, DPO ni decodificación especulativa.

## Capacidades

- Recuperación de imágenes por consulta textual (búsqueda semántica de fotos) en inglés y persa.
- Codificación conjunta de imágenes y texto en un espacio vectorial compartido para calcular similitudes.
- Ejecución completamente en dispositivo (inferencia local en móvil mediante el motor en C).
- Reducción de huella de almacenamiento con pesos en 8 bits (245 MB) y vocabulario reducido.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, uso de agentes ni multimodalidad de salida.

## Casos de uso

- Búsqueda semántica de fotos en el teléfono: el usuario escribe una descripción en persa o inglés y la app recupera imágenes parecidas calculando similitudes en el espacio vectorial compartido. Adecuado por su tamaño de 245 MB y ejecución local.
- Gestión de galerías en dispositivos sin conectividad: al no requerir servidor, funciona en modo avión o con privacidad estricta.
- Organización automática de albums por consulta: etiquetado o filtrado de fotos según consultas textuales, aprovechando el vocabulario persa.
- Digitalización de archivos personales con fotos adjuntas: búsqueda combinada entre nombres de ficheros y contenido visual en una app de gestión de documentos.
- Aplicaciones de demostración de SigLIP 2 en móvil: base para prototipos de búsqueda visual offline en Android.
- Filtros de contenido en bibliotecas de imágenes locales: recuperación de fotos relevantes para una categoría descrita en texto sin subir datos a la nube.
- Investigación aplicada en recuperación multimodal con modelos compactos: referencia de pipeline de cuantización a 8 bits y reducción de vocabulario para despliegue en sustancial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se reportan métricas de latencia, throughput ni calidad de recuperación (Recall@k) del formato `siglip2.facet` frente al modelo original.

## Requisitos de hardware

- Inferencia en dispositivo: el modelo está diseñado para ejecutarse en teléfono mediante un motor en C (JNI en Android), con fichero de pesos de 245 MB en 8 bits.
- Memoria: aunque no se reporta la VRAM/RAM exacta, el fichero de pesos ocupa 245 MB; se requiere espacio adicional en RAM para activaciones y buffers durante la inferencia.
- GPU recomendadas: no disponibles; el caso de uso principal es CPU/NPU móvil, no GPUs de escritorio.
- Cabe en GPUs de consumo: no se documenta integración con llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: app de Facet Files en Android con motor propio en C; conversión mediante `sense_model.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| facet-files-search | no disponible (8 bits, 245 MB) | no disponible | Apache 2.0 (pesos) | Hugging Face y GitHub | `siglip2.facet` |
| google/siglip2-base-patch16-224 | base (B/16) | no disponible | Apache 2.0 | Hugging Face | safetensors (original) |
| CLIP ViT-B/16 | base (B/16) | no disponible | no disponible en la informacion | Hugging Face | safetensors |
| Otras variantes SigLIP 2 (B/16 384, L/16) | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face | safetensors |

La principal diferencia frente al modelo original es el tamaño reducido (245 MB con pesos en 8 bits), el vocabulario recortado (inglés y persa) y el formato propio orientado a móvil. No hay datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos: heredados del dataset de entrenamiento original de SigLIP 2, no documentados en la ficha.
- Riesgo de alucinación: en tareas de recuperación, posibles falsos positivos al puntuar imágenes no relacionadas con la consulta; no se reportan métricas de precisión.
- Limitaciones de idioma: el vocabulario se ha recortado a inglés y persa; no hay soporte documentado para otros idiomas.
- Limitaciones de contexto: no se especifica longitud de contexto ni número máximo de tokens de texto por consulta.
- Licencia: los pesos son Apache 2.0, pero el motor C incluido en la app es GPL-3.0; integrar el motor en un producto propietario puede obligar a liberar código bajo GPL.
- Caveat de producción: la publicación es muy reciente (26/12/2026), sin descargas ni likes, sin benchmarks y sin documentación de pipeline (`pipeline: no disponible`); el formato `siglip2.facet` es propio y no compatible con librerías estándar.
- El hash SHA-256 publicado debe verificarse antes de usar el fichero descargado.

## Enlaces

- Hugging Face: https://huggingface.co/SajjadMajdi/facet-files-search
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Repositorio Facet Files: https://github.com/Sajjad-Majdi/Facet-Files
- Rama de modelos: https://github.com/Sajjad-Majdi/Facet-Files/tree/models
- Motor C (JNI): https://github.com/Sajjad-Majdi/Facet-Files/tree/main/gallery/src/main/jni
- Convertidor: https://github.com/Sajjad-Majdi/Facet-Files/blob/main/gallery/tools/sense_model.py
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
