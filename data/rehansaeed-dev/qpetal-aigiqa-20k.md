# rehansaeed-dev/qpetal-aigiqa-20k

## Resumen

Q-PETAL (Quality-aware Parameter-Efficient Text-to-Image Assessment Learning) es un adaptador LoRA sobre OpenAI CLIP ViT-L/14 diseñado para evaluar la calidad de imágenes generadas por IA (text-to-image assessment). Lo desarrolla un equipo academico encabezado por Rehan Saeed y publicado en IEEE Transactions on Visualization and Computer Graphics en 2026. El modelo resuelve el problema de predecir una puntuacion de calidad (MOS) en el rango 0-5 para imagenes sinteticas, descomponiendo la evaluacion en dos ramas: alineamiento texto-imagen y calidad perceptual.

Este repositorio concreto contiene el checkpoint de la sesion 0 del protocolo de diez sesiones del paper, entrenado sobre el dataset AIGIQA-20K. No es un modelo generativo ni un LLM: es un cabezal de evaluacion de calidad de imagen. CLIP permanece congelado y solo se entrenan las matrices LoRA (rank 16, alpha 32) insertadas en las proyecciones Q/K/V de los 12 bloques de texto y los 24 bloques de vision, mas un cabezal perceptual 768→512→1 y un escalar de fusion. El checkpoint almacena 3.638.274 parametros entrenables.

Es relevante porque la evaluacion automatica de imagenes generadas es un cuello de botella en pipelines de generacion a escala, y Q-PETAL propone una alternativa parametro-eficiente (menos de 4M de parametros entrenados) frente al ajuste completo de CLIP, con una fusion aprendida entre calidad perceptual y alineamiento semantico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre CLIP ViT-L/14 (transformer vision-language con encoder de texto y de imagen) |
| Parametros totales | 3.638.274 parametros entrenables (LoRA + cabezal perceptual + escalar de fusion); CLIP base congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de alineamiento en ingles: `poor` a `excellent`) |
| Licencia | AGPL-3.0 (el codigo); CLIP y AIGIQA-20K mantienen sus propias licencias |
| Formato de pesos | `.pt` (checkpoint PyTorch, `qpetal.pt`) |

## Arquitectura y entrenamiento

Q-PETAL parte de OpenAI CLIP ViT-L/14, que permanece completamente congelado. Sobre el se insertan adaptadores LoRA de rank 16, alpha 32 y dropout 0.05 en las proyecciones Q/K/V de cada bloque de texto (12) y de cada bloque de vision (24). El modelo produce tres puntuaciones en el rango 0-5: (1) alineamiento, calculado puntuando cinco prompts (`poor` a `excellent`) contra la imagen y convirtiendo las probabilidades en una calidad esperada en 1-5 reescalada a 0-5; (2) perceptual, promediando los embeddings de parches del encoder de imagen y pasandolos por un cabezal 768→512→1 con clamp a 0-5; y (3) fusionada, como `alpha * perceptual + (1 - alpha) * alignment` con `alpha = sigmoid(w)`.

El entrenamiento usa AdamW con learning rate 5e-5, weight decay 1e-3, batch size 6, 20 epocas, 10 parches de entrenamiento y 15 de validacion por sesion. En AIGIQA-20K el escalar de fusion aprendido es `w = -0.7563` y `alpha = 0.3195`, de modo que la puntuacion fusionada pondera aproximadamente un 32% el cabezal perceptual y un 68% el alineamiento. En otros datasets (AGIQA-1K, AGIQA-3K, AIGCIQA2023) el mismo escalar se mantiene cerca de 0,5, lo que indica que AIGIQA-20K es el dataset donde la fusion realmente se desvia del equilibrio. El paper reporta medias sobre diez sesiones de entrenamiento/validacion; este repositorio publica el checkpoint seleccionado de la sesion 0, no la media de las diez.

## Capacidades

- Evaluacion de calidad de imagenes generadas por IA con una puntuacion MOS en el rango 0-5.
- Puntuacion de alineamiento texto-imagen mediante clasificacion en cinco niveles cualitativos (`poor` a `excellent`).
- Puntuacion de calidad perceptual a partir de embeddings de parches de la imagen.
- Puntuacion fusionada que combina ambas ramas con un peso aprendido.
- Evaluacion parametro-eficiente: solo se entrenan 3,6M de parametros sobre CLIP congelado.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de audio o video.
- No se documentan capacidades multilingues mas alla de los prompts de alineamiento en ingles.

