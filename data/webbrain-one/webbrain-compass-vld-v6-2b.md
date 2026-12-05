# webbrain-one/webbrain-compass-vld-v6-2b

## Resumen

WebBrain Compass VLD v6 2B es un modelo multimodal de tipo image-text-to-text desarrollado por webbrain-one, pensado como el modelo por defecto de su agente de navegador WebBrain, que se ejecuta localmente en el navegador mediante WebGPU. Se trata de un fine-tuning de `webbrain-one/lfm3-vld-2b-multipass`, derivado a su vez de `LiquidAI/LFM3-VL-2B`, la familia Liquid Foundation Model de Liquid AI. Con 1.918.181.888 parametros (aproximadamente 1,92 mil millones), hereda la arquitectura hibrida de la familia LFM3 y anade capacidades especificas de decision y descripcion visual orientadas a tareas de navegacion.

El modelo resuelve tres roles concretos dentro del agente: preguntas y respuestas de un solo turno o multiturno sobre texto de pagina o capturas, con citas byte-exactas con el formato `[WB-W-XXXXXX]`; descripcion visual estructurada de viewports en seis secciones fijas; y decisiones binarias rapidas mediante un protocolo de verificacion (Verify Protocol) que se evalua con margenes de logits Yes menos No y una sonda lineal sobre el estado oculto final (`decision_hidden`). Su relevancia actual radica en que opera sin tool calls en el navegador, lo que reduce la superficie de ataque y la latencia en comparacion con pipelines que dependen de funciones externas.

