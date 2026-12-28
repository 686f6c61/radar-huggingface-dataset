# reaperdoesntknow/MoA-155M

## Resumen

MoA-155M es un modelo de generacion de texto de 155 millones de parametros publicado por el usuario reaperdoesntknow en Hugging Face, etiquetado como parte de la linea Convergent Intelligence LLC y asociado a la arquitectura o metodologia denominada MoA (Mixture of Agents). El modelo se distribuye con licencia Apache 2.0, esta orientado a un unico idioma (ingles) y se ha entrenado sobre dos datasets publicos: TIGER-Lab/MathInstruct y yahma/alpaca-cleaned, lo que sugiere un enfoque en instrucciones de matematicas y seguimiento general de instrucciones.

Su relevancia practica reside en el tamano reducido (155M de parametros, repositorio de 0,4 GB), que permite ejecutarlo en hardware modesto, incluso en GPU de consumo, y desplegarlo en entornos con restricciones de memoria. Es un modelo de nicho, con 1708 descargas y sin likes, y su model card no aporta informacion tecnica detallada: la mayor parte de los campos aparece con el marcador "[More Information Needed]".

La informacion disponible no permite confirmar la arquitectura exacta, la longitud de contexto, el regimen de entrenamiento ni resultados de evaluacion. Esta ficha documenta lo que el autor y los metadatos del repositorio declaran, marcando explicitamente como "no disponible" todo lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoA (Mixture of Agents), segun etiquetas del repositorio; detalles estructurales no disponibles |
| Parametros totales | 155M (segun el ID del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato habitual en repositorios transformers; no confirmado en la model card) |

## Arquitectura y entrenamiento

El repositorio etiqueta el modelo con los tags "moa" y "convergentintel", dentro de lo que el autor denomina Discrepancy Calculus (DISC), un marco teorico propio descrito como un enfoque de teoria de la medida para controlar la discrepancia entre la salida esperada y la observada. La model card detalla conceptos de ese marco (operador de discrepancia, conjuntos de salto, "ghost imprinting") pero no especifica la arquitectura interna del transformer ni la configuracion de capas, cabezas de atencion o dimensiones ocultas.

Los datos de entrenamiento declarados son TIGER-Lab/MathInstruct y yahma/alpaca-cleaned, dos datasets publicos orientados a instrucciones matematicas y ajuste de instrucciones general, respectivamente. No se publica el numero total de tokens, la composicion exacta del dataset combinado, la existencia de RLHF o DPO, ni los hiperparametros de entrenamiento; la model card deja esos apartados con el marcador "[More Information Needed]".

## Capacidades

- Generacion de texto en ingles en tareas de seguimiento de instrucciones, inferido del pipeline declarado (text-generation) y de los datasets de ajuste.
- Resolucion de problemas matematicos basicos o intermedios, inferido del uso de MathInstruct como dataset de entrenamiento.
- Ejecucion de instrucciones generales de estilo alpaca, inferido del uso de alpaca-cleaned.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata del repositorio.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes de texto en ingles: con 155M de parametros y 0,4 GB de repositorio, el modelo cabe en una GPU de consumo y permite iterar sobre prompts y evaluaciones en local sin infraestructura dedicada.
- Educacion matematica basica: al haberse ajustado sobre MathInstruct, puede emplearse para generar explicaciones paso a paso de ejercicios escolares en ingles, con supervision humana en la revision del resultado.
- Generacion de respuestas de estilo instruccional en aplicaciones de bajo coste: su tamano reduce el coste por token en comparacion con modelos de miles de millones de parametros, adecuado para tareas de baja criticidad.
- Filtrado y clasificacion auxiliar de texto en ingles: puede usarse como primer modelo en pipelines de preprocesamiento o enrutado, por su baja latencia esperada y escaso consumo de memoria.
- Entorno de investigacion y docencia: es un candidato manejable para experimentos sobre tecnicas de entrenamiento o para estudiar el marco DISC descrito en la model card, dado el bajo coste de replicacion.
- Generacion de texto en entornos con hardware limitado o sin GPU: al ser un modelo pequeno, puede ejecutarse en CPU o en equipos portatiles para demos y pruebas de integracion.
- Evaluacion comparativa de metodos de ajuste: su condicion de modelo pequeno ajustado con datasets publicos lo hace util como linea base en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precision de 16 bits (155M parametros x 2 bytes); cifras orientativas calculadas a partir del tamano del modelo, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM, como GTX 1650, RTX 3050 o superiores, es suficiente; tambien cabe en CUDA de centros de datos (A100, H100) aunque no los aproveche.
- Ejecucion en consumer GPU: si, en practicamente cualquier GPU de consumo actual y tambien en CPU.
- Opciones de despliegue: transformers con PyTorch (libreria declarada); otras herramientas como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este modelo (formato de pesos no verificado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-155M (este modelo) | 155M | no disponible | Apache 2.0 | Hugging Face, 1708 descargas | Ajustado con MathInstruct y alpaca-cleaned; solo ingles |
| Modelos de ~125-160M tipo GPT-2 small / distilgpt2 | ~124-160M | 1024 tokens (tipico) | MIT / Apache 2.0 | Hugging Face | No ajustados especificamente a instrucciones; comparativa de referencia generica |
| Modelos pequenos de instrucciones (~135-360M, p. ej. SmolLM-135M) | 135M-360M | 2048+ tokens | Apache 2.0 | Hugging Face | Comparativa de referencia generica; no se han encontrado resultados de benchmarks para MoA-155M que permitan comparar rendimiento |

No se dispone de datos de rendimiento comparativo publicado para este modelo; la comparativa se limita a categoria, tamano y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el entrenamiento con datasets publicos de instrucciones (alpaca-cleaned, MathInstruct) habitualmente arrastra sesgos presentes en esos corpus, pero no hay analisis disponible.
- Riesgo de alucinacion: no evaluado; en un modelo de 155M de parametros el riesgo es elevado incluso en tareas factuales o matematicas, por lo que requiere validacion de salidas.
- Limitacion de idioma: solo ingles segun la metadata; no hay garantia de calidad en castellano u otros idiomas.
- Longitud de contexto: no disponible, lo que dificulta disenar aplicaciones que dependan de ventanas largas.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero los datasets de entrenamiento (MathInstruct, alpaca-cleaned) pueden imponer condiciones adicionales que conviene revisar.
- Caveat de produccion: la model card es la plantilla automatica de Hugging Face sin informacion tecnica; los unicos datos fiables son los metadatos y las etiquetas del repositorio. El modelo no tiene comunidad establecida (0 likes) y su mantenimiento no esta garantizado.
- Advertencia de seguridad: no se documentan filtros de contenido ni evaluacion de uso indebido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Perfil del autor / Convergent Intelligence LLC Research Division: https://huggingface.co/reaperdoesntknow
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Sc (enlace citado en la model card, truncado en la informacion disponible)
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Referencia metodologica citada (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
