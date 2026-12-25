# ziemkowski/Hy4.1-flash-oQ6e-mtp

## Resumen

Hy4.1-flash-oQ6e-mtp es una cuantización en formato MLX del modelo Hy4.1-flash, publicada por el usuario ziemkowski. Se trata de un checkpoint de aproximadamente 220 258 millones de parámetros lógicos, cuantizado con oQ (oMLX v0.8.9) en precisión mixta con un promedio efectivo de 6,739 bits por peso. El objetivo del artefacto es ofrecer una versión ejecutable en el entorno MLX de Apple (Apple Silicon) de un modelo de gran tamaño que, en su forma original, requeriría mucho más espacio de almacenamiento.

El paquete incluye tres componentes diferenciados: el modelo de lenguaje (218 939 millones de parámetros lógicos), un módulo de visión ligero (467 millones) y una cabeza MTP (Multi-Token Prediction, 852 millones). La inclusión de la cabeza MTP es lo que indica el sufijo `-mtp` del nombre, y permite decodificación especulativa o predicción de varios tokens por paso. El repositorio ocupa 185,5 GB en disco, con 172 800 GiB de almacenamiento real de tensores.

Es relevante ahora porque es una de las pocas publicaciones de un modelo de esta escala en cuantización de 6 bits mixta compatible con MLX, lo que lo hace candidato a ejecutarse en estaciones Mac con memoria unificada grande. Sin embargo, el checkpoint no tiene descargas, no tiene afinidad declarada y carece de licencia e información de idiomas, lo que debe tenerse en cuenta antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo declara MLX; incluye componentes de lenguaje, visión y cabeza MTP; no se especifica si es transformer denso, MoE o híbrido) |
| Parametros totales | 220,258B lógicos (218,939B lenguaje + 0,467B visión + 0,852B cabeza MTP) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mezcla de affine 6-bit (grupo 32 y grupo 64), affine 8-bit (grupo 64), BF16, FP32 e I32; promedio efectivo 6,739 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repositorio | 185,5 GB (172 800 GiB de tensores) |
| Lanzamiento | 25 de diciembre de 2026 (creación y actualización el mismo día) |

Distribución de la cuantización por tipo de tensor:

| Formato de almacenamiento | Pesos lógicos | Proporción | Almacenamiento de tensores | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 6-bit, grupo 32 | 63,361B | 28,767% | 51,633 GiB | 7,00 |
| Affine 6-bit, grupo 64 | 148,579B | 67,457% | 112,430 GiB | 6,50 |
| Affine 8-bit, grupo 64 | 7,758B | 3,522% | 7,677 GiB | 8,50 |
| BF16 | 0,551B | 0,250% | 1,026 GiB | 16,00 |
| FP32 | 0,009B | 0,004% | 0,033 GiB | 32,00 |
| I32 | 0,000B | 0,000% | 0,002 GiB | 32,00 |
| Total | 220,258B | 100% | 172,800 GiB | 6,739 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Hy4.1-flash: no se especifica si se trata de un transformer denso, un MoE o una arquitectura híbrida, ni se documenta la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

Lo que sí se documenta es la estructura del artefacto: un modelo de lenguaje principal, un módulo de visión (visión-lenguaje) y una cabeza MTP. La cabeza MTP corresponde a Multi-Token Prediction, una técnica que entrena una cabeza auxiliar para predecir varios tokens futuros de forma simultánea; en inferencia se emplea habitualmente para decodificación especulativa, que reduce el número de pasos de decodificación y mejora el throughput. La cuantización aplicada es de precisión mixta: el 96,2% de los pesos lógicos (grupos 32 y 64 en 6 bits) está en el rango 6-7 bits efectivos, mientras que un 3,5% se conserva en 8 bits y solo un 0,25% permanece en BF16, con una fracción residual en FP32 e I32 (probablemente parámetros peqqueños, normas o índices). La cuantización affine con grupos de 32 y 64 confirma el formato de cuantización por bloques de MLX.

La actualización del 25 de diciembre de 2026 indica que el checkpoint fue recuantizado con oMLX v0.8.9 y recomienda volver a descargarlo a quien tuviera una copia anterior. No hay información sobre el proceso de entrenamiento del modelo base ni de sus innovaciones técnicas.

## Capacidades