El entrenamiento se realizo sobre una mezcla multimodal de 70.717 filas de entrenamiento y 1.631 de validacion, auditada a nivel de licencia en cinco componentes. El modelo se distribuye con exportaciones GGUF, ONNX para WebGPU y un adaptador LoRA, y esta disponible bajo la licencia LFM Open License v1.0 (lfm1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de la familia LFM3 (Liquid Foundation Model), multimodal vision-lenguaje; detalles internos de capas no disponibles |
| Parametros totales | 1.918.181.888 (aprox. 1,92 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, FP16 (vision encoder ONNX), Q8F16 y Q4F16 (ONNX) |
| Idiomas soportados | No disponible (la model card menciona rechazo educado en el idioma del usuario) |
| Licencia | LFM Open License v1.0 (lfm1.0), etiquetada como "other" |
| Formato de pesos | safetensors, GGUF, ONNX, LoRA adapter |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM3-VL-2B` y pasa por un fine-tuning intermedio (`webbrain-one/lfm3-vld-2b-multipass`) antes de llegar a la version Compass VLD v6. La arquitectura es la de la familia LFM3 con capacidad de vision, es decir, un modelo de lenguaje con encoder visual integrado que acepta imagenes y texto como entrada y genera texto. La model card no detalla el numero de capas, la dimension oculta ni el mecanismo de atencion exacto, por lo que esos datos se marcan como no disponibles.

El entrenamiento utilizo una mezcla auditada de 70.717 filas de entrenamiento y 1.631 de validacion, compuesta por cinco bloques: `vision_vl2` (46.879 filas, CC-BY-4.0, con WebSight, ScreenParse, MiniWoB++ y renders web sinteticos), `vision_curated` (5.880 filas, licencias permisivas como Orchard MIT, markov-ai Apache-2.0 y look-before-you-click MIT), `decision_d1` (7.236 filas sinteticas de tareas de decision de navegador), `routing_compass` (6.950 filas con manifest comercial y trazas de WebBrain) y un quinto componente que la informacion disponible trunca. La innovacion tecnica destacable es el Verify Protocol: en lugar de generar una respuesta larga, el modelo puntua una respuesta propuesta comparando los logits de "Yes" y "No", y adicionalmente expone el estado oculto final (`decision_hidden`) para que una sonda lineal entrene la decision. Esto permite decisiones de baja latencia (1,13 s en Q4_K_M y 1,50 s en Q8_0 segun la evaluacion del autor) sin generacion autoregresiva extensa.

## Capacidades

- Generacion de texto y respuesta a preguntas de un solo turno y multiturno sobre texto de pagina, capturas de pantalla y pasajes offline de Wikipedia o Emergency Box.
- Citas byte-exactas con tokens `[WB-W-XXXXXX]` para trazabilidad de la fuente.
- Descripcion visual estructurada de viewports en seis secciones: proposito de la pagina, texto visible, entradas, senales de estado, bloqueadores y desconocidos.
- Decisiones binarias rapidas mediante el Verify Protocol (puntuacion Yes/No por margen de logits) y sonda lineal sobre `decision_hidden`.
- Rechazo educado de peticiones de tipo Act/Dev en el idioma del usuario, manteniendo el rol asignado.
- Operacion sin tool calls dentro del navegador, lo que simplifica el despliegue y reduce dependencias externas.
- Capacidades multilingues: la model card no enumera idiomas, pero el comportamiento de rechazo se adapta al idioma del usuario.
- No se documentan capacidades de audio ni modo thinking explicito.

## Casos de uso

- Asistente de lectura de paginas y PDFs en el navegador: el modelo responde preguntas sobre el contenido visible de una pagina o un PDF, citando fragmentos con tokens `[WB-W-XXXXXX]`, lo que permite al usuario verificar la fuente sin salir del navegador.
- Descripcion accesible de viewports: genera las seis secciones estructuradas (proposito, texto visible, entradas, estado, bloqueadores, desconocidos) para alimentar lectores de pantalla o resumenes de pagina en aplicaciones de accesibilidad.
- Verificacion de respuestas en agentes de navegacion: dado un par pregunta-respuesta propuesto, el modelo puntua si la respuesta es correcta mediante el margen Yes/No, actuando como filtro de calidad antes de ejecutar una accion en la pagina.
- Automatizacion de tareas web repetitivas: en combinacion con el agente WebBrain, el modelo decide el siguiente paso en tareas como rellenar formularios o localizar botones, usando la descripcion visual y la senal de decision para reducir acciones erroneas.
- Asistente offline de consulta: con pasajes de Wikipedia o Emergency Box precargados, el modelo responde preguntas sin conexion, util en entornos con conectividad limitada o en escenarios de emergencia.
- Clasificacion y enrutado de intenciones en el navegador: el modelo distingue entre peticiones de Ask, Act y Dev y rechaza las que no corresponden a su rol, lo que permite enrutar cada solicitud al componente adecuado del agente.
- Evaluacion de calidad de descripciones visuales: el modo de descripcion estructurada se puede usar para comparar capturas de pantalla antes y despues de un cambio de UI y detectar regresiones visuales en pruebas automatizadas.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del autor publicada el 2 de diciembre de 2026, con muestras fijas y respuestas visibles o resultados de tarea. Compass y LFM3-VL-2B se evaluaron en Q8_0 GGUF, y LFM2.5-24B-A2B en Q4_K_M. MiniWoB++ uso ocho tareas con cinco semillas cada una y un limite de salida de 512 tokens. El entrenamiento de Compass incluyo tareas de la misma familia, y la evaluacion uso semillas nuevas.

| Benchmark | Compass VLD v6 2B | LFM3-VL-2B | LFM2.5-24B-A2B |
|---|---:|---:|---:|
| Media de ocho suites de entrada de texto | 34,2 % | 26,7 % | 33,4 % |
| Media de tres suites visuales y de navegador | 68,1 % | 63,5 % | — |
| MiniWoB++ | 45,0 % | 17,5 % | 0,0 % |

El autor senala que Compass quedo a 4,3 puntos porcentuales de Qwen3.6-35B-A3B (38,5 %) en la misma media acotada de ocho suites, y que Qwen3.6 alcanzo con frecuencia el limite de 1.024 tokens. Tambien se publican puertas de evaluacion internas:

| Puerta de evaluacion | Objetivo | Resultado | Estado |
|---|---|---|---|
| Vision Suite Q4_K_M (E1) | >= 44/100 estricto y > 58 (base v5) | 62/100 estricto (rubrica media 0,8930, 0 errores, 1,13 s) | PASS |
| Vision Suite Q8_0 (E1) | Verificacion de referencia | 66/100 estricto (rubrica media 0,8994, 0 errores, 1,50 s) | PASS |
| Validez de seis secciones (E5) | >= 99,0 % | 99,00 % (495/500 casos de validacion VL-2) | PASS |
| d1 final_test Raw Verify (E3) | >= 120/126 verify, 24/24 comp, 0/48 falsos comp, >= 23/24 unknown | 122/126 verify, 24/24 comp, 0/48 falsos comp, 24/24 unknown | PASS |
| Chat en navegador held-out (E4) | Idioma >= 95 %, Act >= 95 %, citas 100 %, 0 fugas | Idioma 95,95 %, Act 100,0 %, citas 100,0 %, fugas 0 | PASS |
| Routing Replay (E2) | Estructurado >= 95/100, laxo > 32/89, 0 hits de longitud | Estructurado 96/100, laxo 33/89, hits de longitud 0 | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 3,8 GB solo para pesos (1,92 mil millones de parametros); en Q8_0, alrededor de 2 GB; en Q4_K_M, en torno a 1,2-1,5 GB, mas el coste del encoder visual y del contexto.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q8_0; para BF16 se recomienda al menos 8 GB. En servidor, A100, H100 o L40S ofrecen margen para lotes mayores y contexto extendido.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, especialmente con Q4_K_M o Q8_0.
- Opciones de despliegue: llama.cpp mediante los GGUF publicados (endpoints `/v1/chat/completions` y `/v1/systemone`), ONNX Runtime Web o WebGPU con los bundles `decoder_q8f16.onnx`, `decoder_q4f16.onnx` y `vision_encoder_fp16.onnx`, y transformers con los pesos safetensors. No se documenta soporte explicito de vLLM, TGI u Ollama en la informacion disponible.
- Latencia: el autor reporta 1,13 s en Q4_K_M y 1,50 s en Q8_0 para la suite de vision, con 0 errores. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebBrain Compass VLD v6 2B | 1,92 mil millones | No disponible | 34,2 % en ocho suites de texto; 68,1 % en tres suites visuales; 45,0 % en MiniWoB++ | LFM Open License v1.0 | Hugging Face, GGUF, ONNX, LoRA |
| LiquidAI LFM3-VL-2B | 2 mil millones (aprox.) | No disponible | 26,7 % en ocho suites de texto; 63,5 % en tres suites visuales; 17,5 % en MiniWoB++ | LFM Open License v1.0 | Hugging Face |
| LFM2.5-24B-A2B | 24 mil millones totales, A2B (MoE) | No disponible | 33,4 % en ocho suites de texto; sin cobertura en el grupo visual; 0,0 % en MiniWoB++ | No disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | 35 mil millones totales, A3B (MoE) | No disponible | 38,5 % en la misma media acotada de ocho suites | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; al entrenarse sobre trazas de navegacion y renders web sinteticos, puede heredar sesgos de esos datos, especialmente en descripciones visuales de interfaces.
- Riesgo de alucinacion en preguntas sobre paginas: las citas `[WB-W-XXXXXX]` mitigan el problema, pero no lo eliminan; conviene validar la fuente citada en produccion.
- La longitud de contexto no esta publicada; el autor menciona un limite de salida de 1.024 tokens en algunas evaluaciones, lo que sugiere restricciones practicas en respuestas largas.
- Los idiomas soportados no se enumeran; el comportamiento multilingue se limita al rechazo educado en el idioma del usuario y no hay garantias de calidad en idiomas distintos del ingles.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; es necesario revisar sus terminos antes de desplegar el modelo en productos.
- El modelo esta disenado para operar sin tool calls y con roles acotados (Ask, Vision, Verify); usarlo fuera de ese diseno puede degradar la calidad.
- La evaluacion la publica el propio autor, con tareas de la misma familia en el entrenamiento y semillas nuevas en la evaluacion; los resultados deben interpretarse con cautela hasta que existan evaluaciones independientes.
- El modelo base es de octubre de 2026 y el fine-tuning de diciembre de 2026; el ecosistema de herramientas (vLLM, TGI, Ollama) puede no tener soporte completo todavia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/webbrain-compass-vld-v6-2b
- Bundle ONNX para WebGPU: https://huggingface.co/webbrain-one/webbrain-compass-vld-v6-2b-onnx
- Exportaciones GGUF para llama.cpp: https://huggingface.co/webbrain-one/webbrain-compass-vld-v6-2b-gguf
- Adaptador LoRA y pesos del proyector: https://huggingface.co/webbrain-one/webbrain-compass-vld-v6-2b-lora
- Modelo base intermedio: https://huggingface.co/webbrain-one/lfm3-vld-2b-multipass
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Sitio del proyecto WebBrain: https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
