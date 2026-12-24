# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, orientada a la ejecucion en Apple Silicon. El modelo base es un transformer denso de 7.600 millones de parametros con una ventana de contexto de 1 millon de tokens, afinado para instrucciones (chat). Esta variante aplica cuantizacion afin de 8 bits con grupo de 64 y mantiene las normas, escalas y sesgos en BF16, lo que preserva la fidelidad numerica respecto al original.

El repo ocupa 8,1 GB y se distribuye en safetensors con la libreria `mlx`, por lo que solo es directamente utilizable en macOS con chips Apple (M1/M2/M3/M4). El atractivo inmediato es que permite ejecutar un modelo de 7B con 1M de contexto en un MacBook Air de 16 GB, algo inviable con el modelo en BF16. La cuantizacion reduce la divergencia KL media a 0,0013 sobre WikiText-2, con un 97,58 % de acuerdo top-1 frente a la referencia BF16.

El autor publica tambien una variante de 4 bits (4,39 GB) para equipos con menos memoria, lo que convierte este repositorio en una pieza practica para desarrolladores que quieran razonamiento de larga duracion, analisis de documentos extensos o generacion de codigo localmente sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2) |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) en el modelo base; en esta variante, segun hardware, 8K o 32K en configuraciones tipicas |
| Tipos de cuantizacion | 8 bits afin, grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only denso de la familia Qwen2.5, con 7.600 millones de parametros, atencion de escala completa (full attention), RoPE y GLU en las capas feed-forward. La version 1M extiende la ventana de atencion a 1.048.576 tokens mediante tecnicas de extension de contexto y se afina para chat (Instruct) con datos de instrucciones y alineamiento. No se dispone de cifras sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

La variante MLX-8bit no reentrena el modelo: aplica cuantizacion post-entrenamiento con cuantizacion afin de 8 bits y tamano de grupo 64. Xylolabs reporta fidelidad frente al BF16 evaluada con divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada, lo que permite usar esta cuantizacion sin degradar significativamente el comportamiento. El autor no describe innovaciones de arquitectura propias; la aportacion se limita al pipeline de cuantizacion y al empaquetado para `mlx_lm`.

## Capacidades

- Generacion de texto y conversacion multi-turno con formato instruct.
- Razonamiento sobre contextos muy largos (hasta 1M tokens en el modelo base, sujeto a la memoria disponible en MLX).
- Generacion de codigo, matematicas y analisis de texto.
- Soporte de function calling / tool calling heredado del modelo base Qwen2.5-Instruct.
- Capacidades multilingues (el modelo original Qwen2.5 es plurilingue; los idiomas concretos de esta variante figuran como no disponibles).
- Modo de razonamiento sin etiquetas especiales explicitas en la model card.
- No incluye vision ni audio: el pipeline es unicamente text-generation.

## Casos de uso

- Analisis de documentos extensos en local: procesar libros, contratos o informes de cientos de miles de tokens en un Mac con MLX, aprovechando la ventana de 1M del modelo base y la memoria reducida del formato 8 bits.
- Asistente de programacion en macOS: generar, revisar y refactorizar codigo en el editor con inferencia local, sin conexion a servidores, usando `mlx_lm.generate` o un cliente integrado.
- Atencion al cliente automatizada: mantener conversaciones multi-turno con contexto historico amplio, con un coste de memoria de 8,09 GB en el modelo.
- Investigacion academica: experimentos reproducibles en Apple Silicon con un modelo 7B cuantizado de alta fidelidad (KL 0,0013) para estudiar tecnicas de contexto largo.
- Chat local en entornos sin GPU: despliegue en MacBook Air/mini de 16 GB como asistente personal o chatbot de oficina.
- Generacion de resumenes y extraccion de informacion de corpus grandes: procesar lotes de documentos con un modelo que soporta contextos muy largos y cuantizacion que cabe en memoria unificada.
- Prototipado de agentes: usar el soporte de tool calling del modelo base para construir flujos multi-paso en local antes de migrar a produccion en GPU.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al BF16 en WikiText-2 y prosa reservada:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit afin g=64, normas/escalas/sesgos BF16) | 8,09 GB | 0,001335 | 97,58 % | 0,001089 | 98,08 % |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,028371 | 91,71 % | 0,021682 | 93,14 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: 8,09 GB de pesos en 8 bits; el contexto adicional consume memoria (la tabla del autor indica hasta 8K de contexto en 16 GB y hasta 32K en 24 GB o mas).
- Equipos recomendados: MacBook Air o Mac mini con 16 GB (contexto 8K); MacBook Pro o Mac mini con 24 GB o mas (contexto 32K); Mac Studio o Ultra con 48-256 GB para margen adicional.
- Solo Apple Silicon: la libreria MLX no se ejecuta en GPU NVIDIA/AMD; esta variante no cabe en consumer GPU tipo RTX 4090 sin conversion a otro formato.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.server` (API compatible con OpenAI) y scripts propios basados en MLX; no es compatible con vLLM, llama.cpp, Ollama o TGI sin reconversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs MLX 8-bit (este) | 7,6 B | 1M (8K/32K en MLX segun RAM) | MLX 8-bit safetensors, 8,09 GB | Apache 2.0 | HF, MLX |
| Xylolabs MLX 4-bit (OBS) | 7,6 B | 1M (segun RAM) | MLX 4-bit safetensors, 4,39 GB | Apache 2.0 | HF, MLX |
| Qwen2.5-7B-Instruct-1M (original) | 7,6 B | 1M | BF16 safetensors | Apache 2.0 | HF, vLLM, TGI |
| Qwen2.5-7B-Instruct | 7,6 B | 128K | safetensors / GGUF | Apache 2.0 | HF, vLLM, llama.cpp |

La comparativa con otros modelos de 7B de otros fabricantes (Llama 3.1 8B, Mistral 7B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el modelo base Qwen2.5 procede de un corpus web y puede reproducir sesgos; no se dispone de una auditoria especifica del autor.
- Alucinacion: como cualquier LLM de 7B, puede inventar hechos, citas o codigo; se recomienda validacion en produccion.
- Contexto efectivo en esta variante: aunque el modelo base admite 1M de tokens, la tabla del autor limita el uso practico a 8K (16 GB) o 32K (24 GB en adelante) segun la memoria unificada del equipo.
- Restricciones de plataforma: solo MLX/Apple Silicon; no es portable a CUDA sin conversion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original y las politicas de acceptation de Qwen.
- Idiomas concretos de esta variante no documentados; los avisos del modelo base sobre idiomas de baja representacion siguen aplicando.
- Cuantizacion: la perdida de precision es baja (KL 0,0013) pero no nula; no usar como referencia numerica absoluta.
- Considerar la caveat del recuento de parametros sin verificar: los datos de 7,6 B proceden del modelo base, no de una medicion de los pesos cuantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-mlx-8bit/
- Libreria MLX: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit/blob/main/BENCHMARKS.md
