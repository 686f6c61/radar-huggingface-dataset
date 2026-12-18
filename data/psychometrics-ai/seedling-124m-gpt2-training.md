# psychometrics-ai/seedling-124m-gpt2-training

## Resumen

El repositorio `psychometrics-ai/seedling-124m-gpt2-training` no contiene un modelo listo para inferencia, sino el estado intermedio de entrenamiento de `seedling-124m-gpt2`, un transformer tipo GPT-2 de 124 millones de parametros desarrollado por psychometrics-ai. Incluye los pesos finales en el paso 76.293 junto con el estado del optimizador AdamW, la posicion del data-loader y el estado del generador de numeros aleatorios, lo que permite reanudar el entrenamiento exactamente donde se detuvo.

El modelo se entrena sobre un flujo de tokens de 40.000 millones construido a partir de FineWeb y FineWeb-Edu (Penedo et al., 2024), ambos bajo licencia ODC-By 1.0. El proyecto forma parte de una serie de modelos Seedling orientados a investigacion en psicometria de modelos de lenguaje, y este repositorio actua como artefacto de reproducibilidad para continuar el preentrenamiento.

Su relevancia radica en que expone de forma abierta y con licencia MIT todo el pipeline de entrenamiento reproducible (codigo, orden de documentos, versiones fijadas de los datasets), algo poco comun en modelos de este tamano y util para estudios de escalado, reproducibilidad y analisis psicometrico. Para usar el modelo en inferencia debe cargarse el repositorio del modelo, no este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only) |
| Parametros totales | 124 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(..., weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 de 124 millones de parametros, un transformer decoder-only con atencion causal. El repositorio no detalla configuracion interna (numero de capas, dimensiones, cabezas de atencion ni longitud de contexto), por lo que esos datos figuran como no disponibles.

El entrenamiento se realizo sobre un flujo de 40.000 millones de tokens generado a partir de FineWeb y FineWeb-Edu con versiones de dataset fijadas (pinned) para garantizar reproducibilidad. El estado guardado corresponde al paso 76.293 e incluye pesos del modelo, estado del optimizador AdamW, posicion del data-loader y estado RNG. El repositorio tambien incluye `data_order/doc_order.tsv.gz` (orden exacto en que cada documento se escribio al flujo de tokens, compartido por todos los modelos Seedling) y `data_order/manifest.json` con las versiones y recuentos de tokens de FineWeb y FineWeb-Edu. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto autoregresiva propia de un GPT-2 de 124 millones de parametros.
- Capacidad de reanudar el entrenamiento de forma determinista gracias a los estados guardados (pesos, AdamW, data-loader, RNG).
- Reproduccion exacta del flujo de tokens mediante `tokenization.py --source fineweb-mix --tokens 40e9`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles (los datasets FineWeb y FineWeb-Edu son mayoritariamente en ingles, pero la model card no lo declara).

## Casos de uso

- Investigacion en psicometria de modelos de lenguaje: el proyecto Seedling esta orientado a medir propiedades psicometricas de LLM; este checkpoint permite analizar el estado del modelo en el paso 76.293 y comparar con otros modelos de la serie.
- Reproducibilidad de experimentos de escalado: al fijar versiones de FineWeb y FineWeb-Edu y guardar el orden de documentos, se puede reconstruir exactamente el flujo de tokens de 40.000 millones para replicar resultados.
- Continuacion de preentrenamiento: cargando `latest.pt` en `runs/124M/` y ejecutando `python training.py --size 124M --resume` se retoma el entrenamiento sin perder el estado del optimizador ni la posicion del data-loader.
- Estudio de dinamica de optimizacion: el estado de AdamW y el estado RNG permiten analizar trayectorias de entrenamiento, efectos de la tasa de aprendizaje o del orden de datos.
- Docencia y formacion: un GPT-2 de 124 millones con pipeline completamente abierto es adecuado para explicar el ciclo completo de preentrenamiento (tokenizacion, streaming de datos, checkpointing).
- Base para experimentos de ajuste fino: los pesos del modelo pueden servir como punto de partida para tareas downstream de bajo coste computacional, aunque para inferencia debe cargarse el repositorio `seedling-124m-gpt2`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por tamano (124 millones de parametros en precision completa, unos 500 MB de pesos) cabria en GPUs consumer, pero el repositorio es un estado de entrenamiento, no un checkpoint de inferencia.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si por tamano, aunque no se documenta.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo indicado es PyTorch con el codigo del repositorio `mistr3ated/ai-psychometrics` (carpeta `part2-how-llms-learn/seedling/gpt2`).
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 2,6 GB (incluye pesos, estado de AdamW y datos de orden de documentos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-124m-gpt2 (training state) | 124 M | no disponible | MIT | Hugging Face (estado de entrenamiento) |
| GPT-2 124M (OpenAI) | 124 M | 1.024 tokens | MIT | Hugging Face |
| seedling-124m-gpt2 (modelo) | 124 M | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo de inferencia: contiene el estado de entrenamiento; para generar texto debe cargarse `psychometrics-ai/seedling-124m-gpt2`.
- El archivo `latest.pt` requiere `torch.load(path, weights_only=False)`, lo que implica ejecutar codigo pickle arbitrario; debe cargarse solo desde fuentes de confianza.
- No hay datos publicados de benchmarks, contexto, idiomas ni cuantizaciones, lo que impide evaluar su calidad real.
- Al ser un modelo de 124 millones de parametros entrenado sobre datos web en ingles (FineWeb/FineWeb-Edu), es previsible un riesgo alto de alucinacion y sesgos heredados del corpus, aunque no se documenta explicitamente.
- La licencia MIT permite uso comercial sin restricciones, pero los datasets de origen (FineWeb y FineWeb-Edu) estan bajo ODC-By 1.0 y exigen atribucion.
- No se documentan mecanismos de alineacion (RLHF/DPO), por lo que no es adecuado para despliegues en produccion orientados a usuario final.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Modelo asociado: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2
- Codigo de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/gpt2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb (arXiv:2406.17557): https://doi.org/10.48550/arXiv.2406.17557
