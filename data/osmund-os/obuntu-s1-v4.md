# osmund-os/obuntu-s1-v4

## Resumen

OSmund S1 v4 es un modelo pequeno de clasificacion de intenciones y enrutado de comandos desarrollado por osmund-os (antes Obuntu), pensado para funcionar como primera capa de un asistente de voz y escritorio: lee cada peticion hablada o escrita y decide si debe actuar, escribir, responder, describir, fundamentar, pilotar, escalar o detenerse. Deriva de `sentence-transformers/all-MiniLM-L6-v2` (22 M de parametros, Apache-2.0) y anade pooling medio mas cuatro cabezas lineales para predecir ruta, percepcion, job y una de las 761 acciones disponibles.

La version v4 introduce filas de entrenamiento de `intent-kinds` descontaminadas, parafrasis coloquiales sinteticas, distillation con un ensamble de tres semillas como teacher, RLVR analitico en etapa 2 para penalizar `false_act`, `wrong_act` y `unsafe_misroutes`, y un model soup 50/50. El resultado se distribuye como un unico ONNX int8 fusionado de 23,1 MB con `QAttention` y ~1 ms de inferencia en CPU, lo que lo hace viable en dispositivos sin GPU.

Su relevancia actual reside en que demuestra que un modelo de 22 M de parametros, cuantizado agresivamente y con un gate de confianza (p >= 0,5), puede servir como router determinista de acciones en un asistente de produccion con garantias de seguridad verificadas (300/300 coincidencias exactas con AVX-VNNI oculto). No es un modelo generativo: es un clasificador de enrutado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L6-v2) con mean pooling y 4 cabezas lineales |
| Parametros totales | 22 M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico con `QAttention` fusionado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero `s1.int8.onnx`, 23,1 MB) |

## Arquitectura y entrenamiento

El modelo parte del encoder `sentence-transformers/all-MiniLM-L6-v2` (22 M de parametros) y se especializa con cuatro cabezas lineales sobre el embedding pooled: `route` (act, type, answer, describe, ground, pilot, escalate, stop), `perception` (none, atspi, vision), `job` y, cuando la ruta es `act`, una de las 761 acciones OSmund. Los slots se rellenan de forma determinista y el modelo solo actua si la confianza p >= 0,5, la accion es segura y todos los detalles se entendieron.

El entrenamiento de v4 anade respecto a v3.1: 2.993 filas de `intent-kinds` estrictamente descontaminadas, 3.205 parafrasis coloquiales sinteticas con trampas lexicas disjuntas y cadenas multi-paso sin solapamiento sobre 16.874 textos held-out; distillation con etiquetas suaves de un ensamble teacher de 3 semillas; RLVR analitico en etapa 2 con ancla KL que penaliza `false_act`, `wrong_act` y `unsafe_misroutes`; y un model soup 50/50 en el mismo basin. El formato de salida es el mismo ONNX int8 fusionado de 23,1 MB con ~1 ms en CPU, y se verifico 300/300 coincidencias exactas de ruta e intencion con AVX-VNNI oculto (`novnni.so`, diferencia maxima de probabilidad 0,0091).

## Capacidades

- Clasificacion de intencion en 761 acciones OSmund mediante la ruta `act`.
- Enrutado de peticiones a 8 rutas: act, type, answer, describe, ground, pilot, escalate, stop.
- Prediccion de percepcion requerida: none, atspi o vision.
- Relleno determinista de slots sin generacion de texto libre.
- Gate de confianza (p >= 0,5) para evitar acciones erroneas o inseguras.
- Entrada de voz (via transcripcion previa) y de texto.
- Solo ingles.
- No es un modelo generativo: no produce respuestas ni codigo.
- No dispone de tool calling generico ni de razonamiento multi-paso libre; el "razonamiento" se limita a la prediccion de cadena de acciones.

## Casos de uso

- Enrutado de comandos en asistentes de voz de escritorio: recibe la transcripcion y decide si la peticion corresponde a una accion concreta, a una respuesta o a escalado, con ~1 ms de latencia en CPU.
- Automatizacion local sin GPU: al ejecutarse como ONNX int8 de 23,1 MB puede embeberse en un portatil o mini-PC para clasificar ordenes de escritorio (abrir apps, cambiar ajustes) sin conexion.
- Filtro de seguridad previo a la ejecucion de acciones: el gate de confianza y la penalizacion de `false_act`/`wrong_act` evitan que el asistente ejecute acciones cuando la peticion es ambigua.
- Deteccion de intencion para pipelines de atencion al cliente con comandos acotados: permite separar peticiones de accion de consultas informativas antes de delegar en un LLM generativo.
- Router de un sistema multi-agente: clasifica la solicitud en `route` y `perception` para decidir que subsistema (pilot, vision, ground) debe intervenir, reduciendo el coste de invocar modelos mayores.
- Clasificador de intencion sobre conjuntos tipo SLURP, MASSIVE, HWU64 o CLINC150 en investigacion de spoken language understanding, con resultados de referencia publicados en su model card.