- Generación de texto: la presencia de un modelo de lenguaje de 218 939 millones de parámetros lógicos respalda generación de texto general.
- Visión: el repositorio incluye un módulo de visión (0,467B), lo que indica capacidad de entrada de imágenes, aunque no se especifica la modalidad exacta.
- Predicción de múltiples tokens: la cabeza MTP de 0,852B permite decodificación especulativa o predicción de varios tokens por paso.
- Ejecución en MLX: el checkpoint está preparado para la librería MLX de Apple.
- Tool calling y function calling: no disponible en la información.
- Agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Modo de razonamiento o etiquetas think: no disponible en la información.

## Casos de uso

- Generación de texto en local sobre Apple Silicon: el checkpoint está empaquetado en MLX con cuantización de 6,739 bits/peso efectivos, por lo que se puede cargar en una estación Mac con memoria unificada grande (el repositorio ocupa 185,5 GB, de modo que el Mac necesita memoria unificada en ese orden o superior) para generar texto sin depender de servicios en la nube.
- Decodificación especulativa: al incluir una cabeza MTP, el modelo puede usar predicción multi-token para acelerar la generación cuando se integra en un motor que soporte draft-and-verify; resultaría útil para reducir la latencia por token en tareas de generación larga.
- Flujos con entrada de imágenes: el módulo de visión de 0,467B permite alimentar el modelo con imágenes en tareas de descripción, extracción de información o preguntas sobre capturas, aunque la ausencia de documentación obliga a validar la modalidad antes de usarlo.
- Prototipado e investigación con cuantización mixta: el desglose detallado de formatos (6 bits grupo 32 y 64, 8 bits, BF16, FP32, I32) es útil para comparar el impacto de la precisión mixta en calidad frente a checkpoints en BF16 del mismo modelo base.
- Evaluación comparativa en el ecosistema MLX: puede usarse como sujeto de pruebas para medir el rendimiento de MLX en un modelo de ~220B lógicos y observar el consumo de memoria unificado en Apple Silicon.
- Distribución de modelos a gran escala para desarrollo offline: el formato safetensors con metadatos de cuantización permite servir el modelo en entornos sin conexión o con restricciones de red, siempre que se cumplan requisitos de memoria y se resuelva la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se debe inferir del recuento de parámetros; el propio repositorio indica que el recuento sin verificar no debe emplearse para estimar tamaño de pesos ni VRAM. Como referencia de almacenamiento, los tensores ocupan 172 800 GiB (185,5 GB), por lo que el dispositivo debe disponer de memoria al menos de ese orden.
- GPU recomendadas: al ser un checkpoint MLX, está orientado a Apple Silicon con memoria unificada; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio (185,5 GB) supera la memoria de la mayoría de GPU de consumo actuales, y no hay datos para confirmar compatibilidad.
- Opciones de despliegue: MLX (formato nativo del repo) y motores compatibles con MLX; vLLM, llama.cpp, Ollama o TGI no tienen soporte documentado para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia en los metadatos ni en el README, por lo que el uso comercial y la redistribución no están autorizados de forma explícita.
- Sin información de idiomas: se desconoce el soporte multilingüe y la calidad en castellano.
- Sin datos de entrenamiento ni evaluación: no hay información sobre dataset, número de tokens, alineamiento (RLHF/DPO) ni benchmarks.
- Cuantización agresiva en 6 bits: el 67,5% de los pesos lógicos está en affine 6-bit grupo 64 y el 28,8% en grupo 32; se esperable cierta pérdida de calidad frente al modelo original en BF16, aunque no hay mediciones publicadas.
- Riesgo de alucinación: al no existir evaluaciones ni documentación del modelo base, no se puede acotar el riesgo; la inclusión de una cabeza MTP tampoco exime de este riesgo.
- Reputación del repositorio: el checkpoint tiene 0 descargas y 0 me gusta, y no hay pipeline ni campos de idioma declarados; conviene validar su procedencia antes de usarlo en producción.
- Recomendación de recarga: el autor indica que el modelo se recuantizó con oMLX v0.8.9 el 25 de diciembre de 2026 y que se vuelva a descargar si se tenía una copia anterior.
- Longitud de contexto desconocida: no se puede dimensionar el uso para tareas de contexto largo.
- Requisito de memoria elevado: 185,5 GB de repo implican un Hardware con memoria unificada muy superior a la de la mayoría de equipos de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ziemkowski/Hy4.1-flash-oQ6e-mtp
- Proyecto oQ / oMLX: https://github.com/jundot/omlx
