# suryatmodulus/Kroko-ASR

## Resumen

Kroko-ASR es un modelo de reconocimiento automático del habla (ASR) publicado en Hugging Face por el usuario suryatmodulus bajo el paraguas del proyecto Kroko, una iniciativa independiente centrada en transcripcion de voz orientada a desarrolladores. El modelo se distribuye como un repositorio de 3,0 GB y esta etiquetado para el pipeline `automatic-speech-recognition`, con soporte declarado para cinco idiomas: ingles, frances, aleman, espanol y portugues.

Segun la model card del autor, Kroko emplea modelos de arquitectura Zipformer optimizados para baja latencia y despliegue ligero, construidos sobre el motor Sherpa-ONNX (proyecto del que el autor declara no ser afiliado). La estrategia del proyecto es dual: modelos comunitarios con licencia CC-BY-SA y modelos comerciales/OEM de mayor precision, aunque la ficha del repositorio concreto presenta incoherencias en el campo de licencia (aparece como `other` con nombre `test`).

La relevancia de este modelo radica en su enfoque de despliegue en entornos con recursos limitados: Android nativo via ONNX Runtime, navegador mediante WASM y streaming por WebSockets. No obstante, la informacion disponible es escasa y parcialmente contradictoria, por lo que muchos parametros tecnicos deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (segun model card), sobre Sherpa-ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming ASR) |
| Tipos de cuantizacion | no disponible (despliegue via ONNX Runtime) |
| Idiomas soportados | en, fr, de, es, pt |
| Licencia | declarada como `other` / `test` en el repo; la model card menciona CC-BY-SA para modelos comunitarios y Apache-2.0 para el motor |
| Formato de pesos | no disponible (repo de 3,0 GB; despliegue via ONNX Runtime) |

## Arquitectura y entrenamiento

La model card indica que Kroko utiliza modelos Zipformer optimizados, una arquitectura de encoder basada en conformer con atencion multi-cabeza y capas de convolucion, disenada especificamente para ASR eficiente. El motor subyacente es Sherpa-ONNX, lo que implica que la inferencia se realiza mediante grafos ONNX Runtime, lo que facilita el despliegue en dispositivos moviles y navegadores.

No se proporcionan datos sobre el volumen de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion (RLHF/DPO) ni innovaciones especificas mas alla de la propia arquitectura Zipformer. La informacion sobre el proceso de entrenamiento es, por tanto, no disponible.

## Capacidades

- Transcripcion de voz a texto en cinco idiomas: ingles, frances, aleman, espanol y portugues.
- Reconocimiento en streaming de baja latencia, adecuado para audio en tiempo real via WebSockets.
- Ejecucion nativa en Android mediante ONNX Runtime.
- Ejecucion en navegador mediante WebAssembly (WASM), sin necesidad de servidor.
- Despliegue multiplataforma y soporte para multiples lenguajes de programacion segun la model card.
- Posibilidad de fine-tuning para vocabularios especificos de dominio (segun el autor).
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones moviles: el modelo puede ejecutarse nativamente en Android via ONNX Runtime, permitiendo dictado por voz sin conexion a un servidor.
- Subtitulado en directo en navegador: mediante WASM, se puede integrar en una web para transcribir audio del microfono del usuario sin backend.
- Asistentes de voz embebidos: la baja latencia del Zipformer lo hace adecuado para comandos de voz en dispositivos con recursos limitados.
- Actas y notas de reunion multilingues: con soporte para en, fr, de, es y pt, puede transcribir reuniones en entornos europeos con varios idiomas.
- Atencion al cliente por voz: integracion en sistemas de telefonia o chat de voz para transcribir consultas antes de pasarlas a un agente o a un LLM.
- Investigacion en ASR: al ser un modelo comunitario ligero, sirve como linea base para experimentos de reconocimiento de voz y comparativas con Whisper o Parakeet.
- Prototipado rapido de pipelines de voz: el despliegue via Sherpa-ONNX y los ejemplos del proyecto reducen el trabajo de integracion inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas de `accuracy` y `cer` en los metadatos, pero no incluye valores numericos concretos ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse via ONNX Runtime, el consumo depende del modelo ONNX concreto y del backend (CPU, GPU o NPU).
- GPU recomendadas: no disponible; el enfoque del proyecto es despliegue en CPU, movil y navegador, no en GPU de datacenter.
- Compatibilidad con GPU de consumo: no confirmada; el diseno apunta a ejecucion en CPU y dispositivos moviles.
- Opciones de despliegue: ONNX Runtime (Android), WebAssembly (navegador), Sherpa-ONNX, WebSockets para streaming.
- Latencia y throughput: no disponibles; la model card afirma baja latencia pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kroko-ASR | no disponible | no disponible | 5 | other / test (declarada) | Hugging Face |
| Whisper (OpenAI) | 39M-1,55B segun variante | 30 s de audio | ~99 | MIT | Abierto, ampliamente desplegado |
| Parakeet (NVIDIA) | no disponible en esta ficha | no disponible | mayoritariamente ingles | no disponible | NeMo / Hugging Face |

La comparacion cuantitativa no es posible con los datos disponibles; la model card cita Whisper y Parakeet como referencias de rendimiento pero sin cifras.

## Limitaciones y advertencias

- La licencia del repositorio es ambigua: el campo declara `other` con nombre `test`, mientras la model card habla de CC-BY-SA para modelos comunitarios y Apache-2.0 para el motor. Esto es un riesgo legal para uso comercial.
- El repositorio no tiene descargas ni likes y fue creado y actualizado en la misma fecha (2026-11-30), lo que sugiere un estado muy temprano o no verificado.
- No se documentan sesgos conocidos, pero al ser un modelo multilingue de entrenamiento desconocido, es probable que el rendimiento varie mucho entre idiomas.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede generar texto plausible en segmentos de audio ruidosos o ininteligibles.
- Solo cinco idiomas soportados; no se cubren acentos regionales ni variedades dialectales de forma explicita.
- No se especifican requisitos de hardware, lo que dificulta planificar el despliegue en produccion.
- La model card mezcla informacion del proyecto Kroko con la del modelo concreto; no queda claro que artefacto exacto contiene el repositorio de 3,0 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryatmodulus/Kroko-ASR
- Repositorio principal del proyecto en Hugging Face: https://huggingface.co/Banafo/Kroko-ASR
- Web oficial: https://kroko.ai/
- Demo en navegador (WASM): https://huggingface.co/spaces/Banafo/Kroko-Streaming-ASR-Wasm
- App Android: https://play.google.com/store/apps/details?id=com.krokoasr.demo&hl=en
- Discord: https://discord.gg/JT7wdtnK79
- Reddit: https://www.reddit.com/r/kroko_ai/
- Motor Sherpa-ONNX: https://k2-fsa.github.io/sherpa/
