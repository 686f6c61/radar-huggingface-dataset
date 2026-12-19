# strangelab/cellpose-dino-vitb-bf16

## Resumen

Cellpose DINO ViT-B en BF16 (`strangelab/cellpose-dino-vitb-bf16`) es una conversión de precisión del checkpoint `cpdino-vitb` de MouseLand, el modelo de segmentación de instancias para microscopía que forma parte de Cellpose 4.2.1.1 y que utiliza el backbone DINOv3 ViT-B de Meta. Lo publica el usuario strangelab y su propósito es exclusivamente de empaquetado: no se ha reentrenado ni modificado ningún peso, solo se ha convertido a BF16 para reducir el tamaño de descarga de 343,6 MB a 171,8 MB.

El modelo resuelve la segmentación de células y núcleos en imágenes de microscopía mediante máscaras de instancia, y es relevante porque permite ejecutar el flujo por defecto de Cellpose en BF16 (incluido Apple Metal) descargando la mitad de pesos, sin pérdida de fidelidad en las máscaras según las mediciones del autor: 98 de 98 imágenes EVICAN producen máscaras idénticas píxel a píxel respecto al checkpoint original.

Se distribuye en formato de state-dict nativo de Cellpose (`pytorch_model.bin`), con licencia DINOv3 heredada del backbone, y requiere la librería `cellpose==4.2.1.1` más el paquete `dinov3` instalado por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B (DINOv3) como backbone dentro del pipeline CellposeDINO de segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | BF16 (conversión desde el checkpoint original, presumiblemente FP32) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | DINOv3 License (etiquetada como `other`, `license_name: dinov3`) |
| Formato de pesos | `pytorch_model.bin` (state-dict nativo de Cellpose); tamaño de repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo es una conversión de precisión de `mouseland/cellpose-sam` en su variante `cpdino-vitb`, que combina el backbone DINOv3 ViT-B de Meta con la cabeza de segmentación de instancias de Cellpose. La tarea es `image-segmentation` con pipeline de segmentación de instancias para microscopía. No hay información disponible sobre el número de parámetros, la composición del dataset de entrenamiento ni si hubo fases de ajuste fino supervisado o preferencias; el autor indica explícitamente que "no training changed the model" y que esta publicación es solo una conversión BF16.

La innovación relevante es de despliegue, no de modelado: el checkpoint resultante pesa 171,8 MB frente a los 343,6 MB del original y reproduce las mismas máscaras en el camino BF16 por defecto de Cellpose 4.2.1.1 sobre Apple Metal. Para pesos FP32 o para partir de un punto de ajuste fino, el autor recomienda usar el checkpoint original.

## Capacidades

- Segmentación de instancias de células y núcleos en imágenes de microscopía (tarea principal, pipeline `image-segmentation`).
- Generación de máscaras a nivel de píxel compatibles con el formato de salida de Cellpose.
- Ejecución en el flujo BF16 por defecto de Cellpose 4.2.1.1, con soporte de GPU CUDA y Apple Metal mediante `--use_gpu`.
- Integración con la CLI de Cellpose (`python -m cellpose --image_path ... --pretrained_model ... --save_png`).
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes ni multilingüismo: es un modelo exclusivamente de visión para segmentación.

## Casos de uso

- Análisis de imágenes EVICAN en laboratorio: el modelo reproduce las máscaras del checkpoint original en las 98 imágenes de evaluación con F1 agrupado de 0,783 a IoU ≥ 0,5, por lo que sirve para pipelines de segmentación celular ya validados sobre ese conjunto.
- Despliegue en equipos con Apple Silicon: al ser una conversión BF16 pensada para el camino por defecto en Apple Metal, encaja en estaciones de trabajo Mac donde se quiera evitar la descarga de 343,6 MB y ejecutar Cellpose localmente.
- Pipelines de microscopía de alto rendimiento con almacenamiento limitado: la reducción de 343,6 MB a 171,8 MB por checkpoint facilita distribuir el modelo en contenedores, imágenes de laboratorio o nodos con cuota de disco ajustada.
- Segmentación por lotes desde línea de comandos: la integración directa con `python -m cellpose` permite procesar directorios de imágenes `.tif` y exportar máscaras PNG sin escribir código adicional.
- Reproducción de resultados existentes: al ser bit a bit idéntico en máscaras al checkpoint de MouseLand en el runtime BF16 probado, es adecuado para replicar análisis previos sin cambiar las segmentaciones obtenidas.
- Base para experimentos de cuantización adicional: al estar ya en BF16 y mantener el formato state-dict de Cellpose, puede servir como punto de partida para probar otras precisiones o backends, aunque el autor recomienda el checkpoint original para ajuste fino.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre el conjunto de evaluación EVICAN con Cellpose 4.2.1.1 en Apple Metal:

