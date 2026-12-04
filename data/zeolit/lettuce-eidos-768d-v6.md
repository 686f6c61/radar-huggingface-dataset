# Zeolit/lettuce-eidos-768d-v6

## Resumen

lettuce-eidos-768d-v6 es un modelo de embeddings multilingue desarrollado por Zeolit, pensado especificamente para la recuperacion de memoria conversacional, el anclaje de resumenes (summary grounding) y la deteccion de near-duplicates en mas de 15 idiomas. Se construye como un student ModernBERT de 16 capas, podado a partir de `jhu-clsp/mmBERT-base` (22 capas), con una tabla de embeddings factorizada por SVD de rango 192 y una cabeza de attention pooling aprendida. Cuenta con aproximadamente 125 millones de parametros y una ventana de contexto de 4.096 tokens.

El modelo se destila de `microsoft/harrier-oss-v1-0.6b` y se entrena conjuntamente en recuperacion multilingue, memoria de roleplay, anclaje de resumenes y deduplicacion semantica. Produce vectores de 768 dimensiones con truncamiento Matryoshka hasta 64 dimensiones, lo que permite ajustar el coste de almacenamiento y latencia segun la tolerancia a perdida de calidad. Su distribucion incluye una version ONNX INT8 W8A32 de solo 125,6 MB, disenada para inferencia en CPU y en dispositivo.

Es relevante ahora porque cubre un nicho concreto: la memoria a largo plazo de asistentes conversacionales y agentes de roleplay, donde se necesita recuperar recuerdos relevantes de un historial largo con latencia baja y sin GPU. La version v6 introduce codificacion asimetrica (prefijo `query: ` solo en consultas), a diferencia de v5, que era simetrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT, 16 capas, 768 hidden, 12 heads, FFN 1152 |
| Parametros totales | ~125M (49,3M vocabulario SVD rango 192, ~75,5M transformer, 0,2M attention pool) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | W8A32 INT8 ONNX (125,6 MB), FP32 ONNX (~500 MB), PyTorch FP32 (~500 MB) |
| Idiomas soportados | ar, de, en, es, fr, hi, it, ja, ko, nl, pl, pt, ru, tr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 y FP32), PyTorch state dict (.pt), tokenizer Fast (tokenizer.json) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder ModernBERT de 16 capas podado desde `jhu-clsp/mmBERT-base` (22 capas). Conserva las capas 0, 1, 3, 4, 6, 7, 8, 10, 11, 13, 14, 15, 17, 18, 20 y 21 del modelo base. La tabla de embeddings del vocabulario (256.000 tokens) se factoriza mediante SVD de rango 192 (`256k × 192` mas `192 × 768`), lo que reduce el peso del vocabulario a 49,3 millones de parametros. El pooling es una attention pooling aprendida con proyeccion `768 → 256 → 1`, seguida de normalizacion L2. La salida es de 768 dimensiones con truncamiento Matryoshka a 512, 384, 256, 128 y 64.

El entrenamiento se realizo en dos etapas. La primera, de alineamiento, duro 20.000 pasos con learning rate 5e-5 y objetivo de destilacion coseno hacia `microsoft/harrier-oss-v1-0.6b` sobre Wikipedia multilingue y corpus generales. La segunda, conjunta, duro 48.000 pasos con learning rate 2e-5 y combino destilacion del teacher, Matryoshka (768→64), recuperacion de roleplay multilingue, anclaje de resumenes y deduplicacion semantica con secuencias de hasta 4.096 tokens. La cuantizacion W8A32 hibrida se introduce porque la cuantizacion dinamica estandar W8A8 degrada las activaciones GeGLU de ModernBERT (paridad coseno de 0,919 segun la model card).

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud semantica y recuperacion (pipeline `sentence-similarity`).
- Recuperacion multilingue en 15 idiomas con codificacion asimetrica (prefijo `query: ` en consultas, sin prefijo en documentos).
- Memoria conversacional: recuperacion de turnos de chat, eventos de roleplay, resumenes y notas.
- Anclaje de resumenes (summary grounding): verificacion de que un resumen se apoya en las fuentes originales.
- Deduplicacion semantica y deteccion de near-duplicates.
- Truncamiento Matryoshka a 512, 384, 256, 128 y 64 dimensiones para ajustar coste y calidad.
- Inferencia en CPU y en dispositivo mediante ONNX Runtime, con pooling y normalizacion L2 fusionados en el grafo.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento: es exclusivamente un encoder de embeddings.

## Casos de uso

