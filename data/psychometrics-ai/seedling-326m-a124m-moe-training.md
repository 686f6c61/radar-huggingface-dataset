# psychometrics-ai/seedling-326m-a124m-moe-training

## Resumen

`seedling-326m-a124m-moe` es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por psychometrics-ai dentro del proyecto Seedling, una serie de modelos pequenos orientados a experimentacion educativa en psicometria de LLM. El identificador indica una arquitectura MoE con aproximadamente 326 millones de parametros totales y 124 millones de parametros activos por token, entrenada sobre un flujo de datos derivado de FineWeb-mix con un objetivo de 40.000 millones de tokens.

Este repositorio concreto **no contiene el modelo utilizable**, sino el estado de entrenamiento (`latest.pt`) necesario para reanudar el entrenamiento desde el paso 76.293. Incluye pesos, estado del optimizador AdamW, posicion del data-loader y estado del generador de numeros aleatorios. Para usar el modelo en inferencia hay que cargar el repositorio `seedling-326m-a124m-moe`.

Su relevancia es principalmente metodologica: documenta de forma reproducible (dataset fijado por version, codigo publico, tokenizacion reproducible) el entrenamiento completo de una MoE pequena, lo que resulta util para investigacion sobre eficiencia de parametros activos y para formacion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el nombre del modelo |
| Parametros totales | 326 M (segun el nombre del modelo) |
| Parametros activos | 124 M (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, cargado con `torch.load(path, weights_only=False)`); este repo contiene estado de entrenamiento, no pesos de inferencia |
| Tamano del repositorio | 3,9 GB |
| Paso de entrenamiento | 76.293 |
| Estado incluido | pesos, AdamW, posicion del data-loader, estado RNG |
| Objetivo de tokens de entrenamiento | 40.000 millones (`--tokens 40e9`) |
| Dataset | FineWeb-mix (versiones fijadas) |

## Arquitectura y entrenamiento

El modelo es una Mixture-of-Experts de aproximadamente 326 M de parametros totales con 124 M activos, lo que implica una relacion de activacion de en torno al 38 %. El codigo de entrenamiento esta en el repositorio `mistr3ated/ai-psychometrics`, ruta `part2-how-llms-learn/seedling/moe`, y la configuracion se selecciona con `--size small`.

El entrenamiento se realizo sobre un flujo de tokens construido con `tokenization.py --source fineweb-mix --tokens 40e9`, que reconstruye exactamente el flujo usado porque lee versiones fijadas del dataset. El manifiesto de datos y el orden de documentos son compartidos por toda la familia Seedling y se documentan en el repositorio `seedling-124m-gpt2-training`. El estado guardado corresponde al paso 76.293 e incluye el estado completo de AdamW, la posicion del data-loader y el estado aleatorio, lo que permite una reanudacion exacta. No se dispone de informacion sobre la composicion detallada del dataset, el esquema de mezcla de expertos (numero de expertos, top-k, funcion de balanceo) ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada por la arquitectura MoE descrita.
- Capacidad de razonamiento, codigo y matematicas: no hay informacion especifica publicada; el tamano (124 M activos) sugiere capacidades limitadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dataset FineWeb-mix es mayoritariamente en ingles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.
- Reanudacion reproducible del entrenamiento: si, mediante `latest.pt` y el script `training.py --size small --resume`.

## Casos de uso

- Reanudacion de entrenamientos largos: cargar `latest.pt` en `runs/small/` y ejecutar `python training.py --size small --resume` permite continuar desde el paso 76.293 sin perder el estado del optimizador ni la posicion del data-loader, lo que es util en entornos con limite de tiempo de GPU.
- Investigacion sobre eficiencia de parametros activos: la configuracion 326 M / 124 M activos permite estudiar la relacion entre parametros totales, activos y calidad en modelos pequenos con un presupuesto de 40.000 millones de tokens.
- Reproducibilidad de pipelines de datos: el script `tokenization.py` con versiones fijadas del dataset sirve como referencia para construir flujos de tokens deterministas sobre FineWeb-mix.
- Formacion y docencia en LLM: el proyecto Seedling esta orientado a psicometria de LLM y aprendizaje practico; este repositorio documenta el ciclo completo de entrenamiento de una MoE pequena.
- Experimentos de mezcla de expertos: al disponer del codigo y del estado completo, se pueden lanzar variantes (cambios en el numero de expertos o en el enrutado) partiendo del mismo punto.
- Base para ajuste fino o evaluacion comparativa: una vez cargado el repositorio de modelo correspondiente, la MoE puede servir como linea base de bajo coste frente a transformers densos de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, 326 M de parametros en FP16 ocupan aproximadamente 0,65 GB de pesos, y en int8 unos 0,33 GB; a ello hay que sumar cache KV y overhead del runtime.
- GPU recomendadas: no disponibles. Por tamano, el modelo deberia caber en GPUs de consumo (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) tanto en inferencia como en ajuste fino ligero.
- Entrenamiento: el repositorio de estado de entrenamiento ocupa 3,9 GB (pesos mas estado de AdamW), lo que indica que reanudar el entrenamiento requiere al menos esa cantidad de memoria solo para el estado, mas activaciones y gradientes; no se especifica el hardware usado.
- Opciones de despliegue: no disponibles. El formato de pesos es PyTorch (`.pt`), por lo que el despliegue requeriria el codigo del proyecto o una conversion a safetensors/GGUF; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-326m-a124m-moe (este) | 326 M | 124 M | no disponible | MIT | Estado de entrenamiento en HF; modelo en repo separado |
| seedling-124m-gpt2 | 124 M | 124 M (denso) | no disponible | no disponible | Repositorio de manifiesto de datos en HF |
| Alternativas MoE pequenas de codigo abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de ninguno de los modelos citados en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Este repositorio **no es un modelo listo para inferencia**: contiene solo el estado de entrenamiento (`latest.pt`). Para usar el modelo hay que cargar `psychometrics-ai/seedling-326m-a124m-moe`.
- El archivo se carga con `torch.load(path, weights_only=False)`, lo que implica ejecucion de codigo arbitrario al deserializar; debe hacerse solo con archivos de confianza y en un entorno aislado.
- Tamano reducido (124 M de parametros activos): se esperan capacidades limitadas de razonamiento, codigo y conocimiento factual, con riesgo alto de alucinacion en tareas abiertas.
- Sin datos publicados de benchmarks, idiomas ni contexto: no es posible evaluar su calidad ni su idoneidad para produccion.
- El dataset FineWeb-mix es mayoritariamente en ingles; el soporte de castellano no esta documentado.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece ninguna garantia ni soporte.
- No hay informacion sobre sesgos, filtrado de datos ni mitigaciones de seguridad.
- El campo `pipeline` no esta definido y el repositorio no declara idiomas, lo que indica que no esta preparado para su uso directo en plataformas de inferencia gestionada.

## Enlaces

- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-training
- Repositorio del modelo: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe
- Repositorio de datos y manifiesto: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo de entrenamiento (MoE): https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/moe
