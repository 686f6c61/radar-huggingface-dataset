# ukisai/Swift-Qwen3.8-27B-GGUF

## Resumen

Swift-Qwen3.8-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo Swift-Qwen3.8-27B, un derivado de Qwen3.8-27B desarrollado por UkisAI que introduce un adaptador orientado a la eficiencia en el razonamiento. El objetivo del modelo es reducir de forma sustancial el numero de tokens de pensamiento generados sin degradar la precision en tareas de razonamiento, matematicas, codigo e instrucciones. Segun la model card, el adaptador consigue un 58,3 % menos de tokens de pensamiento en mediana y una perdida inferior al 1 % en rendimiento, lo que se traduce en una aceleracion de aproximadamente x1,95 en varias tareas.

El modelo base tiene 27.320.697.856 parametros (unos 27,3 mil millones) y una pipeline declarada de image-text-to-text, lo que indica soporte multimodal de entrada de imagen y texto. Esta publicacion concreta ofrece pesos GGUF con cuantizacion asistida por imatrix para su uso en llama.cpp y entornos compatibles, con un tamano de repositorio de 509,7 GB que agrupa multiples variantes de cuantizacion. Es relevante ahora porque el coste computacional de los modelos de razonamiento con modo pensamiento es uno de los principales cuellos de botella en produccion, y este modelo ataca directamente ese problema manteniendo la precision del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen3.8-27B; transformer con modo de razonamiento) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizacion asistida por imatrix; variantes concretas no detalladas |
| Idiomas soportados | No disponibles (la evaluacion incluye C-Eval, de chino, y benchmarks en ingles) |
| Licencia | swift-open-license-1.0 (licencia propia del autor, con licenciamiento empresarial) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un derivado de Qwen3.8-27B al que se le anade un adaptador Swift que modifica el comportamiento de generacion de tokens de razonamiento. La model card describe el resultado como un derivado "reasoning-efficient": el adaptador reduce la verbosidad del modo pensamiento manteniendo la precision del modelo base. No se detalla en la informacion disponible la arquitectura interna del adaptador, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la eficiencia en tokens de pensamiento: la evaluacion compara el base Qwen3.8-27B en BF16 con el mismo base mas el adaptador Swift, midiendo tanto la puntuacion en benchmarks como el numero medio y mediano de tokens consumidos. La cuantizacion GGUF de esta publicacion utiliza imatrix, una tecnica de calibracion que mejora la calidad de las cuantizaciones de baja precision en llama.cpp.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo pensamiento optimizado en tokens (etiquetas think).
- Razonamiento cientifico y de conocimiento general (evaluado en GPQA-Diamond, MMLU-Pro y C-Eval).
- Matematicas competitivas (evaluado en AIME 2026).
- Seguimiento de instrucciones complejas (evaluado en IFBench).
- Generacion de codigo (la demo de velocidad usa un prompt de LiveCodeBench v6).
- Capacidad multimodal de entrada imagen-texto segun la pipeline declarada (image-text-to-text).
- Compatibilidad con endpoints y con llama.cpp, segun los tags del repositorio.
- Soporte multilingue: no disponible de forma explicita, aunque la evaluacion incluye C-Eval (chino) y benchmarks en ingles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con modo pensamiento, y la reduccion de tokens de razonamiento disminuye coste y latencia por interaccion en comparacion con el base.
- Generacion de codigo en produccion: la demo sobre LiveCodeBench v6 y la aceleracion x1,95 lo hacen adecuado para pipelines de generacion y revision de codigo donde el tiempo de respuesta importa.
- Razonamiento cientifico y tecnico asistido: con un 88,28 % en GPQA-Diamond, puede emplearse en herramientas de apoyo a preguntas de nivel experto en dominios STEM.
- Tutoria matematica: el rendimiento en AIME 2026 (98,67 % en el base) permite usarlo en sistemas de resolucion paso a paso de problemas matematicos con explicaciones mas concisas.
- Agentes con razonamiento multi-paso: la eficiencia en tokens reduce el coste acumulado en cadenas largas de llamadas a herramientas y pasos intermedios.
- Despliegue local o en hardware modesto: al estar en GGUF con cuantizacion imatrix, puede ejecutarse en llama.cpp y en entornos con GPU de consumo, facilitando prototipos y despliegues on-premise.
- Procesamiento de documentos con imagen: la pipeline image-text-to-text permite extraccion y razonamiento sobre contenido visual combinado con texto.

## Benchmarks y rendimiento

La model card compara Qwen3.8-27B BF16 (Base) con el mismo base mas el adaptador Swift. Los datos disponibles en la informacion proporcionada son:

| Benchmark | Base | Swift | Tokens medios Base | Tokens medios Swift | Reduccion media | Reduccion mediana |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 88,38 % | 88,28 % | 15.014 | 8.855 | -41,0 % | -58,3 % |
| MMLU-Pro | 85,47 % | 84,95 % | 2.980 | 1.603 | -46,2 % | -28,3 % |
| C-Eval | 90,00 % | 90,62 % | 1.492 | 804 | -46,1 % | -19,3 % |
| IFBench | 73,53 % | 71,80 % | 8.052 | 4.657 | -42,2 % | -50,5 % |
| AIME 2026 | 98,67 % | no disponible | no disponible | no disponible | no disponible | no disponible |

La tabla de la model card esta truncada en el apartado de matematicas, por lo que los resultados de Swift en AIME 2026 y los benchmarks posteriores no estan disponibles en la informacion proporcionada. La model card afirma una perdida global inferior al 1 % y una aceleracion de x1,95 en varias tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de 27,3 mil millones de parametros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 15-17 GB de VRAM, pero este dato no figura en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el formato GGUF con imatrix esta pensado para llama.cpp y hardware variado.
- Opciones de despliegue: llama.cpp (tag explicito), endpoints compatibles; vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: la model card reporta una aceleracion de x1,95 en varias tareas respecto al base, sin cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-GGUF | 27,3 mil millones | No disponible | GPQA-Diamond 88,28 %; MMLU-Pro 84,95 %; C-Eval 90,62 % | swift-open-license-1.0 | GGUF |
| Qwen3.8-27B (base) | 27,3 mil millones | No disponible | GPQA-Diamond 88,38 %; MMLU-Pro 85,47 %; C-Eval 90,00 % | No disponible | BF16 |
| Otras alternativas de ~27B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos en la informacion proporcionada es frente al modelo base Qwen3.8-27B. No se dispone de datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de razonamiento generativo, mantiene el riesgo habitual.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los idiomas soportados no se detallan, aunque la evaluacion cubre ingles y chino.
- Restricciones de licencia: la licencia swift-open-license-1.0 es una licencia propia con enlace a terminos de licenciamiento empresarial; es necesario revisar los terminos antes de uso comercial.
- Caveats para produccion: la evaluacion del adaptador muestra una ligera perdida en IFBench (73,53 % a 71,80 %) y MMLU-Pro (85,47 % a 84,95 %); la tabla de benchmarks de la model card esta truncada en la informacion disponible, por lo que faltan resultados de matematicas y posteriores. El repositorio ocupa 509,7 GB, lo que implica descargar solo la variante de cuantizacion necesaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ukisai/Swift-Qwen3.8-27B-GGUF
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Licencia y acceso: https://huggingface.co/ukisai/Swift-Qwen3.8-27b#license-and-access
- Apoyo al proyecto: https://buymeacoffee.com/ukisai
