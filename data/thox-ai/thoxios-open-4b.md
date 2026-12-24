# Thox-ai/ThoxIOS-Open-4B

## Resumen

ThoxIOS-Open-4B es un paquete de distribucion (packaging) sobre los pesos del modelo Qwen3-4B de Alibaba, publicado por Thox-ai y orientado a ejecucion local en dispositivos moviles y hardware ARM de bajo consumo. No es un modelo entrenado por Thox: el autor declara explicitamente que los pesos son los del modelo base upstream y que su aportacion se limita al system profile, un Knowledge Pack versionado, el Modelfile de Ollama y la documentacion de despliegue.

El modelo se distribuye en cuantizacion Q4_K_M (2,50 GB) y se ejecuta mediante Ollama (version probada 0.40.17) y llama.cpp. La propuesta de valor es un asistente local-first con un perfil de sistema de bajo rechazo, pensado para dispositivos THOX (ThoxMini y ThoxClip, ambos sobre Allwinner A733 con 12 GB de RAM) con una ventana de contexto configurada de 32.768 tokens.

Su relevancia radica en que ejemplifica una tendencia creciente: finetunes sustituidos por configuraciones reproducibles sobre modelos abiertos ya existentes, con evaluaciones acotadas y publicadas de forma transparente (aunque con conjuntos de 150 elementos y un solo run). Las cifras reportadas (GSM8K 88,0%, MATH niveles 1-4 75,3%, ARC-Challenge 88,7%) corresponden a un unico run del 3 de diciembre de 2026 con thinking activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-4B (arquitectura del modelo base; no se detalla configuracion interna en la informacion disponible) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configurado para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (unico build publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base; conservar el aviso Apache) |
| Formato de pesos | Ollama Modelfile / GGUF (Q4_K_M, 2.497.280.480 bytes) |

## Arquitectura y entrenamiento

No se ha entrenado ningun peso nuevo: ThoxIOS-Open-4B reutiliza los pesos de Qwen/Qwen3-4B. La arquitectura, los datos de entrenamiento y las tecnicas de alineamiento (RLHF, DPO u otras) son los del modelo base y no se documentan en la informacion proporcionada. La model card no describe innovaciones tecnicas propias mas alla del empaquetado: system prompt, ajustes de ejecucion y Knowledge Pack.

Thox describe el modelo como "configuration-derived", es decir, una receta reproducible sobre pesos upstream. El SHA256 del archivo es compartido con Thox-ai/thoxagent-core-4b (`3e4cb14174460404e7a233e531675303b2fbf7749c02f91864fe311ab6344e4f`), de modo que ambos listings sirven exactamente el mismo binario de 2,50 GB con nombres, system prompts y ajustes distintos. Las mediciones se realizaron con un system prompt plano, reemplazando la persona propia de la pagina, para aislar pesos, plantilla y ajustes.

## Capacidades

- Generacion de texto en ingles con razonamiento intermedio; la evaluacion se hizo con thinking activado (etiquetas think del modelo base).
- Razonamiento matematico: 88,0% en GSM8K y 75,3% en MATH niveles 1-4 sobre 150 items por conjunto.
- Conocimiento y razonamiento de sentido comun: 88,7% en ARC-Challenge.
- Tool calling / function calling: 41,8% de llamadas nativas emitidas sobre 146 prompts held-out; 29,5% de coincidencia exacta.
- Abstenerse de llamar a una herramienta cuando ninguna aplica: 100,0% sobre 100 preguntas de control.
- Grounding mediante Knowledge Pack: 8/8 en la evaluacion reportada (medicion del 1 de noviembre de 2026, no re-medida para la ficha actual).
- Perfil de bajo rechazo derivado del system profile (no de pesos abliterated ni reentrenados).
- Respuestas largas: mediana de 1.045 tokens en GSM8K, 1.438 en MATH y 970 en ARC-Challenge.
- Ejecucion local on-device via Ollama y llama.cpp.

## Casos de uso

- Asistente matematico offline en dispositivo: el modelo resuelve problemas de aritmetica y algebra (GSM8K 88%, MATH L1-4 75,3%) sin conexion a red, adecuado para moviles y prototipos de hardware con 12 GB de RAM.
- Automatizacion de tool calling en agentes locales: con un 42% de llamadas nativas y un 100% de no-llamada cuando no hay herramienta aplicable, es util en escenarios donde el coste de una llamada erronea es alto y el modelo debe abstenerse.
- Chat local-first con contexto de 32.768 tokens: permite mantener conversaciones multi-turno y pegar documentos largos (contratos, notas, logs) en dispositivos THOX sin salir del dispositivo.
- Base para despliegues reproducibles: el SHA256 fijo y el empaquetado en Ollama facilitan la fijacion de versiones en entornos de CI o flotas de dispositivos.
- Prototipado sobre hardware ARM de bajo consumo: medido a 15,34 tok/s en CPU (1 de noviembre de 2026) con 3,89 GB de huella, es viable para demos y aplicaciones interactivas no criticas.
- Evaluacion comparativa de configuraciones: al compartir pesos con thoxagent-core-4b, permite comparar el efecto de distintos system prompts y Knowledge Packs sobre el mismo modelo base.
- Integracion en pipelines de llama.cpp u Ollama para aplicaciones de escritorio o embebidas que requieran un unico archivo GGUF de 2,50 GB.

## Benchmarks y rendimiento

