# twanghcmut/sana-so101-stackcup

## Resumen

SANA-Robot-AR 4.5B finetuned on SO-101 stack-cup es un ajuste fino completo del checkpoint preentrenado SANA-Robot-AR, desarrollado por el usuario twanghcmut, sobre el conjunto de datos LeRobot `tmhoanggg/so101-stack-cup-v4`. Se trata de un modelo de accion-mundo (world-action model) orientado a robótica manipulativa con el brazo SO-101, capaz de generar tanto vídeo predictivo como comandos de accion a partir de instrucciones en lenguaje natural y observaciones de cámara frontal y de muñeca.

El modelo resuelve el problema de generar comandos de control (pan, lift, elbow, wrist flex, wrist roll y gripper) para una tarea concreta de apilado de vasos ("stack the pink cup on the beige cup, then stack them on the white cup"), combinando un codificador de texto Gemma 2 2B it y un VAE de vídeo LTX-2.3 que no se incluyen en el repositorio. Es relevante para la comunidad de robótica porque publica el pipeline completo de entrenamiento (configuración, mapeo de estado/accion, curva de pérdida) y una evaluación open-loop sobre episodios retenidos, aunque el despliegue en bucle cerrado sobre el robot no se ha validado.

El repositorio ocupa 17,9 GB y se distribuye bajo licencia Apache 2.0, con la librería LeRobot como dependencia principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SANA-Robot-AR (world-action model con codificador de texto Gemma 2 2B it y VAE de vídeo LTX-2.3, no incluidos) |
| Parametros totales | 4.5B (según el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en inglés en el dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model_ema.pth` (PyTorch), cargado por el código de inferencia de SANA-Robot |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del checkpoint preentrenado SANA-Robot-AR, un world-action model autorregresivo que predice simultáneamente fotogramas de vídeo y comandos de accion. La entrada combina dos vistas de cámara (frontal y de muñeca) a resolución 256x256 por vista y una instrucción textual procesada por Gemma 2 2B it; el VAE de vídeo es LTX-2.3. Ninguno de estos dos componentes se incluye en el repositorio y deben obtenerse del release de SANA-Robot.

El entrenamiento se realizó durante 4000 pasos en una única A100 de 80 GB, con unas 8 horas de duración, tasa de aprendizaje 5e-5, 200 pasos de warmup, chunks de 32 acciones y momentos de Adam almacenados en bfloat16. El conjunto de datos contiene 120 episodios LeRobot, de los cuales 10 se reservaron para evaluación (`holdout.json`, índice 5 mod 12). La pérdida final fue de 0,149 en vídeo y 0,031 en accion. No se conservaron pesos promediados durante el entrenamiento, por lo que `model_ema.pth` contiene los pesos de entrenamiento en el paso 4000.

## Capacidades

- Generación de comandos de accion para el brazo robótico SO-101 en seis dimensiones: pan, lift, elbow, wrist flex, wrist roll y gripper.
- Predicción de vídeo futuro (world model) a partir de observaciones de cámara frontal y de muñeca.
- Condicionamiento por instrucción en lenguaje natural (la instrucción concreta del dataset es "stack the pink cup on the beige cup, then stack them on the white cup").
- Generación por chunks de 32 acciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio: no disponible (solo visión robótica específica de las dos cámaras del dataset).

## Casos de uso

- Apilado de vasos con el brazo SO-101: el modelo genera comandos de accion por chunks de 32 pasos condicionados por la instrucción y las dos vistas de cámara, adecuado para reproducir la tarea exacta del dataset de ajuste fino.
- Investigación en world-action models: permite estudiar la predicción conjunta de vídeo y accion y comparar curvas de pérdida (vídeo 0,149, accion 0,031) frente a otros enfoques.
- Evaluación open-loop de políticas robóticas: el error medio por articulación sobre episodios retenidos (pan 2,0°, lift 4,0°, elbow 6,2°, wrist flex 2,7°, wrist roll 1,1°, gripper 1,4 unidades) sirve como referencia reproducible para comparar políticas.
- Generación de datos sintéticos de vídeo para aumento de dataset: el modelo predice fotogramas futuros, aunque la calidad del VAE limita el PSNR a 24 dB en este dominio.
- Prototipado de pipelines LeRobot: el repositorio incluye `config.yaml`, mapeo de estado/accion y normalización en `configs/`, útil como plantilla para ajustar el mismo modelo a otras tareas.
- Benchmark de referencia para tareas de manipulación con SO-101: al publicar el split de holdout y las métricas por articulación, permite comparar futuros ajustes finos sobre el mismo dataset.

## Benchmarks y rendimiento

Evaluación open-loop sobre los episodios retenidos, error medio por articulación en grados (pan, lift, elbow, wrist flex, wrist roll) y unidades de gripper, con chunks de 32 pasos:

| Modelo | pan | lift | elbow | wrist flex | wrist roll | gripper |
|---|---|---|---|---|---|---|
| Este modelo | 2,0 | 4,0 | 6,2 | 2,7 | 1,1 | 1,4 |
| Hold current state | 4,6 | 11,5 | 15,6 | 6,2 | 1,7 | 4,1 |

El vídeo generado es borroso, principalmente por el VAE: los fotogramas reales pasados por su encoder y decoder alcanzan solo 24 dB de PSNR en estos datos. El modelo no se ha ejecutado en bucle cerrado sobre el robot.

## Requisitos de hardware

- El entrenamiento se realizó en una A100 de 80 GB durante unas 8 horas (4000 pasos, chunks de 32 acciones, bfloat16).
- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint completo ocupa 17,9 GB en el repositorio.
- GPU recomendadas: no disponible; el autor solo reporta la A100 80 GB usada para entrenar.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: código de inferencia de SANA-Robot (carga `model_ema.pth`) y librería LeRobot; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia interna es la línea base "hold current state" incluida en la tabla de evaluación open-loop del propio autor.

## Limitaciones y advertencias

- El modelo no se ha probado en bucle cerrado sobre el robot; todo el rendimiento reportado es open-loop.
- El vídeo generado es borroso por limitaciones del VAE LTX-2.3 (24 dB de PSNR en reconstrucción de fotogramas reales).
- El ajuste fino está especializado en una única tarea e instrucción ("stack the pink cup on the beige cup, then stack them on the white cup") y en un único brazo (SO-101); no hay evidencia de generalización a otras tareas.
- El codificador de texto Gemma 2 2B it y el VAE de vídeo LTX-2.3 no están incluidos en el repositorio y deben obtenerse del release de SANA-Robot.
- `model_ema.pth` no contiene pesos promediados, sino los pesos de entrenamiento en el paso 4000.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- No hay información sobre sesgos, idiomas soportados ni cuantizaciones disponibles.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias externas (Gemma 2 2B it, LTX-2.3) tienen sus propias licencias que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/twanghcmut/sana-so101-stackcup
- Dataset: https://huggingface.co/datasets/tmhoanggg/so101-stack-cup-v4
- Repositorio de SANA-Robot (referenciado en la model card, sin URL directa en la información disponible): no disponible
