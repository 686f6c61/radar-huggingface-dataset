# Tbs4y/BiRefNet

## Resumen

BiRefNet (específicamente el repositorio de exportaciones ONNX publicado por el usuario Tbs4y) es un paquete de archivos ONNX derivados del modelo de segmentación de imágenes BiRefNet. El repositorio no entrena un modelo nuevo: redistribuye copias de exportaciones ONNX existentes bajo licencia MIT y añade un archivo propio cuantizado a INT8 y comprimido con Zstandard.

El elemento diferenciador del repositorio es el archivo `BiRefNet Lite 512 Mobile INT8.lpq.zst`, generado a partir de `BiRefNet Lite 512 Mobile.onnx` (copia de `senty-au/BiRefNet_lite-ONNX-dynamic` en el commit `173d635935b93839608b9b9039da8d1d212471e9`). Aplica cuantización simétrica por bloques de 64 pesos en INT8 sobre los inicializadores FLOAT de al menos 1024 valores que alimentan operaciones MatMul, Gemm, Conv, ConvTranspose o DeformConv, y conserva el resto del archivo ONNX sin cambios.

El resultado ocupa aproximadamente una cuarta parte del tamaño original (el repositorio completo pesa 1,0 GB) y está pensado para reducir el coste de almacenamiento y distribución de un modelo de segmentación binaria de primer plano (saliency/foreground segmentation) en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiRefNet (modelo de segmentación binaria de imágenes; la arquitectura interna no está detallada en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | INT8 simétrico por bloques de 64 pesos (bloque `block: 64`, escala en bfloat16); exportación ONNX FP32 original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32); ONNX cuantizado a INT8 empaquetado en contenedor `LPQ1` y comprimido con Zstandard nivel 19 (`.lpq.zst`) |
| Entrada/salida | Segmentación binaria de primer plano (imagen de entrada, máscara de salida); resolución base 512 en la variante Lite 512 Mobile |
| Tamaño del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo; se limita a redistribuir exportaciones ONNX de BiRefNet y a aplicar una transformada de cuantización post-entrenamiento. La copia base es `BiRefNet Lite 512 Mobile.onnx`, procedente de `senty-au/BiRefNet_lite-ONNX-dynamic`, que corresponde a una variante ligera de BiRefNet con resolución 512 y exportación dinámica en ONNX. No se proporcionan datos sobre el número de tokens, composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de visión).

La innovación técnica del repositorio es el formato de empaquetado `LPQ1`. El proceso identifica todos los inicializadores FLOAT de al menos 1024 valores que son entrada de peso de operaciones MatMul, Gemm, Conv, ConvTranspose o DeformConv, y los cuantiza de forma simétrica en bloques de 64 valores consecutivos con una escala por bloque (`max|w| / 127`, redondeada hacia arriba a bfloat16). Los valores se almacenan como `round(w / scale)` en el rango -127..127. El resto de bytes del archivo ONNX se mantiene intacto y el conjunto se comprime con Zstandard a nivel 19.

El formato tras descomprimir Zstandard (little-endian) es: `'LPQ1'`, un entero sin signo de 32 bits `n`, la cabecera JSON de `n` bytes, relleno de ceros hasta múltiplo de 4, las escalas (bfloat16, una por bloque), los pesos cuantizados `q` (un int8 por peso) y el resto del archivo. La cabecera tiene la forma `{"v":1,"size":<bytes ONNX>,"block":64,"scale":"bf16","segs":[[offset, count], ...]}`. La descompresión a un ONNX FP32 regular consiste en escribir `q * scale` como float32 en el desplazamiento de cada segmento y copiar `rest` alrededor de los segmentos en orden; el resultado mantiene la misma longitud y grafo que el original, con pesos dequantizados.

## Capacidades

- Segmentación binaria de primer plano (saliency) sobre imágenes: dado un archivo de imagen, produce una máscara del sujeto principal.
- Inferencia mediante ONNX Runtime y otros runtimes compatibles con ONNX.
- Exportación dinámica (dynamic shapes) según la fuente `BiRefNet_lite-ONNX-dynamic`.
- Variante Lite 512 Mobile orientada a menor coste computacional (resolución 512).
- Distribución compacta: cuantización a INT8 y compresión Zstandard para almacenamiento y transferencia.
- Soporte de tool calling, agentes, multilingüismo, visión multimodal o audio: no aplicable o no disponible; es un modelo de segmentación de imagen.
- No se documentan capacidades adicionales como thinking mode ni razonamiento multi-paso.

## Casos de uso

