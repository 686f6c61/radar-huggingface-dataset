# PLAN-Lab/WDDQ

## Resumen

WDDQ (World Diffusion Done Quick) es un modelo generativo de vídeo condicionado por acciones desarrollado por PLAN Lab en la Universidad de Illinois Urbana-Champaign (autores: Jerry Xiong, Ying Shen e Ismini Lourentzou). El modelo actúa como un "world model" para Minecraft: a partir de un único fotograma de 640 × 360 píxeles y de las acciones de teclado y ratón del jugador, predice y genera los fotogramas siguientes, produciendo vídeo a 20 FPS.

La propuesta es relevante por su eficiencia: tanto el autoencoder de vídeo como el world model se entrenaron desde cero en menos de 50 horas de GPU en una única NVIDIA GH200, sin acceso al estado interno del motor del juego. El sistema se compone de un autoencoder de vídeo de 138M parámetros y un world model de 696M parámetros (predictor causal más difusor espacial), ambos publicados en FP32 con formato safetensors.

En la evaluación sobre 500 secuencias retenidas de Minecraft de 128 fotogramas, WDDQ reduce la Fréchet Video Distance (FVD) un 39,6 % y el error de ratón un 51,1 % respecto a MineWorld, con una tasa de inferencia de 8,81 FPS en una GH200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de vídeo (encoder/decoder de difusión causal) + world model compuesto por predictor causal y difusor espacial |
| Parametros totales | 834M (138M autoencoder + 696M world model) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa historial de latentes; el ejemplo de la model card usa 120 acciones, equivalentes a 6 segundos a 20 FPS) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP32 |
| Idiomas soportados | No aplica (modelo de generación de vídeo, no de texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (FP32) acompañado de `config.json` |

## Arquitectura y entrenamiento

WDDQ funciona en tres etapas. Primero, un encoder comprime cuatro fotogramas a una rejilla latente de 12 × 20 con 32 canales, lo que supone una compresión de 384×. Segundo, un predictor causal toma los latentes pasados y las acciones del jugador para predecir el siguiente latente; durante el entrenamiento se enmascara la mitad de sus tokens, y un difusor espacial muestrea el latente siguiente condicionado a esa predicción. Tercero, un decoder de difusión causal decodifica un fotograma cada vez usando el latente y el fotograma anterior. El remuestreo del latente tras cada acción permite que la vista se actualice antes de que lleguen las cuatro acciones siguientes.

El entrenamiento se realizó con vídeo y acciones grabadas de Minecraft (el ejemplo de la model card descarga episodios del dataset VPT contractor), sin acceso al estado del motor del juego. La pérdida perceptual del autoencoder se obtiene con una red preentrenada (LPIPS). Los checkpoints publicados están en el paso 100.000 (autoencoder) y 200.000 (world model, con EMA). No se especifica en la información disponible el número total de tokens de entrenamiento ni si se empleó RLHF o DPO, algo esperable en un modelo de generación de vídeo.

## Capacidades

- Generación de vídeo condicionada por acciones a partir de un único fotograma de 640 × 360 píxeles.
- Generación de vídeo a 20 FPS; el ejemplo de la model card produce 6 segundos a partir de 120 acciones.
- Condicionamiento por acciones discretas de teclado y movimiento de cámara/ratón en formato JSONL (`{"forward": 1, "camera": [0, 0]}`).
- Entrada desde imagen o desde MP4, con selección de fotograma inicial y acción correspondiente mediante el parámetro `--start`.
- Funciona como world model: predice la evolución visual del entorno Minecraft sin consultar el motor del juego.
- Capacidad de actualización incremental de la vista al remuestrear el latente tras cada acción.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni soporte multilingüe; sus etiquetas en Hugging Face son exclusivamente de `image-to-video` y world model.

## Casos de uso

- Investigación en world models: WDDQ permite estudiar cómo un modelo aprende dinámicas de un entorno interactivo (Minecraft) a partir de vídeo y acciones, sin acceso al estado del simulador, lo que lo hace útil como banco de pruebas para agentes basados en modelos del mundo.
- Generación de datos sintéticos para entrenamiento de agentes: el modelo puede producir rollouts de Minecraft condicionados por secuencias de acciones, ampliando datasets de demostraciones para entrenar políticas o modelos de imitación.
- Evaluación de agentes en entornos simulados: al predecir el siguiente estado visual dada una acción, WDDQ sirve como simulador aproximado para probar políticas antes de ejecutarlas en el juego real.
- Planificación con modelos del mundo: un agente puede usar el modelo para "imaginar" las consecuencias visuales de distintas secuencias de acciones y seleccionar la más prometedora antes de actuar.
- Reproducción y comparación de técnicas de difusión para vídeo: el modelo está entrenado desde cero en menos de 50 horas de GPU en una GH200, lo que lo convierte en una referencia práctica para experimentos de difusión de vídeo con recursos limitados.
- Demostraciones interactivas de image-to-video condicionado por acciones: el pipeline permite generar clips de 6 segundos (120 acciones a 20 FPS) a partir de un fotograma propio, útil para prototipos y validación cualitativa frente a MineWorld y Open Oasis.
- Estudio de eficiencia de autoencoders de vídeo: el autoencoder de 138M parámetros con compresión de 384× (12 × 20 × 32) puede reutilizarse o compararse en tareas de compresión latente de vídeo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 secuencias retenidas de Minecraft de 128 fotogramas cada una:

| Modelo | FVD ↓ | Action F1 ↑ | Mouse L1 ↓ | Inference FPS ↑ |
|---|---:|---:|---:|---:|
| WDDQ | 63,4 | 0,812 | 0,261 | 8,81 |
| MineWorld | 104,9 | 0,764 | 0,534 | 3,59 |
| Open Oasis | 365,1 | 0,604 | 0,597 | 9,60 |

Notas de la model card: el Action F1 se estima con el modelo de dinámica inversa de VPT a partir del vídeo generado y promedia siete grupos de acciones discretas; Mouse L1 mide el error en movimientos de cámara discretizados; los FPS de inferencia incluyen la decodificación en una GH200. Las configuraciones de muestreo están en las Tablas 2 y 3 del paper.

## Requisitos de hardware

- El repositorio ocupa 3,3 GB y los pesos se publican en FP32: 138M parámetros del autoencoder (aproximadamente 0,55 GB) y 696M del world model (aproximadamente 2,8 GB), unos 3,3 GB en total en FP32.
- La model card indica que se requiere Python 3.10+ y una GPU con CUDA; no se especifica VRAM mínima.
- GPU de referencia en la evaluación: NVIDIA GH200, con 8,81 FPS de inferencia incluyendo decodificación.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) ni requisitos de VRAM para cuantizaciones, ya que no se publican pesos cuantizados.
- Opciones de despliegue: el repositorio oficial de GitHub (`PLAN-Lab/WDDQ`) con el paquete `wddq` instalable vía `pip install -e .`; la inferencia se lanza con `python -m wddq.inference`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: 8,81 FPS en GH200 según la tabla de resultados; no se proporcionan otras cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | FVD ↓ | Action F1 ↑ | Mouse L1 ↓ | Inference FPS ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| WDDQ | 834M (138M + 696M) | 1 fotograma 640 × 360 + acciones | 63,4 | 0,812 | 0,261 | 8,81 | No disponible | Pesos en Hugging Face (PLAN-Lab/WDDQ) |
| MineWorld | No disponible | No disponible | 104,9 | 0,764 | 0,534 | 3,59 | No disponible | No disponible en la información proporcionada |
| Open Oasis | No disponible | No disponible | 365,1 | 0,604 | 0,597 | 9,60 | No disponible | No disponible en la información proporcionada |

