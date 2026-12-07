# w732857315/nncoss-Qwen3-0.6B

## Resumen

nncoss-Qwen3-0.6B es una coleccion de paquetes de inferencia en formato propietario `.nncoss` construidos sobre el modelo base Qwen/Qwen3-0.6B de Alibaba Qwen. No se trata de un modelo nuevo entrenado desde cero, sino de un conjunto de artefactos empaquetados para el motor de inferencia nncoss, que incluye el decodificador y el `tokenizer.json` en un unico fichero autocontenido, cargable tanto de forma nativa como via WASM.

El repositorio agrupa cinco variantes funcionales: un modelo de 4 bits calibrado con GPTQ y destilado (aproximadamente 4,25 bits por peso), una version Q8_0 convertida desde GGUF de llama.cpp, una version INT8 derivada del modelo ncnn, un ejemplo de fine-tuning LoRA con rango 8 y cuatro experimentos de edicion directa de pesos. Los cuatro experimentos de edicion de pesos obtuvieron puntuaciones inferiores al modelo sin editar y el autor los conserva unicamente como registro experimental, sin recomendarlos para uso.

La relevancia actual del repositorio es fundamentalmente de ingenieria de motores de inferencia: sirve como banco de pruebas reproducible para comparar el rendimiento de nncoss frente a llama.cpp y ncnn_llm ejecutando exactamente los mismos pesos cuantizados. El modelo base Qwen3-0.6B aporta 751.632.384 parametros y capacidades multilingues en chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), empaquetado en formato nncoss |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (GPTQ calibrado + destilacion, ~4,25 bit/peso), Q8_0 (bloques de 32 elementos), INT8 (bloques de 64 elementos), LoRA rango 8 fusionado a INT8 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncoss` (paquete unico con decodificador + tokenizer.json); pesos base en safetensors |
| Tamano del repositorio | 12,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. Sobre esa base, el autor aplica varias transformaciones. La variante Q4 emplea cuantizacion GPTQ con calibracion y posterior destilacion de las escalas de fila, las capas Norm y los sesgos, alcanzando aproximadamente 4,25 bits por peso. La variante Q8_0 se obtiene convirtiendo un GGUF generado con llama.cpp (commit 8e23278), preservando los codigos int8 byte a byte y expandiendo los coeficientes f16 a f32 de forma sin perdida, con bloques de 32 elementos y embeddings y LM Head tambien en INT8. La variante INT8 proviene del modelo `qwen3_0.6b_int8` de la libreria ncnn, con bloques de 64 elementos, embeddings en bf16 compartidos con el LM Head y un valor de RoPE theta de 100000 (frente a 1000000 del original).

El ejemplo LoRA entrena con `nncoss train` sobre el modelo Q4 usando el fichero de identidad incluido en el repositorio, con rango 8 y 40 pasos, fusionando despues el adaptador y almacenando el resultado en INT8. Los experimentos de edicion de pesos modifican directamente escalas de fila de 16 neuronas MLP (la llamada "puerta de recuperacion"), escalas de 8 cabezas KV y la puesta a cero de la neurona 2997 de la capa 1 del MLP. No se documenta en la informacion disponible el volumen de tokens de preentrenamiento, la composicion del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento basico heredados de Qwen3-0.6B, con soporte de modo no-thinking y thinking mediante etiquetas think.
- Comprension y generacion en chino e ingles.
- Ejecucion de preguntas de opcion multiple tipo examen (evaluado en GAOKAO-Bench).
- Inferencia nativa y via WASM gracias al formato `.nncoss` autocontenido.
- Capacidad de fine-tuning mediante LoRA con la herramienta `nncoss train`.
- Edicion directa de pesos a nivel de neurona, escala de fila y cabeza de atencion.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes en la informacion disponible.
- No se documenta capacidad de vision ni audio.

## Casos de uso

- Benchmarking de motores de inferencia: el repositorio permite comparar nncoss frente a llama.cpp y ncnn_llm ejecutando los mismos pesos Q8_0 e INT8, con metricas de prefill y decode por hilo, lo que facilita decisiones de seleccion de runtime en entornos CPU.
- Inferencia en dispositivos de bajos recursos: el modelo Q4 ocupa 330 MB, lo que permite desplegar un modelo de lenguaje funcional en equipos sin GPU dedicada o en entornos WASM dentro del navegador.
- Prototipado de asistentes conversacionales ligeros en chino e ingles: con 751 millones de parametros y un paquete unico, se puede integrar rapidamente en aplicaciones de escritorio o edge sin gestion de multiples ficheros.
- Investigacion en edicion de pesos: los experimentos incluidos (puerta de recuperacion, escalas de cabezas KV, ablacion de neuronas) sirven como material de referencia para estudiar como afectan modificaciones locales al comportamiento del modelo.
- Docencia y formacion en cuantizacion: las variantes Q4, Q8_0 e INT8 con hashes SHA-256 documentados permiten reproducir comparativas de precision y velocidad de forma verificable.
- Validacion de pipelines de fine-tuning: el ejemplo LoRA con `train.json` incluido demuestra el flujo completo de entrenamiento, fusion y empaquetado en un motor concreto.
- Evaluacion de calidad de cuantizacion: la comparacion frente a f32 (top-1 de 0,859, KL medio de 0,111, perplejidad de 9,489 a 9,676) sirve como referencia para calibrar expectativas de perdida en modelos pequenos.

## Benchmarks y rendimiento

Precision del modelo Q4 frente a f32 (7 textos internos, 908 posiciones):

| Metrica | Valor |
|---|---|
| Coincidencia top-1 | 0,859 |
| KL medio (f32 frente a Q4) | 0,111 |
| Perplejidad f32 | 9,489 |
| Perplejidad Q4 | 9,676 |

GAOKAO-Bench (9 materias, 108 preguntas, modo no-thinking, greedy, sin herramientas):

| Variante | Precision |
|---|---|
| qwen3-0.6b-q4 | 41,7 % |
| q4 + puerta de recuperacion | 35,2 % |
| q4 + puerta de recuperacion + bucle de repeticion | 36,1 % |
| q4 + solo bucle de repeticion | 30,6 % |

Velocidad en Intel Core i7-9750H (6 nucleos, AVX2, macOS 15; prompt de 256 tokens, 64 tokens generados; tokens/s):

| Framework | Prefill 6 hilos | Decode 6 hilos | Prefill 1 hilo | Decode 1 hilo |
|---|---|---|---|---|
| nncoss (Q8_0) | 276,3 / 275,9 | 37,9 / 41,2 | 87,5 / 86,0 | 27,3 / 28,0 |
| llama.cpp (Q8_0) | 206,6 / 179,8 | 32,3 / 36,1 | 64,2 / 64,7 | 14,3 / 14,5 |
| ncnn-MoE-Runtime + PR 28 | 46,1 / 40,3 | 26,8 / 26,1 | 12,7 / 10,2 | 6,4 |
| ncnn-MoE-Runtime original | 48,3 / 45,5 | 5,2 | 12,5 / 12,6 | 1,2 |

| Framework | Prefill 6 hilos | Decode 6 hilos | Prefill 1 hilo | Decode 1 hilo |
|---|---|---|---|---|
| nncoss (INT8) | 306,8 / 306,6 | 27,1 / 27,5 | 92,1 / 92,5 | 15,2 / 15,7 |
| ncnn_llm original | 400,7 / 397,2 | 16,7 / 17,0 | 103,7 / 103,0 | 15,1 / 15,0 |
| ncnn_llm + PR 61 | 397,1 / 396,3 | 29,9 / 30,1 | 102,5 / 102,7 | 17,6 / 17,5 |

## Requisitos de hardware

- VRAM/RAM estimada: Q4 aproximadamente 330 MB en disco; Q8_0 aproximadamente 682 MB; INT8 aproximadamente 791 MB. La inferencia en CPU es viable con estos tamanos.
- GPU recomendadas: no se documentan requisitos de GPU en la informacion disponible; las pruebas publicadas se realizaron en CPU (Intel Core i7-9750H con AVX2).
- Cabe en GPU consumer: si, dado el tamano de 0,6 mil millones de parametros y las cuantizaciones de 4 a 8 bits, cualquier GPU consumer moderna puede alojarlo, aunque no se aportan mediciones especificas.
- Opciones de despliegue: motor nncoss (nativo y WASM); los pesos de origen son compatibles con llama.cpp y ncnn_llm segun las conversiones documentadas.
- Latencia y throughput: ver tabla de benchmarks; en Q8_0 con 6 hilos, nncoss alcanza 37,9 a 41,2 tokens/s en decode y 276 tokens/s en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nncoss-Qwen3-0.6B | 751.632.384 | no disponible | Apache 2.0 | `.nncoss` | Paquetes para motor nncoss con variantes Q4, Q8_0, INT8 y LoRA |
| Qwen/Qwen3-0.6B | 751.632.384 | no disponible | Apache 2.0 | safetensors | Modelo base original de Alibaba Qwen |
| llama.cpp (runtime) | no aplica | no aplica | MIT | GGUF | Motor de referencia para los mismos pesos Q8_0 |
| ncnn_llm (runtime) | no aplica | no aplica | no disponible | ncnn | Motor de referencia para los mismos pesos INT8 |

La comparativa relevante es de motores de inferencia sobre los mismos pesos, no de modelos distintos: nncoss supera a llama.cpp en prefill (1,3 a 1,5 veces) y en decode (14 a 17 % con 6 hilos, aproximadamente 1,9 veces con 1 hilo) para Q8_0, mientras que ncnn_llm con la mejora PR 61 supera a nncoss en decode INT8 en torno al 10 % y mantiene ventaja en prefill.

## Limitaciones y advertencias

- Los cuatro experimentos de edicion de pesos obtienen resultados inferiores al modelo sin editar en GAOKAO-Bench (30,6 a 36,1 % frente a 41,7 %) y el autor no los recomienda para uso.
- El ejemplo LoRA esta entrenado solo 40 pasos sobre un conjunto de identidad y no constituye un modelo de proposito general; su perdida de 0,0044 refleja sobreajuste al conjunto de entrenamiento.
- El modelo base es de 0,6 mil millones de parametros, con capacidad de razonamiento limitada; la precision del 41,7 % en GAOKAO-Bench lo situa lejos de modelos de mayor tamano.
- Solo se declaran idiomas chino e ingles; el rendimiento en castellano no esta documentado.
- No se documenta la longitud de contexto soportada por el paquete nncoss.
- La inferencia requiere una version de nncoss con soporte de paquetes `.nncoss` (posterior al 2026-12-05); versiones anteriores no cargaran estos ficheros.
- La variante INT8 usa un valor de RoPE theta de 100000 en lugar de 1000000, lo que puede alterar el comportamiento en contextos largos respecto al modelo original.
- El rendimiento medido corresponde a una CPU concreta (i7-9750H, AVX2) y no es extrapolable directamente a otros procesadores o a GPU.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia original de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/w732857315/nncoss-Qwen3-0.6B
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Motor nncoss: https://github.com/732857315/nncoss
- Documentacion de formato: https://github.com/732857315/nncoss/blob/main/docs/format.md
- Documentacion de modelos: https://github.com/732857315/nncoss/blob/main/docs/models.md
- Experimentos de edicion: https://github.com/732857315/nncoss/blob/main/docs/brain-experiments.md
- Decisiones de diseno: https://github.com/732857315/nncoss/blob/main/docs/decisions.md
- Benchmarks: https://github.com/732857315/nncoss/blob/main/docs/benchmarks.md
- Dataset de resultados: https://huggingface.co/datasets/w732857315/nncoss
- Modelo school-r1: https://huggingface.co/w732857315/nncoss-Qwen3-0.6B-school
- PR 28 de ncnn-MoE-Runtime: https://github.com/crafcat7/ncnn-MoE-Runtime/pull/28
- PR 61 de ncnn_llm: https://github.com/futz12/ncnn_llm/pull/61
