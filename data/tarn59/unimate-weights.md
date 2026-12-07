# tarn59/UniMate-Weights

## Resumen

UniMate-Weights es un checkpoint de pesos para UniMate, un modelo de generacion de movimiento humano (text-to-3D animation) presentado por Mou et al. en SIGGRAPH Asia 2026 (arXiv 2609.05415). No es el checkpoint oficial de los autores: es un reentrenamiento independiente realizado por un tercero (tarn59) sobre una unica GPU, usando el codigo y la configuracion publicados por los autores sin modificaciones. El modelo anima esqueletos diversos a partir de descripciones textuales, resolviendo el problema de generalizacion entre distintas topologias de esqueleto mediante un transformer de difusion con flow matching.

El repositorio contiene dos ejecuciones: v2 (auditada, con 13 clips defectuosos eliminados y 18 reparados del dataset UniML3D) y v1 (sobre datos sin auditar, conservada para comparacion). El checkpoint principal tiene 74.077.328 parametros (unos 74 millones) y se distribuye en safetensors de 283 MB, ademas de un checkpoint de entrenamiento completo de 1,13 GB. La relevancia actual reside en que es una reproduccion verificable y documentada de un modelo de animacion de esqueletos, con trazabilidad completa del proceso de auditoria de datos y curvas de entrenamiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con flow matching, 10 bloques, encoder spectral-RoPE compartido, modulacion AdaLN |
| Parametros totales | 74.077.328 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (genera secuencias de 60 frames) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32/fp16, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de movimiento, no de lenguaje; las entradas son texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (model_ema.safetensors, model.safetensors) y PyTorch .pt (checkpoint de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es un diffusion transformer con flow matching para generacion de movimiento sobre esqueletos. Consta de diez bloques transformer con modulacion AdaLN y un encoder spectral-RoPE compartido por todos los bloques (el state_dict lo lista bajo once nombres por el re-tie de alias, de ahi la advertencia de usar `safetensors.torch.load_model` en lugar de `load_file`). El modelo opera sobre grafos de esqueleto con `max_joints=61` y `max_depth=19`, valores calculados automaticamente a partir del dataset. Genera secuencias de 60 frames.

El entrenamiento se realizo desde cero sobre el dataset UniML3D (Linzhan/UniML3D), con 10.204 clips de entrenamiento, durante 120.000 pasos en una unica GPU mediante `accelerate launch`, con precision y semilla no detalladas en la informacion disponible. La configuracion usada es `configs/uniml3d_60frames_graph_adaln.json` sin cambios. La version v2 incorpora una auditoria de datos: cada clip fue puntuado con el modelo EMA de v1 bajo tres muestreos de ruido, timestep y crop, detectando cuatro picos de perdida aislados (pasos 43.600 con perdida 91 y norma de gradiente 588, 78.100 con perdida 29, 106.900 y 112.900) atribuidos a rigs y clips defectuosos de Objaverse. Se eliminaron 13 clips y se repararon 18 mediante ediciones a los NPZ de exportacion de la etapa 1. No se menciona RLHF ni DPO (no aplica a generacion de movimiento). El checkpoint final es el EMA tras 120.000 pasos.

## Capacidades

- Generacion de movimiento humano condicionada por texto (text-to-motion) sobre esqueletos arbitrarios.
- Animacion de personajes con topologias de esqueleto diversas (hasta 61 articulaciones y profundidad de grafo 19).
- Generacion de secuencias de 60 frames por muestra.
- Soporte de multiples repeticiones de muestreo (`--num_repetitions`) para obtener varias animaciones por prompt.
- Integracion con el pipeline de datos de UniMate para extraer la pose T y la topologia del esqueleto objetivo.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no aplica; la entrada textual se procesa mediante el pipeline de UniMate, cuyo codificador de texto no se detalla en la informacion disponible.

## Casos de uso

- Animacion de personajes en videojuegos: el modelo genera secuencias de 60 frames condicionadas por texto para esqueletos propios del estudio, siempre que se construya el directorio `dataset/features/` con la etapa 4 del pipeline de UniMate para extraer la pose T y la topologia del esqueleto objetivo.
- Previsualizacion rapida de animaciones en produccion audiovisual: permite generar borradores de movimiento a partir de descripciones textuales antes de pasar a captura de movimiento o animacion manual, con 283 MB de pesos que caben en cualquier GPU de consumo.
- Investigacion en generacion de movimiento: sirve como reproduccion independiente y documentada de UniMate para comparar variantes de entrenamiento, ya que incluye curvas de perdida, logs de TensorBoard y el checkpoint completo para reanudar con `--resume`.
- Fine-tuning sobre dominios especificos: el archivo `model.safetensors` (pesos no EMA) y el checkpoint `.pt` con estado de AdamW y scheduler permiten continuar el entrenamiento sobre datasets propios de esqueletos.
- Auditoria y limpieza de datasets de animacion: los scripts y listas de omision en `audit/` (reporte, puntuaciones por clip, `applied_skip_list_objaverse.txt`, `patch_log.json`) son reutilizables para detectar clips defectuosos en otros corpus de Objaverse.
- Docencia y prototipado en animacion por computador: al ser MIT y ligero, permite desplegar ejemplos interactivos de text-to-motion en entornos academicos con una sola GPU.
- Generacion de variantes de movimiento: con `--num_repetitions 3` se obtienen tres animaciones distintas por prompt para explorar alternativas creativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los numeros del paper no son aplicables a este checkpoint salvo que se evalue por separado, ya que el entrenamiento se hizo con una GPU frente a las 8 del ejemplo oficial, con distinta precision, orden de muestreo y semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB para los pesos EMA en fp32 (283 MB) mas el estado del sampler; holgadamente por debajo de 4 GB en la practica.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el entrenamiento se realizo en una unica GPU de estacion de trabajo (modelo no especificado).
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: scripts de inferencia de UniMate (`python -m unimate.inference.sample`), carga directa con `safetensors.torch.load_model` y PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: 1,7 GB si se excluyen `v1/` y `audit/`; 3,6 GB el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| UniMate-Weights (este) | 74 M | 60 frames | MIT | Hugging Face (reentrenamiento de terceros) |
| UniMate oficial (Mou et al.) | no disponible | 60 frames | no disponible | no disponible en la informacion |
| Otros modelos text-to-motion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de alternativas comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa.

## Limitaciones y advertencias

- No es el checkpoint oficial de los autores: los resultados del paper no aplican; fue entrenado por un tercero en una sola GPU con 8 veces menos muestras por paso que la configuracion de referencia.
- Los pesos pueden diferir de cualquier otra ejecucion independiente por hardware, precision, orden de muestreo y semilla.
- El modelo v1 presento cuatro picos de perdida aislados por clips defectuosos; v2 corrige el dataset, pero persiste la dependencia de la calidad de los rigs de entrada.
- Riesgo de artefactos en el movimiento generado ante esqueletos con topologias fuera de la distribucion de entrenamiento (mas de 61 articulaciones o profundidad superior a 19).
- Requiere construir `dataset/features/` con la etapa 4 del pipeline de UniMate y usar `dataset_stats.npy` en inferencia; sin ellos el sampler no funciona.
- La carga de safetensors exige `load_model` (no `load_file`) por el re-tie del encoder spectral-RoPE compartido.
- Licencia MIT permite uso comercial, pero no se detallan sesgos demograficos ni de estilo de movimiento en la informacion disponible.
- No se documentan limitaciones de idioma porque el modelo no procesa lenguaje de forma nativa; la calidad depende del codificador de texto del pipeline de UniMate.

## Enlaces

- Hugging Face: https://huggingface.co/tarn59/UniMate-Weights
- Repositorio de codigo UniMate: https://github.com/Friedrich-M/UniMate
- Paper (arXiv): https://arxiv.org/abs/2609.05415
- Dataset UniML3D: https://huggingface.co/datasets/Linzhan/UniML3D
