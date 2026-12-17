# Thox-ai/ThoxDecide-0.6B

## Resumen

ThoxDecide-0.6B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3-0.6B desarrollado por Thox-ai, orientado a la toma de decisiones y el enrutamiento (routing) en dispositivos de borde. Su proposito principal no es la generacion de texto abierta, sino puntuar opciones tipadas con probabilidades por opcion sin emitir tokens generados, actuando como un "modelo de sistema uno" rapido para decidir entre alternativas.

El modelo se distribuye en safetensors y GGUF, con variantes cuantizadas Q8_0, Q4_K_M y BF16, y esta pensado para ejecutarse en hardware de bajo consumo de la linea THOX (ThoxAir, ThoxMini, ThoxClip, ThoxKey), con contextos configurables de 8.192 y 32.768 tokens segun el dispositivo. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

Es relevante ahora porque muestra un patron de especializacion agresiva: sacrifica precision en razonamiento general (GSM8K cae del 73,3% del base al 30,7%) a cambio de respuestas mucho mas cortas (mediana de 40 tokens frente a 703 en GSM8K) y de un comportamiento de decision determinista, lo que lo hace adecuado para pipelines de enrutamiento en el borde mas que para tareas cognitivas complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen/Qwen3-0.6B) |
| Parametros totales | 0,6B (segun denominacion del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (ThoxAir) y 32.768 tokens (ThoxMini, ThoxClip, ThoxKey) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, BF16; safetensors en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B parametros, y se ajusta mediante SFT sobre el dataset Thox-ai/thoxmind-decision-sft. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion tecnica declarada es el modo de decision: el modelo puntua opciones tipadas con probabilidades por opcion sin generar tokens, lo que reduce drasticamente la longitud de las respuestas (medianas de 40, 81 y 18 tokens en GSM8K, MATH y ARC-Challenge respectivamente, frente a 703, 1.528 y 482 del base). El repositorio incluye tambien adaptadores LoRA (adapter_model.safetensors de 81 MB) ademas de los pesos fusionados. La evaluacion se realizo con el modo de razonamiento activado ("thinking on", etiquetas think) y un prompt de sistema plano.

## Capacidades

- Generacion de texto y respuesta conversacional en ingles.
- Decision y enrutamiento: puntuacion de opciones tipadas con probabilidades por opcion, sin generacion de tokens.
- Llamada a herramientas (tool calling / function calling) nativa, con 65,8% de llamadas nativas y 34,2% de coincidencia exacta en el conjunto de evaluacion THOX.
- Capacidad de abstenerse de llamar a una herramienta cuando ninguna encaja (100% en el conjunto de 100 preguntas sin herramienta aplicable).
- Razonamiento basico y matematicas elementales (GSM8K 30,7%, MATH niveles 1-4 36,0%), con respuestas muy concisas.
- Ejecucion en dispositivo (on-device) via Ollama y llama.cpp, compatible con endpoints.
- No dispone de capacidades de vision, audio ni multimodalidad segun la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en el borde: usar el modelo para decidir, entre un conjunto de opciones tipadas, que herramienta o accion ejecutar en dispositivos THOX con 4-12 GB de RAM, aprovechando que no genera tokens y que el pico de RAM medido es de 1.723 MB (Q8_0, contexto 8.192) o 4.604 MB (contexto 32.768).
- Clasificacion de intenciones en asistentes locales: puntuar la intencion del usuario entre categorias predefinidas con probabilidades por opcion, evitando el coste de una generacion completa en un modelo de 0,6B.
- Puerta de llamada a herramientas (tool gating): decidir si una consulta requiere invocar una funcion antes de pasar a un modelo mayor, con un 100% de absteccion cuando ninguna herramienta aplica en la evaluacion publicada.
- Filtrado y moderacion rapida: asignar una puntuacion de decision a contenido entrante en un pipeline de preprocesado en dispositivo, con respuestas de decenas de tokens y baja latencia.
- Agente de bajo nivel en hardware embebido: integrar el modelo en ThoxAir, ThoxMini, ThoxClip o ThoxKey para decisiones de sistema uno (siguiente accion, seleccion de ruta) donde el presupuesto de computo es minimo.
- Evaluacion comparativa de fine-tunes: servir como referencia de cuanto se degrada el razonamiento (GSM8K 73,3% a 30,7%) al especializar un modelo pequeno en decision, util para calibrar compromisos en proyectos de destilacion.

## Benchmarks y rendimiento

Evaluacion estandar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama (0.40.17), 150 items por conjunto, thinking activado, semilla por item y prompt de sistema plano. Los margenes indicados por el autor son de mas/menos 4 puntos a 150 items.

| Test | Base (Qwen/Qwen3-0.6B) | ThoxDecide-0.6B |
|---|---|---|
| GSM8K accuracy | 73,3% | 30,7% |
| MATH L1-4 accuracy | 66,7% | 36,0% |
| ARC-Challenge accuracy | 64,0% | 54,0% |
| Tool calls: llamada nativa realizada | 95,2% | 65,8% |
| Tool calls: coincidencia exacta | 34,2% | 34,2% |
| Sin llamada cuando ninguna herramienta encaja | 100,0% | 100,0% |
| GSM8K tokens medianos de respuesta | 703 | 40 |
| MATH tokens medianos de respuesta | 1.528 | 81 |
| ARC tokens medianos de respuesta | 482 | 18 |

## Requisitos de hardware

- VRAM/RAM para inferencia segun cuantizacion: Q4_K_M 397 MB, Q8_0 639 MB, BF16 1,20 GB (tamanos de fichero GGUF); safetensors BF16 1,19 GB.
- Pico de RAM medido por el autor: 1.723 MB en ThoxAir (Allwinner A733 + XIAO ESP32-S3 Sense, 4 GB) con contexto 8.192; 4.604 MB en ThoxMini, ThoxClip y ThoxKey con contexto 32.768.
- Cabe en GPU de consumo y en placas embebidas de 4 GB o mas; el autor lo valida en placas Allwinner A733 y en un host PC de 8 GB asumidos para ThoxKey. No se publican pruebas en A100, H100 ni RTX 4090.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxdecide-0.6b`), llama.cpp y GGUF; compatible con endpoints. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta longitud mediana de respuesta (18-81 tokens segun tarea), no tiempo por token ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH L1-4 | ARC-C | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ThoxDecide-0.6B | 0,6B | 8.192 / 32.768 | 30,7% | 36,0% | 54,0% | Apache 2.0 | Hugging Face, Ollama, GGUF |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en la informacion | 73,3% | 66,7% | 64,0% | no disponible en la informacion | Hugging Face |
| Alternativas de 0,6B orientadas a decision | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos publicados es frente a su propio base, Qwen/Qwen3-0.6B, que supera al fine-tune en las tres tareas de razonamiento pero no en el comportamiento de decision ni en concision de respuesta.

## Limitaciones y advertencias

- Degradacion severa del razonamiento: GSM8K baja de 73,3% a 30,7% y MATH L1-4 de 66,7% a 36,0% respecto al base; no debe usarse para matematicas o problemas de varios pasos.
- La coincidencia exacta en tool calling se mantiene en 34,2%, igual que el base, por lo que la fiabilidad de argumentos generados es baja.
- Solo ingles; no hay soporte multilingue declarado.
- Evaluacion realizada con 150 items por conjunto y margen de error de aproximadamente mas/menos 4 puntos; el propio autor advierte de tratar numeros cercanos como empates.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de decision sin generacion reduce la superficie de texto libre, pero no lo elimina en tareas generativas.
- Sesgos no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de SFT deben verificarse por separado si se redistribuye.
- La seccion "About this model" proviene de una version anterior de la model card y sus afirmaciones no fueron re-medidas; solo los numeros de la tabla de resultados estan verificados.
- El tamano del repositorio (13,6 GB) incluye multiples copias de pesos y adaptadores; no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-0.6B
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thoxmind-decision-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Imagen de badges: https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-badges.png
- Diagrama de construccion: https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-stack.png
- Diagrama de dispositivos: https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/devices.png
- Grafica de precision: https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-accuracy.png
- Grafica de tool calling: https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-tools.png
- Grafica de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-tokens.png
