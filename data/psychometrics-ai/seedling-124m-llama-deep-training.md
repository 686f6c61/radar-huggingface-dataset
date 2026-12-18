# psychometrics-ai/seedling-124m-llama-deep-training

## Resumen

`seedling-124m-llama-deep-training` es un punto de control (checkpoint) de entrenamiento publicado por psychometrics-ai, no un modelo listo para inferencia. Corresponde al estado final del entrenamiento de `seedling-124m-llama-deep`, un transformer tipo Llama de 124 millones de parametros entrenado sobre un flujo de tokens de 40.000 millones procedente de un mix de FineWeb. El fichero principal, `latest.pt`, contiene los pesos del modelo, el estado del optimizador AdamW, la posicion del data-loader y el estado del generador de numeros aleatorios en el paso 76.293.

Su relevancia es practica para quien quiera reproducir o continuar el entrenamiento desde el punto exacto donde se detuvo, ya que el repositorio incluye las instrucciones y el codigo necesarios para reconstruir el flujo de datos y reanudar el entrenamiento. Para usar el modelo en inferencia, la model card indica explicitamente que debe cargarse el repositorio del modelo (`seedling-124m-llama-deep`), no este. La licencia es MIT y el tamano del repositorio es de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun el nombre del modelo; detalles de capas no disponibles) |
| Parametros totales | 124 millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama con 124 millones de parametros, segun la nomenclatura del repositorio. El entrenamiento se realizo sobre un flujo de tokens de 40.000 millones construido a partir de un mix de FineWeb (`--source fineweb-mix --tokens 40e9`), con versiones de dataset fijadas para garantizar la reproducibilidad del flujo. El checkpoint corresponde al paso 76.293 e incluye el estado completo de AdamW, la posicion del data-loader y el estado aleatorio, lo que permite reanudar el entrenamiento sin perder la trayectoria del optimizador ni el orden de los datos.

El codigo de entrenamiento y tokenizacion esta disponible en el repositorio de GitHub del autor (`mistr3ated/ai-psychometrics`, ruta `part2-how-llms-learn/seedling/llama-deep`). El manifiesto de datos y el orden de documentos, compartidos por todos los modelos Seedling, se encuentran en el repositorio `seedling-124m-gpt2-training`. No se dispone de informacion sobre tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones adicionales de arquitectura.

## Capacidades

- Generacion de texto autoregresiva propia de un transformer de 124 millones de parametros.
- Capacidad de reanudar el entrenamiento desde el paso 76.293 con el estado completo de AdamW y del data-loader.
- Reproducibilidad del flujo de datos mediante tokenizacion con versiones fijadas de dataset.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio o modo de pensamiento.
- Al tratarse de un checkpoint de entrenamiento, no esta pensado para uso directo en inferencia; la model card remite al repositorio del modelo para ello.

## Casos de uso

- Reanudar el entrenamiento: cargar `latest.pt` en `runs/small/` y ejecutar `python training.py --size small --resume` permite continuar el entrenamiento desde el paso 76.293 conservando el estado del optimizador y la posicion del data-loader.
- Reproduccion de experimentos: reconstruir el flujo de tokens con `python tokenization.py --source fineweb-mix --tokens 40e9` y reanudar el entrenamiento permite verificar la reproducibilidad de los resultados del autor.
- Investigacion en psicometria de modelos: el tag `psychometrics` sugiere que el modelo forma parte de un estudio sobre propiedades psicometricas de LLMs pequenos, util para analizar comportamiento y sesgos en modelos de 124 millones de parametros.
- Estudio de dinamica de entrenamiento: disponer del estado completo de AdamW en el paso 76.293 facilita analisis de convergencia, trayectoria del optimizador y efectos del orden de datos.
- Base para fine-tuning: los pesos del modelo pueden servir como punto de partida para ajuste fino en tareas especificas, aunque la model card recomienda usar el repositorio del modelo para inferencia.
- Docencia y formacion: el codigo de tokenizacion y entrenamiento, junto con el checkpoint, permite ilustrar el ciclo completo de entrenamiento de un LLM pequeno con datos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 124 millones de parametros en precision completa (fp32), los pesos ocupan aproximadamente 0,5 GB; en fp16, unos 0,25 GB, sin contar overhead de activaciones y KV cache.
- GPU recomendadas: no disponible. Por el tamano del modelo, es plausible que quepa en GPUs de consumo, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: no disponible. La model card solo documenta el uso con PyTorch (`torch.load`) para reanudar entrenamiento; no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-124m-llama-deep-training | 124M | No disponible | MIT | Checkpoint de entrenamiento en Hugging Face |
| seedling-124m-llama-deep | 124M | No disponible | No disponible | Repositorio de modelo en Hugging Face (referenciado) |
| seedling-124m-gpt2-training | 124M | No disponible | No disponible | Checkpoint de entrenamiento con manifiesto de datos compartido |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio contiene un checkpoint de entrenamiento, no un modelo listo para inferencia; la model card indica que debe cargarse el repositorio del modelo para usarlo.
- El fichero `latest.pt` requiere `torch.load(path, weights_only=False)`, lo que implica ejecutar codigo de deserializacion de PyTorch; conviene cargarlo solo desde fuentes de confianza.
- No hay informacion sobre sesgos, riesgo de alulcinacion, limitaciones de contexto o idioma en la model card.
- La licencia MIT permite uso comercial y modificacion, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas mas alla de las de MIT.
- El modelo se entreno sobre un mix de FineWeb; no se detalla la composicion del dataset ni posibles sesgos derivados de los datos web.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento en tareas downstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-training
- Repositorio del modelo: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep
- Repositorio con manifiesto de datos compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo de entrenamiento y tokenizacion: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama-deep