- Memoria a largo plazo en asistentes conversacionales: el modelo indexa turnos de chat y recupera los mas relevantes para la consulta actual. Sus 4.096 tokens de contexto permiten codificar bloques de conversacion completos sin trocear en exceso, y la version INT8 de 125,6 MB permite ejecutarlo en el propio dispositivo del usuario.
- Sistemas de roleplay con continuidad narrativa: se almacenan eventos, localizaciones y objetos mencionados en la partida y se recuperan cuando el usuario pregunta por ellos, como en el ejemplo de la model card sobre donde se escondio la espada.
- Anclaje de resumenes en pipelines de documentacion: dado un resumen generado, se recuperan los fragmentos fuente y se verifica la similitud para detectar afirmaciones no respaldadas.
- Deduplicacion de memorias y notas: antes de insertar un recuerdo nuevo en la base vectorial, se compara con los existentes para evitar entradas redundantes; el truncamiento a 64 dimensiones acelera este filtro previo.
- Busqueda multilingue en bases de conocimiento: al soportar 15 idiomas, permite consultas en espanol contra documentos en ingles o aleman dentro del mismo espacio vectorial.
- Recuperacion en aplicaciones moviles o de escritorio sin GPU: el ONNX INT8 con proveedor CPU permite desplegar busqueda semantica local en portatiles y telefonos.
- Deteccion de near-duplicates en corpus de entrenamiento o catalogos: el modelo compara pares de textos y puntua su similitud coseno para filtrar contenido repetido.

## Benchmarks y rendimiento

La model card referencia dos ficheros de evaluacion (`evaluation/report.json` con la comparacion v5 vs v6 en roleplay, persona, resumen y deduplicacion, y `evaluation/mteb_multilingual_v2.json` con las puntuaciones de 131 tareas de MTEB Multilingual v2), pero no se han incluido los valores numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. El modelo INT8 ONNX ocupa 125,6 MB en disco y su huella en memoria es del orden de cientos de MB durante la inferencia en CPU.
- GPU recomendadas: no necesarias. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede acelerar el proceso, pero el caso de uso declarado es CPU y dispositivo.
- Cabe en cualquier GPU de consumo e incluso en CPU de portatiles y moviles.
- Opciones de despliegue: ONNX Runtime (proveedor CPU recomendado por el autor), con pooling y normalizacion L2 fusionados en el grafo. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos y no aplican a este encoder.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Notas |
|---|---|---|---|---|---|
| lettuce-eidos-768d-v6 | ~125M | 4.096 | 768 (Matryoshka 64-512) | Apache 2.0 | Asimetrico, INT8 ONNX 125,6 MB, enfocado a memoria conversacional |
| lettuce-eidos-768d-v5 | no disponible | no disponible | 768 | Apache 2.0 | Version anterior, simetrica, INT8 de 262 MB |
| jhu-clsp/mmBERT-base | no disponible | no disponible | no disponible | no disponible | Modelo base del que se poda el student |
| microsoft/harrier-oss-v1-0.6b | ~0,6B (por el nombre) | no disponible | no disponible | no disponible | Teacher usado para destilacion |

Los datos de los modelos comparables no estan detallados en la informacion disponible; solo se conocen sus nombres y su relacion con este modelo.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona de forma autonoma y no soporta tool calling ni agentes.
- Codificacion asimetrica obligatoria: omitir el prefijo `query: ` en las consultas o anadirlo a los documentos degrada la calidad de recuperacion respecto a lo esperado.
- Ventana de contexto limitada a 4.096 tokens: conversaciones o documentos mas largos deben trocearse.
- El truncamiento Matryoshka a dimensiones bajas (64, 128) reduce la precision; el autor recomienda renormalizar tras el truncamiento.
- La cuantizacion W8A32 introduce una pequena perdida de paridad respecto a FP32 (la model card menciona 0,919 de coseno para W8A8 estandar, corregido en la version hibrida, pero no se detalla la paridad final de W8A32).
- Riesgo de alucinacion no aplica en sentido estricto al no generar texto, pero si puede producir similitudes espurias en pares de textos con vocabulario compartido pero significado distinto.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre Wikipedia, StackExchange, MIRACL, MrTyDi y corpus de roleplay, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Zeolit/lettuce-eidos-768d-v6
- Version anterior v5: https://huggingface.co/Zeolit/lettuce-eidos-768d-v5
- Producto LettuceAI: https://lettuceai.app
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Teacher de destilacion: `microsoft/harrier-oss-v1-0.6b` (no se proporciona URL directa en la informacion disponible)