- Eliminación de fondo en procesamiento por lotes: el archivo ONNX cuantizado permite ejecutar la segmentación con ONNX Runtime en servidores sin GPU de gama alta, integrado en pipelines de producción que procesan grandes volúmenes de imágenes.
- Preprocesado para generación de imágenes: generar máscaras de primer plano que sirvan como entrada a modelos de difusión para tareas de inpainting o composición.
- Segmentación en aplicaciones de comercio electrónico: aislar productos del fondo para uniformizar catálogos y eliminar fondos no deseados de forma automática.
- Edición de vídeo y fotografía: obtener máscaras por fotograma en aplicaciones de recorte y reemplazo de fondo, aprovechando la ligereza de la variante Lite 512 Mobile para procesamiento cerca del usuario final.
- Sistemas de videollamada y creación de contenido: segmentación en tiempo real en dispositivos de cliente donde el modelo cuantizado reduce el consumo de memoria respecto a la versión FP32.
- Distribución de modelos en entornos con ancho de banda limitado: el contenedor `LPQ1` comprimido con Zstandard reduce el tamaño a una cuarta parte, útil para despliegues en dispositivos embebidos o edge.
- Evaluación y experimentación con cuantización: el formato documentado permite reproducir la dequantización a FP32 y medir la degradación de calidad frente al ONNX original en estudios de compresión de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (mIoU, Dice, etc.) ni datos de latencia o throughput para la versión cuantizada frente a la FP32.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio completo ocupa 1,0 GB; el archivo cuantizado ocupa aproximadamente una cuarta parte de su equivalente FP32, por lo que se puede inferir que reduce la memoria, pero no se indica un valor exacto.
- GPU recomendadas: no disponible. Al ser una exportación ONNX, puede ejecutarse tanto en CPU como en GPU con ONNX Runtime.
- Ejecución en consumer GPU: no disponible de forma explícita; la variante Lite 512 Mobile está orientada a modelos ligeros, por lo que en principio es apta para GPUs de consumo, pero no se confirman cifras.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA/DirectML), y cualquier runtime que acepte ONNX con el grafo original tras dequantizar. El archivo `.lpq.zst` requiere un paso previo de descompresión Zstandard y reconstrucción de pesos FP32 (o adaptación del formato al runtime elegido).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Cuantización | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tbs4y/BiRefNet (variante INT8 lpq.zst) | Segmentación binaria | INT8 simétrico por bloques de 64 | ONNX empaquetado LPQ1 + Zstd | MIT | Hugging Face |
| senty-au/BiRefNet_lite-ONNX-dynamic | Segmentación binaria | FP32 | ONNX | MIT (según fuente citada) | Hugging Face |
| Otras variantes BiRefNet en ONNX | Segmentación binaria | FP32 | ONNX | MIT | Hugging Face |
| Modelos de segmentación ONNX alternativos (p. ej. U2Net, ISNet) | Segmentación binaria | FP32/INT8 | ONNX | variable | Hugging Face |

No se dispone de benchmarks comparativos ni de métricas de calidad para establecer una comparación cuantitativa fiable; los datos de tamaño y formato son los únicos disponibles.

## Limitaciones y advertencias

- El repositorio no incluye datos de rendimiento ni de calidad de la cuantización; la degradación frente a FP32 no está medida ni publicada.
- La cuantización solo afecta a inicializadores FLOAT de 1024 o más valores entrada de MatMul, Gemm, Conv, ConvTranspose o DeformConv; otros pesos permanecen en su precisión original, por lo que el tamaño final puede variar entre variantes.
- El formato `LPQ1` no es estándar: requiere un script de descompresión y reconstrucción antes de ejecutarse en ONNX Runtime u otros runtime convencionales.
- Es un modelo de segmentación de imagen, no de lenguaje: no dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo aplicables.
- No se especifican sesgos, limitaciones de dominio ni condiciones de distribución del dataset de entrenamiento original.
- La licencia MIT permite uso comercial, pero las obligaciones de atribución se deben verificar tanto en este repositorio como en el origen `senty-au/BiRefNet_lite-ONNX-dynamic` y en el proyecto BiRefNet original.
- No se indica el pipeline ni los idiomas en la metadata de Hugging Face, lo que impide más verificaciones automáticas.

## Enlaces

- Hugging Face: https://huggingface.co/Tbs4y/BiRefNet
- Origen citado de la exportación ONNX: https://huggingface.co/senty-au/BiRefNet_lite-ONNX-dynamic (commit `173d635935b93839608b9b9039da8d1d212471e9`)
- Proyecto BiRefNet original: no disponible en la información proporcionada.
- Paper, blog o demo: no disponible en la información proporcionada.
