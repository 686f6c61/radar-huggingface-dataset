# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Quality es una cuantizacion de 8 bits del modelo Qwen4-35B-A3B de Qwen, empaquetada por el usuario independiente Youssofal para su uso con MTPLX, un runtime de inferencia para Apple Silicon. El modelo base es un transformer con arquitectura MoE (mezcla de expertos) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, que incorpora una cabeza especulativa MTP (multi-token prediction) nativa, una ventana de contexto de 1.048.576 tokens y un codificador de vision multimodal completo.

El paquete resuelve el problema de ejecutar un modelo de este tamano en hardware Apple Silicon (M3, M4, M5) manteniendo una fidelidad cercana al checkpoint BF16 original. Para ello cuantiza el tronco completo (256 expertos enrutados, expertos compartidos, atencion QSA, proyecciones GDN, embeddings y LM head) a 8 bits afines con grupo de 64, mientras deja intactos en BF16 los pesos de hiperconexion, normas, recurrencia/conv de GDN y la torre de vision completa (333 tensores). La tabla n-gram de 20.000 millones de parametros se distribuye por separado en `ngram-table.safetensors` en 4 bits.

La relevancia actual radica en que es una de las primeras distribuciones publicas que combina decodificacion especulativa MTP nativa, vision BF16 sin tocar y contexto de 1M tokens en un unico paquete optimizado para Mac. Segun el autor, la aceptacion del borrador MTP medida alcanza el 45,3% con el sampler oficial de Qwen y el 56,2% en modo greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion QSA, proyecciones GDN, cabeza MTP especulativa y torre de vision |
| Parametros totales | 35B en el modelo base (10.563.277.203 en el checkpoint safetensors del repo) |
| Parametros activos | ~3B (modelo base 35B-A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 8-bit affine g64 (tronco y cabeza MTP), 4-bit g32 (tabla n-gram), BF16 (vision, normas, GDN, hiperconexiones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (index + `model-vision.safetensors` + `ngram-table.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados mas expertos compartidos, con atencion QSA (Qwen Sparse Attention) y proyecciones GDN. Incorpora una cabeza MTP nativa de aproximadamente 2.000 millones de parametros que actua como borrador especulativo, y una tabla n-gram de 20.000 millones de parametros empaquetada por separado. El codificador de vision consta de 333 tensores en BF16.

El paquete de Youssofal no reentrena el modelo: aplica cuantizacion post-entrenamiento. El tronco completo, la cabeza MTP y el LM head se cuantizan a 8 bits afines con tamano de grupo 64; las normas, hiperconexiones, parametros de recurrencia y convolucion de GDN y la torre de vision se preservan en BF16. La tabla n-gram se cuantiza a 4 bits g32 y se transmite desde SSD o se mantiene residente en GPU en Macs de 64-128 GB o mas. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con contexto de hasta 1M tokens.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`) con torre de vision BF16 completa.
- Decodificacion especulativa MTP nativa: borrador multi-token con aceptacion del 45,3% (sampler oficial) y 56,2% (greedy).
- Razonamiento multi-paso y agentes: los tags incluyen `opencode`, `pi` y `hermes`, lo que sugiere integracion con frameworks de agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Contrato de muestreo oficial de Qwen4: `temperature=1.0, top_p=0.95, top_k=20`.
- Compatibilidad con el runtime MTPLX v3 para macOS en Apple Silicon (M3, M4, M5, MacBook Pro, Mac Studio).

## Casos de uso

- Asistencia de codigo en local: con 1M de contexto y soporte de agentes, el modelo puede cargar repositorios completos y mantener conversaciones de refactorizacion multi-archivo sin salir del Mac.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar libros, informes o bases de codigo completas en una sola pasada, con la tabla n-gram transmitida desde SSD para no agotar la memoria unificada.
- Procesamiento multimodal de imagenes: la torre de vision BF16 intacta permite tareas de descripcion, OCR y respuesta a preguntas sobre imagenes en local, util para privacidad de datos sensibles.
- Desarrollo asistido por agentes: los tags de opencode, pi y hermes indican uso previsto en pipelines de agentes que requieren tool calling y razonamiento multi-paso sobre Apple Silicon.
- Prototipado e investigacion en Mac: investigadores que necesitan un modelo de 35B MoE con contexto largo sin GPU dedicada pueden desplegarlo en un MacBook Pro o Mac Studio con 64 GB o mas de memoria unificada.
- Atencion al cliente o chat interno: el modelo puede gestionar conversaciones multi-turno con contexto largo y baja latencia gracias a la decodificacion especulativa MTP, en despliegues on-premise sobre macOS.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al checkpoint BF16 de referencia (`Qwen/Qwen4-35B-A3B`) medidas sobre 256 posiciones de completado, asi como verificaciones de aceptacion MTP y de vision.

| Metrica | Valor |
|---|---|
| KL media (BF16 vs cuantizado) | 0,01542 |
| KL mediana | 0,00006 |
| Coincidencia top-1 | 97,27% |
| Aceptacion MTP (sampler oficial, T=1.0, top_p=0.95, top_k=20) | 45,3% (425/939) |
| Aceptacion MTP (greedy, T=0.0) | 56,2% (462/822) |
| Verificacion torre de vision | PASS (333/333 tensores BF16) |
| Pesos residentes (sin n-gram en SSD) | 36,69 GiB (34,99 cuerpo + 0,83 vision + 0,87 MTP) |
| Descarga total | 48,64 GiB (incluye 11,92 GiB de tabla n-gram) |

Comparativa interna de los tres packs del autor:

| Pack | Pesos residentes | KL media | KL mediana | Top-1 | Vision |
|---|---:|---:|---:|---:|---|
| Bare Speed | 21,0 GiB (+11,9 PLE) | 0,04495 | 0,00012 | 94,53% | 333/333 BF16 |
| Optimized Speed | 22,9 GiB (+11,9 PLE) | 0,02937 | 0,00013 | 96,48% | 333/333 BF16 |
| Optimized Quality (este) | 36,7 GiB (+11,9 PLE) | 0,01542 | 0,00006 | 97,27% | 333/333 BF16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o mas; 128 GB o mas permite mantener la tabla n-gram residente en GPU con amplio margen para KV cache.
- Pesos residentes: 36,69 GiB (cuerpo 34,99 GiB + vision 0,83 GiB + MTP 0,87 GiB), con la tabla n-gram de 11,92 GiB transmitida desde SSD.
- Hardware objetivo: Apple Silicon M3, M4, M5 y M5 Max, MacBook Pro y Mac Studio. No esta pensado para GPU NVIDIA ni AMD.
- Despliegue: exclusivamente mediante el runtime MTPLX v3 (`pip install -U mtplx` y `mtplx serve --model ...`), o la app de macOS de MTPLX.
- VRAM estimada en GPU dedicada: no aplica; el paquete esta disenado para memoria unificada de Apple Silicon.
- Latencia y throughput: el autor indica que publicara los benchmarks de velocidad finales de MTPLX v3 en el lanzamiento; no hay cifras de tokens por segundo disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Optimized-Quality (este) | 35B MoE (3B activos) | 1M | Apache 2.0 | HF + MTPLX v3 | Cuantizacion 8-bit g64, vision BF16, MTP nativo |
| Qwen4-35B-A3B-MTPLX-Optimized-Speed | 35B MoE (3B activos) | 1M | Apache 2.0 | HF + MTPLX v3 | 4-bit g32 dinamico, menor huella (22,9 GiB), KL 0,02937 |
| Qwen4-35B-A3B-MTPLX-Bare-Speed | 35B MoE (3B activos) | 1M | Apache 2.0 | HF + MTPLX v3 | 4-bit g64, el mas ligero (21,0 GiB), KL 0,04495 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B MoE (3B activos) | 1M | Apache 2.0 | HF | Referencia de calidad, no optimizado para Apple Silicon |

No se dispone de comparativas con modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime MTPLX v3: el paquete no es utilizable con vLLM, llama.cpp, Ollama o TGI; solo funciona con la herramienta propietaria de mtplx.com, cuya version v3 aun no esta publicada en el momento de la ficha.
- Cuantizacion con perdida: aunque la fidelidad es alta (97,27% top-1, KL media 0,01542), no es identica al BF16; tareas sensibles a la precision pueden degradarse.
- La tabla n-gram de 11,92 GiB debe transmitirse desde SSD en Macs con menos de 64 GB, lo que puede anadir latencia en el primer acceso.
- El modelo base puede alucinar y presentar sesgos; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el runtime MTPLX tiene sus propias condiciones que deben revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validacion independiente de las metricas del autor.
- El numero real de parametros en safetensors (10.563.277.203) no coincide con los 35B nominales del modelo base, lo que refleja el empaquetado parcial/cuantizado y debe tenerse en cuenta al planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Bare Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Pack Optimized Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Runtime MTPLX: https://mtplx.com
