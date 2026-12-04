# webbrain-one/lfm3-vld-2b-multipass

## Resumen

LFM3-VL-2B-VLD Multipass es un ajuste fino del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollado por webbrain-one para su agente de navegador de codigo abierto WebBrain. El modelo adapta la arquitectura vision-lenguaje original para ejecutar el protocolo de decision "multipass VL-D", que consiste en verificar opciones (respuesta Yes/No por opcion) y emitir un codigo de lectura (readout) de la opcion seleccionada. Esta pensado para tomar decisiones sobre capturas de pantalla de flujos de navegacion, no para generacion de texto libre.

El ajuste se ha realizado sin un fine-tuning completo de la torre de vision ni del backbone de lenguaje: la torre de vision permanece congelada y el backbone linguistico se adapta mediante LoRA (r=32, alpha=64) fusionado a BF16. Los datos de entrenamiento son capturas de flujos multimodales de navegador, destilados desde LiquidAI/d1-2B. El modelo tiene 1.918.181.888 parametros y un repositorio de 3,9 GB en safetensors.

Su relevancia practica esta en que convierte un modelo VL de 2B en un clasificador de decisiones fiable para agentes de navegador, con resultados de 126/126 en el benchmark interno de decisiones categoricas, frente a 106/126 del modelo base. Es un modelo especializado, no generalista, y su licencia lfm1.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (LFM3-VL) con protocolo de decision multipass VL-D |
| Parametros totales | 1.918.181.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, ONNX q8f16 y q4f16, GGUF BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (transformers), ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, un transformer multimodal con torre de vision y backbone de lenguaje. El ajuste de webbrain-one congela la torre de vision y adapta el backbone linguistico con LoRA de rango 32 y alpha 64, fusionado posteriormente a BF16. Ademas se entrenan sondas lineales de decision (decision probes) que exponen una representacion oculta (`decision_hidden`) para el protocolo de decision.

El entrenamiento se basa en destilacion desde LiquidAI/d1-2B sobre capturas de pantalla de flujos de navegador multimodales de WebBrain. El protocolo multipass VL-D evalua cada opcion con una verificacion binaria (Yes/No) y emite un codigo de opcion como readout. No se ha realizado un fine-tuning completo de vision ni del modulo Compass. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decision multimodal sobre capturas de pantalla: verifica opciones (Yes/No) y emite un codigo de opcion seleccionada.
- Protocolo multipass VL-D con modos `verify`, `readout` y `probe`/`probe-cs`.
- Reconocimiento de opciones no validas ("unknown recognized") en el benchmark interno.
- Integracion con agentes de navegador para seleccion de acciones en flujos web.
- Exportaciones para despliegue en WebGPU (ONNX) y llama.cpp (GGUF), incluido endpoint `/v1/systemone`.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, vision adicional o audio: no disponible; la vision se limita al uso como entrada de decision.

## Casos de uso

- Agentes de navegador autonomos: el modelo recibe capturas de pantalla de la pagina y decide que opcion o accion ejecutar, usando el protocolo `verify` para validar cada opcion antes de emitir el `readout`. Es adecuado por su alta precision en el benchmark de decisiones.
- Automatizacion de formularios y flujos web: seleccion de campos, botones y opciones en pantallas complejas, con deteccion de opciones invalidas o no presentes.
- Verificacion de estados de UI en pipelines de QA: el modelo comprueba si una opcion concreta esta disponible en una captura, lo que permite tests de regresion visuales.
- Asistente local en el navegador: despliegue en WebGPU mediante el bundle ONNX q8f16/q4f16 para ejecutar decisiones en el dispositivo sin enviar capturas a un servidor.
- Enrutado de decisiones en agentes multi-paso: el `readout` proporciona un codigo de opcion que un orquestador puede mapear a acciones concretas, reduciendo ambiguedad en la seleccion.
- Clasificacion de opciones en entornos con restricciones de latencia: el modelo de 2B y las cuantizaciones Q4_K_M permiten inferencia en hardware modesto para decisiones rapidas.
- Investigacion en destilacion de decisiones multimodales: sirve como referencia para estudiar como un modelo VL pequeno puede igualar a un modelo mayor (d1-2B) en una tarea acotada.

## Benchmarks y rendimiento

Resultados en el d1 Balanced Browser Decision Benchmark (`final_test`, 126 preguntas categoricas):

| Modelo / protocolo | Correctas | Completions encontradas | Falsas completions | Unknown reconocido | MAE de score |
|---|---:|---:|---:|---:|---:|
| LFM3-VLD-2B (`probe` / `probe-cs`) | 126/126 (100,0%) | 24/24 | 0/48 | 24/24 | 9,56e-8 |
| LFM3-VLD-2B (`verify` zero-shot) | 126/126 (100,0%) | 24/24 | 0/48 | 24/24 | 4,11e-5 |
| LFM3-VLD-2B (`readout`) | 125/126 (99,2%) | 24/24 | 0/48 | 24/24 | 0,0189 |
| Base LiquidAI/LFM3-VL-2B (`verify` zero-shot) | 106/126 (84,1%) | 24/24 | 0/48 | 4/24 | 0,0004 |
| Base LiquidAI/LFM3-VL-2B (`readout`) | 102/126 (81,0%) | 24/24 | 1/48 | 0/24 | 0,1106 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 3,8 GB para pesos (1.918 M parametros); con overhead de activaciones y vision, se recomienda al menos 6-8 GB.
- Cuantizaciones GGUF Q8_0 y Q4_K_M reducen el peso a aproximadamente 2 GB y 1,2 GB respectivamente, permitiendo inferencia en GPUs de gama media.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 para BF16; A100/H100 no necesarias para este tamano.
- Cabe en GPUs de consumo: si, en RTX 3060 o superiores con cuantizacion; el bundle ONNX q4f16 esta pensado para WebGPU en el navegador.
- Opciones de despliegue: transformers, llama.cpp (GGUF, endpoints `/v1/chat/completions` y `/v1/systemone`), ONNX Runtime WebGPU; vLLM y TGI no confirmados en la informacion.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmark de decision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VLD-2B Multipass | 1.918 M | no disponible | 126/126 (`verify`), 125/126 (`readout`) | lfm1.0 | Hugging Face, ONNX, GGUF |
| LiquidAI/LFM3-VL-2B (base) | no disponible | no disponible | 106/126 (`verify`), 102/126 (`readout`) | lfm1.0 | Hugging Face |
| LiquidAI/d1-2B (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de decision multimodal en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decisiones de navegador; no es un modelo generalista de texto, codigo o matematicas.
- La torre de vision esta congelada y el ajuste es LoRA fusionado; puede degradarse en dominios visuales distintos a capturas de navegador.
- El benchmark es interno (126 preguntas) y no garantiza generalizacion a otros flujos o resoluciones.
- Riesgo de alucinacion en la seleccion de opciones cuando la captura es ambigua o de baja calidad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Licencia lfm1.0: revisar condiciones antes de uso comercial; la model card la etiqueta como "other".
- Requiere codigo personalizado (`custom_code`) y el protocolo VL-D para un uso correcto; el uso como modelo de chat convencional no esta soportado.
- No se han publicado datos de sesgos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/lfm3-vld-2b-multipass
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo profesor: https://huggingface.co/LiquidAI/d1-2B
- ONNX: https://huggingface.co/webbrain-one/lfm3-vl-2b-vld-onnx
- GGUF: https://huggingface.co/webbrain-one/lfm3-vl-2b-vld-gguf
- LoRA: https://huggingface.co/webbrain-one/lfm3-vl-2b-vld-lora
- WebBrain: https://webbrain.one/
