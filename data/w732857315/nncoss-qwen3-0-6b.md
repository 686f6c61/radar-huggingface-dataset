# w732857315/nncoss-Qwen3-0.6B

## Resumen

nncoss-Qwen3-0.6B es una coleccion de paquetes de inferencia en formato propietario `.nncoss` derivados del modelo base Qwen/Qwen3-0.6B de Alibaba Qwen. El autor, w732857315, empaqueta el decodificador y el `tokenizer.json` en un unico fichero cargable por el motor nncoss (nativo y WASM), y publica variantes en 4 bits (GPTQ calibrado y destilado), Q8_0, INT8, un ejemplo de fine-tuning LoRA y cuatro experimentos de edicion directa de pesos.

El proposito principal no es ofrecer un modelo nuevo con capacidades superiores, sino servir de banco de pruebas reproducible para el motor nncoss: comparativas de velocidad frente a llama.cpp y ncnn_llm con los mismos pesos, validacion de precision de la cuantizacion Q4 y registro de experimentos de edicion de pesos. El modelo base Qwen3-0.6B es un transformer denso de 751.632.384 parametros (segun safetensors) con ventana de contexto nativa de 32.768 tokens y modo de razonamiento opcional mediante etiquetas think.

La relevancia actual es acotada: se trata de un artefacto de investigacion con 57 descargas y 0 likes, util para quien quiera evaluar el motor nncoss o reproducir los experimentos de edicion de pesos, no como sustituto de los pesos oficiales de Qwen3-0.6B para produccion. Los propios resultados publicados muestran que las cuatro ediciones de pesos empeoran el rendimiento frente al modelo sin editar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), empaquetado en formato `.nncoss` |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen3-0.6B (no verificado en los paquetes) |
| Tipos de cuantizacion | Q4 (GPTQ calibrado + destilacion de scales, Norm y bias, ~4,25 bit/peso), Q8_0 (bloques de 32 elementos, coeficientes f16 expandidos a f32), INT8 (bloques de 64 elementos, embeddings en bf16), LoRA rank 8 fusionado y guardado en INT8 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncoss` (contenedor propio con decodificador y `tokenizer.json`); los GGUF Q8_0 originales se han retirado del repo |
| Tamano del repo | 12,1 GB (incluye 8 ficheros `.nncoss` y sus hashes) |
| Fecha de creacion | 2026-11-27 |
| Ultima actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3 con atencion por cabezas KV agrupadas y RoPE. El paquete INT8 procedente de ncnn usa theta de RoPE 100000 (el valor que emplea ncnn_llm en la practica), mientras que el original de Qwen3 usa 1000000; esta discrepancia esta documentada por el autor y conviene tenerla en cuenta al comparar resultados.

No hay entrenamiento desde cero: las variantes derivan del checkpoint oficial mediante cuantizacion y edicion. La variante Q4 se obtiene con calibracion GPTQ y una posterior destilacion de las scales de fila, las normas y los bias para recuperar precision. La variante Q8_0 se genera con `convert_hf_to_gguf.py --outtype bf16` y `llama-quantize ... Q8_0` de llama.cpp (commit 8e23278) y se convierte a `.nncoss` conservando los codigos int8 byte a byte. La variante INT8 proviene del modelo `qwen3_0.6b_int8` de la libreria ncnn. El ejemplo LoRA entrena 40 pasos con rank 8 sobre el Q4 usando el fichero de identidad `crates/nncoss-train/examples/identity.jsonl` del propio repositorio nncoss. Las cuatro ediciones de pesos son intervenciones manuales: modificacion de scales de fila en 16 neuronas MLP (puerta de recuperacion), reduccion a la mitad o ampliacion 1,5x de las scales de 8 cabezas KV (bucle de repeticion) y puesta a cero de la neurona 2997 de la capa 1 del MLP.

## Capacidades

- Generacion de texto y razonamiento basico heredados de Qwen3-0.6B, con modo de razonamiento opcional mediante etiquetas think en el modelo base.
- Comprension y generacion en chino e ingles; el modelo base declara soporte multilingue mas amplio, pero la model card solo lista zh y en.
- Generacion de codigo y matematicas a nivel de modelo pequeno (0,6B), adecuado para tareas guiadas y no para razonamiento complejo.
- Carga nativa y en WebAssembly a traves del motor nncoss, sin fichero de tokenizer separado.
- Paquete autocontenido: decodificador y `tokenizer.json` en un unico fichero, con SHA-256 publicados para verificacion.
- Ejemplo de fine-tuning LoRA reproducible con `nncoss train` (rank 8, 40 pasos) que demuestra el flujo de entrenamiento del motor.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta model card.

## Casos de uso

- Evaluacion comparativa de motores de inferencia: usar los paquetes Q8_0 e INT8 para replicar las tablas de velocidad frente a llama.cpp y ncnn_llm con pesos identicos y medir prefill y decode en un i7-9750H o hardware equivalente.
- Pruebas de precision de cuantizacion: el paquete Q4 incluye metricas de referencia (top-1 0,859, KL 0,111, perplejidad 9,489 a 9,676) que permiten validar implementaciones alternativas de GPTQ o de destilacion de scales.
- Despliegue en navegador o entornos WASM: el formato `.nncoss` se carga de forma nativa y en WebAssembly, lo que facilita demos de chat con un modelo de 0,6B sin backend dedicado.
- Docencia y formacion en edicion de pesos: los cuatro paquetes de `edits/` documentan con hashes y resultados como afecta tocar scales de MLP o cabezas KV, utiles como material practico de interpretabilidad.
- Prototipado de fine-tuning LoRA: el paquete `qwen3-0.6b-q4-lora` sirve como plantilla para verificar que un pipeline de entrenamiento converge (perdida de 4,06 a 0,0044 en 40 pasos) antes de escalar a modelos mayores.
- Verificacion de integridad en pipelines: los SHA-256 del fichero completo y del decodificador permiten comprobar que el binario desplegado coincide con el publicado, algo relevante en entornos con cadena de suministro controlada.
- Referencia negativa en experimentos: las ediciones de pesos puntuan por debajo del modelo sin editar (41,7% frente a 35,2%, 36,1% y 30,6% en GAOKAO-Bench), por lo que sirven como control en estudios de edicion de pesos.

## Benchmarks y rendimiento

Precision del paquete Q4 frente a f32 (7 textos internos, 908 posiciones):

| Metrica | Valor |
|---|---|
| Coincidencia top-1 | 0,859 |
| KL(f32 ‖ Q4) media | 0,111 |
| Perplejidad f32 | 9,489 |
| Perplejidad Q4 | 9,676 |

GAOKAO-Bench, 9 asignaturas, 108 preguntas, sin modo think, decodificacion greedy, sin herramientas:

| Variante | Precision |
|---|---|
| qwen3-0.6b-q4 (sin editar) | 41,7% |
| Edicion puerta de recuperacion | 35,2% |
| Edicion puerta de recuperacion + bucle de repeticion | 36,1% |
| Edicion bucle de repeticion | 30,6% |

Velocidad con Q8_0 (mismos pesos, i7-9750H, AVX2, prompt 256 tokens, 64 tokens generados, tokens/s):

| Framework | Prefill 6 hilos | Decode 6 hilos | Prefill 1 hilo | Decode 1 hilo |
|---|---|---|---|---|
| nncoss | 276,3 / 275,9 | 37,9 / 41,2 | 87,5 / 86,0 | 27,3 / 28,0 |
| llama.cpp (8e23278) | 206,6 / 179,8 | 32,3 / 36,1 | 64,2 / 64,7 | 14,3 / 14,5 |
| ncnn-MoE-Runtime + PR #28 | 46,1 / 40,3 | 26,8 / 26,1 | 12,7 / 10,2 | 6,4 |
| ncnn-MoE-Runtime original | 48,3 / 45,5 | 5,2 | 12,5 / 12,6 | 1,2 |

Velocidad con INT8 (mismo modelo ncnn, mismas condiciones):

| Framework | Prefill 6 hilos | Decode 6 hilos | Prefill 1 hilo | Decode 1 hilo |
|---|---|---|---|---|
| nncoss | 306,8 / 306,6 | 27,1 / 27,5 | 92,1 / 92,5 | 15,2 / 15,7 |
| ncnn_llm original | 400,7 / 397,2 | 16,7 / 17,0 | 103,7 / 103,0 | 15,1 / 15,0 |
| ncnn_llm + PR #61 | 397,1 / 396,3 | 29,9 / 30,1 | 102,5 / 102,7 | 17,6 / 17,5 |

## Requisitos de hardware

- VRAM o RAM estimada: el paquete Q4 ocupa 330.285.824 bytes (~315 MiB), el Q8_0 y el LoRA 682.167.552 bytes (~650 MiB) y el INT8 790.777.088 bytes (~754 MiB). La inferencia completa cabe holgadamente en cualquier GPU consumer con 2 GB o mas, y en CPU con 1 GB de RAM libre.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada para este tamano; tambien es viable en CPU pura, que es el escenario medido por el autor.
- Cabe en GPU consumer: si, sin restricciones practicas de VRAM por el tamano del modelo.
- Opciones de despliegue: el motor nncoss (nativo y WASM, version posterior al 2026-12-05 para soportar `.nncoss` de chat). Los pesos originales de Qwen3-0.6B pueden desplegarse con llama.cpp, Ollama, vLLM o TGI, pero los ficheros `.nncoss` de este repo no son compatibles con esos motores.
- Latencia y throughput medidos: en un Intel Core i7-9750H a 6 hilos, prefill de 276,3 tokens/s y decode de 37,9 a 41,2 tokens/s con Q8_0; con INT8, prefill de 306,8 tokens/s y decode de 27,1 a 27,5 tokens/s. En un solo hilo, decode de 27,3 a 28,0 tokens/s con Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nncoss-Qwen3-0.6B | 751.632.384 | 32.768 (heredado) | Apache 2.0 | `.nncoss` | Paquetes experimentales, 4 variantes Q4 y 4 ediciones |
| Qwen/Qwen3-0.6B | 751.632.384 | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base oficial, mas variantes de cuantizacion de la comunidad |
| Qwen3-1.7B | no disponible en esta ficha | no disponible | Apache 2.0 | safetensors, GGUF | Misma familia, mayor capacidad a costa de mas VRAM |
| Llama 3.2 1B | no disponible en esta ficha | no disponible | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con licencia no Apache |

## Limitaciones y advertencias

- Las cuatro ediciones de pesos publicadas en `edits/` obtienen peor puntuacion que el modelo sin editar en GAOKAO-Bench (35,2%, 36,1% y 30,6% frente a 41,7%); el autor las conserva solo como registro experimental y no las recomienda para uso.
- El ejemplo LoRA esta entrenado sobre un fichero de identidad propio y solo demuestra que el pipeline converge; no es un modelo generalista mejorado.
- La variante INT8 procedente de ncnn usa theta de RoPE 100000 en lugar de 1000000, lo que puede alterar el comportamiento en contextos largos respecto al modelo original.
- El formato `.nncoss` solo es compatible con el motor nncoss; no se puede cargar en llama.cpp, vLLM, Ollama ni TGI sin conversion.
- Solo se declaran los idiomas zh y en; el rendimiento en castellano no esta documentado y probablemente sea limitado en un modelo de 0,6B.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad para estas variantes concretas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la precision de las cuantizaciones ni sobre la idoneidad de las ediciones de pesos.
- El repositorio pesa 12,1 GB por acumulacion de paquetes; conviene descargar solo el fichero necesario.
- La fecha de creacion (2026-11-27) y la referencia a versiones del motor posteriores al 2026-12-05 implican dependencia de una version concreta de nncoss para cargar los paquetes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/w732857315/nncoss-Qwen3-0.6B
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Documentacion de formato: https://github.com/732857315/nncoss/blob/main/docs/format.md
- Registro de modelos: https://github.com/732857315/nncoss/blob/main/docs/models.md
- Experimentos de edicion: https://github.com/732857315/nncoss/blob/main/docs/brain-experiments.md
- Decisiones de diseno: https://github.com/732857315/nncoss/blob/main/docs/decisions.md
- Benchmarks del motor: https://github.com/732857315/nncoss/blob/main/docs/benchmarks.md
- Dataset con salidas de benchmark: https://huggingface.co/datasets/w732857315/nncoss
- Repositorio del modelo school-r1: https://huggingface.co/w732857315/nncoss-Qwen3-0.6B-school
- PR #28 de ncnn-MoE-Runtime: https://github.com/crafcat7/ncnn-MoE-Runtime/pull/28
- PR #61 de ncnn_llm: https://github.com/futz12/ncnn_llm/pull/61
