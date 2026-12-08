# Sankar-2910/genz-translator-v3

## Resumen
GenZ Translator v3 es un modelo de lenguaje compacto de 29,65 millones de parametros, desarrollado por el usuario independiente Sankar-2910, especializado en una unica tarea: traducir jerga y abreviaturas de la generacion Z (slang de internet en ingles) a ingles estandar claro y natural. Se trata de un transformer decoder-only de estilo Llama, con 7 capas, tamano oculto de 448 y una longitud de contexto muy reducida de 384 tokens, pensado para inferencia local en dispositivos con recursos limitados.

El modelo no pretende ser un asistente generalista: su model card lo describe explicitamente como un traductor especializado, no como un modelo conversacional. Su interes practico reside en su huella minima (repo de 0,1 GB, ~30 M de parametros) y su baja latencia, que el autor situa por debajo de 50 ms en un movil con 4 GB de RAM en la demo de la version v2. Esto lo hace adecuado para preprocesar mensajes informales en pipelines de moderacion, analitica social o interfaces de usuario.

La version v3 se publica bajo licencia Apache 2.0 y formato safetensors, con un tokenizer BPE a nivel de byte personalizado y un vocabulario de 8.000 tokens. La model card disponible documenta principalmente los cambios de la v2 (etapa de fine-tuning adicional), por lo que los datos especificos de la v3 no estan detallados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun model card); no disponibles en metadatos del repo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 7 |
| Tamano oculto | 448 |
| Cabezas de atencion | 7 |
| Cabezas KV | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 |
| Tokenizer | BPE a nivel de byte personalizado |
| Tarea prevista | traduccion de jerga en un solo turno |
| Framework | PyTorch / Transformers |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only de estilo Llama, con 7 capas, 448 dimensiones ocultas, 7 cabezas de atencion y 7 cabezas KV (atencion multi-cabeza clasica, sin GQA), y un tamano intermedio de 1.792. Usa embeddings de entrada y pesos de la cabeza de salida separados (`tie_word_embeddings=False`) y un tokenizer BPE a nivel de byte propio con 8.000 tokens. La ventana de contexto es de solo 384 tokens, coherente con su tarea de traduccion de mensajes cortos.

El entrenamiento parte de un fine-tuning sobre el dataset `Sankar-2910/genz-to-english`. La model card documenta una etapa de fine-tuning continuado introducida en la v2, orientada a mejorar abreviaturas comunes (WYD, tbh, omw, ty, np) y preguntas sobre el significado de expresiones. En esa etapa, la perdida de validacion combinada bajo de 0,9301 a 0,3704 en el checkpoint seleccionado, aunque el conjunto de validacion curado contenia solo 82 ejemplos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades
- Traduccion de abreviaturas de internet en ingles (WYD, tbh, omw, ty, np, entre otras) a ingles estandar.
- Reescritura de mensajes informales y captions cortos de redes sociales a un registro conversacional claro.
- Respuesta a preguntas sobre el significado de expresiones de jerga.
- Preservacion del significado, la emocion y la actitud del mensaje original segun la model card.
- Generacion de texto en un solo turno; no esta disenado para conversacion multi-turno.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidades multilingues: no disponibles; el modelo se declara en ingles.
- No dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso
- Moderacion y normalizacion de contenido en redes sociales: el modelo traduce mensajes con jerga a ingles estandar antes de pasarlos a un clasificador de toxicidad o sentimiento, lo que reduce falsos negativos por vocabulario informal.
- Analitica de opinion en plataformas sociales: preprocesar comentarios y captions de la generacion Z para que los sistemas de analisis lexico posteriores trabajen sobre texto normalizado.
- Atencion al cliente en canales informales: interpretar mensajes de usuarios escritos con abreviaturas y slang para enrutarlos o resumirlos al operador, gracias a su baja latencia (unos 4-5 ms por prompt en lotes de 32 segun la evaluacion del autor).
- Aplicaciones moviles embebidas: al ocupar ~30 M de parametros y 0,1 GB en safetensors, puede ejecutarse en telefonos con 4 GB de RAM, como demuestra la demo de la v2, para funciones de accesibilidad o ayuda a la comprension de mensajes.
- Herramientas educativas o de accesibilidad linguistica: explicar a padres, docentes o hablantes no nativos el significado de expresiones de jerga actual.
- Investigacion sobre modelos compactos: servir como banco de pruebas de bajo coste para experimentos de fine-tuning, tokenizers personalizados o destilacion de tareas especificas.
- Preprocesado en pipelines de datos: normalizar grandes volumenes de texto informal antes de alimentar modelos mayores, reduciendo coste computacional.

