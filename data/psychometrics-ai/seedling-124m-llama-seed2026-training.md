# psychometrics-ai/seedling-124m-llama-seed2026-training

## Resumen

seedling-124m-llama-seed2026-training es un modelo de generacion de texto en ingles publicado por psychometrics-ai dentro de la suite Seedling. Segun la model card, se trata de un entrenamiento en curso y la documentacion definitiva se anadira cuando finalice el proceso, por lo que los datos disponibles son muy limitados. El identificador indica una arquitectura tipo Llama con aproximadamente 124 millones de parametros y una semilla de entrenamiento fijada (seed2026), un patron habitual en experimentos de reproducibilidad.

El modelo se distribuye en formato compatible con la libreria transformers y bajo licencia MIT, lo que permite su uso comercial sin restricciones significativas. Con 124 millones de parametros se situa en la categoria de modelos pequenos, aptos para experimentacion, prototipado y despliegue en hardware modesto. Su relevancia actual es limitada dado que no hay checkpoint final certificado ni resultados publicados; debe tratarse como un artefacto experimental.

No se ha publicado informacion sobre arquitectura detallada, datos de entrenamiento, contexto maximo ni capacidades especificas mas alla de la generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (inferida del identificador; no confirmada en la model card) |
| Parametros totales | 124M (segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Compatible con transformers (formato exacto no especificado; repo de 1,5 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura mas alla de lo que sugiere el nombre del repositorio, que apunta a una implementacion Llama de 124 millones de parametros. No se especifican numero de capas, dimensiones de atencion, tipo de normalizacion ni si emplea atencion agrupada por consultas (GQA).

Respecto al entrenamiento, la model card indica explicitamente que el proceso sigue en curso y que la documentacion se completara al finalizar. No hay datos sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas. El sufijo "seed2026" sugiere que se fijo una semilla de inicializacion o de datos para facilitar la reproducibilidad, pero esto no esta confirmado en la documentacion.

## Capacidades

- Generacion de texto en ingles, segun la etiqueta de pipeline `text-generation`.
- Compatibilidad con la libreria transformers.
- Endpoints compatibles (tag `endpoints_compatible`), lo que permite invocacion via API gestionada.
- Soporte de tool calling: no disponible.
- Razonamiento multi-paso o agentes: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: al ser un modelo pequeno compatible con transformers, permite validar infraestructura de inferencia (tokenizacion, batching, gestion de contexto) antes de escalar a modelos mayores.
- Fine-tuning experimental en tareas especificas de ingles: sus 124M de parametros permiten ajuste completo en una unica GPU consumer con tecnicas de bajo consumo de memoria, util para clasificacion o generacion controlada en dominios acotados.
- Investigacion en reproducibilidad: el sufijo seed2026 sugiere un diseno orientado a experimentos repetibles, por lo que encaja en estudios sobre variabilidad de entrenamiento o comparacion de semillas.
- Evaluacion de licencias y distribucion: la licencia MIT facilita su inclusion en productos derivados o en conjuntos de modelos internos sin obligaciones de atribucion complejas.
- Despliegue en entornos con recursos limitados: 124M de parametros permiten inferencia en CPU o en GPU de gama baja con cuantizacion, adecuado para demos locales y entornos embebidos.
- Generacion de texto de bajo coste en lote: para tareas simples de completado o resumenes en ingles, el coste por token es minimo comparado con modelos de miles de millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 124M en precision completa (FP32) se requieren aproximadamente 0,5 GB solo de pesos; en FP16/BF16, unos 0,25 GB; con cuantizacion de 8 bits, alrededor de 0,13 GB. La model card no proporciona cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; modelos como GTX 1650, RTX 3060 o superiores funcionan sin problema. En CPU la inferencia es viable aunque mas lenta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en hardware integrado.
- Opciones de despliegue: transformers (soporte confirmado), y en principio cualquiera de las herramientas habituales (llama.cpp, vLLM, TGI) si se convierte el checkpoint a los formatos correspondientes, aunque su compatibilidad no esta verificada en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| seedling-124m-llama-seed2026-training | 124M | no disponible | MIT | Entrenamiento en curso |
| GPT-2 small (OpenAI) | 124M | 1.024 tokens | MIT | Publicado y documentado |
| SmolLM-135M (Hugging Face) | 135M | 2.048 tokens | Apache 2.0 | Publicado y documentado |
| Llama 3.2 1B | 1.000M | 128K tokens | Llama 3.2 Community License | Publicado |

La comparativa con GPT-2 small y SmolLM-135M es directa por tamano. Ambos tienen documentacion completa y benchmarks publicados, mientras que seedling-124m carece de ambos. Llama 3.2 1B es un orden de magnitud mayor y esta orientado a un uso diferente.

## Limitaciones y advertencias

- El entrenamiento sigue en curso segun la model card: los pesos publicados pueden ser intermedios y no representar el rendimiento final.
- No hay datos de evaluacion ni benchmarks, por lo que no es posible estimar su calidad de generacion.
- Solo soporta ingles; no se ha documentado capacidad multilingue.
- Longitud de contexto desconocida, lo que impide planificar tareas que requieran ventanas amplias.
- Riesgo de alucinacion no caracterizado por ausencia de evaluaciones.
- Sesgos conocidos: no disponibles.
- Licencia MIT: permite uso comercial sin restricciones, pero al ser un modelo experimental conviene verificar el estado del repositorio antes de integrarlo en produccion.
- La documentacion no confirma la arquitectura ni los detalles de entrenamiento; las inferencias sobre arquitectura derivan unicamente del nombre del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2026-training