| Metrica | Valor |
|---|---|
| Descarga de pesos (MB) | 171,8 |
| Descarga de pesos de referencia (MB) | 343,6 |
| Imagenes con mascaras identicas al stock a nivel de pixel | 98 / 98 |
| F1 agrupado de mascaras stock a IoU >= 0,5 | 0,783 |

No se han publicado en la información disponible otros resultados de benchmarks (por ejemplo, métricas por clase o comparativas con otros modelos de segmentación).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 171,8 MB en BF16, por lo que la huella de pesos es pequeña y el consumo dominante será el de las activaciones de imagen.
- GPU recomendadas: no disponibles en la información proporcionada; el autor menciona soporte de CUDA y Apple Metal (`--use_gpu`) en Cellpose.
- Compatibilidad con GPU de consumo: plausible por el tamaño reducido del checkpoint, pero no confirmada en la documentación disponible.
- Opciones de despliegue: Cellpose 4.2.1.1 (CLI `python -m cellpose` o API Python) con el paquete `dinov3` instalado desde el repositorio de Meta; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strangelab/cellpose-dino-vitb-bf16` | no disponible | no aplica | 98/98 mascaras identicas al stock; F1 0,783 (EVICAN, IoU >= 0,5) | DINOv3 License | Hugging Face, 171,8 MB |
| `mouseland/cellpose-sam` (`cpdino-vitb`) | no disponible | no aplica | mismo comportamiento en BF16 según el autor | Cellpose + DINOv3 | Hugging Face, 343,6 MB |
| Cellpose 4.2.1.1 stock (referencia del test) | no disponible | no aplica | F1 0,783 (EVICAN, IoU >= 0,5) | Cellpose + DINOv3 | Paquete Cellpose |

No se dispone de datos de otros modelos comparables de segmentación celular en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: no debe usarse como punto de partida para ajuste fino ni cuando se necesiten pesos FP32; el autor recomienda el checkpoint original en esos casos.
- La equivalencia de máscaras (98/98) se midió en un único entorno: Cellpose 4.2.1.1 sobre Apple Metal en BF16; no se garantiza en otros backends o versiones.
- El conjunto EVICAN mezcla condiciones de adquisición y el propio autor advierte que la comparación no establece independencia respecto a todos los datos de entrenamiento upstream.
- Licencia DINOv3 (`other`): es necesario revisar los términos del repositorio de Meta antes de cualquier uso comercial o redistribución; se adjuntan `LICENSE-CELLPOSE` y `LICENSE-DINOV3.md`.
- Dependencia externa obligatoria: Cellpose exige instalar `dinov3` desde el repositorio de Facebook Research en un commit concreto, lo que añade fricción al despliegue.
- No hay información sobre sesgos, tasas de alucinación (no aplica a segmentación) ni rendimiento fuera de microscopía; el modelo está especializado exclusivamente en segmentación de imágenes de microscopía.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, por lo que no hay validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/cellpose-dino-vitb-bf16
- Checkpoint base (MouseLand CellposeDINO ViT-B): https://huggingface.co/mouseland/cellpose-sam/blob/7c61431b5fbb078f3296754bd15d9f51b320f837/cpdino-vitb
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/LICENSE.md
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Documentación de modelos de Cellpose: https://cellpose.readthedocs.io/en/latest/models.html
- Dataset EVICAN: https://doi.org/10.17617/3.AJBV1S
- Detalles del benchmark del autor: https://huggingface.co/strangelab/cellpose-dino-vitb-bf16/blob/ec3b72a8c7f12aa375cf64c03402fb3b3898e0b5/README.md
