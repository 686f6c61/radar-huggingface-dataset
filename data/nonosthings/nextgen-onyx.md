# nonosthings/NextGen-Onyx

## Resumen

NextGen Onyx es un modelo de lenguaje experimental de 58,3 millones de parametros desarrollado por nonosthings, disenado para ejecutarse en dispositivo (on-device) con capacidades explicitas de razonamiento y "thinking". Se construyo desde cero en PyTorch como parte del proyecto NextGen y se distribuye en formato GGUF F16 listo para llama.cpp y runtimes locales compatibles. Su arquitectura es un transformer personalizado de 12 capas con RMSNorm, RoPE, GQA, SwiGLU y embeddings atados, exportado en el layout `llama` de GGUF.

El modelo destaca por su ventana de contexto de 65.536 tokens, inusualmente grande para su tamano, y por emitir trazas de razonamiento envueltas en etiquetas think antes de la respuesta final. Con solo ~58,3M de parametros y un vocabulario de 8.192 tokens, esta pensado para escenarios de inferencia local con recursos muy limitados, no para tareas de proposito general de alta precision. Su relevancia actual radica en explorar el razonamiento explicito en modelos extremadamente pequenos que caben en cualquier equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado NextGen (RMSNorm, RoPE, GQA, SwiGLU, embeddings atados), exportado en layout `llama` GGUF |
| Parametros totales | 58.343.040 (~58,3M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | F16 GGUF (unico archivo publicado, ~112 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (F16) |

Detalles adicionales de arquitectura: 12 capas, hidden size 640, feed-forward size 1.792, 10 cabezas de query y 2 cabezas KV (GQA), vocabulario de 8.192 tokens con tokenizer byte-level BPE (`gpt2`).

## Arquitectura y entrenamiento

NextGen Onyx es un transformer decoder-only de 12 capas con atencion por grupos de consulta (GQA, 10 cabezas de query y 2 KV), normalizacion RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU y embeddings atados entre entrada y salida. El modelo se entreno desde cero en PyTorch, sin partir de un checkpoint preentrenado, y se exporto al formato GGUF con layout compatible con `llama.cpp`. La version publicada corresponde a "NextGen Onyx v3 64K Step 87100", lo que sugiere un entrenamiento por pasos de 87.100 iteraciones con contexto de 64K.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el entrenamiento para emitir trazas de razonamiento explicitas en etiquetas think antes de la respuesta final, junto con una ventana de contexto de 65.536 tokens para un modelo de este tamano.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat embebida (`<user>`, `<assistant>`, `<end>`).
- Razonamiento explicito mediante trazas envueltas en etiquetas think antes de la respuesta final.
- Razonamiento paso a paso en tareas aritmeticas y logicas simples (el propio autor propone ejemplos como "Solve step by step: what is 17 * 24?").
- Contexto largo de hasta 65.536 tokens, adecuado para conversaciones multi-turno extensas.
- Ejecucion local en dispositivo mediante llama.cpp y runtimes compatibles con GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistente conversacional local en dispositivos con recursos minimos: el modelo (~112 MB en F16) puede ejecutarse en CPU o GPU de gama baja mediante llama.cpp, gestionando conversaciones multi-turno con la plantilla de chat embebida.
- Razonamiento paso a paso en tareas aritmeticas y logicas basicas: las trazas think permiten inspeccionar el proceso de razonamiento en problemas sencillos, util para prototipos educativos o de investigacion sobre cadenas de pensamiento.
- Prototipado de pipelines de razonamiento en investigacion: su tamano reducido y su entrenamiento desde cero lo hacen adecuado como banco de pruebas para estudiar el comportamiento de trazas de razonamiento en modelos pequenos.
- Integracion en aplicaciones de escritorio o moviles sin conexion: el formato GGUF y la baja huella de memoria permiten embeber el modelo en apps locales de generacion de texto en ingles.
- Analisis de documentos largos en ingles: la ventana de 65.536 tokens permite procesar textos extensos, aunque la calidad estara limitada por el tamano del modelo.
- Evaluacion comparativa de modelos pequenos: sirve como referencia experimental frente a su contraparte instantanea NextGen-Barite para estudiar el coste y beneficio del razonamiento explicito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~112 MB en F16 GGUF (el archivo pesa ~112 MB); con cuantizaciones menores no publicadas el consumo seria inferior.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre es suficiente; el modelo esta disenado para ejecucion on-device, por lo que funciona en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en CPU sin aceleracion dedicada.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf nonosthings/NextGen-Onyx:Onyx.gguf -cnv`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NextGen Onyx | ~58,3M | 65.536 | en | No disponible | GGUF F16 |
| NextGen-Barite | No disponible | No disponible | No disponible | No disponible | No disponible |
| SmolLM2-135M | 135M | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

La unica alternativa referenciada por el propio autor es NextGen-Barite, el modelo "instant-reply" del mismo proyecto, del que no se dispone de especificaciones en la informacion proporcionada. No se dispone de datos de rendimiento comparativo con otros modelos pequenos.

## Limitaciones y advertencias

- Modelo experimental de solo 58,3M de parametros: las trazas think y las respuestas finales pueden contener errores factuales o logicos, especialmente en temas complejos o especializados.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La licencia no esta disponible, por lo que no se puede confirmar si se permite el uso comercial.
- No se documentan sesgos conocidos, pero al entrenarse desde cero sin informacion sobre el dataset no es posible evaluar su composicion.
- Riesgo de alucinacion elevado por el tamano reducido del modelo y la ausencia de datos de evaluacion.
- Entrenado desde cero sin checkpoint preentrenado, lo que limita su conocimiento del mundo frente a modelos derivados de bases mayores.
- No se documenta soporte de tool calling ni capacidades de agente, lo que restringe su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/nonosthings/NextGen-Onyx
- Repositorio NextGen: https://github.com/nonosthings/NextGen
- Aplicacion NextGen: https://app.nonosthings.com/nextgen/
- Modelo contraparte NextGen-Barite: https://huggingface.co/nonosthings/NextGen-Barite
