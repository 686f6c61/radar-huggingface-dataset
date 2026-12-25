# psychometrics-ai/seedling-124m-llama-deep-seed2012

## Resumen

Seedling-124m-llama-deep-seed2012 es un modelo de generacion de texto de 124 millones de parametros, publicado por el usuario psychometrics-ai dentro de la denominada "Seedling suite", una familia de modelos pequenos. Segun la model card, el entrenamiento esta todavia en curso y la documentacion tecnica se anadira cuando finalice, por lo que la informacion disponible es minima.

El identificador sugiere una arquitectura basada en Llama (familia llama) con un tamano de 124M, un rango propio de modelos pequenos orientados a experimentacion, prototipado y despliegue en hardware modesto. El modelo se distribuye bajo licencia MIT y esta etiquetado unicamente para ingles.

Su relevancia actual es limitada dado que no hay benchmarks, no se documentan datos de entrenamiento ni se especifica el contexto. Resulta util como pieza de una suite reproducible de modelos pequenos (el sufijo "seed2012" apunta a una semilla de entrenamiento concreta) y como candidato para pruebas de fine-tuning o investigacion en psicometria aplicada a modelos de lenguaje, area que parece ser el foco del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Llama (inferida del nombre; no confirmada en la model card) |
| Parametros totales | 124M (aproximadamente 124 millones, segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | MIT |
| Formato de pesos | No especificado; el repositorio es compatible con `transformers` |

## Arquitectura y entrenamiento

No hay documentacion de arquitectura en la model card mas alla de la etiqueta `transformers` y el nombre del modelo, que apunta a una implementacion tipo Llama. El tamano de 124M situa al modelo en la categoria de modelos pequenos (comparable a GPT-2 small o a los modelos de 125M de la familia OPT/Pythia), adecuados para entrenamiento y experimentacion con recursos reducidos.

Los datos de entrenamiento son no disponibles: no se especifica numero de tokens, composicion del dataset, uso de RLHF/DPO ni metodologia de preentrenamiento. La model card indica explicitamente "Training in progress", por lo que los pesos pueden corresponder a un checkpoint intermedio y no a un modelo final. El sufijo "seed2012" sugiere que se trata de una ejecucion concreta dentro de una suite de experimentos con distintas semillas.

## Capacidades

- Generacion de texto en ingles como tarea principal (`pipeline_tag: text-generation`).
- Compatibilidad con la libreria `transformers` de Hugging Face y con la API de endpoints (`endpoints_compatible`).
- Capacidades de razonamiento avanzado, codigo, matematicas y uso de herramientas: no documentadas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo esta etiquetado solo para ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: el tamano de 124M permite cargar el modelo en CPU o en una GPU consumer para pruebas de integracion con `transformers` antes de invertir en modelos mayores.
- Experimentacion academica con semillas de entrenamiento: el sufijo `seed2012` lo hace adecuado para estudios de reproducibilidad comparando checkpoints de la misma suite.
- Fine-tuning ligero en tareas especificas del ingles: al ser MIT y de tamano reducido, puede adaptarse con LoRA o fine-tuning completo en una sola GPU para clasificacion, resumen o generacion acotada.
- Evaluacion de metodologias de psicometria computacional: dado el nombre de la organizacion (psychometrics-ai), encaja como sujeto de pruebas en analisis de sesgos, escalas psicometricas aplicadas a texto o evaluacion de comportamiento del modelo.
- Despliegue en entornos con recursos limitados: el tamano permite servir el modelo en dispositivos CPU-only o GPUs de 8 GB o menos para aplicaciones de baja latencia no criticas.
- Generacion de datos sinteticos en ingles: util para crear conjuntos de texto de bajo coste en tareas de aumentacion o preliminares, siempre que se valide la calidad por no existir benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP16 (250 millones de bytes de pesos, ~124M parametros) y en torno a 0,3 GB en cuantizacion de 8 bits o 0,15-0,2 GB en 4 bits, estimaciones teoricas no verificadas con el modelo.
- GPU recomendadas: no hay requisitos documentados; por tamano cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090), en GPUs de datacenter (A100, H100) y en CPU.
- Compatibilidad con GPU consumer: si, cabe practicamente en cualquier GPU con mas de 1 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: al estar en formato `transformers`, es compatible con vLLM, TGI y pipelines de Hugging Face; no se confirma formato GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| seedling-124m-llama-deep-seed2012 | 124M | no disponible | MIT | Entrenamiento en curso, sin benchmarks |
| GPT-2 (small) | 124M | 1.024 tokens | MIT | Referencia clasica de 124M, ingles |
| OPT-125M | 125M | 2.048 tokens | Apache 2.0 | Modelo pequeno de Meta con documentacion completa |
| Pythia-160M | 160M | 2.048 tokens | Apache 2.0 | Suite academica reproducible con checkpoints intermedios |

La comparativa se basa en tamano y categoria; no existen datos de rendimiento del modelo Seedling que permitan comparaciones cuantitativas.

## Limitaciones y advertencias

- Entrenamiento en curso: la model card advierte explicitamente de que el modelo puede ser un checkpoint intermedio y no una version final; no debe usarse en produccion sin validacion.
- Sesgos conocidos: no documentados; al ser un modelo solo en ingles entrenado sin informacion sobre la composicion del dataset, existe riesgo de sesgos de genero, raza y otros no cuantificados.
- Riesgo de alucinacion: alto por tamano reducido y ausencia de evaluaciones; no se recomienda para tareas factuales criticas.
- Limitaciones de idioma y contexto: solo ingles; contexto desconocido, por lo que no conviene asumir ventanas largas.
- Restricciones de licencia: MIT permite uso comercial con atribucion, sin restricciones adicionales conocidas; conviene revisar el archivo de licencia del repositorio.
- Caveat de produccion: el tamano del repositorio es de 11 GB frente a los ~0,5 GB de pesos esperados para 124M de parametros, lo que sugiere la presencia de multiples checkpoints, estados de optimizador o artefactos de entrenamiento; al descargar el modelo deben filtrarse los archivos relevantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2012
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos, demos) asociados al modelo.
