# TernaryNet/T-Inkling2-Mini-GGUF

## Resumen

T-Inkling2-Mini-GGUF es una cuantizacion ternaria del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por TernaryNet para su uso con una bifurcacion propia de llama.cpp. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26.072 millones de parametros totales, y esta version comprime los pesos de los expertos enrutados a formatos ternarios (T3_1, 1,75 bits por peso) y de cinco niveles (P5_1, 2,5 bits por peso), reduciendo el fichero de unos 20 GB del checkpoint original NVFP4 a 7,78 GB.

La relevancia de esta publicacion radica en que demuestra que es posible ejecutar un MoE de 26B con contexto de hasta 1.048.576 tokens en hardware relativamente modesto: el modelo completo cabe en 7,78 GB, lo que permite su despliegue en GPU de consumo con suficiente VRAM. Ademas, el autor incluye un cabezal de borrador DSpark para decodificacion especulativa y una tecnica opcional de contraste de bucles (LoopCD) que reduce el razonamiento entre un 10 y un 25 por ciento.

El modelo esta licenciado bajo Apache 2.0, lo que facilita su uso comercial, y esta orientado a tareas conversacionales, razonamiento y llamadas a herramientas. No obstante, requiere compilar una bifurcacion especifica de llama.cpp (rama `inkling`, release `inkling-v1-036fa84`), ya que los tipos de peso T3_1 y P5_1 no forman parte de llama.cpp upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con pesos ternarios y de cinco niveles en expertos enrutados |
| Parametros totales | 26.072.434.176 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | T3_1 (ternario, 1,75 bits/peso), P5_1 (cinco niveles, 2,50 bits/peso), Q5_0 (5,5 bits/peso) en atencion, cabeza de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `T-Inkling2-Mini.gguf`, 7,78 GB); cabezal DSpark en GGUF Q8_0 (452.934.304 bytes) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos (MoE) con 26.072 millones de parametros totales. La version ternaria de TernaryNet almacena aproximadamente la mitad de los expertos enrutados en formato T3_1 (codigos ternarios {-1, 0, 1} con una escala fp16 por cada 128 pesos, 1,75 bits por peso) y la otra mitad en formato P5_1 (codigos de cinco niveles {-2..2} con una escala fp16 por cada 128 pesos, 2,50 bits por peso). La atencion, la cabeza de salida y los embeddings se mantienen en Q5_0 (5,5 bits por peso), mientras que las normas, el router y los pesos de bucle y posicion relativa conservan el formato original.

El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Como innovaciones tecnicas destacables, la publicacion incluye LoopCD (contraste de la pasada final del bucle con la primera, que acorta el razonamiento entre un 10 y un 25 por ciento a costa de un 9 a 14 por ciento mas de latencia de decodificacion y un 12,5 por ciento mas de cache de atencion) y un cabezal de borrador DSpark para decodificacion especulativa que permite generar 3 o 4 tokens por paso. El modelo expone un campo `reasoning_effort` con niveles `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh` y `max`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento de multiples pasos con modo de pensamiento configurable mediante `reasoning_effort`.
- Llamadas a herramientas (tool calling) con respuestas en formato OpenAI en el endpoint `/v1/chat/completions`, sin necesidad de flag de plantilla de chat.
- Razonamiento matematico y logico complejo, con respuestas largas en tareas dificiles (se recomienda permitir al menos 64k tokens de salida).
- Decodificacion especulativa opcional mediante el cabezal DSpark, con 3 o 4 tokens borrador por paso.
- Capacidad de acortar el razonamiento con LoopCD, util para reducir coste en produccion.
- Solo texto: esta version no incluye fichero de proyector de imagenes.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens) gracias a su ventana de contexto, lo que permite mantener historiales extensos de cliente sin truncar.
- Generacion de codigo en produccion: soporta tool calling y se integra en pipelines mediante el endpoint compatible con OpenAI, permitiendo invocarlo desde orquestadores existentes sin cambios de API.
- Analisis de documentos extensos: con contexto de un millon de tokens, puede procesar informes, expedientes o bases de codigo completas en una sola pasada.
- Agentes autonomos de multiples pasos: el campo `reasoning_effort` permite ajustar el nivel de razonamiento segun la complejidad de la tarea, y el modo `none` reduce coste en tareas simples.
- Asistente de razonamiento matematico y logico: adecuado para resolver problemas que requieren cadenas de pensamiento largas, con la precaucion de reservar suficientes tokens de salida.
- Despliegue en hardware de consumo: con 7,78 GB de pesos, cabe en GPU de consumo con VRAM suficiente, lo que permite prototipado local y entornos de desarrollo sin GPU de datacenter.
- Servicio de inferencia de bajo coste: la cuantizacion ternaria reduce el uso de memoria y permite servir el modelo en una sola GPU con buenos ratios de throughput (234 tokens/s de decodificacion en RTX PRO 6000).

