# Rahspide/MNN-Pocket-0.3B-RU-GGUF

## Resumen

MNN-Pocket-0.3B-RU es un modelo de generacion de texto en ruso de 302.830.976 parametros (0,30 B) desarrollado por Rahspide, obtenido mediante preentrenamiento continuado sobre el modelo base taobao-mnn/MNN-Pocket-0.3B-Base, de arquitectura de tipo Qwen3. Su proposito no es conversacional: el modelo continua un prefijo de texto en lugar de responder a instrucciones, por lo que esta disenado para sugerencias de teclado, autocompletado y continuacion de texto en aplicaciones de escritorio y moviles.

La version publicada en este repositorio es una conversion a formato GGUF para su uso con llama.cpp, con cuatro niveles de cuantizacion que van desde 580 MB (F16) hasta 208 MB (Q4_1). El modelo fue entrenado con preentrenamiento continuado sobre 1.200 millones de tokens, con un reparto de 0,9 B en ruso, 0,204 B en ingles y 0,096 B en chino, lo que refleja un sesgo claro hacia el ruso manteniendo competencia residual en ingles y chino.

Su relevancia actual reside en el nicho de modelos ultraligeros para inferencia en dispositivo (edge computing): con 223 MB en Q4_K_M cabe en telefonos y sistemas embebidos, y el autor reporta velocidades de generacion de 88 tok/s en una CPU x86 de 16 hilos y de 47-52 tok/s en una CPU de servidor de 4 vCPU. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3 (modelo base taobao-mnn/MNN-Pocket-0.3B-Base) |
| Parametros totales | 302.830.976 (0,30 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q4_1 |
| Idiomas soportados | Ruso (principal), ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de taobao-mnn/MNN-Pocket-0.3B-Base, un transformer de tipo Qwen3 con 302,8 millones de parametros. Sobre esa base, Rahspide aplico preentrenamiento continuado con 1.200 millones de tokens: 0,9 B en ruso, 0,204 B en ingles y 0,096 B en chino. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo declarado es la continuacion de texto, no la conversacion, lo que es coherente con un entrenamiento puramente de modelado de lenguaje.

La innovacion tecnica destacable es el tokenizador byte-level: un token puede terminar en medio de un caracter cirilico, y es llama.cpp quien se encarga de bufferizar la secuencia UTF-8 parcial. Cualquier decodificador propio debe replicar ese comportamiento para evitar texto corrupto. La conversion a GGUF incluye cuatro variantes de cuantizacion optimizadas para despliegue en dispositivo, desde la referencia F16 hasta Q4_1 como la mas pequena.

## Capacidades

- Continuacion de texto en ruso: el modelo completa prefijos en lugar de responder a instrucciones, lo que lo hace adecuado para autocompletado y sugerencias.
- Generacion de texto en ingles y chino con menor calidad que en ruso, dado el desbalance del corpus de entrenamiento.
- Inferencia en dispositivo: el tamano de 208-223 MB en Q4 permite ejecucion en telefonos y sistemas embebidos.
- Compatibilidad con llama.cpp: soporta el endpoint de Hugging Face mediante `llama-cli -hf`.
- No dispone de tool calling ni function calling segun la informacion disponible.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- No esta disenado para conversacion multi-turno ni para seguir instrucciones.

## Casos de uso

- Autocompletado en teclados moviles: el modelo continua el prefijo que el usuario esta escribiendo en ruso; con 223 MB en Q4_K_M y 88 tok/s en CPU x86, es viable integrarlo en un teclado Android o iOS sin depender de la nube.
- Sugerencias de texto en editores: integrado en un editor de textos o correo para completar frases en ruso mientras el usuario escribe, aprovechando que el modelo continua en lugar de responder.
- Generacion de texto en sistemas embebidos: con 208 MB en Q4_1 cabe en dispositivos con poca memoria y CPU modesta (47-52 tok/s en 4 vCPU), adecuado para terminales de punto de venta o paneles industriales con interfaz en ruso.
- Prototipado rapido de funciones de NLP en ruso: al ser Apache 2.0 y ejecutable con llama.cpp, sirve para validar ideas de continuacion de texto antes de invertir en modelos mayores.
- Filtrado y expansion de consultas de busqueda: dado un prefijo de consulta en ruso, el modelo puede generar expansiones o continuaciones para mejorar la recuperacion en motores de busqueda locales.
- Educacion y demostraciones: modelo de bajo coste para ensenar tecnicas de cuantizacion GGUF y despliegue en edge sin requerir GPU.
- Generacion de texto auxiliar en aplicaciones multilingues con foco en ruso: cuando la aplicacion necesita completar texto en ruso pero tambien acepta entradas en ingles o chino, el modelo cubre los tres idiomas con distinta calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de velocidad con `llama-bench` (9 repeticiones, prompt de 512 tokens, generacion de 128 tokens, CPU x86 de 16 hilos, Ryzen 7 7735HS):

| Build | Procesamiento de prompt | Generacion |
|---|---|---|
| Q4_K_M | 472 ± 100 tok/s | 88 ± 15 tok/s |
| Q4_1 | 435 ± 60 tok/s | 87 ± 26 tok/s |
| Q8_0 | 742 ± 111 tok/s | 62 ± 18 tok/s |

El autor advierte que el host es compartido y que una segunda ejecucion dio hasta un tercio menos en velocidad de prompt; en una CPU de servidor de 4 vCPU las mismas builds dan 47-52 tok/s de generacion, con variacion del 20 % entre instancias. No se han medido cifras en telefono.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues; el modelo esta pensado para CPU. En GPU, Q4_K_M (223 MB) requeriria menos de 1 GB de VRAM incluyendo overhead.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede ejecutarlo sobradamente; tambien A100 o H100, aunque el modelo esta infrautilizado en ellas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en muchas integradas.
- Cabe en telefono: si, con Q4_K_M (223 MB) o Q4_1 (208 MB).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: 88 tok/s de generacion en CPU x86 de 16 hilos (Q4_K_M), 62 tok/s en Q8_0, y 47-52 tok/s en CPU de servidor de 4 vCPU. Cifras de telefono no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B-RU (este) | 0,30 B | no disponible | ru, en, zh | Apache 2.0 | GGUF, safetensors (base) |
| Qwen2.5-0.5B | 0,49 B | 32.768 tokens (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 0,36 B | 8.192 tokens (segun documentacion publica) | principalmente ingles | Apache 2.0 | safetensors, GGUF |

La comparativa con Qwen2.5-0.5B y SmolLM2-360M es orientativa por tamano; no se dispone de datos de benchmarks que permitan comparar calidad en ruso. La ventaja diferencial de este modelo es su especializacion en ruso y su tamano minimo (208 MB en Q4_1), mientras que las alternativas genericas ofrecen mayor contexto y mejor soporte multilingue pero peor rendimiento especifico en ruso para continuacion de texto.

## Limitaciones y advertencias

- No es un modelo conversacional: continua el prefijo en lugar de responder, por lo que no debe usarse como asistente de chat sin un prompt de continuacion adecuado.
- Sesgo linguistico: el 75 % del corpus es ruso, lo que degrada la calidad en ingles y chino.
- Riesgo de alucinacion: al ser un modelo de continuacion de texto, puede generar contenido factualmente incorrecto o incoherente, especialmente en dominios especializados.
- Longitud de contexto no documentada: se desconoce la ventana maxima soportada, lo que limita su uso en tareas que requieran contexto largo.
- Tokenizador byte-level: los decodificadores propios deben manejar secuencias UTF-8 parciales para evitar caracteres corruptos en cirilico.
- Sin benchmarks de calidad publicados: no hay evidencia cuantitativa de rendimiento en tareas estandar, lo que dificulta la comparacion con alternativas.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el modelo base taobao-mnn/MNN-Pocket-0.3B-Base debe verificarse por si tuviera condiciones adicionales.
- Mediciones de velocidad en host compartido: las cifras del autor tienen variabilidad de hasta un tercio, por lo que deben tomarse como indicativas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU
- Modelo base original: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-Base
- Log de mediciones llama-bench: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU/blob/main/review/llama_bench.log
