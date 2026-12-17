# Noctis12138/hand-native-pilot

## Resumen

hand-native-pilot es un estudio piloto publicado por el usuario Noctis12138 en Hugging Face (diciembre de 2026) que investiga si preentrenar un codificador de vídeo para "ver a través" de oclusores pegados sobre las manos mejora la estimación de pose de mano cuando estas están ocultas. El repositorio contiene el código de entrenamiento y evaluación, los pesos resultantes de tres brazos experimentales (B, R y C) con tres semillas cada uno, y los informes de una comprobación previa (Gate 1) sobre los pesos públicos de ViDiHand2.

El modelo utiliza como backbone V-JEPA 2.1 ViT-L (licencia MIT) con 48 tokens de mano por cada 2 fotogramas que leen todos los bloques del codificador, aplicando LoRA únicamente en la ruta de tokens. El estado del proyecto es "running": los archivos aparecen a medida que finalizan las ejecuciones, sincronizados cada 15 minutos.

Es relevante porque aborda un problema específico y poco explorado en visión por computador egocéntrica: la degradación de la estimación de pose cuando la mano queda ocluida. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que indica que se trata de un proyecto de investigación incipiente y no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 ViT-L como backbone, con 48 tokens de mano por cada 2 fotogramas y LoRA en la ruta de tokens |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | no disponible (los codificadores preentrenados se distribuyen en fp16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | .pt (PyTorch) para los parámetros entrenados; .pth para los codificadores preentrenados en fp16 |

## Arquitectura y entrenamiento

El backbone es V-JEPA 2.1 ViT-L, un codificador de vídeo basado en transformers con predicción en el espacio latente. Sobre él se añaden 48 tokens de mano por cada 2 fotogramas que leen la salida de todos los bloques del codificador, y se aplica LoRA únicamente en la ruta de esos tokens, manteniendo congelado el resto del backbone.

El diseño experimental compara tres brazos con tres semillas cada uno: el brazo B realiza solo ajuste fino con oclusores pegados; el brazo R añade preentrenamiento de características con un profesor ViT-G congelado sobre el clip limpio y oclusores en posiciones aleatorias; el brazo C es igual que R pero con los oclusores colocados sobre las manos. ARCTIC nunca se utiliza para entrenamiento; los brazos se comparan sobre ARCTIC train (277 clips) y Gen-HumanEgo. Como comprobación previa (Gate 1), antes de cualquier entrenamiento se verifica que los pesos públicos de ViDiHand2 reproducen las cifras de EgoHandBench con un error de 0,01 mm, y se mide que su error en manos ocultas es de 1,39 a 1,72 veces el de manos visibles.

## Capacidades

- Estimación de pose de mano en vídeo egocéntrico, con énfasis en escenarios de oclusión.
- Codificación de vídeo mediante V-JEPA 2.1 ViT-L con representaciones latentes.
- Lectura de todos los bloques del codificador a través de 48 tokens de mano por cada 2 fotogramas.
- Evaluación sobre los conjuntos ARCTIC train y Gen-HumanEgo.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No se documentan modos especiales como thinking, visión generalista o audio.

## Casos de uso

- Investigación en estimación de pose de mano bajo oclusión: el repositorio permite reproducir los brazos B, R y C y comparar el error en manos ocultas frente a manos visibles, usando los scripts de `code/` y el lanzador `run_pilot.sh`.
- Análisis de vídeo egocéntrico en primera persona: el backbone V-JEPA 2.1 ViT-L con tokens de mano puede emplearse para extraer representaciones de clips grabados desde una cámara montada en la cabeza, un escenario habitual en estudios de actividad manual.
- Evaluación comparativa de técnicas de preentrenamiento: los brazos R y C permiten medir el efecto de colocar oclusores en posiciones aleatorias frente a colocarlos sobre las manos, con tres semillas por brazo para estimar la varianza.
- Reproducción de resultados de ViDiHand2: el informe de Gate 1 y las tablas de visibilidad permiten verificar que los pesos públicos reproducen EgoHandBench con 0,01 mm de error antes de entrenar.
- Desarrollo de sistemas de interacción mano-objeto en robótica: las predicciones por clip y los errores por fotograma en `preds/` sirven para depurar estimadores en secuencias donde la mano queda parcialmente tapada.
- Base para futuros estudios de oclusión en visión egocéntrica: el código y los pesos intermedios (`_6250` y `_12500`) permiten reanudar o extender el preentrenamiento con otros conjuntos de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio está en estado "running" y las puntuaciones se irán añadiendo en `preds/score_*.json` a medida que finalicen las ejecuciones. El único dato numérico disponible es el de Gate 1: los pesos públicos de ViDiHand2 reproducen EgoHandBench con 0,01 mm de error, y su error en manos ocultas es de 1,39 a 1,72 veces el de manos visibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El backbone es un ViT-L y los codificadores preentrenados se distribuyen en fp16, pero no se especifica el consumo de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la carga de pesos se realiza con `predict.py` sobre PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hand-native-pilot | no disponible (backbone ViT-L) | no disponible | en ejecución; Gate 1 con ViDiHand2: 0,01 mm en EgoHandBench | MIT | Hugging Face, 0 descargas |
| ViDiHand2 | no disponible | no disponible | error en manos ocultas 1,39-1,72x el de manos visibles | no disponible | pesos públicos citados en Gate 1 |
| V-JEPA 2.1 ViT-L | no disponible | no disponible | no disponible | MIT | backbone base del proyecto |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El proyecto está en estado "running": los archivos aparecen de forma incremental y los resultados finales no están completos.
- No se incluyen etiquetas de benchmark ni vídeos (ARCTIC, H2O y otros prohíben su redistribución; deben obtenerse de EgoHandBench).
- Tampoco se incluyen los archivos del modelo MANO ni los pesos originales de V-JEPA.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB en el momento de la consulta, lo que refleja su carácter incipiente.
- Es un modelo de visión para pose de mano; no tiene capacidades de texto, código, tool calling ni multilingües.
- No se documentan sesgos conocidos ni tasas de alucinación, aunque al ser un estimador de pose el riesgo relevante es el error de predicción en manos ocultas.
- La licencia MIT permite uso comercial, pero las restricciones de redistribución de los conjuntos de datos de evaluación (ARCTIC, H2O) condicionan la reproducibilidad de los resultados.
- No se especifican requisitos de hardware ni latencias, por lo que no puede garantizarse su viabilidad en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Noctis12138/hand-native-pilot
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
