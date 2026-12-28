# Renesas/Phi-4-mini-instruct-GGUF

## Resumen

Renesas/Phi-4-mini-instruct-GGUF es una conversión a formato GGUF del modelo Microsoft Phi-4-mini-instruct (3.836 millones de parámetros) optimizada por Renesas para ejecutarse en la NPU NPX6 del SoC automotriz R-Car X5H mediante el SDK NPX_Toolkit, que extiende llama.cpp con un backend de NPU. El repositorio distribuye dos ficheros: un GGUF en FP16 (conversión directa de los pesos originales sin modificaciones) y un GGUF W8A8 con cuantización Q8_0 por fila y una divergencia KL de 0,03 frente a CPU FP32.

El interés de esta ficha es que sirve como referencia para la inferencia de LLM en NPUs embebidas de tipo automotriz: los datos publicados son mediciones reales sobre un NPU NPX6 (12 núcleos, 1066 MHz) con rendimientos de 7,66 tok/s (FP16) y 11,1 tok/s (W8A8) en decodificación y aproximadamente 436-441 tok/s en prefill de una ventana de 512 tokens. El modelo base es un transformer pequeño orientado a razonamiento, código y tareas conversacionales, con contexto de 128K tokens según la ficha de Microsoft, adecuado para despliegues en vehículo o en borde.

La relevancia actual es poder evaluar si un modelo de ~4B parámetros es viable en un NPU de bajo consumo con SDK propietario y compatibilidad OpenAI, con cifras de precisión cuantizada suficientemente buenas para producción en tareas de chat y asistencia en cabina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Microsoft Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 en las pruebas NPX_Toolkit publicadas; según la model card de Microsoft el modelo base soporta 128K (no confirmado en este repo) |
| Tipos de cuantizacion | FP16 y W8A8 (Q8_0 con escala por fila, `ffn_down` en FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | microsoft/Phi-4-mini-instruct |
| Tamano del repositorio | 12,5 GB |

## Arquitectura y entrenamiento

El modelo es una conversión directa a GGUF de Microsoft Phi-4-mini-instruct: un transformer decoder-only de 3.836 millones de parámetros, con los pesos originales en FP16 sin modificar, convertidos mediante `convert_hf_to_gguf.py` de llama.cpp. Renesas distribuye además un fichero W8A8 generado con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, que cuantiza los pesos a enteros de 8 bits con una escala por fila, manteniendo `ffn_down` en FP16 para preservar precisión.

No se dispone en la información proporcionada de detalles sobre datos de entrenamiento del modelo base (composición del dataset, número de tokens, uso de RLHF/DPO). Lo relevante aquí es la adaptación al hardware: NPX_Toolkit añade a llama.cpp un backend de NPU para el NPX6 del R-Car X5H, con soporte de llama-cli, llama-server (API compatible con OpenAI), llama-bench y llama-perplexity.

## Capacidades

- Generación de texto en modo conversacional (pipeline tag: text-generation, tag conversational).
- Razonamiento, código y matemáticas heredadas del modelo base Phi-4-mini-instruct (no verificadas en este repositorio).
- Inferencia en NPU NPX6 mediante NPX_Toolkit, con modo de cuantización dinámica al cargar (`NPX_W8A8=1`).
- Compatible con endpoints (tag `endpoints_compatible`) y con el servidor de llama-server, que expone una API compatible con OpenAI.
- Precisión numérica retardada: la versión W8A8 conserva el mismo token top en el 93,3% de los casos y una divergencia KL de 0,03 frente a CPU F32.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional en cabina (HMI de vehículo): el modelo de ~4B puede ejecutar chat multi-turno local en la NPU sin depender de la nube, con prefill de 512 tokens a ~436-441 tok/s y decodificación de 7,66-11,1 tok/s, suficiente para respuestas cortas.
- Generación de código en herramientas de desarrollo embebido: Phi-4-mini conserva capacidades de código y puede integrarse en un pipeline de edición asistida en un host con R-Car X5H.
- Razonamiento ligero en borde con contexto de 4K tokens: tareas de resumen de documentos cortos, extracción estructurada o clasificación en el propio vehículo.
- APIs internas con formato OpenAI: desplegando `llama-server` en la NPU del R-Car, se puede exponer un endpoint compatible con los clientes existentes (SDKs de OpenAI, LangChain) sin reescribir el frontend.
- Búsqueda y respuesta aumentada (RAG) en el vehículo: con la ventana de 4K configurada y el prefill a 441 tok/s, es viable inyectar fragmentos cortos de manual del propietario o documentación para responder consultas.
- Benchmarking y caracterización de hardware: libres vía `llama-bench` y `llama-perplexity` con las cargas de prueba documentadas (pp512, tg64, 2048 tokens en caché).
- Prototipado de agentes multi-paso de bajo coste en automoción, usando el modo conversacional y la API OpenAI del servidor.

## Benchmarks y rendimiento

Datos publicados por Renesas en un NPU NPX6 (12 núcleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 7,66 | 441 | 0,00024 | 99,7% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 11,1 | 436 | 0,03 | 93,3% |

Con 2048 tokens ya en la caché: FP16 prefill 332 tok/s y decode 5,19 tok/s; W8A8 prefill 330 tok/s y decode 6,56 tok/s. La métrica de precisión se midió con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware de referencia: SoC Renesas R-Car X5H con NPU NPX6 (12 núcleos a 1066 MHz) y xOS v4.32; NPX_MEMORY_MB=18432 recomendado en los comandos de ejemplo.
- VRAM/DRAM estimada: no disponible explícitamente; el repositorio ocupa 12,5 GB (ambos ficheros GGUF) y el ejemplo de ejecución reserva 18.432 MB.
- GPU recomendadas: no aplica para el NPU; para llama.cpp estándar en GPU, según el tamaño del modelo (~4B) cabe con holgura en RTX 3060/4060 12-16 GB, RTX 4090 y A100/H100 (no verificado por el autor).
- Cabe en consumer GPU: sí (GPU de 8 GB en cuantización Q8_0 con margen reducido; en FP16 se recomienda al menos 12-16 GB de VRAM o memoria compartida).
- Opciones de despliegue: NPX_Toolkit (llama-cli, llama-server con API OpenAI, llama-bench, llama-perplexity); llama.cpp estándar; vLLM/Ollama/TGI no están documentados para esta NPU.
- Latencia y throughput estimados: los medidos en la tabla (7,66-11,1 tok/s decode; 330-441 tok/s prefill, dependiendo de la cuantización y de si hay tokens en caché).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Phi-4-mini-instruct-GGUF (W8A8) | 3,84B | 4K configurados en pruebas (128K base según Microsoft) | 11,1 tok/s decode, 436 tok/s prefill en NPX6 | MIT | GGUF en HF |
| microsoft/Phi-4-mini-instruct (original) | 3,84B | 128K | no disponible en esta ficha | MIT | FP16 safetensors en HF |
| Llama 3.2 3B Instruct | 3,21B | 128K (según ficha del fabricante) | no disponible en esta ficha | Licencia Llama | safetensors/GGUF |
| Qwen2.5-3B-Instruct | 3,09B | 32K (según ficha del fabricante) | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF |

La comparativa se limita a datos de parámetros, contexto y licencia; no hay benchmarks cruzados publicados en la información disponible que permitan una comparación de rendimiento tasada.

## Limitaciones y advertencias

- Es un modelo de ~3,8B; la calidad de razonamiento y de código es inferior a la de modelos de 7B+ y puede alucinar en tareas abiertas.
- La versión W8A8 pierde precisión: KL 0,03 y 93,3% de coincidencia en el token top frente a FP16; para tareas sensibles se recomienda FP16.
- El contexto usado en las pruebas es 4096 tokens; aunque el modelo base admite más, no hay medición de rendimiento más allá de 2048 tokens en caché.
- La NPU del R-Car X5H y el SDK NPX_Toolkit son propietarios: la descarga requiere cuenta myRenesas y el fichero `npx-llm-b001-1.0-rc5.tgz` se distribuye fuera de Hugging Face.
- La licencia MIT aplica al modelo upstream; hay que revisar `LICENSE` y `NOTICE.md` del repositorio para condiciones de redistribución.
- Idiomas soportados no disponibles; no asumir buen rendimiento en castellano sin evaluarlo.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados en la información disponible; el repositorio se centra en métricas de rendimiento hardware y divergencia numérica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Guía de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Portal seguro Renesas (descarga del SDK, requiere myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia MIT: https://opensource.org/license/mit
