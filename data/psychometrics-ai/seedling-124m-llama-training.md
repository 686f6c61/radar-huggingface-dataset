# psychometrics-ai/seedling-124m-llama-training

## Resumen

Seedling-124m-llama-training es el repositorio de estado de entrenamiento (checkpoint reanudable) del modelo seedling-124m-llama, desarrollado por psychometrics-ai dentro de un proyecto didactico de psicometria aplicada a modelos de lenguaje. No contiene pesos listos para inferencia, sino el archivo `latest.pt` con los pesos, el estado del optimizador AdamW, la posicion del data-loader y el estado del generador de numeros aleatorios en el paso 76.293, lo que permite reanudar el entrenamiento exactamente donde se interrumpio.

El modelo base es un transformer tipo Llama de aproximadamente 124 millones de parametros, entrenado sobre un flujo de 40.000 millones de tokens derivado de un mix de FineWeb. Su relevancia es acotada: se trata de una pieza de un proyecto educativo y de investigacion sobre medicion psicometrica de LLMs, no de un modelo orientado a produccion. La licencia MIT y el codigo abierto del pipeline de tokenizacion y entrenamiento facilitan su uso como referencia reproducible.

El repositorio ocupa 1,5 GB y fue creado el 18 de diciembre de 2026. No registra descargas ni likes, y no declara idiomas soportados ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según el nombre del modelo y el codigo de entrenamiento asociado) |
| Parametros totales | Aproximadamente 124 millones (indicado en el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene un checkpoint PyTorch, no pesos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama, según se deduce del sufijo del identificador y de la ruta `seedling/llama` en el repositorio de codigo. El entrenamiento se realizo hasta el paso 76.293 sobre un flujo de 40.000 millones de tokens construido con `tokenization.py --source fineweb-mix --tokens 40e9`, que lee versiones fijadas de los datasets para reconstruir exactamente la misma secuencia de tokens. El documento y el manifiesto de datos son compartidos con los demas modelos Seedling y se encuentran en el repositorio seedling-124m-gpt2-training.

El checkpoint `latest.pt` incluye pesos del modelo, estado del optimizador AdamW, posicion del data-loader y estado del generador aleatorio, lo que garantiza una reanudacion determinista del entrenamiento. No se dispone de informacion sobre la composicion detallada del dataset, el regimen de entrenamiento (por ejemplo, si hubo RLHF o DPO) ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva como modelo de lenguaje base.
- Capacidad de continuar el entrenamiento desde el paso 76.293 mediante el script `training.py --size small --resume`.
- Reproducibilidad del flujo de tokens de entrenamiento mediante el script de tokenizacion incluido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte multilingue especifico.

## Casos de uso

- Investigacion educativa sobre entrenamiento de LLMs: el checkpoint permite reproducir el proceso de entrenamiento desde el paso 76.293 con el mismo flujo de datos, util para cursos y talleres sobre entrenamiento de modelos.
- Estudios de psicometria aplicada a modelos de lenguaje: el proyecto Seedling esta orientado a medir propiedades psicometricas de LLMs, por lo que este checkpoint sirve como sujeto de evaluacion en experimentos de medicion.
- Analisis de estabilidad del entrenamiento: al incluir el estado completo del optimizador y del data-loader, permite estudiar la dinamica de convergencia y el efecto de reanudaciones sobre la perdida.
- Reentrenamiento con datos modificados: partiendo del checkpoint se puede continuar el entrenamiento con un flujo de tokens distinto para comparar el efecto de cambios en los datos.
- Reproduccion de experimentos academicos: la fijacion de versiones de datasets y el estado aleatorio permiten replicar resultados de forma exacta.
- Base para modelos derivados de bajo coste: con 124 millones de parametros, el modelo puede ajustarse finamente en hardware modesto para tareas especificas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tamano de 124 millones de parametros, un checkpoint en precision completa (fp32) ocuparia aproximadamente 0,5 GB de pesos; el repositorio de 1,5 GB incluye ademas el estado del optimizador AdamW.
- GPU recomendadas: no disponible. El entrenamiento se ejecuta con `--size small`, lo que sugiere que cabe en GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 124 millones de parametros, aunque no se confirma en la documentacion.
- Opciones de despliegue: no se documentan opciones de inferencia (vLLM, llama.cpp, Ollama, TGI). El repositorio esta pensado para reanudar entrenamiento con PyTorch, no para servir el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-124m-llama-training | ~124 M | No disponible | MIT | Checkpoint de entrenamiento en Hugging Face |
| seedling-124m-llama | ~124 M | No disponible | MIT (segun el proyecto) | Repositorio de modelo en Hugging Face |
| seedling-124m-gpt2-training | ~124 M | No disponible | MIT (segun el proyecto) | Checkpoint de entrenamiento en Hugging Face |
| GPT-2 (124M) | 124 M | 1.024 tokens | MIT | Pesos publicados por OpenAI |

La comparativa se limita a los modelos del propio proyecto Seedling y a GPT-2 como referencia de tamano similar; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- El repositorio no contiene un modelo listo para inferencia: es un estado de entrenamiento que debe cargarse con `torch.load(path, weights_only=False)` y no con las utilidades habituales de modelos.
- No se declaran idiomas soportados ni datos de evaluacion, por lo que no hay garantias de calidad en ninguna tarea.
- No se documenta el dataset de entrenamiento mas alla de la referencia a FineWeb y al manifiesto compartido, lo que limita el analisis de sesgos.
- Riesgo de alucinacion no evaluado; al ser un modelo base de 124 millones de parametros, es previsible una calidad limitada en generacion.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantia sobre el comportamiento del modelo.
- El proyecto tiene caracter educativo y de investigacion; no se recomienda su uso en produccion sin evaluacion adicional.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de descargas o likes indican que se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio del checkpoint: https://huggingface.co/psychometrics-ai/seedling-124m-llama-training
- Repositorio del modelo: https://huggingface.co/psychometrics-ai/seedling-124m-llama
- Repositorio del checkpoint GPT-2 del proyecto: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama
