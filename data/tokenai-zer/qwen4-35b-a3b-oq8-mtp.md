# TokenAI-zer/Qwen4-35B-A3B-oQ8-mtp

## Resumen

Qwen4-35B-A3B-oQ8-mtp es una cuantizacion no oficial en formato oMLX oQ8 del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba), empaquetada por el usuario independiente TokenAI-zer para ejecucion en Apple Silicon. Se trata de un transformer MoE multimodal (image-text-to-text) que conserva el codificador de vision y la cabeza MTP (multi-token prediction) que oMLX Lightning MTP emplea para decodificacion especulativa. El checkpoint empaquetado ocupa 57,79 GiB (62,05 GB) repartidos en 13 archivos safetensors y emplea 8,736 bits efectivos por peso en el conjunto del modelo.

La relevancia de esta variante es practica: permite ejecutar en un Mac con memoria unificada un modelo cuyo peso logico asciende a 56.823 millones de parametros, manteniendo capacidades multimodales y decodificacion especulativa. El modelo base declara una longitud de contexto de 1.048.576 tokens en su configuracion, si bien el contexto usable depende de la memoria disponible. La arquitectura combina capas Gated DeltaNet y Qwen Sparse Attention en proporcion 3:1, con 256 expertos enrutados (top-8 mas un experto compartido) y una tabla de embeddings n-gram en la capa 2.

Esta ficha describe exclusivamente la cuantizacion oQ8-mtp; las variantes oQ4-mtp y oQ6-mtp del mismo autor reducen el tamano a 32,80 GiB y 45,38 GiB respectivamente, a costa de menor fidelidad respecto al release BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal con capas Gated DeltaNet y Qwen Sparse Attention 3:1, 40 capas, hidden size 2048) |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados mas un experto compartido; el autor no publica el recuento activo) |
| Longitud de contexto | 1.048.576 tokens en config; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oMLX oQ8 (Affine 8-bit, grupo 64 y grupo 32); 8,736 bits efectivos por peso en el checkpoint completo |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (no GGUF, no PyTorch); 13 shards, 57,79 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 40 capas que alterna capas Gated DeltaNet y Qwen Sparse Attention en una proporcion 3:1, con un tamano oculto de 2048. El bloque MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido, y en la capa 2 se inserta una tabla de embeddings n-gram de 20,480B de pesos logicos. El codificador de vision aporta 0,447B de parametros y se conserva en BF16 dentro de esta cuantizacion. La cabeza MTP, de 0,859B de parametros, se mantiene con la opcion preserve-MTP de oQ en Affine 8-bit grupo 64, lo que habilita la decodificacion especulativa de oMLX Lightning MTP.

La cuantizacion se genero a partir del release BF16 del modelo base (revision `849378c`) con oMLX oQ8 y grupo por defecto de 64. oQ asigna a la tabla de embeddings n-gram un ancho de bits propio (9,00 bits/peso, grupo 32) separado del resto del modelo, al tratarse de una tabla de busqueda grande y menos sensible que el decodificador. El desglose por formato es: Affine 8-bit grupo 64 para 34,537B de pesos (8,50 bits/peso), Affine 8-bit grupo 32 para 20,480B (9,00 bits/peso), Affine 8-bit grupo 128 para 1,336B (8,25 bits/peso) y BF16 para 0,470B (16,00 bits/peso). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento configurable (`reasoning_effort`, con valor bajo en las pruebas del autor).
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text) mediante el codificador de vision conservado en BF16.
- Decodificacion especulativa mediante la cabeza MTP y oMLX Lightning MTP con profundidad adaptativa.
- Generacion de codigo: las pruebas del autor emplean prompts de programacion en Python con type hints, docstring y tests de pytest.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- Soporte de contexto largo: la configuracion declara 1.048.576 tokens, sujeto a memoria disponible.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Asistencia de programacion en local sobre Mac: el modelo genera funciones Python completas con type hints, docstring y tests, como demuestra el prompt de prueba del autor; la decodificacion especulativa con MTP acelera la generacion de codigo en Apple Silicon.
- Procesamiento de documentos con imagenes: al conservar el codificador de vision, puede recibir capturas, diagramas o paginas escaneadas junto con instrucciones de texto para extraer o resumir informacion.
- Analisis de repositorios y contexto largo: con una ventana declarada de hasta 1.048.576 tokens, es adecuado para tareas que requieren ingerir grandes volumenes de texto, siempre que la memoria unificada del equipo lo permita.
- Prototipado e investigacion en local: permite evaluar un MoE multimodal de 56,8B parametros en un solo equipo Apple Silicon sin depender de GPUs de datacenter.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en flujos de revision o generacion de tests en entornos macOS, con la salvedad de que no se documenta tool calling.
- Trabajo bilingue ingles-chino: traduccion, redaccion y resumen en esos dos idiomas, que son los unicos declarados en los metadatos.
- Experimentacion con decodificacion especulativa: la cabeza MTP preservada permite medir tasas de aceptacion de borradores (73,2% a 81,4% en las pruebas del autor) y ajustar la profundidad adaptativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que estas variantes no tienen resultados de benchmark posteriores a la cuantizacion.

Los unicos datos de rendimiento disponibles son las pruebas de velocidad del autor en un Apple M5 Max (CPU de 18 nucleos, GPU de 40 nucleos, 128 GB de memoria unificada), macOS 27.2.1, oMLX 0.8.5, con `reasoning_effort` bajo, temperatura 1.0, top_p 0.95, top_k 20, max_tokens 4096 y una peticion simultanea:

| Variante | Ejecucion | Tokens generados | Tokens de razonamiento | Velocidad de decodificacion | Borradores MTP aceptados |
|---|---|---|---|---|---|
| oQ8-mtp | 1 | 853 | 40 | 136,0 tok/s | 73,2% |
| oQ8-mtp | 2 | 1.270 | 567 | 154,7 tok/s | 81,4% |
| oQ8-mtp | 3 | 1.821 | 1.017 | 182,6 tok/s | 80,0% |

Media de las tres ejecuciones cortas: 157,8 tok/s (rango 136 a 183). Para comparar, oQ4-mtp alcanza 185,1 tok/s y oQ6-mtp 186,1 tok/s en la misma prueba. El autor advierte que son ejecuciones cortas de una sola peticion, no una suite de benchmarks, y que la velocidad cae a medida que crece el contexto.

## Requisitos de hardware

- VRAM o memoria unificada: el directorio del modelo ocupa 57,80 GiB (62,06 GB); se necesita un equipo con al menos esa capacidad mas margen para el contexto y el runtime. Las pruebas se realizaron con 128 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor valida Apple M5 Max (40 nucleos de GPU, 128 GB). No se documenta soporte para A100, H100 ni RTX 4090, ya que el formato es MLX y no GGUF ni PyTorch.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (el formato es exclusivo de MLX). No es ejecutable en GPUs NVIDIA consumer con este checkpoint.
- Opciones de despliegue: oMLX 0.8.5 o superior con Trust Remote Code activado; el tokenizador requiere `tiktoken`, que oMLX incluye. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 157,8 tok/s de media en decodificacion (rango 136 a 183) en M5 Max con MTP activo y profundidad adaptativa por defecto; el rendimiento disminuye con contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8-mtp (esta ficha) | 56,823B totales | 1.048.576 tokens en config | MLX safetensors, Apple Silicon | apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-oQ6-mtp | no disponible (mismo modelo base) | 1.048.576 tokens en config | MLX safetensors, 45,38 GiB | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-oQ4-mtp | no disponible (mismo modelo base) | 1.048.576 tokens en config | MLX safetensors, 32,80 GiB | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base BF16) | 56,823B totales | 1.048.576 tokens en config | safetensors BF16 | apache-2.0 | Hugging Face |

Las tres variantes oQ comparten arquitectura, contexto y licencia; difieren en tamano (32,80, 45,38 y 57,80 GiB), bits efectivos por peso (4,958, 6,859 y 8,736) y velocidad de decodificacion medida (185,1, 186,1 y 157,8 tok/s). No se dispone de datos de benchmarks de precision para comparar la calidad entre variantes ni frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- Cuantizacion con perdida: el autor no publica resultados de benchmarks posteriores a la cuantizacion, por lo que la degradacion de calidad respecto al BF16 no esta cuantificada.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`), lo que implica revisar y confiar en ese codigo antes de cargar el modelo.
- Dependencia de oMLX 0.8.5 o superior: no funciona en versiones anteriores ni en otros runtimes (vLLM, llama.cpp, Ollama, TGI).
- Exclusivo de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA o AMD.
- Contexto usable limitado por memoria: aunque la configuracion declara 1.048.576 tokens, en la practica el contexto efectivo depende de la memoria unificada disponible.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- Modelo no oficial: el autor no esta afiliado a Qwen ni a Alibaba; la licencia apache-2.0 se hereda del modelo base, cuyo texto se enlaza en el repositorio.
- Sin adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Las mediciones de velocidad son ejecuciones cortas de una sola peticion, no una suite de benchmarks, y las respuestas no fueron evaluadas por correccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante oQ4-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ4-mtp
- Variante oQ6-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ6-mtp
