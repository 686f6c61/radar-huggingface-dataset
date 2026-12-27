# psychometrics-ai/seedling-124m-llama-deep-seed2015-training

## Resumen

Seedling-124m-llama-deep-seed2015-training es un modelo de generacion de texto de 124 millones de parametros publicado por psychometrics-ai dentro de la suite Seedling. Segun su model card, se trata de un experimento en curso ("training in progress") y la tarjeta definitiva se anadira cuando finalice el entrenamiento, por lo que la informacion tecnica disponible es minima.

El nombre indica una arquitectura basada en Llama (por la nomenclatura "llama-deep") y una siembra de entrenamiento fijada en 2015, lo que sugiere un estudio de reproducibilidad o de sensibilidad al seed en modelos pequenos. El modelo se distribuye bajo licencia MIT y esta etiquetado como text-generation en ingles con transformers, pero no aporta descripcion de dataset, hiperparametros ni resultados.

Su relevancia es limitada para produccion dado el estado de entrenamiento incompleto, el tamano reducido y la ausencia de benchmarks; su interes es principalmente como pieza de investigacion o como checkpoint intermedio dentro de la suite Seedling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tipo Llama (deducida del nombre "llama-deep"); detalles no disponibles |
| Parametros totales | 124 millones (segun nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (libreria `transformers`; tamano de repo 1.5 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento. El nombre "llama-deep-seed2015-training" sugiere un transformer autoregresivo de familia Llama con posiblemente mas capas que el Llama base de tamano equivalente (el sufijo "deep"), y una siembra de entrenamiento con valor 2015. No hay datos sobre numero de tokens, composicion del corpus, uso de RLHF, DPO o tecnicas de alineacion.

El estado declarado es "training in progress": el checkpoint publicado puede no corresponder a un modelo convergido y no existe garantia de que los pesos representen un modelo funcional para generacion de texto de calidad. La longitud de contexto, el tokenizer y la configuracion exacta de atencion no se han hecho publicos.

## Capacidades

- Generacion de texto autoregresiva en ingles, en teoria, aunque el estado de entrenamiento impide confirmar la calidad de las salidas.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo se declara ingles.
- Modo de razonamiento extendido o etiquetas think: no documentado.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre reproducibilidad: el seed fijo (2015) permite repetir experimentos de entrenamiento de modelos de 124M y comparar deriva entre ejecuciones.
- Experimentos academicos con modelos pequenos: util para pruebas de laboratorio sobre inicializacion, curriculo de datos o escalado horizontal de capas ("deep").
- Prototipado de pipelines de inferencia: sirve como modelo ligero para probar integraciones con transformers o servidores de inferencia antes de escalar a modelos mayores.
- Estudio de sensibilidad al seed en la suite Seedling: permite comparar checkpoints con distintas siembras y analizar varianza de perdida y metricas.
- Benchmark interno de hardware: con 124M y unos 1.5 GB de peso en el repo, es util para medir throughput y latencia en GPU consumer en estudios de despliegue.
- Docencia sobre fine-tuning de transformers: peso pequeno que cabe en una sola GPU consumer para demostraciones de LoRA o cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo esta en entrenamiento y que la model card se anadira al finalizar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 250 MB para pesos, mas cache KV; en int8 unos 130 MB y en int4 unos 70 MB, asumiendo 124M de parametros y la ausencia de contexto largo desconocido.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090); tambien se puede ejecutar en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna, e incluso en iGPU con cuantizacion.
- Opciones de despliegue: transformers (formato declarado), siempre que la configuracion sea compatible; llama.cpp, Ollama o vLLM solo serian aplicables si se convierte a GGUF o se dispone de config valida, lo cual no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| seedling-124m-llama-deep-seed2015-training | 124M | No disponible | MIT | Entrenamiento en curso |
| Llama 3.2 1B | 1.2B aprox. | No disponible en esta ficha | Meta Llama Community License | Modelo publicado con model card completa |
| GPT-2 124M | 124M | 1024 | MIT | Publicado con card detallada |
| SmolLM-135M | 135M | No disponible en esta ficha | Apache 2.0 | Publicado con benchmarks |

No se dispone de comparativa cuantitativa frente a estas alternativas porque falta informacion de benchmarks del modelo Seedling.

## Limitaciones y advertencias

- Estado de entrenamiento incompleto: el autor advierte que el entrenamiento sigue en curso; las salidas pueden ser incoherentes o de baja calidad.
- Ausencia de model card definitiva: no hay informacion sobre dataset, hiperparametros, tokenizer ni configuracion de contexto.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se pueden evaluar sesgos ni sesgos de idioma.
- Riesgo de alucinacion: desconocido, pero esperable en un modelo de 124M sin alineacion documentada.
- Solo ingles declarado; cualquier uso multilingue estaria fuera de las capacidades indicadas.
- Licencia MIT: permisiva para uso comercial, pero el usuario asume el riesgo metodo-logico de usar un checkpoint no finalizado.
- Fiabilidad para produccion: no recomendado mientras el entrenamiento no haya finalizado y se publiquen evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2015-training
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la informacion proporcionada.
