# rehansaeed-dev/qpetal-agiqa-1k

## Resumen

Q-PETAL (Quality-aware Parameter-Efficient Text-to-Image Assessment Learning for Perceptual and Alignment Disentanglement) es un adaptador LoRA sobre el modelo de vision-lenguaje OpenAI CLIP ViT-L/14, disenado especificamente para la evaluacion automatica de calidad de imagenes generadas por texto (text-to-image assessment). Lo desarrolla Rehan Saeed y colaboradores, y se publica en IEEE Transactions on Visualization and Computer Graphics en 2026. El repositorio `rehansaeed-dev/qpetal-agiqa-1k` contiene el checkpoint de la sesion 0 entrenado sobre el conjunto de datos AGIQA-1K.

El modelo aborda un problema concreto: predecir puntuaciones de calidad perceptual y de alineacion prompt-imagen en imagenes sinteticas, un dominio donde los metodos clasicos de image quality assessment (IQA) fallan porque no consideran la relacion semantica entre el texto de entrada y la imagen generada. Q-PETAL descompone la prediccion en dos ramas (alineacion y perceptual) y las fusiona mediante un escalar aprendido, manteniendo el backbone CLIP completamente congelado.

La relevancia actual reside en la explosion de modelos generativos de imagen, que hace necesario disponer de metricas automaticas fiables y economicas para filtrar, ordenar o evaluar grandes volumenes de imagenes generadas. Al ser un adaptador LoRA de apenas 3,6 millones de parametros sobre un backbone congelado, el coste de entrenamiento e inferencia es muy bajo en comparacion con el ajuste completo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 congelado + LoRA (rank 16, alpha 32) + cabeza perceptron 768→512→1 + escalar de fusion |
| Parametros totales | 3.638.274 parametros almacenados en el checkpoint (backbone CLIP adicional, congelado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje, no generativo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de evaluacion son en ingles: `poor` a `excellent`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | checkpoint PyTorch (`qpetal.pt`) con LoRA, cabeza perceptual y escalar de fusion |

## Arquitectura y entrenamiento

El modelo parte de OpenAI CLIP ViT-L/14, que permanece congelado durante todo el entrenamiento. Sobre el se aplica LoRA con rank 16, alpha 32 y dropout 0.05 en las proyecciones Q/K/V de cada bloque de texto (12 bloques) y de cada bloque de vision (24 bloques). Adicionalmente incorpora una cabeza perceptron que proyecta los embeddings de parches del encoder de imagen (promediados) mediante una capa 768→512→1, y un escalar de fusion aprendido.

La prediccion se descompone en tres salidas en el rango 0–5: alineacion (probabilidades de cinco prompts de calidad `poor` a `excellent` convertidas a esperanza y reescaladas), perceptual (salida de la cabeza sobre embeddings promediados, recortada a 0–5) y fusionada (`alpha * perceptual + (1 - alpha) * alignment`, con `alpha = sigmoid(w)`). En este checkpoint `w = -0.0247` y `alpha = 0.4938`, es decir, una mezcla casi equitativa de ambas ramas.

El entrenamiento sigue `configs/paper.yaml`: AdamW con learning rate 5e-5, weight decay 1e-3, batch size 6, 20 epocas, 10 parches de entrenamiento y 15 de validacion. Se selecciona, por sesion, la epoca con mejor media de SRCC y PLCC sobre la puntuacion fusionada en validacion. El checkpoint publicado corresponde a la sesion 0, una unica particion del protocolo de diez sesiones del paper, no la media de las diez.

## Capacidades

- Evaluacion de calidad de imagenes generadas por texto: predice puntuaciones de alineacion prompt-imagen y de calidad perceptual en el rango 0–5.
- Puntuacion fusionada: combina ambas ramas con un peso aprendido, util como metrica unica de ranking.
- Evaluacion perceptual sin referencia textual explicita: la rama perceptual opera sobre embeddings de imagen promediados.
- Extraccion de caracteristicas visuales y textuales via el backbone CLIP subyacente.
- No es un modelo generativo: no produce texto ni imagenes, solo puntuaciones escalares.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; los prompts de alineacion estan en ingles.

## Casos de uso

- Filtrado de datasets sinteticos: puntuar grandes lotes de imagenes generadas y descartar las de baja calidad perceptual o baja alineacion con el prompt, usando la rama apropiada segun el criterio de curacion.
- Evaluacion de pipelines text-to-image: comparar configuraciones de generacion (prompts, seeds, modelos) midiendo la calidad fusionada de las salidas de forma automatica y reproducible.
- Control de calidad en produccion: integrar el modelo como paso de validacion que rechace imagenes generadas por debajo de un umbral antes de publicarlas en un catalogo o aplicacion.
- Investigacion en IQA: servir como baseline reproducible para metodos de evaluacion de calidad de imagenes sinteticas, dado que el paper publica el protocolo completo y el codigo.
- Ranking de candidatos en busqueda visual generativa: ordenar varias imagenes generadas para un mismo prompt segun la puntuacion fusionada.
- Analisis de desalineacion prompt-imagen: usar la rama de alineacion de forma aislada para detectar prompts que el generador interpreta deficientemente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el paper reporta medias sobre diez sesiones de entrenamiento/validacion con metricas SRCC y PLCC, pero no incluye los valores numericos; el checkpoint publicado es una unica sesion (sesion 0) y no la media del protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone CLIP ViT-L/14 ocupa aproximadamente 1,7 GB en fp32 (unos 0,9 GB en fp16); el adaptador LoRA y la cabeza anaden unos 15 MB. En total, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para procesar lotes grandes, una A100 o H100 acelera el throughput.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas.
- Opciones de despliegue: el codigo oficial (`evaluate.py`) usa PyTorch y descarga CLIP ViT-L/14 en `~/.cache/clip`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros metodos de evaluacion de calidad de imagenes sinteticas (por ejemplo, CLIPScore, ImageReward o HPSv2), ni datos numericos que permitan establecer una comparacion rigurosa.

## Limitaciones y advertencias

- El checkpoint corresponde a una unica sesion (sesion 0) del protocolo de diez sesiones del paper; su rendimiento puede no coincidir con la media reportada en la publicacion.
- AGIQA-1K tiene una unica MOS (mean opinion score); el entrenador ajusta las tres salidas (alineacion, perceptual y fusionada) contra esa misma MOS, lo que puede introducir correlaciones artificiales entre ramas.
- Modelo especializado exclusivamente en evaluacion de calidad de imagenes generadas por texto; no es util para otras tareas.
- Los prompts de alineacion estan en ingles; el comportamiento con otros idiomas no esta documentado.
- Licencia AGPL-3.0: el uso en servicios de red puede obligar a liberar el codigo modificado; revisar implicaciones para uso comercial.
- OpenAI CLIP y AGIQA-1K conservan sus propias licencias, que deben respetarse por separado.
- Riesgo de sesgo heredado del backbone CLIP y del conjunto AGIQA-1K, no evaluado en la informacion disponible.
- Las imagenes de benchmark no se incluyen en el repositorio; es necesario obtener AGIQA-1K por separado.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rehansaeed-dev/qpetal-agiqa-1k
- Paper (IEEE TVCG 2026): https://doi.org/10.1109/TVCG.2026.3740565
- Codigo: https://github.com/rehansaeed-dev/q-petal
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
