# nerako/pi05-agentic-vla-sft-checkpoints

## Resumen

π0.5 Agentic VLA SFT checkpoints es una coleccion de checkpoints de politica robotica publicada por el usuario nerako en Hugging Face, derivada mediante fine-tuning supervisado (SFT) del modelo JSLdr/pi05-droid-jointpos-agentic-vla-v2. Se trata de un modelo de vision-lenguaje-accion (VLA) orientado a tareas de grasping en entornos de sobremesa simulados, construido sobre el stack openpi. El repositorio agrupa dos experimentos independientes, cada uno con un checkpoint completo de 25.000 pasos de entrenamiento en formato PyTorch.

La diferencia entre ambos experimentos reside en la informacion que recibe la politica en tiempo de inferencia. El experimento baseline consume RGB externo y de muneca, estado del robot e instruccion original, mientras que el experimento target-point anade coordenadas normalizadas del centro del objeto objetivo en cada cuarta consulta de la politica. Ambos parten del mismo modelo base y comparten receta de entrenamiento, lo que permite comparar el efecto de la senal espacial adicional.

El repositorio ocupa 41,9 GB e incluye, ademas de los pesos en safetensors, los assets de normalizacion, la configuracion de entrenamiento y los ficheros de optimizador y metadatos para reanudar el entrenamiento. Es relevante para investigadores en robotica que necesiten reproducir o extender politicas VLA con razonamiento espacial explicito, aunque su alcance es acotado: dominio simulado, idioma ingles y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en openpi, politica π0.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision original PyTorch) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint PyTorch de openpi), mas optimizer.pt y metadata.pt |

## Arquitectura y entrenamiento

El modelo es una politica VLA del linaje π0.5 implementada sobre openpi. La entrada combina imagenes RGB de camara externa y de muneca, estado del robot e instruccion en lenguaje natural; la salida es una accion decodificada segun la receta descrita en cada model card. El experimento target-point incorpora ademas coordenadas normalizadas del centro del objetivo sobre la imagen en cada cuarta consulta, lo que introduce una senal espacial explicita en el bucle de control.

El entrenamiento consiste en un fine-tuning supervisado de 25.000 pasos sobre el modelo base JSLdr/pi05-droid-jointpos-agentic-vla-v2, usando los datasets nerako/Spatial-Reasoning-VLA-SFT y nerako/Spatial-Reasoning-VLA-SFT-Stage2-Part2, compuestos por demostraciones de grasping en mesa simulada. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. Los checkpoints incluyen optimizer.pt y metadata.pt, lo que permite reanudar el entrenamiento.

## Capacidades

- Generacion de acciones roboticas de grasping a partir de observaciones visuales y estado del robot.
- Percepcion visual multimodal con camara externa y camara de muneca.
- Seguimiento de instrucciones en lenguaje natural en ingles.
- Razonamiento espacial explicito en la variante target-point mediante coordenadas normalizadas del objetivo.
- Control de politica multi-paso con consultas periodicas a la politica.
- Reanudacion de entrenamiento gracias a los ficheros de optimizador y metadatos incluidos.
- No se documentan capacidades de tool calling, agentes conversacionales, codigo, matematicas ni audio.

## Casos de uso

- Investigacion en grasping simulado: usar el checkpoint baseline como referencia reproducible para comparar tecnicas de SFT sobre politicas VLA en tareas de mesa.
- Ablacion de senal espacial: entrenar o evaluar la variante target-point frente al baseline para medir el impacto de proporcionar coordenadas del objetivo al modelo.
- Punto de partida para fine-tuning propio: los checkpoints incluyen optimizer.pt y metadata.pt, de modo que un equipo puede continuar el entrenamiento con su propio dataset de demostraciones.
- Evaluacion de robustez ante instrucciones: al condicionar la politica con lenguaje natural, sirve para estudiar como varia el comportamiento ante reformulaciones de la instruccion.
- Integracion en pipelines de simulacion robotica: cargar el checkpoint con openpi y ejecutar rollouts en entornos de sobremesa para generar datos o validar controladores.
- Estudio de arquitecturas VLA en robotica: analizar la decodificacion de acciones y el uso de observaciones multimodales en un modelo derivado de π0.5.
- Docencia y prototipado: ejemplo completo de fine-tuning SFT de una politica VLA con assets de normalizacion y configuracion incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 41,9 GB; un solo checkpoint requiere descargar pesos, assets de normalizacion, configuracion y README mediante patrones de snapshot_download.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del tamano de parametros del modelo base, que no se declara.
- GPU recomendadas: no disponible. Para modelos VLA de este linaje suele requerirse GPU con suficiente memoria para pesos y observaciones visuales, pero no hay datos concretos en la ficha.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: openpi (PyTorch) es el stack indicado por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nerako/pi05-agentic-vla-sft-checkpoints | no disponible | no disponible | Grasping simulado (VLA) | no disponible | Hugging Face, 0 descargas |
| JSLdr/pi05-droid-jointpos-agentic-vla-v2 | no disponible | no disponible | VLA agentica (modelo base) | no disponible | Hugging Face |
| nerako/pi05-spatial-reasoning-vla-sft-25k | no disponible | no disponible | VLA con razonamiento espacial (baseline original) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento para contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- Dominio muy acotado: entrenado exclusivamente con demostraciones de grasping en mesa simulada; no se garantiza transferencia a robots reales ni a otras tareas.
- Solo idioma ingles en las instrucciones.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de sobreajuste al simulador y a la distribucion de los datasets de entrenamiento.
- La variante target-point requiere coordenadas del objetivo en tiempo de inferencia, lo que anade dependencia de un detector o anotacion externa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.
- Alucinacion en el sentido de acciones no validas fisicamente: no se documentan filtros de seguridad ni limites de accion.
- Los pesos estan en precision PyTorch; no se ofrecen versiones cuantizadas para despliegue ligero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerako/pi05-agentic-vla-sft-checkpoints
- Modelo base: https://huggingface.co/JSLdr/pi05-droid-jointpos-agentic-vla-v2
- Checkpoint baseline original: https://huggingface.co/nerako/pi05-spatial-reasoning-vla-sft-25k
- Dataset etapa 1: https://huggingface.co/datasets/nerako/Spatial-Reasoning-VLA-SFT
- Dataset etapa 2: https://huggingface.co/datasets/nerako/Spatial-Reasoning-VLA-SFT-Stage2-Part2
- Checkpoint baseline (25.000 pasos): https://huggingface.co/nerako/pi05-agentic-vla-sft-checkpoints/tree/main/baseline/step-25000
- Checkpoint target-point (25.000 pasos): https://huggingface.co/nerako/pi05-agentic-vla-sft-checkpoints/tree/main/target-point/step-25000
