# Uddipan242/verbatim-sum-v2-multi

## Resumen

Verbatim-Sum v2 Multi es un modelo de resumen extractivo multilingue disenado para ejecutarse en dispositivo (movil, navegador y servidores ligeros). Lo desarrolla el autor independiente Uddipan242 y se distribuye en formato ONNX con licencia Apache 2.0. Su propuesta central es un resumen extractivo con "zero hallucination": todas las frases de salida son literales del texto fuente, lo que elimina el riesgo de alucinacion a cambio de no reformular.

El modelo parte de `jhu-clsp/mmBERT-small` como backbone y se exporta en dos variantes cuantizadas: una de 4 bits (23,59 MB) orientada a moviles y WebGPU, y otra INT8 (33,81 MB) para CPU de escritorio y servidor. Cubre 20 idiomas supervisados (incluido hinglish) y, gracias al vocabulario multilingue de 256.000 tokens de mmBERT, mantiene cobertura zero-shot en mas de 1.800 idiomas. Su contexto nativo es de 1.024+ tokens en una sola pasada, con puntuacion cruzada entre ventanas para documentos mas largos.

Es relevante ahora porque propone una alternativa de bajo coste computacional (latencia p50 de ~30 ms en CPU) para resumen en produccion donde la fidelidad literal importa mas que la fluidez generativa, y porque su empaquetado ONNX permite despliegue directo en navegador y dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small) con doble cabeza de puntuacion (salience + readability) y busqueda por haces desacoplada |
| Parametros totales | no disponible (derivado de mmBERT-small; el repo pesa 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024+ tokens en una pasada; puntuacion cruzada entre ventanas para documentos mas largos |
| Tipos de cuantizacion | 4-bit (MatMulNBits + embeddings INT8 factorizados por SVD) e INT8 |
| Idiomas soportados | 20 supervisados: ar, bn, de, en, es, fr, gu, hi, hinglish, id, ja, ko, mr, pt, ru, ta, te, tr, ur, zh; cobertura zero-shot en 1.800+ idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (q4: 23,59 MB; int8: 33,81 MB) + tokenizer.json (BPE podado) |

## Arquitectura y entrenamiento

El modelo es un encoder multilingue derivado de `jhu-clsp/mmBERT-small` con dos cabezas de prediccion: una de relevancia (salience) y otra de legibilidad (readability), que puntuan frases candidatas para seleccionar un subconjunto extractivo. La seleccion final se realiza mediante busqueda por haces desacoplada que admite tres estilos de salida: parrafo "easy", "bullets" y "concise". Para documentos que exceden la ventana, se aplica puntuacion cruzada entre ventanas anclada al inicio del texto.

El entrenamiento se realizo sobre 51.043 documentos y combina oraculos multilingues de ROUGE, destilacion de saliencia de un profesor, perdidas de ranking ListNet y de margen por pares, y supresion de negativos duros de boilerplate. El tokenizador es un BPE podado sin perdida que cubre los 20+ idiomas con una tasa de `<unk>` del 0%. El modelo tambien soporta resumen multi-documento (`summarize_multi`) con deduplicacion entre documentos.

## Capacidades

- Resumen extractivo multilingue con fidelidad literal: cada frase de salida proviene del texto fuente (tasa de alucinacion reportada del 0,0%).
- Tres estilos de salida: parrafo "easy", lista de vinetas ("bullets") y "concise".
- Resumen multi-documento con deduplicacion entre fuentes.
- Contexto nativo de 1.024+ tokens y manejo de documentos mas largos mediante puntuacion cruzada entre ventanas.
- Rechazo de boilerplate (cabeceras, pies, avisos legales) con tasa reportada del 100,0%.
- Cobertura de 20 idiomas supervisados, incluido hinglish, y generalizacion zero-shot a 1.800+ idiomas.
- Ejecucion en dispositivo: CPU movil, WebGPU/WASM en navegador y servidores ligeros.
- No soporta generacion libre, tool calling, agentes ni multimodalidad: es un modelo puramente extractivo y de seleccion de frases.

## Casos de uso

- Resumen en el navegador sin servidor: al ejecutarse via ONNX/WebGPU/WASM, puede integrarse en extensiones o aplicaciones web para resumir articulos o correos localmente, sin enviar el texto a un backend y con latencia p50 de ~30 ms en CPU.
- Procesamiento en movil de noticias y boletines RSS: el tag "rss" y el tamano de 23,59 MB (q4) permiten resumir feeds dentro de una app movil con memoria limitada y sin conexion.
- Atencion al cliente con resumen de hilos: dado su caracter extractivo, puede condensar conversaciones multi-turno o tickets largos en bullets sin riesgo de inventar datos, algo critico en contextos regulados.
- Cumplimiento y revision documental: al garantizar que cada frase es literal del original, es adecuado para resumir contratos, informes o normativa donde la trazabilidad textual es un requisito.
- Agregacion de noticias multi-fuente: `summarize_multi` con deduplicacion permite combinar varios articulos sobre un mismo evento en un resumen unico sin repetir informacion.
- Resumen multilingue en pipelines de datos: con 20 idiomas supervisados y tokenizador sin `<unk>`, puede usarse como paso de preprocesado para condensar corpus en ingles, hindi, arabe, chino, etc., antes de indexar o entrenar.
- Modo offline en entornos con recursos restringidos: la variante INT8 (33,81 MB) cabe en CPU de servidor ligero y permite desplegar resumen sin GPU en entornos edge o air-gapped.

## Benchmarks y rendimiento

Resultados reportados en el conjunto de test multilingue no visto (51.043 documentos de entrenamiento):

| Metrica | Valor |
|---|---|
| ROUGE-1 global | 33,36 (baseline Lead: 31,94; mejora +1,43) |
| ROUGE-2 global | 12,89 |
| Rechazo de boilerplate | 100,0% |
| Tasa de alucinacion | 0,0% |
| Latencia p50 CPU (q4) | 32,63 ms |
| Latencia p50 CPU (int8) | 29,98 ms |

Desglose por idioma (ROUGE-1 del modelo frente a baseline Lead):

| Idioma | Docs test | Lead R1 | Modelo R1 | Mejora R1 | R2 |
|---|---:|---:|---:|---:|---:|
| ar | 100 | 14,06 | 14,49 | +0,43 | 2,76 |
| bn | 69 | 51,69 | 52,14 | +0,45 | 18,36 |
| de | 79 | 31,81 | 33,30 | +1,49 | 22,94 |
| en | 664 | 32,01 | 35,30 | +3,29 | 17,30 |
| es | 100 | 21,14 | 21,96 | +0,82 | 3,46 |
| fr | 100 | 25,06 | 23,92 | -1,13 | 6,55 |
| gu | 50 | 45,46 | 45,87 | +0,42 | 12,21 |
| hi | 120 | 51,02 | 52,22 | +1,21 | 16,32 |
| hinglish | 80 | 25,04 | 24,90 | -0,15 | 5,13 |
| id | 80 | 22,55 | 22,79 | +0,24 | 7,23 |
| ja | 79 | 37,94 | 38,80 | +0,86 | 17,14 |
| ko | 60 | 33,01 | 34,91 | +1,90 | 12,17 |
| mr | 60 | 51,25 | 49,57 | -1,68 | 15,59 |
| pt | 80 | 18,56 | 20,36 | +1,80 | 2,86 |
| ru | 80 | 14,20 | 15,43 | +1,23 | 2,73 |
| ta | 59 | 54,01 | 55,11 | +1,10 | 21,42 |
| te | 58 | 54,10 | 52,90 | -1,20 | 17,87 |
| tr | 60 | 14,16 | 15,71 | +1,54 | 4,72 |
| ur | 4 | 23,89 | 20,23 | -3,66 | 4,60 |
| zh | 79 | 29,37 | 29,66 | +0,29 | 13,97 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta disenado para CPU (variantes de 23,59 MB y 33,81 MB).
- GPU recomendadas: no aplica; opcionalmente WebGPU en navegador para aceleracion.
- Cabe en cualquier GPU consumer, movil o incluso en memoria de un telefono de gama media.
- Opciones de despliegue: ONNX Runtime (CPU, WebGPU, WASM); el paquete incluye runtime Python (`extractive_summarizer_v2.VerbatimSumV2`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 32,63 ms (q4) y 29,98 ms (int8) en CPU, segun el autor. Throughput no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de resumen extractivo de referencia en la informacion disponible. Como referencia interna del propio autor, la version anterior `Uddipan242/verbatim-sum-24m` cubria menos idiomas y no incluia la doble cabeza de legibilidad ni el resumen multi-documento. Frente a baselines extractivos triviales (Lead, es decir, tomar las primeras frases), el modelo mejora en la mayoria de idiomas, aunque pierde en frances, marathi, telugu, urdu y hinglish.

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| Verbatim-Sum v2 Multi | no disponible | 1.024+ tokens | 20 supervisados + zero-shot | Apache 2.0 |
| Verbatim-Sum 24m (autor) | no disponible | no disponible | menor cobertura | Apache 2.0 |
| Baseline Lead | no aplica | no aplica | independiente del idioma | no aplica |

## Limitaciones y advertencias

- Al ser extractivo, no reformula ni parafrasea: la calidad depende de que las frases del original sean ya claras y bien redactadas.
- En algunos idiomas el modelo rinde por debajo del baseline trivial Lead (frances -1,13, marathi -1,68, telugu -1,20, urdu -3,66, hinglish -0,15 en ROUGE-1), por lo que conviene validar por idioma antes de desplegar.
- La cobertura de urdu en el test es muy baja (4 documentos), lo que hace sus metricas poco fiables.
- El contexto nativo es de 1.024+ tokens; documentos largos dependen de la puntuacion cruzada entre ventanas, cuyo comportamiento no esta cuantificado en la informacion disponible.
- No se han publicado evaluaciones de sesgos ni de robustez frente a texto adversarial.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo deriva de `jhu-clsp/mmBERT-small`, cuyas condiciones deben verificarse por separado.
- No apto para tareas generativas, agentes, tool calling ni resumen abstractivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Uddipan242/verbatim-sum-v2-multi
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Version anterior del autor: https://huggingface.co/Uddipan242/verbatim-sum-24m
