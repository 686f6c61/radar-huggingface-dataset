# rrchat/Styx-2B-GGUF

## Resumen

Styx-2B-GGUF es la distribucion cuantizada en formato GGUF de Styx-2B, un modelo de lenguaje compacto de aproximadamente 2.500 millones de parametros desarrollado por la organizacion rrchat dentro de su linea RR-Gen2. Se trata de un ajuste fino del modelo base openbmb/MiniCPM5-2B, orientado a generar respuestas directas y concisas en ingles y ruso, priorizando la latencia baja sobre la puntuacion bruta en benchmarks.

El modelo esta disenado para escenarios de inferencia en el borde (edge) y local: enrutadores de peticiones, agentes ligeros con soporte de tool calling y function calling, y asistentes interactivos donde el tiempo de respuesta y el consumo de VRAM son criticos. Su principal propuesta de valor es la velocidad: segun la model card, Styx-2B completa evaluaciones entre 1,5 y 3 veces mas rapido que su modelo base en hardware identico (RTX 3060 12GB, cuantizacion Q5_K_M).

La distribucion incluye tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) compatibles con llama.cpp y llama-server, lo que facilita su despliegue en equipos de consumo y entornos sin GPU dedicada de gran capacidad. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM5-2B; detalles internos no disponibles) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (valor usado en la configuracion de referencia con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Styx-2B es un ajuste fino de openbmb/MiniCPM5-2B, un modelo transformer de aproximadamente 2,5B de parametros. La model card no detalla la arquitectura interna especifica (numero de capas, dimensiones de atencion, tipo de atencion) ni la composicion del dataset de entrenamiento o el numero de tokens utilizados en el ajuste.

La innovacion principal declarada por el autor no es arquitectonica sino de comportamiento: el modelo fue ajustado para responder de forma directa y concisa, sin cadenas de razonamiento extensas. Segun la model card, incluso con el modo de pensamiento desactivado (`enable_thinking=False`), los modelos base siguen emitiendo derivaciones paso a paso y alcanzan con frecuencia los limites de longitud de salida, mientras que Styx-2B responde de inmediato. Esta caracteristica reduce la latencia de extremo a extremo a costa de puntuaciones inferiores en benchmarks de razonamiento complejo. El autor menciona que una variante RR-Gen2-Thinking esta en desarrollo para cargas donde prima la precision sobre la latencia.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Respuestas directas y concisas con baja latencia (sin cadenas de razonamiento largas por defecto).
- Soporte de tool calling y function calling, segun las etiquetas del modelo.
- Soporte de agentes ligeros y protocolo MCP (Model Context Protocol), segun la model card.
- Uso como enrutador de peticiones (router) en pipelines de inferencia.
- Generacion de codigo basica (etiqueta `code`; sin datos de rendimiento especificos en la informacion disponible).
- Seguimiento de instrucciones y comportamiento conversacional.
- Capacidad bilingue ingles-ruso.
- Sin capacidades de vision, audio ni modo de razonamiento explicito en esta version.

## Casos de uso

- Enrutador de peticiones en produccion: Styx-2B puede clasificar y dirigir consultas entrantes hacia modelos mayores en un pipeline multi-modelo, aprovechando su baja latencia y su tamano reducido para mantener el coste del enrutamiento minimo.
- Agentes locales con tool calling: integrado mediante llama-server, el modelo puede gestionar llamadas a funciones y protocolos MCP en entornos de escritorio o dispositivos con recursos limitados, donde no es viable desplegar un modelo de mayor tamano.
- Asistentes interactivos de baja latencia: para aplicaciones conversacionales donde el tiempo de primera respuesta es critico, el ajuste para respuestas directas evita derivaciones largas y reduce el tiempo de finalizacion de la generacion.
- Atencion al cliente automatizada en ruso e ingles: el soporte bilingue permite gestionar conversaciones multi-turno en ambos idiomas con una ventana de contexto de 16.384 tokens.
- Clasificacion y extraccion de informacion en el borde: tareas de etiquetado, resumen corto o extraccion estructurada ejecutables en CPU o en GPU de consumo con cuantizacion Q4_K_M (1,45 GiB).
- Prototipado y evaluacion local: gracias a las cuantizaciones GGUF y a la compatibilidad con llama.cpp, es adecuado para pruebas de concepto en portatiles o equipos sin GPU dedicada.
- Generacion de codigo asistida en entornos ligeros: para autocompletado o sugerencias cortas donde no se requiere razonamiento profundo.

## Benchmarks y rendimiento

La model card no presenta puntuaciones absolutas de benchmarks en texto (las cifras aparecen en una imagen, `RR_GEN2_BENCHMARKS.jpg`, no transcrita en la informacion disponible). Los datos de rendimiento disponibles son comparativas de tiempo de evaluacion frente al modelo base MiniCPM5-2B en RTX 3060 12GB, Q5_K_M, KV-cache Q8_0, contexto 16.384, `enable_thinking=False` y `temp=0.2`:

| Metrica | Styx-2B | MiniCPM5-2B | Mejora |
|---|---|---|---|
| Tiempo total de evaluacion | 28,5 min (129,9 tok/s) | 90,3 min | 3,2x mas rapido |
| GPQA Diamond | 2,3 min | 25,0 min | 11,1x mas rapido |
| LiveCodeBench v6 | 1,9 min | 18,4 min | 9,9x mas rapido |
| MMLU-Redux | 1,1 min | 5,6 min | 4,9x mas rapido |

El autor indica que, en puntuaciones brutas, los modelos RR-Gen2 quedan por detras de sus bases, con la excepcion de Argus-12B en GPQA Diamond (68,33% frente a 65,0%). No se han publicado en la informacion disponible las puntuaciones absolutas de Styx-2B en MMLU, HumanEval, GSM8K u otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-1,8 GB con Q4_K_M, 1,7-2,0 GB con Q5_K_M y 2,5-2,8 GB con Q8_0, mas el espacio de la KV-cache (configurada en Q8_0 en la referencia).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor uso una RTX 3060 12GB como referencia de evaluacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 3050 o superiores; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y llama-server (comando de referencia con `-ngl 99 --jinja -fa on -ctk q8_0 -ctv q8_0 -c 16384`); compatible con el ecosistema GGUF (Ollama y otros runners basados en llama.cpp no se mencionan explicitamente en la informacion disponible).
- Throughput estimado: 129,9 tok/s en RTX 3060 12GB con Q5_K_M y KV-cache Q8_0, segun la model card.
- Latencia: no se proporcionan cifras de latencia por token ni de tiempo hasta el primer token en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Styx-2B-GGUF | ~2,5B | 16.384 | Respuesta directa, baja latencia, en/ru | Apache 2.0 | GGUF en Hugging Face |
| MiniCPM5-2B (base) | ~2,5B | No disponible | Modelo base generalista | No disponible en la informacion | Hugging Face (openbmb) |
| Hydra-9B (RR-Gen2) | 9B | No disponible | Respuesta directa, baja latencia | No disponible en la informacion | Linea RR-Gen2 de rrchat |
| Argus-12B (RR-Gen2) | 12B | No disponible | Respuesta directa, baja latencia | No disponible en la informacion | Linea RR-Gen2 de rrchat |

La comparativa directa mas relevante es frente a MiniCPM5-2B: mismo tamano y misma base, pero Styx-2B prioriza velocidad (3,2x mas rapido en la evaluacion global) a costa de puntuaciones brutas. Hydra-9B y Argus-12B son alternativas de la misma familia para escenarios que requieren mayor capacidad, con un coste de VRAM proporcionalmente mayor.

## Limitaciones y advertencias

- El modelo sacrifica precision en razonamiento complejo a cambio de latencia: el propio autor indica que queda por detras de su base en puntuaciones brutas de benchmarks.
- Riesgo de alucinacion inherente a modelos de 2,5B de parametros; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Soporte limitado a dos idiomas (ingles y ruso); el rendimiento en castellano no esta documentado.
- Ventana de contexto de 16.384 tokens en la configuracion de referencia; no se especifica si el modelo soporta contextos mayores.
- Sin modo de razonamiento explicito en esta version (la variante Thinking esta anunciada pero no disponible).
- No se detallan sesgos conocidos ni datos de composicion del dataset de ajuste en la model card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base MiniCPM5-2B antes de desplegar en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria extensa del rendimiento declarado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rrchat/Styx-2B-GGUF
- Pesos completos (merged): https://huggingface.co/rrchat/Styx-2B
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-2B
- Organizacion: https://huggingface.co/rrchat