## Casos de uso

- Filtrado automatico en pipelines de generacion de imagenes: puntuar cada imagen generada con la rama fusionada y descartar por debajo de un umbral de calidad antes de publicarla o entregarla al usuario.
- Control de calidad en datasets de entrenamiento text-to-image: usar la puntuacion de alineamiento para detectar pares imagen-prompt mal emparejados y limpiar corpus antes de reentrenar modelos generativos.
- Evaluacion A/B de modelos de difusion: comparar dos generadores sobre el mismo conjunto de prompts usando las puntuaciones de Q-PETAL como metrica automatica complementaria a la evaluacion humana.
- Monitorizacion de deriva de calidad en produccion: integrar el checkpoint en un job periodico que puntue muestras de la salida del sistema y alerte si la distribucion de MOS se degrada.
- Investigacion en evaluacion de calidad de imagen: reproducir el protocolo del paper sobre AIGIQA-20K, AGIQA-1K, AGIQA-3K y AIGCIQA2023 usando el script `evaluate.py` oficial.
- Seleccion de semillas o pasos de muestreo: puntuar variantes de una misma generacion (distintas semillas o schedulers) y elegir la de mayor calidad fusionada de forma automatica.
- Benchmarking interno de modelos generativos: sustituir o complementar metricas como FID con una medida de calidad perceptual y alineamiento orientada a la percepcion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El paper reporta medias de SRCC y PLCC sobre diez sesiones, pero la model card no incluye las cifras concretas ni las tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint entrenable ocupa unos pocos MB (3,6M de parametros en fp32, aproximadamente 15 MB), pero requiere cargar CLIP ViT-L/14 completo (unos 428M de parametros, en torno a 1,7 GB en fp32 o 0,9 GB en fp16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; una RTX 3060 o superior es suficiente. Para entrenamiento con batch size 6 se recomienda una GPU de 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: el codigo oficial usa PyTorch y el loader de CLIP (`clip.load("ViT-L/14")`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Base | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-PETAL (este repo) | 3,6M | CLIP ViT-L/14 congelado | Evaluacion de calidad text-to-image | AGPL-3.0 (codigo) | Hugging Face + GitHub |
| Ajuste completo de CLIP ViT-L/14 | ~428M | CLIP ViT-L/14 | Evaluacion de calidad text-to-image | Segun CLIP (MIT) | Requiere entrenamiento propio |
| Otros evaluadores IQA sobre CLIP | no disponible | CLIP ViT-L/14 | Evaluacion de calidad de imagen | no disponible | no disponible |

La informacion disponible no permite establecer comparaciones numericas de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El checkpoint publicado corresponde solo a la sesion 0 del protocolo de diez sesiones; no reproduce la media reportada en el paper.
- La licencia AGPL-3.0 del codigo (derivada de CLIP-LoRA) impone obligaciones de copyleft que pueden ser incompatibles con el uso comercial cerrado; debe revisarse con atencion antes de integrarlo en productos propietarios.
- OpenAI CLIP y el dataset AIGIQA-20K mantienen sus propias licencias, que el usuario debe respetar por separado.
- El modelo solo evalua calidad de imagen; no genera imagenes ni texto y no dispone de tool calling ni capacidades de agente.
- Los prompts de alineamiento estan en ingles, lo que puede introducir sesgo en la evaluacion de imagenes descritas en otros idiomas.
- Riesgo de sesgo heredado de CLIP y del dataset AIGIQA-20K en la percepcion de calidad y alineamiento.
- No se documentan datos sobre robustez, calibracion ni tasas de error en dominios fuera de los datasets de evaluacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Las imagenes de benchmark no se incluyen en el repositorio; hay que obtenerlas por separado.

## Enlaces

- Hugging Face: https://huggingface.co/rehansaeed-dev/qpetal-aigiqa-20k
- Codigo: https://github.com/rehansaeed-dev/q-petal
- Paper (DOI): https://doi.org/10.1109/TVCG.2026.3740565
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
