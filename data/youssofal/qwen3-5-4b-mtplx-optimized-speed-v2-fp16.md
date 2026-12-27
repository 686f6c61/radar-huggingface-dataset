# Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16

## Resumen

Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16 es una cuantizacion optimizada del modelo base Qwen/Qwen3.5-4B, publicada por el usuario Youssofal dentro del ecosistema MTPLX (una herramienta de inferencia local para macOS y Apple Silicon). El modelo original es un modelo multimodal de Qwen de 4.000 millones de parametros, con cabeza de draft propia para decodificacion especulativa y una ventana de contexto de 262.144 tokens, orientado a chat, generacion de codigo, vision (image-text-to-text) y uso de herramientas.

Esta variante concreta ocupa 4,52 GB y combina cuantizacion de 6 bits y 8 bits en grupos de 64: la atencion se cuantiza a 8 bits, y la tabla de palabras y las capas feed-forward a 6 bits, estas ultimas rotadas con una transformada de Hadamard antes del redondeo. Las convoluciones, las normas y la torre de vision (297 tensores) permanecen en 16 bits (FP16), y la cabeza de draft en 4 bits. El objetivo es ofrecer un equilibrio entre velocidad y fidelidad respecto al modelo original en BF16, dirigido a Macs con Apple Silicon (M1 y M2 en particular) con 8, 16 o mas GB de memoria unificada.