## Benchmarks y rendimiento

La model card incluye una tabla de velocidades medida con `llama-bench` (prompt de 512 tokens, 128 tokens generados) y con `llama-server` para la columna del cabezal de borrador:

| Dispositivo | Prompt (tok/s) | Decode (tok/s) | Decode con LoopCD | Decode con cabezal de borrador |
|---|---|---|---|---|
| NVIDIA RTX PRO 6000 | 8.609 | 234 | 202 | 344 |
| NVIDIA H100 | 6.044 | 219 | 192 | 280 |
| NVIDIA L40S | 6.438 | 147 | 126 | 210 |
| Apple M2 Pro (Metal) | 296 | 32,5 | 29,7 | 36,3 |

La model card menciona que se ejecutaron benchmarks comparativos frente al modelo original en formato NVFP4 (GPQA-Diamond, LiveCodeBench, ARC-AGI-1, BigCodeBench) con `top_k: 8`, pero los resultados numericos de esa comparacion no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 7,78 GB; un solo slot de 262.144 tokens consume 23,2 GB en RTX PRO 6000 incluyendo pesos. El consumo crece con el valor de `-c` (contexto total).
- GPU recomendadas: NVIDIA RTX PRO 6000, H100, L40S; Apple M2 Pro con Metal.
- Cabe en GPU de consumo: si, siempre que se disponga de VRAM suficiente para pesos mas cache de contexto; el modelo completo en 7,78 GB es viable en tarjetas de gama alta de consumo.
- Opciones de despliegue: exclusivamente la bifurcacion de llama.cpp de TernaryNet (rama `inkling`, release `inkling-v1-036fa84`, solo codigo fuente, sin binarios precompilados). llama.cpp upstream no puede cargar el fichero. Compilacion con `-DGGML_CUDA=ON` o `-DGGML_METAL=ON`.
- Latencia y throughput: ver tabla de benchmarks; la decodificacion con cabezal de borrador alcanza 344 tok/s en RTX PRO 6000 y 280 tok/s en H100. LoopCD reduce el throughput entre un 9 y un 14 por ciento.
- Nota: es obligatorio pasar `-c` al servidor, ya que el modelo dimensiona su cache segun ese valor. Con `-np 1` para un unico usuario.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Inkling2-Mini-GGUF (este) | 26.072 M | 1.048.576 | GGUF ternario (7,78 GB) | Apache 2.0 | Hugging Face, requiere fork de llama.cpp |
| Inkling 2 Mini (original) | 26.072 M | 1.048.576 | NVFP4 GGUF (~17,6 GB) / checkpoint ~20 GB | Apache 2.0 | Hugging Face, ggml-org |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos numericos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una bifurcacion no oficial de llama.cpp (rama `inkling`); llama.cpp upstream no carga los tipos T3_1 y P5_1. Solo hay codigo fuente, sin binarios precompilados.
- Solo texto: no incluye proyector de imagenes en esta version.
- La cuantizacion ternaria puede degradar la calidad frente al checkpoint original; la model card no publica la comparacion numerica completa de benchmarks.
- El modo de pensamiento `none` acorta el razonamiento pero no lo elimina por completo.
- Las respuestas en tareas de razonamiento dificiles son largas; se recomienda reservar al menos 64k tokens de salida para evitar truncamientos.
- El uso del cabezal de borrador DSpark puede producir salidas no identicas token a token respecto a la ejecucion sin el, debido al cambio de forma del lote en la verificacion.
- LoopCD incrementa el uso de cache de atencion un 12,5 por ciento y ralentiza la decodificacion entre un 9 y un 14 por ciento.
- Los parametros de muestreo del servidor difieren de los usados en los benchmarks (temperatura 0,8, top-k 40, top-p 0,95, min-p 0,05 por defecto); para reproducir resultados hay que pasar los flags indicados.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse en el repositorio original de Thinking Machines Lab.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Bifurcacion de llama.cpp: https://github.com/TernaryNet/llama.cpp (rama `inkling`)
- Release de la bifurcacion: https://github.com/TernaryNet/llama.cpp/releases/tag/inkling-v1-036fa84
- Documentacion de la bifurcacion: https://github.com/TernaryNet/llama.cpp/blob/inkling/docs/inkling2.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
