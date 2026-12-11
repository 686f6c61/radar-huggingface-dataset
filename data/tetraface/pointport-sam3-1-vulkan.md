# tetraface/pointport-sam3.1-vulkan

## Resumen

PointPort SAM3.1 Vulkan es una conversión de los pesos de Meta SAM3.1 (`sam3.1_multiplex.pt`) al formato nativo de PointPort, un backend de inferencia en C++ sobre Vulkan que no requiere PyTorch ni CUDA para ejecutar el modelo. Lo publica el usuario tetraface como recurso independiente, no oficial de Meta, y su propósito es permitir la segmentación de imágenes y el seguimiento de vídeo dentro de la aplicación PointPort sin necesidad de descargar el checkpoint original de 3,5 GB ni de convertir los pesos localmente.

El modelo resuelve tareas de segmentación guiada por prompt de texto (imagen estática), generación de máscaras y seguimiento de máscaras sembradas en secuencias de vídeo. Los pesos no se han reentrenado: se trata de una conversión de formato y precisión, con matrices y convoluciones almacenadas principalmente en F16 y algunos tensores seleccionados en F32. El paquete total ocupa aproximadamente 1,85 GB (1,72 GiB).

Es relevante para quienes necesitan ejecutar SAM3.1 en hardware de consumo mediante Vulkan y un stack C++ ligero, evitando dependencias de CUDA y de la pila de PyTorch. La contrapartida es que el bundle está acoplado a una revisión concreta de sam3.cpp y a los wrappers de PointPort, y no es un consumidor genérico de SAM3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector ViT (SAM3.1) convertido a GGML; tracker con manifiestos y pesos binarios separados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; sin ventana de texto declarada) |
| Tipos de cuantizacion | F16 mixto con tensores F32 seleccionados (no se ofrecen GGUF cuantizados a Q4/Q8) |
| Idiomas soportados | en, ja |
| Licencia | SAM License (licencia "other", `sam-license`, actualizada el 19 de noviembre de 2025) |
| Formato de pesos | GGML versión 3 (`sam3-detector-f16.ggml`), JSON de manifiestos y `.bin` para tracking |

## Arquitectura y entrenamiento

El modelo base es Meta SAM3.1, un segmentador de imágenes y vídeo con detector ViT y cabezas de máscara, del que esta conversión conserva la topología. El fichero GGML contiene 1.129 tensores del detector (incluido el tokenizador embebido); el tracker base aporta 475 tensores y la extensión interactiva, cuatro tensores adicionales. La conversión no introduce cambios arquitectónicos: solo transforma el almacenamiento a F16 con tensores F32 puntuales.

No se ha realizado fine-tuning ni entrenamiento adicional. El autor declara explícitamente que los pesos no están ajustados y que el proceso es una conversión de formato y precisión sobre el checkpoint `sam3.1_multiplex.pt`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Segmentación de imágenes guiada por prompt de texto (solo requiere el fichero GGML del detector).
- Generación de máscaras de segmentación (`mask-generation`) sobre imágenes estáticas.
- Seguimiento de vídeo mediante máscaras sembradas, con secuencias de cinco fotogramas validada en pruebas históricas del producto.
- Flujo de tracking interactivo mediante la extensión `interactive-neck.bin`.
- Tokenizador embebido en el fichero del detector, por lo que no se necesita un tokenizer externo.
- Inferencia nativa en C++ sobre Vulkan, sin PyTorch ni CUDA para el backend nativo.
- Idiomas declarados: inglés y japonés.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni visión general más allá de la segmentación.

## Casos de uso

- Segmentación interactiva en aplicaciones de escritorio: el paquete se integra en la DLL/CLI nativa de PointPort para recortar objetos a partir de un prompt de texto, sin instalar CUDA ni PyTorch.
- Edición fotográfica y retoque: generación de máscaras por texto sobre imágenes estáticas usando únicamente `sam3-detector-f16.ggml`, lo que simplifica el despliegue en equipos sin GPU dedicada de gama alta.
- Seguimiento de objetos en vídeo corto: con los cinco ficheros de runtime se pueden seguir máscaras sembradas en secuencias de cinco fotogramas, adecuado para prototipos de anotación o análisis de clips breves.
- Anotación asistida de datasets: el flujo de máscaras sembradas acelera el etiquetado manual de fotogramas clave en pipelines de visión por computador.
- Herramientas de análisis de vídeo en local: al ejecutarse sobre Vulkan en C++, encaja en aplicaciones de escritorio que procesan material sensible sin enviar datos a la nube.
- Pruebas de integración en CI: los ficheros `manifest.json`, `provenance.json` y `SHA256SUMS` permiten verificar integridad y origen en pipelines de empaquetado y smoke tests de release.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evidencia de validación es histórica y de producto: seis máscaras de imagen y secuencias de seguimiento sembrado de cinco fotogramas en una NVIDIA RTX 3060, sin benchmark general ni certificación de hardware AMD o Intel.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el payload de pesos es de aproximadamente 1,85 GB (1,72 GiB), por lo que la huella de memoria será del orden de esa cifra más las activaciones.
- GPU recomendadas: no hay lista oficial; la validación histórica se hizo en una NVIDIA RTX 3060.
- Compatibilidad con GPU de consumo: sí, según la validación en RTX 3060; no hay certificación declarada para AMD ni Intel.
- Backend de despliegue: PointPort SAM3 nativo (DLL/CLI de imagen y CLI de tracking) sobre Vulkan, con una revisión fijada de sam3.cpp registrada en `provenance.json`.
- No compatible como drop-in con Transformers, PyTorch ni otras builds de sam3.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointPort SAM3.1 Vulkan (este) | no disponible | no disponible | GGML F16/F32 + binarios de tracking | SAM License | Hugging Face, acoplado a PointPort |
| facebook/sam3.1 (original) | no disponible | no disponible | checkpoint `.pt` (3,5 GB) | SAM License | Hugging Face |
| Otras builds de sam3.cpp | no disponible | no disponible | según build | SAM License | repos de terceros |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El fichero GGML del detector no es un checkpoint SAM3 genérico completo: el tracking depende de los manifiestos y ficheros de pesos adjuntos.
- Acoplado a la revisión fijada de sam3.cpp y a los wrappers de PointPort; no es consumible por Transformers, PyTorch u otras builds.
- No garantiza la totalidad de la API ni de las funcionalidades de SAM3.1 upstream; el tracking nativo cubre solo el flujo de máscaras sembradas implementado.
- Validación limitada: seis máscaras de imagen y secuencias de cinco fotogramas en RTX 3060; sin garantía para vídeo largo ni certificación en AMD/Intel.
- Conversión no oficial de Meta; posibles sesgos heredados del modelo original, no documentados en esta ficha.
- Riesgo de alucinación de máscaras o segmentaciones incorrectas en imágenes ambiguas; no hay métricas publicadas de calidad.
- La SAM License exige conservar `LICENSE`, `NOTICE` y `licenses/` en cualquier redistribución e incluye condiciones de cumplimiento legal, control de exportaciones y usos prohibidos; hay que leerla completa antes de uso comercial.
- Idiomas declarados limitados a inglés y japonés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetraface/pointport-sam3.1-vulkan
- Modelo base: https://huggingface.co/facebook/sam3.1
- README en japonés: README.ja.md (referenciado en la model card)
- Documentación de validación: VALIDATION.md (incluido en el repositorio)
- Licencia SAM: LICENSE (incluido en el repositorio)
- Avisos de terceros: NOTICE y carpeta `licenses/` (incluidos en el repositorio)
