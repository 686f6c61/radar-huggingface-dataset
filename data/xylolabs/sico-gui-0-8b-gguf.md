# Xylolabs/Sico-GUI-0.8B-GGUF

## Resumen

Sico-GUI-0.8B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Sico-GUI-0.8B de Microsoft, un agente de interfaz gráfica (GUI agent) orientado a Android. El modelo observa la pantalla del dispositivo mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Está construido sobre Qwen3.5-0.8B y se ha afinado durante siete rondas de "evolución conjunta datos-modelo" (Data–Model Co-Evolution), un bucle cerrado en el que las interacciones del modelo alimentan la siguiente ronda de datos de entrenamiento.

La versión original tiene 0,8B parámetros (752.393.024 pesos según metadatos del Hub) y una ventana de contexto de 262.144 tokens, lo que permite mantener el historial de pasos de una tarea GUI extensa. Esta variante GGUF, publicada por Xylolabs el 4 de diciembre de 2026, ofrece cuantizaciones desde Q2_K (0,34 GB) hasta Q8_0 (0,81 GB), junto con los ficheros de proyección multimodal `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`, y está pensada para ejecutarse con llama.cpp en hardware modesto. Su relevancia actual reside en que permite desplegar un agente GUI multimodal de 0,8B en GPUs de consumo o incluso en entornos con poca VRAM, manteniendo una fidelidad medida frente al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto → texto), afinado desde Qwen3.5-0.8B |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix/OBS-GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf` para la parte visual |

## Arquitectura y entrenamiento

Sico-GUI-0.8B es un modelo decoder-only multimodal que recibe como entradas la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos. Produce un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Está afinado desde Qwen3.5-0.8B mediante siete rondas de evolución conjunta datos-modelo: en cada ronda, un modelo más fuerte explora más trayectorias, enriquece el grafo de máquina de estados (SMG) de cada aplicación y genera nuevas tareas y datos de entrenamiento para la ronda siguiente.

El entrenamiento se realizó entre septiembre y noviembre de 2026 sobre 8 × NVIDIA H20, con un total de 1,5 días repartidos en las siete rondas. La versión GGUF ha sido cuantizada con OBS/GPTQ e imatrix por Xylolabs, y se compara frente al modelo BF16 en WikiText-2, chat y texto reservado.

## Capacidades

- Control de interfaz gráfica en Android: emite acciones estructuradas tap, type, scroll, navigate y answer en formato JSON con etiquetado XML.
- Comprensión multimodal imagen + texto: procesa capturas de pantalla como entrada visual junto con la instrucción del usuario.
- Razonamiento multi-paso: genera un bloque de razonamiento y resumen del paso antes de la acción, lo que facilita el encadenamiento de varias acciones para completar una tarea.
- Llamada a herramientas (tool calling): la salida del modelo es una llamada a herramienta con un JSON de acción, apta para ser parseada por un orquestador.
- Ventana de contexto muy amplia (262.144 tokens) para mantener el historial de pasos y resúmenes en tareas GUI largas.
- Uso conversacional: la etiqueta `conversational` del Hub confirma soporte para interacción multi-turno.

## Casos de uso

- Automatización de pruebas end-to-end en Android: el modelo recibe la captura de la app bajo prueba y emite las acciones necesarias para recorrer un flujo; su contexto de 262.144 tokens permite mantener todo el historial de pasos de una suite larga.
- Agentes de automatización personal en móvil: asistente que ejecuta tareas como rellenar formularios, navegar por menús o responder notificaciones interpretando la pantalla paso a paso.
- RPA ligera sin acceso a la API interna de la app: al operar solo con capturas y acciones, funciona sobre aplicaciones de terceros que no exponen API.
- Orquestación de agentes con tool calling: el JSON de acción generado se entrega directamente a un ejecutor (ADB u otro driver) que aplica la acción sobre el dispositivo.
- Despliegue en entornos de recursos limitados: la cuantización Q4_K_M (0,51 GB) permite ejecutar el agente en GPU de consumo o en portátiles con llama.cpp, con una fidelidad medida del 87,90% de top-1 frente al BF16.
- Investigación en evolución datos-modelo: reproduce el bucle SMG + tareas descrito en el paper de Sico para experimentar con nuevas apps o dominios.

## Benchmarks y rendimiento

La model card publica la fidelidad de cada cuantización frente al BF16 en NVIDIA H200 con `llama.cpp` (`-ngl 99`):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q2_K | 0.34 GB | 0.536734 | 64.08% | 0.706117 | 0.575063 | 63.85% | 4/7 |
| Xylolabs IQ3_M | 0.42 GB | 0.135497 | 79.42% | 0.163428 | 0.148101 | 80.64% | 5/7 |
| Xylolabs IQ4_XS | 0.46 GB | 0.068383 | 86.08% | 0.082904 | 0.083923 | 85.23% | 5/7 |
| Xylolabs IQ4_NL | 0.50 GB | 0.046938 | 88.28% | 0.056565 | 0.051812 | 87.55% | 5/7 |
| Xylolabs Q4_K_M | 0.51 GB | 0.043878 | 88.33% | 0.053341 | 0.047594 | 87.90% | 6/7 |
| Xylolabs Q5_K_M | 0.61 GB | 0.011791 | 93.52% | 0.014697 | 0.013062 | 93.79% | 5/7 |
| Xylolabs Q6_K | 0.66 GB | 0.005004 | 95.48% | 0.005927 | 0.005884 | 95.80% | 6/7 |
| Xylolabs Q8_0 | 0.81 GB | 0.002164 | 97.23% | 0.002476 | 0.002741 | 96.92% | 6/7 |

Estos datos miden fidelidad respecto al BF16, no rendimiento absoluto en tareas GUI; no se han publicado benchmarks de éxito en tareas (por ejemplo, tasa de cumplimiento en apps Android) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre ~0,34 GB (Q2_K) y ~0,81 GB (Q8_0) para los pesos cuantizados, más el fichero de proyección multimodal (`mmproj-Q8_0.gguf` o `mmproj-BF16.gguf`); con contexto de 262.144 tokens la caché KV domina el consumo, muy superior a los pesos.
- GPU recomendadas: cualquier GPU con varios GB de VRAM libre; los benchmarks de la model card se midieron en NVIDIA H200, pero el tamaño de pesos permite tarjetas muy modestas.
- Cabe en GPU de consumo: sí, RTX 3060/4060 y superiores, incluso en portátiles, siempre que se recorte la longitud de contexto.
- Despliegue: llama.cpp (`llama-server -hf Xylolabs/Sico-GUI-0.8B-GGUF:Q4_K_M --mmproj mmproj-Q8_0.gguf --jinja`), compatible con endpoints; no se menciona soporte vLLM ni Ollama en la documentación del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-0.8B-GGUF | 0,8B | 262.144 | GGUF (Q2_K–Q8_0) | MIT | Cuantizacion de Sico-GUI-0.8B para llama.cpp |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | safetensors | MIT | Modelo base original en BF16 |
| microsoft/Sico-GUI-2B / 4B / 9B | 2B / 4B / 9B | no disponible | safetensors | MIT | Misma familia, mayor tamano |

No se dispone de comparativa con otros agentes GUI de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Orientado exclusivamente a GUI de Android: no es un modelo de propósito general y su salida esperada es una acción JSON etiquetada en XML.
- Las cuantizaciones agresivas degradan notablemente la fidelidad: Q2_K baja al 64,08% de top-1 en WikiText-2 y 4/7 en Ans7; para producción se recomienda Q4_K_M o superior.
- Riesgo de acciones erróneas: al tratarse de un agente que opera un dispositivo, una salida mal parseada o alucinada puede desencadenar taps o textos no deseados; conviene validar el JSON y aplicar límites de pasos.
- El contexto de 262.144 tokens es costoso en memoria KV y latencia; para tareas cortas conviene truncar.
- Idiomas soportados no declarados en el Hub; la precisión multilingüe no está verificada.
- No se publican tasas de éxito en tareas reales; los benchmarks son de fidelidad de cuantización frente al BF16.
- Licencia MIT en el repo de cuantización; debe verificarse también el cumplimiento de la licencia del modelo base y de Qwen3.5-0.8B antes de uso comercial a gran escala.
- La salida depende de la calidad de la captura de pantalla; resoluciones inusuales o interfaces muy dinámicas pueden degradar el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repo Sico: https://github.com/microsoft/Sico
- Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
