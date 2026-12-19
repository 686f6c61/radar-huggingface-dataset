# psychometrics-ai/seedling-124m-mamba-training

## Resumen

`seedling-124m-mamba-training` es un checkpoint de estado de entrenamiento (no un modelo listo para inferencia) publicado por psychometrics-ai. Contiene el archivo `latest.pt`, que almacena los pesos del modelo seedling-124m-mamba en el paso 76.293, junto con el estado del optimizador AdamW, la posicion del data-loader y el estado del generador de numeros aleatorios. Su proposito es permitir reanudar el entrenamiento desde el punto exacto en que se detuvo.

El modelo subyacente, seedling-124m-mamba, es una red de 124 millones de parametros basada en arquitectura Mamba-2 (modelo de espacio de estados, SSM), entrenada sobre un flujo de tokens derivado de FineWeb-Mix con un presupuesto de 20.000 millones de tokens. El repositorio de estado ocupa 1,5 GB, coherente con pesos en precision completa o mixta mas el estado del optimizador.

Es relevante para investigadores que quieran reproducir, auditar o continuar el entrenamiento de un modelo SSM pequeno con un pipeline abierto (codigo en GitHub, tokenizacion reproducible con versiones fijadas de datasets y licencia MIT). No debe cargarse directamente para inferencia: para eso existe el repositorio `psychometrics-ai/seedling-124m-mamba`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 (modelo de espacio de estados, SSM) |
| Parametros totales | 124 millones (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint esta en PyTorch, `latest.pt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo emplea Mamba-2, una arquitectura de espacio de estados que sustituye la atencion cuadratica por recurrencias selectivas con coste lineal en la longitud de secuencia. El checkpoint corresponde al paso 76.293 de entrenamiento y se entreno sobre un flujo de tokens construido con `tokenization.py --source fineweb-mix --tokens 40e9`, que lee versiones fijadas de datasets para reconstruir exactamente el mismo flujo usado durante el entrenamiento. El presupuesto de entrenamiento indicado en la model card es de 20.000 millones de tokens.

El estado guardado incluye pesos del modelo, estado del optimizador AdamW, posicion del data-loader y estado de numeros aleatorios, lo que permite una reanudacion determinista. El manifiesto de datos y el orden de documentos son compartidos por todos los modelos Seedling y se documentan en el repositorio `seedling-124m-gpt2-training`. No se dispone de informacion sobre composicion detallada del dataset, uso de RLHF/DPO ni innovaciones adicionales de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva (capacidad esperada de un modelo de lenguaje de 124M, no verificada en la informacion disponible).
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Reanudacion de entrenamiento: capacidad principal del repositorio, mediante `python training.py --size small --resume` con un presupuesto de tokens superior a 20B y un schedule de learning rate de continuacion.

## Casos de uso

- Continuacion de entrenamiento de investigacion: cargar `latest.pt` en `runs/small/` y ejecutar `training.py --size small --resume` para extender el entrenamiento mas alla de los 20.000 millones de tokens con un schedule de learning rate de continuacion, aprovechando el estado completo de AdamW y del data-loader.
- Reproducibilidad de experimentos: reconstruir el flujo de tokens con `tokenization.py --source fineweb-mix --tokens 40e9` y comparar la curva de perdida desde el paso 76.293 para validar que el pipeline reproduce el entrenamiento original.
- Estudio de arquitecturas SSM frente a transformers: usar este checkpoint como punto de partida para comparar Mamba-2 con el modelo hermano `seedling-124m-gpt2` bajo el mismo manifiesto de datos y el mismo presupuesto de tokens.
- Analisis de eficiencia de entrenamiento: inspeccionar el estado de AdamW y la posicion del data-loader para estudiar el consumo de memoria y el comportamiento del optimizador en modelos SSM pequenos.
- Base para fine-tuning academico: partir de los pesos del paso 76.293 para experimentos de ajuste supervisado en tareas psicometricas o de evaluacion, dado el contexto del autor (psychometrics-ai).
- Docencia y formacion: utilizar el pipeline abierto (codigo en GitHub, licencia MIT) como ejemplo reproducible de entrenamiento de un LLM de 124M con arquitectura no transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio (es un checkpoint de entrenamiento, no de inferencia). Para referencia, un modelo de 124M en precision completa requiere aproximadamente 0,5 GB solo para pesos; el archivo `latest.pt` de 1,5 GB incluye ademas el estado de AdamW.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento y la reanudacion requieren GPU con soporte CUDA; el tamano del modelo (124M) es compatible con GPUs consumer de gama media-alta, aunque no se especifica en la model card.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 124M parametros, pero no confirmado en la informacion disponible.
- Opciones de despliegue: el repositorio esta pensado para PyTorch (`torch.load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI. Para inferencia debe usarse el repositorio `psychometrics-ai/seedling-124m-mamba`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-mamba-training | 124M | Mamba-2 (SSM) | no disponible | MIT | Hugging Face (checkpoint de entrenamiento) |
| seedling-124m-mamba | 124M | Mamba-2 (SSM) | no disponible | MIT (presumible, mismo autor) | Hugging Face (modelo para inferencia) |
| seedling-124m-gpt2 | 124M | GPT-2 (transformer) | no disponible | MIT (presumible, mismo autor) | Hugging Face (modelo y checkpoint de entrenamiento) |

La comparativa se limita a los modelos hermanos de la familia Seedling, que comparten manifiesto de datos y presupuesto de entrenamiento. No se dispone de datos de rendimiento para comparar con alternativas externas de tamano similar.

## Limitaciones y advertencias

- Este repositorio no es un modelo para inferencia: contiene el estado de entrenamiento (`latest.pt`) y debe cargarse con `torch.load(path, weights_only=False)`; para usar el modelo hay que ir al repositorio `seedling-124m-mamba`.
- `weights_only=False` implica ejecucion de codigo arbitrario al cargar el archivo; solo debe cargarse desde fuentes de confianza.
- Sesgos conocidos: no disponible. Al entrenarse sobre FineWeb-Mix, es previsible que herede sesgos de datos web, pero no se documenta en la model card.
- Riesgo de alucinacion: no disponible; un modelo de 124M tiene capacidad limitada de facto, aunque no se aportan evaluaciones.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: MIT, permite uso comercial, modificacion y redistribucion con atribucion.
- Caveat para produccion: el checkpoint corresponde al paso 76.293 y no se indica que sea el estado final optimo; para produccion debe evaluarse el modelo inferencial `seedling-124m-mamba`.
- La reanudacion requiere especificar un presupuesto de tokens superior a 20B y un schedule de learning rate de continuacion; no se documentan valores recomendados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-training
- Modelo para inferencia: https://huggingface.co/psychometrics-ai/seedling-124m-mamba
- Checkpoint y manifiesto de datos GPT-2: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo de entrenamiento Mamba-2: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/mamba
