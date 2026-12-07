# strangelab/cellpose-dino-vitb-bf16

## Resumen

Cellpose DINO ViT-B BF16 es un checkpoint de segmentación de instancias para imágenes de microscopía, publicado por el usuario strangelab como conversión a BF16 del modelo `cpdino-vitb` de MouseLand. No se trata de un modelo entrenado desde cero: es una cuantización del checkpoint original de Cellpose, cuyo backbone es DINOv3 ViT-B de Meta. El objetivo es servir como ruta de inferencia por defecto en BF16 dentro de Cellpose, reduciendo el peso del fichero de 343,6 MB a 171,8 MB sin alterar los pesos en precisión efectiva para el runtime probado.

El modelo resuelve la tarea de segmentación de instancias celulares en imágenes de microscopía, es decir, separar células u objetos individuales dentro de una imagen, no solo detectar píxeles de primer plano. Es relevante porque Cellpose es una herramienta de referencia en biología celular computacional y esta conversión permite ejecutar el pipeline estándar con menor huella de memoria y en hardware de consumo, incluido Apple Metal, manteniendo la equivalencia numérica con el checkpoint original en el entorno probado.

La ficha se basa exclusivamente en la información pública del repositorio de Hugging Face y en la model card. Muchos datos técnicos habituales en modelos de lenguaje (número de parámetros, contexto, idiomas, benchmarks comparativos) no están disponibles o no aplican a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-B (backbone transformer de visión) integrado en Cellpose |
| Parametros totales | no disponible (tamaño del checkpoint: 171,8 MB en BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | BF16 (conversión del checkpoint original en FP32) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | dinov3 (license_name: dinov3; license_link a DINOv3 License) |
| Formato de pesos | PyTorch state-dict nativo de Cellpose (`pytorch_model.bin`) |
| Tarea | Segmentación de instancias en microscopía |
| Modelo base | mouseland/cellpose-sam (relación: quantized) |
| Librería | cellpose |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es una conversión de precisión, no un entrenamiento nuevo. La model card indica explícitamente que "no training changed the model": se parte del checkpoint `cpdino-vitb` de MouseLand (343,6 MB) y se convierte a BF16 (171,8 MB). El backbone es DINOv3 ViT-B de Meta, un transformer de visión auto-supervisado, integrado en la arquitectura de Cellpose para producir máscaras de instancias celulares.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que no es un modelo generativo de lenguaje y la model card no documenta el proceso de entrenamiento original. La innovación técnica relevante es la propia conversión BF16: en la evaluación realizada con Cellpose 4.2.1.1 sobre Apple Metal, la conversión reprodujo las matrices de máscaras a nivel de píxel del checkpoint original, con los mismos valores de tensor en el runtime BF16 probado.

## Capacidades

- Segmentación de instancias celulares en imágenes de microscopía (pipeline `image-segmentation`).
- Producción de máscaras a nivel de píxel, no solo mapas de probabilidad.
- Ejecución mediante la CLI de Cellpose con `--pretrained_model` apuntando al fichero local.
- Compatibilidad con aceleración por GPU CUDA y Apple Metal mediante `--use_gpu`.
- Exportación de resultados a PNG con `--save_png`.
- Uso como modelo preentrenado dentro del ecosistema Cellpose 4.2.1.1.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Segmentación de células en cultivos in vitro: se carga el checkpoint en Cellpose y se procesan imágenes de microscopía de campo claro o fluorescencia para obtener máscaras de instancia por célula, aprovechando la reducción de memoria del BF16.
- Análisis de imágenes EVICAN en investigación: el conjunto EVICAN mezcla condiciones de adquisición, y el modelo obtuvo un F1 pooled de 0,783 con IoU ≥ 0,5, lo que lo hace adecuado para experimentos de segmentación en condiciones heterogéneas.
- Despliegue en estaciones de trabajo con Apple Silicon: al funcionar en Apple Metal y en BF16, permite ejecutar el pipeline en portátiles Mac sin GPU dedicada.
- Integración en pipelines de análisis de alto rendimiento: el menor tamaño del fichero (171,8 MB frente a 343,6 MB) facilita distribuir el modelo en contenedores o entornos con almacenamiento limitado.
- Reproducción de resultados: al reproducir las máscaras del checkpoint original en el runtime probado, sirve para replicar análisis existentes sin cambiar la salida.
- Prototipado rápido en biología celular computacional: la instalación vía pip de Cellpose 4.2.1.1 y DINOv3 permite tener un modelo de segmentación funcional con pocos comandos.
- Docencia y experimentación: el bajo coste computacional y la licencia documentada permiten usarlo en entornos académicos para enseñar segmentación de instancias.

## Benchmarks y rendimiento

La model card reporta una única métrica: sobre las 98 imágenes de evaluación EVICAN completamente anotadas, el F1 pooled con el modelo DINO de serie fue de 0,783 con umbral de IoU ≥ 0,5. La comparación se realizó en Cellpose 4.2.1.1 sobre Apple Metal y mostró que la conversión BF16 reproduce las máscaras del checkpoint original.

| Benchmark | Metrica | Resultado |
|---|---|---|
| EVICAN (98 imágenes anotadas) | F1 pooled, IoU ≥ 0,5 | 0,783 |
| Equivalencia BF16 vs original | Reproducción de máscaras a nivel de píxel | Idéntica en el runtime probado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que no aplican a este modelo. No hay comparación numérica con otros segmentadores en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 171,8 MB en BF16, por lo que la huella de pesos es reducida y el consumo dominante vendrá de las activaciones de imagen.
- GPU recomendadas: no especificadas en la model card; se documenta compatibilidad con CUDA y Apple Metal.
- GPU de consumo: el tamaño del checkpoint sugiere que cabe en GPUs de consumo, aunque no se confirma un modelo concreto.
- Opciones de despliegue: CLI de Cellpose (`python -m cellpose`), con `--use_gpu` para CUDA o Apple Metal; requiere instalar `cellpose==4.2.1.1` y el paquete `dinov3` desde el repositorio de Facebook Research en el commit indicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cellpose DINO ViT-B BF16 (este) | no disponible (171,8 MB) | no aplica | F1 0,783 en EVICAN (IoU ≥ 0,5) | dinov3 | Hugging Face |
| mouseland/cellpose-sam (original) | no disponible (343,6 MB) | no aplica | Mismo comportamiento en el runtime probado | según Cellpose | Hugging Face |
| Otros segmentadores Cellpose | no disponible | no aplica | no disponible | según Cellpose | Hugging Face / repositorio Cellpose |

La comparativa se limita al modelo base del que deriva, ya que la información disponible no incluye datos de otros segmentadores comparables.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: no debe esperarse ninguna mejora de calidad frente al checkpoint original.
- La equivalencia numérica se verificó solo en Cellpose 4.2.1.1 sobre Apple Metal; no se garantiza en otros runtimes o versiones.
- El benchmark EVICAN mezcla condiciones de adquisición y no establece independencia total respecto a los datos de entrenamiento originales.
- No se documentan sesgos, pero al ser un modelo de visión médica/científica, su rendimiento puede degradarse en dominios de imagen distintos a los de entrenamiento.
- Licencia "dinov3" con enlace a la DINOv3 License de Meta: es necesario revisar los términos antes de uso comercial, ya que la licencia no es estándar.
- Se acompaña del aviso de Cellpose (`LICENSE-CELLPOSE`) y de la DINOv3 License; el uso debe respetar ambas.
- Requiere instalar el paquete `dinov3` desde un commit concreto de GitHub, lo que añade una dependencia no trivial en producción.
- Para pesos FP32 o para fine-tuning, la model card recomienda usar el checkpoint original, no esta conversión.
- No dispone de capacidades de texto, agentes ni tool calling; no debe evaluarse con métricas de modelos de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/cellpose-dino-vitb-bf16
- Modelo base: https://huggingface.co/mouseland/cellpose-sam/blob/7c61431b5fbb078f3296754bd15d9f51b320f837/cpdino-vitb
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/LICENSE.md
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Documentación de modelos de Cellpose: https://cellpose.readthedocs.io/en/latest/models.html
- Dataset EVICAN: https://doi.org/10.17617/3.AJBV1S
- Detalles del benchmark: https://huggingface.co/strangelab/cellpose-dino-vitb-bf16/blob/main/benchmark.json
