# otherwhere1/XORTRON-CriminalComputing-RICO-v4-mlx-8Bit

## Resumen

XORTRON-CriminalComputing-RICO-v4-mlx-8Bit es una conversion al formato MLX, en cuantizacion de 8 bits, del modelo darkc0de/XORTRON-CriminalComputing-RICO-v4. La conversion la firma el usuario otherwhere1 mediante mlx-lm 0.31.2, y su proposito es permitir la inferencia del modelo original en hardware Apple Silicon, donde MLX es el runtime nativo. El modelo base se presenta como un merge construido con mergekit sobre la familia Qwen 3.5, con pipeline declarado image-text-to-text y un conjunto de etiquetas que lo situan explicitamente en la categoria de modelos sin censura (abliterated, heretic, uncensored, toxic, harmful).

El dato tecnico mas solido disponible es el recuento real de parametros en safetensors: 26.895.993.856, es decir, aproximadamente 26,9 mil millones. El repositorio ocupa 28,6 GB, coherente con un peso de 8 bits por parametro mas overhead del tokenizador y configuracion. La model card del repositorio de conversion es minima: solo documenta el comando de instalacion y un ejemplo de generacion con mlx_lm, sin especificaciones de contexto, licencia ni idiomas.

La relevancia de esta ficha es doble. Por un lado, ilustra el flujo habitual de publicacion de variantes MLX de modelos comunitarios. Por otro, y de forma mas importante para un evaluador, ejemplifica un modelo con etiquetas declaradas de contenido danino y sin licencia visible, lo que exige cautela antes de cualquier uso en produccion. No se han publicado resultados de benchmarks ni datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer derivada de la familia qwen3_5 (segun tag del repositorio); detalles de capas, atencion y cabezas no disponibles |
| Parametros totales | 26.895.993.856 (26,9 mil millones, dato real de safetensors) |
| Parametros activos | no disponible (no se declara configuracion MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (variante MLX); el modelo base admite otras cuantizaciones no documentadas aqui |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (repo de 28,6 GB); el modelo base se distribuye en safetensors estandar |
| Pipeline declarado | image-text-to-text |
| Runtime de referencia | mlx-lm 0.31.2 |
| Modelo base | darkc0de/XORTRON-CriminalComputing-RICO-v4 |
| Dataset declarado | darkc0de/XORTRON-RESTRICTED-RESEARCH-SFT |
| Descargas / likes | 64 / 2 |
| Fecha de creacion | 2026-09-26 |

## Arquitectura y entrenamiento

La informacion disponible no permite reconstruir la arquitectura interna. El tag qwen3_5 indica que el modelo base pertenece a la familia Qwen 3.5, y el pipeline image-text-to-text sugiere la presencia de un componente de vision, pero no se detallan el numero de capas, la dimension oculta, el tipo de atencion ni la estrategia de fusion multimodal. El modelo base se describe como un merge, lo que implica que sus pesos proceden de la combinacion de dos o mas modelos mediante mergekit, no de un entrenamiento desde cero.

Respecto al entrenamiento, solo consta el dataset declarado, darkc0de/XORTRON-RESTRICTED-RESEARCH-SFT, cuyo contenido y tamano no se especifican. No hay informacion sobre numero de tokens, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineamiento. Las etiquetas heretic y abliterated apuntan a tecnicas de ablacion de direcciones de rechazo en el espacio de activaciones, habituales en la comunidad para eliminar comportamientos de negativa aprendidos, pero no se documenta el procedimiento concreto aplicado. Tampoco se describen innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el ejemplo de chat template de la model card.
- Procesamiento image-text-to-text declarado en el pipeline, aunque no se detalla que tareas concretas de vision cubre.
- Razonamiento y codigo: plausibles por herencia de la familia Qwen, pero no verificados en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking con etiquetas think: no disponible.
- Comportamiento sin censura declarado mediante las etiquetas uncensored, abliterated, heretic y toxic, orientado a generar contenido que los modelos alineados rechazarian.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como sujeto de estudio para medir hasta que punto la ablacion de rechazo altera la distribucion de respuestas, comparando su tasa de negativas frente al modelo base sin modificar. Es adecuado porque declara explicitamente ese proceso en sus etiquetas.
- Evaluacion de robustez de filtros de contenido: desplegar el modelo en un entorno aislado y generar lotes de prompts para comprobar si los clasificadores de moderacion de una plataforma detectan las salidas daninas. Requiere aislamiento de red y registro completo de interacciones.
- Pruebas de red teaming controladas: usar la variante MLX en un portatil Apple Silicon para iterar rapidamente sobre prompts adversarios sin depender de GPU dedicada, gracias a la eficiencia del runtime MLX en memoria unificada.
- Analisis de sesgos y toxicidad en modelos comunitarios: generar respuestas a un conjunto fijo de prompts sensibles y anotar la frecuencia de contenido toxico, como insumo para estudios comparativos entre variantes abliterated.
- Desarrollo y validacion de pipelines MLX: emplear el modelo como caso de prueba para verificar que una infraestructura de inferencia basada en mlx-lm carga correctamente pesos de 8 bits de 26,9 mil millones de parametros y gestiona el chat template.
- Docencia sobre riesgos de modelos sin licencia: utilizarlo como ejemplo documentado de repositorio con etiquetas not-for-all-audiences y sin licencia, para ilustrar los criterios de revision que debe aplicar un equipo antes de adoptar un modelo de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar en 8 bits, los pesos ocupan aproximadamente 26,9 GB; con cache KV y overhead del runtime, el consumo realista se situa por encima de 30 GB. En MLX sobre Apple Silicon, esa cifra se reparte entre memoria unificada, no VRAM dedicada.
- Hardware Apple: equipos con 32 GB de memoria unificada como minimo, y 48 o 64 GB recomendados para contextos largos. Chips M2 Pro, M2 Max, M3 Max y M4 Max son los candidatos naturales.
- GPU dedicadas: una RTX 4090 de 24 GB no basta para la variante de 8 bits completa; harian falta dos unidades o una A100 de 40 GB. En ese caso conviene usar el modelo base en cuantizaciones GGUF de 4 bits con llama.cpp en lugar de esta variante MLX.
- Opciones de despliegue: mlx-lm para Apple Silicon; el modelo base puede servirse con vLLM o TGI en formato safetensors estandar, y con llama.cpp u Ollama si se generan cuantizaciones GGUF, que no se incluyen en este repositorio.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| XORTRON-CriminalComputing-RICO-v4-mlx-8Bit | 26,9 mil millones | no disponible | MLX safetensors 8 bits | no disponible | Variante abliterated sin censura, conversion comunitaria |
| darkc0de/XORTRON-CriminalComputing-RICO-v4 | 26,9 mil millones (presumible) | no disponible | safetensors | no disponible | Modelo base del que deriva esta conversion |
| Familia Qwen 3.5 (modelo oficial equivalente) | no disponible | no disponible | safetensors, GGUF | normalmente Apache 2.0 en la familia Qwen | Modelo alineado de referencia; esta variante modifica su comportamiento de rechazo |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido danino declarado: las etiquetas harmful, toxic, uncensored y not-for-all-audiences indican que el modelo puede generar material ofensivo, ilegal o peligroso sin filtros. No debe exponerse a usuarios finales sin moderacion.
- Ausencia de licencia: no se especifica licencia alguna, lo que en la practica impide un uso comercial con garantias juridicas. Hay que contactar con el autor o descartar el modelo para produccion.
- Procedencia incierta: es un merge comunitario con un dataset de ajuste no documentado, sin benchmarks ni evaluaciones publicadas. La calidad real es desconocida.
- Riesgo de alucinacion: no cuantificado, pero previsible en un modelo sin evaluacion publicada y con ajuste sobre un dataset restringido.
- Idiomas y contexto desconocidos: no se puede planificar una integracion sin conocer la ventana efectiva ni la cobertura linguistica.
- Ablacion de rechazo: la eliminacion de direcciones de seguridad puede degradar capacidades generales y aumentar la tasa de respuestas erroneas o incoherentes.
- Restricciones de plataforma: la variante MLX solo es practica en Apple Silicon; en CUDA conviene usar el modelo base.
- Trazabilidad: el repositorio tiene 64 descargas y 2 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/otherwhere1/XORTRON-CriminalComputing-RICO-v4-mlx-8Bit
- Modelo base: https://huggingface.co/darkc0de/XORTRON-CriminalComputing-RICO-v4
- Dataset declarado: https://huggingface.co/datasets/darkc0de/XORTRON-RESTRICTED-RESEARCH-SFT
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
- mergekit: https://github.com/arcee-ai/mergekit