## Benchmarks y rendimiento

Datos de evaluacion paresados frente a v3.1 (gate de confianza 0,5):

| Conjunto held-out | n | v3.1 | v4 | Delta |
|---|---:|---:|---:|---:|
| Macro route acc (6 sets) | 12.794 | 90,14% | 91,16% | +1,02 pts (p = 0,0497) |
| OSmund test (route / intent) | 1.001 | 98,90% / 91,71% | 98,50% / 92,98% | -0,40 / +1,27 |
| Everyday phrasing (route / intent) | 70 | 77,14% / 62,50% | 81,43% / 67,50% | +4,29 / +5,00 |
| SLURP test | 2.972 | 90,04% | 91,02% | +0,98 (p = 0,018) |
| MASSIVE held-out | 2.360 | 89,53% | 90,72% | +1,19 (p = 0,011) |
| HWU64 test | 995 | 92,96% | 93,27% | +0,30 |
| CLINC150 test | 5.396 | 92,25% | 92,01% | -0,24 |
| Bad auto-actions (`false_act` + `wrong_act`) | 12.794 | 50 + 64 = 114 | 54 + 49 = 103 | -11 (0 unsafe) |
| `intent-kinds` held-out (kind_acc / open_app misuse) | 1.200 | 22,1% / 1,2% (15) | 44,2% / 0,0% (0) | +22,1 / -15 |
| `voice_test` trampas lexicas y chat (sin `act` falso) | 980 | 51,22% (478 falsos) | 88,47% (113 falsos) | +37,24 (p = 1,6e-102) |

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto es un ONNX int8 de 23,1 MB que corre en CPU.
- GPU recomendadas: no aplica; el modelo esta optimizado para CPU x86 con AVX-VNNI y funciona igual con AVX-VNNI oculto.
- Cabe en cualquier CPU moderna, incluidos portatiles de gama baja y mini-PC.
- Despliegue: ONNX Runtime (formato nativo `s1.int8.onnx`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~1 ms en CPU segun la model card. Throughput exacto no disponible.
- Instalacion: los pesos no estan en git; se descargan con `obuntu-model-fetch s1` o desde el tarball de la release de GitHub (SHA-256 `ee90774d0d6783fa1ea8b1fe37d8a58bb1378e08f9369a60990cb3498a25f659`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| OSmund S1 v4 | 22 M (base MiniLM-L6-v2) | no disponible | 91,16% macro route acc (6 sets) | Apache-2.0 | Router especifico de OSmund, ONNX int8, 23,1 MB |
| sentence-transformers/all-MiniLM-L6-v2 | 22 M | 256 tokens (segun model card publica del base, no confirmado aqui) | no aplica (es encoder de embeddings) | Apache-2.0 | Modelo base; no tiene cabezas de enrutado ni acciones |
| Clasificadores de intencion tipo JointBERT/DIET | ~10-100 M | variable | ~85-95% en SLURP/CLINC | variable | Requieren fine-tuning por dominio; no incluyen las 761 acciones OSmund |

No se dispone de otros modelos directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en castellano ni otros idiomas.
- No es un modelo generativo: no produce respuestas, codigo ni texto libre.
- Depende del sistema OSmund para interpretar las 761 acciones y los slots; fuera de ese ecosistema su salida `act` no tiene destino.
- El gate de confianza p >= 0,5 puede rechazar peticiones validas en dominios poco representados.
- Riesgo de alucinacion de ruta o accion en peticiones ambiguas, mitigado por el RLVR y el gate, pero no eliminado.
- El vocabulario coloquial ha mejorado respecto a v3.1 (67,50% intent en everyday phrasing), pero sigue siendo el punto mas debil.
- Los pesos no estan en el repositorio de Hugging Face; el tamano del repo aparece como 0.0 GB y la descarga requiere el CLI propio o la release de GitHub.
- El nombre del modelo conserva "obuntu" por compatibilidad, aunque el proyecto se llama ahora OSmund; posibles confusiones en busquedas.
- Licencia Apache-2.0 permite uso comercial, pero conviene mantener atribucion y revisar las dependencias del paquete de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/osmund-os/obuntu-s1-v4
- Proyecto OSmund: https://osmund.uk
- Release GitHub: https://github.com/osmund-os/obuntu/releases/tag/model-s1-v4
- Documentacion y codigo de entrenamiento: https://github.com/osmund-os/obuntu-ai/blob/master/docs/models/obuntu-s1.md
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