Evaluacion THOX estandar, un unico run del 3 de diciembre de 2026, 150 items por conjunto, Ollama 0.40.17, thinking on, seed por item, system prompt plano. No hay columna del modelo base porque no se evaluo.

| Test | Base (Qwen3-4B) | ThoxIOS-Open-4B |
|---|---|---|
| GSM8K accuracy | no medido | 88,0% |
| MATH L1-4 accuracy | no medido | 75,3% |
| ARC-Challenge accuracy | no medido | 88,7% |
| Tool calls: llamada nativa emitida | no medido | 41,8% |
| Tool calls: coincidencia exacta | no medido | 29,5% |
| No llamar cuando ninguna herramienta aplica | no medido | 100,0% |
| Mediana de tokens de respuesta en GSM8K | no medido | 1.045 |
| Mediana de tokens de respuesta en MATH | no medido | 1.438 |
| Mediana de tokens de respuesta en ARC | no medido | 970 |

Margen de error declarado por el autor: aproximadamente ±4 puntos con 150 items y ±7 con 50, medidos en un solo PC. Las cifras cercanas deben tratarse como empates. El throughput reportado en la evaluacion previa es de 15,34 tok/s en CPU para respuestas largas (1 de noviembre de 2026).

## Requisitos de hardware

- VRAM/RAM para inferencia: pico medido de 7.427 MB con Q4_K_M y contexto de 32.768 tokens en Allwinner A733 de 12 GB.
- Tamano del archivo: 2,50 GB (Q4_K_M), 3,89 GB de huella declarada en la medicion previa.
- GPU recomendadas: no se especifican GPU para este modelo; el publico objetivo son SoC ARM (Allwinner A733) y CPU.
- Cabe en GPU de consumidor: si, teoricamente cualquier GPU con 8 GB o mas puede alojar el GGUF Q4_K_M; no hay medidas publicadas en GPU de consumidor.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-ios-open-4b`, probado en 0.40.17) y llama.cpp (etiquetado en el modelo).
- Latencia y throughput: 15,34 tok/s en CPU para respuestas largas (medicion del 1 de noviembre de 2026); no hay datos de GPU.
- Dispositivos THOX soportados: ThoxMini y ThoxClip (Allwinner A733, 12 GB), ambos con tag `Thox-ai/thox-ios-open-4b:latest` y contexto 32.768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxIOS-Open-4B | 4B | 32.768 | GSM8K 88,0%, MATH L1-4 75,3%, ARC-C 88,7%, tool calls 29,5% exacto | Apache-2.0 | Ollama + HF |
| Thox-ai/thoxagent-core-4b | 4B | no disponible | Mismo archivo y mismas cifras (SHA256 compartido) | Apache-2.0 | Ollama |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta informacion | no medido en la evaluacion THOX | Apache-2.0 (segun el modelo base declarado) | HF |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de la misma categoria de otros autores (por ejemplo, otros modelos de 4B con tool calling), dado que el autor declara explicitamente no haber evaluado el base y no se incluyen resultados de terceros.

## Limitaciones y advertencias

- No es un finetune: los pesos son los de Qwen3-4B. Cualquier ventaja atribuida al empaquetado procede del system prompt y los ajustes, no de entrenamiento adicional.
- Solo ingles: el unico idioma declarado es `en`; no hay evaluacion en castellano ni en otros idiomas.
- Sets de evaluacion pequenos (150 items) con margen de ±4 puntos y un unico run: las cifras pueden variar considerablemente entre ejecuciones; el autor recomienda tratar numeros cercanos como empates.
- Rendimiento de tool calling bajo en coincidencia exacta (29,5%): no es fiable para produccion donde la precision de los argumentos sea critica.
- Riesgo de alucinacion no medido: no hay evaluacion de factualidad ni de tasas de alucinacion.
- Perfil de bajo rechazo: el autor admite que la posicion de bajo rechazo proviene del system profile; los riesgos de uso indebido no estan evaluados ni mitigados con evaluaciones de seguridad publicadas.
- Licencia Apache-2.0 heredada: se debe conservar el aviso de Apache; los elementos propios de THOX (system profile, Knowledge Pack, packaging) pueden tener condiciones no detalladas en la informacion disponible.
- Requisitos de memoria altos para ser un modelo "on-device": 7.427 MB de pico con contexto completo en Q4_K_M, lo que excluye dispositivos con menos de 12 GB de RAM.
- Zero descargas y zero likes en el momento de la consulta: proyecto muy reciente y sin validacion de la comunidad.
- El repositorio de Hugging Face contiene solo empaquetado y documentacion; los pesos reales se obtienen via Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Open-4B
- Ollama (build compartido): https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Imagenes de la model card:
  - https://huggingface.co/Thox-ai/ThoxIOS-Open-4B/resolve/main/assets/thox-ios-open-4b-badges.png
  - https://huggingface.co/Thox-ai/ThoxIOS-Open-4B/resolve/main/assets/thox-ios-open-4b-stack.png
  - https://huggingface.co/Thox-ai/ThoxIOS-Open-4B/resolve/main/assets/devices.png
  - https://huggingface.co/Thox-ai/ThoxIOS-Open-4B/resolve/main/assets/thox-ios-open-4b-accuracy.png
  - https://huggingface.co/Thox-ai/ThoxIOS-Open-4B/resolve/main/assets/thox-ios-open-4b-tools.png
  - https://huggingface.co/Thox-ai/ThoxIOS-Open-4B/resolve/main/assets/thox-ios-open-4b-tokens.png