Su relevancia actual reside en que mantiene practicamente intacta la distribucion de salida del modelo base (divergencia KL media de 0,0029 y coincidencia de top-1 del 96,8 % segun el autor) mientras reduce el peso a 4,52 GB y habilita inferencia local con vision, tool calling y agentes de codigo en portatiles y equipos de escritorio Mac sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen3.5-4B con cabeza de draft propia para decodificacion especulativa; empaquetado para inferencia en MLX/MTPLX |
| Parametros totales | No disponible (el autor indica 4.000 millones para el modelo original; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo original; el planificador de MTPLX limita la conversacion segun memoria: 16.384 tokens con 8 GB, 122.880 con 16 GB y 262.144 con 24 GB o mas |
| Tipos de cuantizacion | Atencion a 8 bits; tabla de palabras y feed-forward a 6 bits (grupos de 64, con rotacion Hadamard en feed-forward); convoluciones, normas y torre de vision en FP16; cabeza de draft a 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetado para la libreria mtplx (MLX); tamano del repo 4,5 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion y empaquetado del modelo Qwen/Qwen3.5-4B, no a un entrenamiento nuevo. El autor no detalla la arquitectura interna del modelo base mas alla de indicar que es un modelo de 4.000 millones de parametros con cabeza de draft propia, ventana de contexto de 262.144 tokens y capacidad multimodal (lectura de imagenes). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esa informacion no esta disponible en la model card.

La innovacion tecnica de este pack es la estrategia de cuantizacion y el pipeline de decodificacion especulativa. La atencion se cuantiza a 8 bits y las capas de feed-forward y la tabla de palabras a 6 bits en grupos de 64, aplicando una transformada de Hadamard previa a las capas feed-forward para repartir valores atipicos y reducir el error de redondeo. Las normas, convoluciones y la torre de vision (297 tensores) se mantienen en FP16 para preservar la calidad de la vision, y la cabeza de draft se cuantiza a 4 bits. En inferencia, MTPLX propone hasta tres tokens por adelantado con la cabeza de draft y el modelo completo verifica cada propuesta con la regla exacta de rechazo, de modo que el resultado final conserva las probabilidades del modelo base. El autor indica que la torre de vision esta completa en el paquete y que no se omite.

## Capacidades

- Generacion de texto conversacional y chat multi-turno con contexto largo (hasta 262.144 tokens en el modelo base; limite por memoria en este paquete).
- Razonamiento y matematicas (el autor evalua el paquete sobre conjuntos que incluyen prosa, matematicas y Rust).
- Generacion y edicion de codigo, incluido codigo Rust segun la evaluacion de calidad realizada.
- Vision: pipeline image-text-to-text; lectura de capturas de pantalla, diagramas y fotos con la torre de vision completa en FP16.
- Tool calling y function calling.
- Soporte de agentes y flujos de varios pasos, integrable con Claude Code, OpenCode, Codex, Pi y Hermes.
- Decodificacion especulativa con cabeza de draft (hasta tres tokens por adelantado) y verificacion exacta por el modelo completo.
- Cache incremental de contexto en chat: el siguiente mensaje lee solo lo nuevo.
- Multilingue: no se detallan los idiomas soportados en la informacion disponible.

## Casos de uso

- Asistentes de codigo en local sobre macOS: con soporte de tool calling y compatibilidad con Claude Code, OpenCode, Codex, Pi y Hermes, el modelo puede sustituir a un modelo en la nube en tareas de edicion y refactorizacion de codigo en un Mac con Apple Silicon, manteniendo el codigo dentro de la maquina.
- Atencion al cliente automatizada en entornos con datos sensibles: la ventana de 262.144 tokens del modelo base (122.880 tokens con 16 GB y 16.384 con 8 GB) permite mantener conversaciones largas con historial extenso sin salir del equipo.
- Analisis de capturas de pantalla y diagramas: al incluir la torre de vision completa, el modelo puede responder preguntas sobre interfaces de usuario, grafos de arquitectura o fotos, util para documentacion tecnica y soporte de productos.
- Automatizacion de flujos con agentes multi-paso: el tool calling y la capacidad de encadenar razonamiento permiten construir agentes que consulten herramientas locales, ejecuten scripts y verifiquen resultados.
- Razonamiento matematico y asistencia tecnica en portatiles: el autor evaluo el paquete sobre problemas de matematicas y Rust, lo que lo hace util para explicar y generar codigo numerico o algoritmico.
- Despliegue de un endpoint local compatible con APIs de OpenAI y Anthropic: mediante `mtplx serve`, el modelo expone dichas APIs en `127.0.0.1:8000`, lo que permite conectar aplicaciones existentes sin cambiar el codigo cliente.
- Prototipado de aplicaciones multimodal en Mac: los equipos con 16 GB o mas pueden experimentar con modelos de vision y texto sin depender de servicios en la nube ni de hardware dedicado.
- Uso educativo y de investigacion: la licencia Apache 2.0 y el peso reducido facilitan el estudio del modelo y de la decodificacion especulativa en entornos academicos con equipos Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente aporta metricas de fidelidad del proceso de cuantizacion frente al modelo original en BF16, medidas sobre 10.240 puntos de prosa, matematicas, Rust y tool calls:

| Paquete | Descarga | Redondeo | Divergencia KL media | Coincidencia top-1 |
|---|---:|---|---:|---:|
| Optimized Speed | 3,23 GB | 4 bits | 0,0803 | 86,6 % |
| Optimized Speed V2 FP16 | 4,52 GB | 6 y 8 bits | 0,0029 | 96,8 % |
| Optimized Quality | 5,24 GB | 8 bits | 0,0013 | 98,2 % |

En cuanto a velocidad, no se ha medido ningun M1 ni M2 con este paquete. El autor indica que su gemelo BF16 escribio 212 tokens por segundo en un M5 Max con una build de MTPLX 3.1, y que un M1 o M2 sera mas lento.

## Requisitos de hardware

- Memoria unificada: el autor indica que funciona en Macs con Apple Silicon con 16 GB o mas, y como ajuste apretado en equipos con 8 GB.
- Longitud de conversacion planificada por MTPLX segun memoria: 16.384 tokens con 8 GB, 122.880 con 16 GB y 262.144 con 24 GB o mas.
- Chips recomendados: M1 y M2 segun la model card; la tabla de seleccion del autor recomienda este pack para M1/M2 con 16 GB o mas (o para M3/M4/M5 cuando se busca mas margen de memoria), y senala como ajustado en 8 GB.
- GPU dedicadas (A100, H100, RTX 4090): no se mencionan; el paquete esta disenado para Apple Silicon via MTPLX/MLX, y el autor indica que no lo ha probado en otros programas MLX.
- Despliegue: aplicacion MTPLX para macOS 14 o posterior (MTPLX 3.1 o superior), instalable con Homebrew (`brew install youssofal/mtplx/mtplx`) o `pip install mtplx`; servidor local con `mtplx serve` exponiendo APIs de OpenAI y Anthropic en `127.0.0.1:8000`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas ni testadas segun la informacion disponible.
- Latencia y throughput: no hay cifras medidas para M1/M2; la unica referencia es la del gemelo BF16 en M5 Max (212 tokens/s).
- Muestreo por defecto de Qwen: temperatura 0,6, top-p 0,95 y top-k 20.

## Comparativa con modelos similares

| Modelo | Tamano del paquete | Cuantizacion | Contexto | Fidelidad frente al original | Licencia |
|---|---:|---|---|---|---|
| Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16 (este) | 4,52 GB | 6 y 8 bits, torre de vision FP16 | 262.144 tokens en el modelo base; limites segun memoria | KL 0,0029 / top-1 96,8 % | Apache 2.0 |
| Qwen3.5-4B-MTPLX-Optimized-Speed | 3,23 GB | 4 bits | Contexto efectivo mayor en 8 GB (aprox. 53.000 tokens) | KL 0,0803 / top-1 86,6 % | Apache 2.0 |
| Qwen3.5-4B-MTPLX-Optimized-Quality | 5,24 GB | 8 bits | Limites planificados por memoria | KL 0,0013 / top-1 98,2 % | Apache 2.0 |
| Qwen/Qwen3.5-4B (original) | No disponible | BF16 | 262.144 tokens | Referencia | Apache 2.0 |

Otras alternativas de terceros del mismo tamano no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de sesgos ni de idiomas soportados; la model card no detalla la composicion del entrenamiento.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion introduce una divergencia KL media de 0,0029 y una coincidencia de top-1 del 96,8 %, lo que implica pequenas desviaciones respecto al original en el 3,2 % de los casos.
- El modelo esta empaquetado para MTPLX y MLX; el autor indica que no lo ha probado en otros programas MLX, por lo que no se garantiza su funcionamiento en ecosistemas alternativos.
- La longitud de contexto efectiva depende de la memoria del equipo: con 8 GB el planificador limita la conversacion a 16.384 tokens, muy por debajo de los 262.144 del modelo original.
- Con 8 GB de memoria el paquete es un "tight fit" segun el autor, con riesgo de presion de memoria.
- No hay mediciones de velocidad en M1 ni M2; la unica referencia es el gemelo BF16 en M5 Max.
- La licencia Apache 2.0 permite uso comercial; el autor confirma que se puede usar en el trabajo.
- MTPLX es un proyecto independiente del autor; no hay garantias de soporte oficial de Qwen.
- La cabeza de draft se cuantiza a 4 bits y solo interviene en la propuesta de tokens; el modelo completo verifica cada token, por lo que la calidad de salida no depende de ella, pero su precision afecta a la tasa de aceptacion y, por tanto, a la velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paquete Optimized Speed: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed
- Paquete Optimized Speed V2 (BF16): https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2
- Paquete Optimized Quality: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Quality
- Paquete Qwen 3.5 9B FP16: https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
- Paquete MiMo V2.6 Qwen 9B: https://huggingface.co/Youssofal/MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed
- Proyecto MTPLX: https://mtplx.com
- Perfil del autor en Hugging Face: https://huggingface.co/Youssofal
