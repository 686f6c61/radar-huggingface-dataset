# Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4

## Resumen

Arete-27B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo NousResearch/Arete-27B (a su vez un ajuste supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs y optimizada para ejecutarse en las NPU Tensix de Tenstorrent, en concreto en la plataforma Blackhole. El modelo conserva la arquitectura del original (un transformer de 27.356.728.560 parámetros con componentes DeltaNet) y sustituye los pesos de atención, DeltaNet y MLP por formatos de coma flotante en bloque bfloat4_b (BFP4) y bfloat8_b (BFP8), manteniendo el resto en bf16. El objetivo es claro: permitir inferencia de un modelo de 27B en hardware de aceleración específica con un consumo energético muy contenido y un tamaño de pesos reducido.

La relevancia de esta ficha reside en que no es un modelo nuevo, sino un artefacto de despliegue: el interés está en la cuantización BFP4/BFP8, en el pipeline de empaquetado para tt-metal/ttnn y en las métricas de calidad (KL frente a BF16) y de rendimiento (prefill y decode) publicadas por el autor. El repo ocupa 106 GB e incluye dos carpetas de formato, bfp4 (17,596 GB empaquetado) y bfp8 (30,963 GB empaquetado), con ficheros safetensors indexados y scripts de empaquetado y verificación.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. No obstante, la información disponible no detalla la composición del dataset de entrenamiento original ni los idiomas soportados de forma explícita, por lo que esos puntos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes DeltaNet (base: Qwen/Qwen3.8-27B, ajuste de NousResearch) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención, DeltaNet y MLP; LM head bfloat8_b; resto bf16) y BFP8 (bfloat8_b en atención, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexados), con metadatos de cuantización en quant4.json y model.safetensors.index.json; scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un ajuste supervisado de Qwen/Qwen3.8-27B. La arquitectura combina capas de atención con módulos DeltaNet y bloques MLP, y el artefacto aquí descrito no reentrena el modelo: aplica una cuantización de coma flotante en bloque (block floating point) sobre los pesos de atención, DeltaNet y MLP, dejando el resto en bf16. En la variante BFP4 el LM head se mantiene en bfloat8_b. El autor incluye un pipeline reproducible de empaquetado (pack_tensix.py) y verificación (verify_grid.py) que permite comprobar el round-trip de los valores empaquetados en el dispositivo.

La innovación técnica principal es la cuantización BFP orientada a los formatos nativos de tt-metal/ttnn (bfloat4_b y bfloat8_b), con metadatos por capa que indican el formato aplicado a cada matriz. La calidad de la cuantización se mide mediante divergencia KL frente a BF16 sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat: 0,02909 para BFP4 y 0,00071 para BFP8. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Razonamiento y respuesta a preguntas en formato instructivo, heredado del ajuste supervisado del modelo base.
- Capacidad de visión mencionada en la model card (torre de visión), aunque el autor indica que la torre de visión todavía no se ejecuta en el dispositivo Tensix.
- Capacidades multilingües: la evaluación de cuantización emplea inglés y coreano; el conjunto completo de idiomas no está disponible.
- Ejecución en hardware Tenstorrent Tensix (Blackhole) mediante tt-metal/ttnn y tt-forge.
- Compatibilidad con transformers para carga en bfloat16 con device_map automático.
- No se documenta soporte explícito de tool calling, function calling ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue en NPU Tenstorrent Blackhole: el modelo está empaquetado para tt-metal/ttnn y permite ejecutar un 27B en una chip Blackhole de una placa p300c con 8,6 tok/s de decode y 1.162 tok/s de prefill (pp512), lo que encaja en entornos de inferencia con restricciones de consumo (65 W en decode).
- Inferencia de bajo consumo energético: con 65 W en decode y pesos BFP4 de 17,596 GB, es adecuado para servidores edge o laboratorios donde la eficiencia energética prima sobre la latencia absoluta.
- Evaluación de cuantizaciones BFP: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y verificar la fidelidad numérica, útil para investigación en formatos de coma flotante en bloque.
- Generación de texto en inglés y coreano: la validación KL sobre WikiText-2 y Wikipedia coreana respalda su uso en tareas de generación y chat en esos idiomas, con una degradación medida de 0,02909 (BFP4) frente a BF16.
- Prototipado con transformers: la carga en bfloat16 con device_map="auto" permite validar el comportamiento del modelo en GPU antes de pasar al dispositivo Tensix.
- Investigación en arquitecturas híbridas atención-DeltaNet: al conservar la estructura del modelo base, sirve para estudiar el comportamiento de DeltaNet bajo cuantización agresiva.
- Integración en pipelines de tt-forge: el formato y los metadatos por capa facilitan la compilación y el despliegue en el stack de Tenstorrent.

## Benchmarks y rendimiento

Calidad de cuantización (KL frente a BF16, 16.240 posiciones de inglés y coreano):

| Formato | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---:|---:|
| Xylolabs BFP4 | 17,596 | 0,02909 |
| Xylolabs BFP8 | 30,963 | 0,00071 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, una chip de placa p300c, batch 1, decode sin MTP, traced decode, relojes de fábrica, media de 3 ejecuciones con tensix-runner en TT-NN 0.83.0):

| Formato | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 | 1.162 | 440,4 | 8,6 | 8,6 | 65,0 |

El autor indica que en el dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos (donde uno difiere, los dos logits superiores de transformers quedan dentro de un paso de bfloat16). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de pesos empaquetado es de 17,596 GB (BFP4) y 30,963 GB (BFP8), a lo que hay que añadir la caché KV y el resto de tensores en bf16.
- GPU recomendadas: no disponibles; el artefacto está orientado a NPU Tenstorrent Tensix (Blackhole, TT-QuietBox 2, placa p300c).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; la carga en transformers se hace en bfloat16 con device_map="auto", lo que requiere memoria suficiente para el modelo en bf16.
- Opciones de despliegue: transformers (bfloat16), tt-metal/ttnn (v0.81.1 para el demo qwen38_27b_qb2), tensix-runner y tt-forge; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: prefill pp512 de 1.162 tok/s, primer token en 440,4 ms con prompt de 512 tokens, decode de 8,6 tok/s tanto a tg128 como a profundidad 4096, con 65 W en decode (BFP8 en Blackhole).
- Almacenamiento: el repo completo ocupa 106 GB; cada carpeta de formato se descarga por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4 | 27,36B | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face |
| NousResearch/Arete-27B (base) | 27,36B | no disponible | bf16 | no disponible en la información | Hugging Face |
| Qwen/Qwen3.8-27B (base del base) | 27B | no disponible | bf16 y cuantizaciones estándar | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento frente a estas alternativas; la única comparación publicada es la KL frente a BF16 del propio modelo base.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible frente a BF16 (KL media de 0,02909), superior a la de BFP8 (0,00071); para tareas sensibles a la precisión conviene usar BFP8 o bf16.
- La torre de visión no se ejecuta en el dispositivo Tensix según el autor; las capacidades multimodales quedan limitadas al entorno transformers.
- El rendimiento en decode es bajo en términos absolutos (8,6 tok/s) y no mejora con la profundidad de contexto (8,6 tok/s a 4096), lo que limita su uso en aplicaciones interactivas de alta demanda.
- Solo se valida texto en inglés y coreano; el resto de idiomas no está documentado.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia del modelo base y a NOTICE para los cambios; conviene revisar ambos.
- El artefacto depende de versiones concretas del stack (TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0, tt-metal v0.81.1), lo que puede complicar la reproducibilidad en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo base del base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/LICENSE