WDDQ supera a MineWorld en FVD (39,6 % mejor), Action F1 y error de ratón (51,1 % mejor), y a Open Oasis en FVD, Action F1 y Mouse L1; Open Oasis es ligeramente más rápido en FPS (9,60 frente a 8,81). No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo está entrenado exclusivamente con vídeo y acciones de Minecraft; no se ha validado en otros entornos ni en vídeo general.
- Licencia no disponible: no se especifica la licencia en Hugging Face ni en la model card, por lo que no puede asumirse su uso comercial sin consultar al autor.
- Sin acceso al estado del motor del juego: al predecir solo a partir de píxeles y acciones, los rollouts pueden divergir de la dinámica real en secuencias largas o ante eventos poco representados en el dataset.
- Evaluación limitada a 500 secuencias retenidas de 128 fotogramas; no hay resultados publicados para horizontes más largos que el ejemplo de 120 acciones (6 segundos).
- El modelo no genera texto ni dispone de capacidades de razonamiento, tool calling o multilingüismo; no debe emplearse fuera de su tarea de generación de vídeo condicionada por acciones.
- No se publican pesos cuantizados ni requisitos de VRAM mínimos, lo que dificulta estimar su despliegue en GPU de consumo.
- Riesgo de artefactos visuales y de alucinación en la generación de fotogramas (objetos o texturas inconsistentes), habitual en modelos de difusión de vídeo; la model card no reporta métricas específicas de fidelidad a largo plazo más allá de FVD, Action F1 y Mouse L1.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, lo que indica un modelo reciente y con validación comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/PLAN-Lab/WDDQ
- Paper (arXiv 2612.06312): https://arxiv.org/abs/2612.06312
- Código en GitHub: https://github.com/PLAN-Lab/WDDQ
- Demos de vídeo y comparativa cualitativa: https://plan-lab.github.io/projects/wddq/
- Sección de comparativa cualitativa (WDDQ, MineWorld, Open Oasis): https://plan-lab.github.io/projects/wddq/#studio-qualitative
- Checkpoint del autoencoder: https://huggingface.co/PLAN-Lab/WDDQ/tree/main/autoencoder
- Checkpoint del world model: https://huggingface.co/PLAN-Lab/WDDQ/tree/main/world_model
- Instrucciones de reproducción del entrenamiento: https://github.com/PLAN-Lab/WDDQ#reproducing-training
