# Xylolabs/Qwen3-4B-MLX-3bit

## Resumen

Qwen3-4B-MLX-3bit es una cuantizacion a 3 bits en formato MLX affine del modelo Qwen/Qwen3-4B, publicada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El modelo base es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings) desarrollado por el equipo Qwen, con 36 capas y atencion GQA (32 cabezas de consulta y 8 de clave/valor).

La cuantizacion emplea OBS/GPTQ con un mapa de precision mixta: las proyecciones MLP se cuantizan a 3 bits con grupo de 64, las capas de atencion y las capas tempranas/tardias sensibles a una mezcla de 4 y 3 bits, los embeddings y el LM head a 6 bits, y los RMSNorm se mantienen en BF16. El resultado pesa 2,039 GB (4,05 bits por peso), lo que permite cargar el modelo en equipos Apple con 8-16 GB de memoria unificada.

Su relevancia actual radica en que ofrece, con una perdida de fidelidad medida (KL de 0,157 en WikiText-2 y 84,89 % de coincidencia top-1 frente al BF16), las capacidades de Qwen3 (modo thinking y no-thinking, tool calling, agentes, mas de 100 idiomas y 32.768 tokens de contexto nativo) en un formato ejecutable con `mlx-lm` en portatiles y equipos de sobremesa de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA |
| Parametros totales | 4,0 B (3,6 B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 3-bit MLX affine con precision mixta (OBS/GPTQ); tambien disponibles variantes 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun la model card de Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 2,039 GB, 4,05 bits por peso |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso con 36 capas, 32 cabezas de consulta y 8 cabezas de clave/valor (GQA), entrenado en dos fases: preentrenamiento y postentrenamiento. La model card de Qwen3 destaca el soporte de conmutacion entre modo thinking (razonamiento logico, matematicas y codigo) y modo no-thinking (dialogo general) dentro del mismo modelo, asi como mejoras en alineacion con preferencias humanas y capacidades de agente. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion de Xylolabs aplica OBS/GPTQ con un mapa de precision por grupos de capas: MLP (gate, up y down proj) a 3 bits, atencion y capas sensibles a 4/3 bits mixtos, embeddings y LM head a 6 bits, y RMSNorm en BF16, todos con tamano de grupo 64. La evaluacion de fidelidad se realizo frente a Qwen3-4B en BF16 con `step=1024`, midiendo divergencia KL y coincidencia top-1 en WikiText-2 y en un conjunto held-out.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento logico, matematicas y generacion de codigo, con modo thinking activable mediante etiquetas think.
- Conmutacion entre modo thinking y modo no-thinking en el mismo modelo.
- Tool calling y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Soporte multilingue de mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Alineacion orientada a escritura creativa, role-playing y seguimiento de instrucciones.
- Capacidad de procesamiento de texto largo hasta 32.768 tokens nativos (131.072 con YaRN).

## Casos de uso

- Asistente local en portatiles Apple: el modelo cabe en 2,039 GB de pesos, por lo que puede ejecutarse en un Mac con 8 GB de memoria unificada usando `mlx-lm`, sin conexion a la nube.
- Atencion al cliente automatizada: con 32.768 tokens de contexto nativo, puede gestionar conversaciones multi-turno con historial extenso y documentos de referencia en el prompt.
- Generacion de codigo en editor local: el soporte de tool calling y modo thinking permite integrarlo en asistentes de programacion que ejecutan herramientas locales (linters, tests) sin enviar codigo a servicios externos.
- Procesamiento de documentos en el dispositivo: resumen y extraccion de informacion de contratos o informes de hasta decenas de miles de tokens, adecuado para flujos con requisitos de privacidad.
- Agentes de automatizacion personal: el soporte de function calling y razonamiento multi-paso habilita agentes que consultan calendarios, correo o APIs locales en un Mac.
- Traduccion y asistencia multilingue: los mas de 100 idiomas soportados permiten tareas de traduccion y reescritura en flujos editoriales o de soporte.
- Prototipado de investigacion en Apple Silicon: permite evaluar el comportamiento de Qwen3-4B en modo thinking/no-thinking con un consumo de memoria muy reducido antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente a Qwen3-4B BF16 (step=1024), segun la model card del autor:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | no disponible |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a su blog, GitHub y documentacion para evaluaciones del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,039 GB de pesos; en la practica, entre 2,5 y 4 GB de memoria unificada para inferencia con cache KV, segun longitud de contexto.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es ejecutable en GPU NVIDIA o AMD con este formato.
- Cabe en equipos consumer Apple: si, en Mac con 8 GB de memoria unificada o superior.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX), con el comando `mlx_lm.generate`; tambien integrable en aplicaciones Python mediante la API de `mlx-lm`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no cargan pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-3bit | 4,0 B | 32.768 (131.072 con YaRN) | MLX, 3-bit mixto (2,039 GB) | Apache 2.0 | Cuantizacion OBS/GPTQ para Apple Silicon; KL 0,157 en WikiText-2 |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,0 B | 32.768 (131.072 con YaRN) | MLX, 4-bit (2,318 GB) | Apache 2.0 | Mismo autor; KL 0,060 en WikiText-2, 89,18 % top-1 |
| Qwen/Qwen3-4B (BF16) | 4,0 B | 32.768 (131.072 con YaRN) | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar; requiere aproximadamente 8 GB en BF16 |
| Xylolabs/Qwen3-4B-MLX-6bit | 4,0 B | 32.768 (131.072 con YaRN) | MLX, 6-bit (3,366 GB) | Apache 2.0 | Mismo autor; KL 0,004 en WikiText-2, 97,16 % top-1 |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida medible de fidelidad: KL de 0,157 en WikiText-2 y 84,89 % de coincidencia top-1, frente a 0,004 y 97,16 % en la variante de 6 bits. Para tareas sensibles a precision (matematicas, codigo, razonamiento largo) conviene usar 4, 6 u 8 bits.
- El modelo esta limitado a Apple Silicon y a la libreria MLX; no puede desplegarse en infraestructura NVIDIA ni con servidores de inferencia estandar como vLLM o TGI.
- La model card advierte de riesgo de repeticiones infinitas si no se ajustan los parametros de muestreo; recomienda `presence_penalty` de 1,5.
- Riesgo de alucinacion inherente a los modelos de 4.000 millones de parametros, mayor en modo thinking con cadenas largas.
- El contexto nativo es de 32.768 tokens; ampliarlo a 131.072 requiere configuracion YaRN y aumenta el consumo de memoria de la cache KV.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero debe conservarse el aviso de licencia y atribucion.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; las cifras de tamano y memoria deben tomarse de la model card del autor.
- No se dispone de evaluacion de sesgos ni de benchmarks de tareas para esta cuantizacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- arXiv 2309.00071: https://arxiv.org/abs/2309.00071
- arXiv 2505.09388: https://arxiv.org/abs/2505.09388