## Benchmarks y rendimiento
La model card documenta resultados de la v2 (no especificamente de la v3) sobre un benchmark artesanal y sobre un conjunto held-out. Se reproducen a continuacion tal como aparecen en la informacion disponible.

Benchmark artesanal (tasas de aprobacion por categoria, v1 frente a v2):

| Categoria | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82% | 100% |
| Abreviaturas contextuales | 16 | 88% | 94% |
| Preguntas de significado | 11 | 27% | 100% |
| Overflow | 1 | 100% | 100% |
| Parrafos | 5 | 100% | 100% |
| Passthrough | 8 | 75% | 75% |
| Polaridad | 10 | 90% | 90% |
| Preservacion de significado | 7 | 57% | 71% |
| Robustez | 37 | 86% | 92% |
| Slang | 34 | 91% | 88% |
| Total categorias puntuadas | — | 80,2% | 92,4% |

Conjunto held-out:

| Metrica | v1 | este modelo |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Slang residual en la salida | 0,0% | 0,1% |
| Salidas en estilo definicion | 0,1% | 0,0% |
| Latencia, batch 32 | 4,1 ms/prompt | 4,7 ms/prompt |

El autor advierte que el benchmark artesanal mide reglas de evaluacion por categoria y no debe interpretarse como precision universal de traduccion, y que el exact match es estricto y penaliza reformulaciones validas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (~120 MB de pesos) y del orden de decenas de MB en cuantizaciones de 8 o 4 bits; no se publican cifras oficiales de cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobredimensionada; tambien funciona en CPU y en moviles.
- Cabe en GPU consumer: si, en practicamente todas, e incluso en dispositivos de gama baja.
- Opciones de despliegue: Transformers (libreria declarada), text-generation-inference (tag del repo) y endpoints compatibles; llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible, aunque el formato safetensors requeriria conversion para llama.cpp.
- Latencia y throughput: aproximadamente 4,7 ms por prompt con batch de 32 segun la evaluacion del autor; la demo de la v2 reporta menos de 50 ms en un movil con 4 GB de RAM.

## Comparativa con modelos similares
No se dispone de comparativas publicadas con modelos equivalentes de traduccion de slang en la informacion proporcionada. Como referencia de categoria, se puede contrastar con modelos compactos generalistas, aunque la comparacion no es directa:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| GenZ Translator v3 | 29,65 M | 384 | Traduccion de jerga | Apache 2.0 |
| SmolLM2-135M | 135 M | 8.192 | Generacion general | Apache 2.0 |
| Qwen2.5-0.5B | 494 M | 32.768 | Generacion general | Apache 2.0 |

Los datos de los modelos alternativos son de conocimiento general y no provienen de la informacion proporcionada; el rendimiento comparativo en traduccion de jerga no esta disponible.

## Limitaciones y advertencias
- Ventana de contexto de solo 384 tokens: no admite conversaciones largas ni documentos extensos.
- No es un asistente general: no esta disenado para conversacion, codigo, matematicas ni recuperacion de conocimiento.
- Dificultades documentadas con ortografias inusuales, caracteres repetidos, texto mezclado de varios idiomas y URLs.
- No garantiza la preservacion de todos los detalles del texto de entrada.
- El exact match en held-out es bajo (14,5%), lo que indica variabilidad en la formulacion de las salidas.
- La jerga evoluciona rapidamente y el modelo puede fallar con expresiones regionales o de nueva aparicion.
- Riesgo de alucinacion en preguntas de significado fuera de su dominio de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion.
- Los resultados de benchmark proceden mayoritariamente de la v2 y de conjuntos de evaluacion pequenos (algunas categorias con menos de 10 ejemplos), por lo que deben interpretarse con cautela.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en video (v2): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama (arXiv 2302.13971): https://arxiv.org/abs/2302.13971
