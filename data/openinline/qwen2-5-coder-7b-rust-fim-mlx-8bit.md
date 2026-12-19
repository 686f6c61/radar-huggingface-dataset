# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit es un modelo de generacion de codigo especializado en Rust y en tareas de fill-in-the-middle (FIM), es decir, completar codigo en el punto donde se situa el cursor a partir de un prefijo y un sufijo. Lo desarrolla OpenInline, un proyecto centrado en autocompletado de codigo en local para editores como VS Code, y deriva de Qwen2.5-Coder-7B mediante un ajuste fino supervisado con el dataset propio OpenInline-FIM.

El modelo se distribuye como un checkpoint MLX cuantizado a 8 bits con cuantizacion afin por grupos de 64, pensado para inferencia local en Apple silicon (Mac con chip M). Los pesos ocupan 8,09 GB repartidos en dos ficheros safetensors, y el adaptador LoRA del ajuste ya esta fusionado en los pesos. La variante MLX-8bit forma parte de una familia de builds (LoRA, BF16, MLX-8bit, MLX-4bit y GGUF) publicada bajo licencia Apache 2.0.

Su relevancia practica es concreta: el autor publica evaluaciones propias con 2.256 casos de Rust y reporta una mejora de 8,11 puntos en su metrica OQS frente al Qwen2.5-Coder base, ademas de un comportamiento mas fiable al detenerse cuando falta informacion en lugar de inventar codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (familia Qwen2.5-Coder) |
| Parametros totales | 7B nominales segun el nombre del modelo; recuento no verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits afin (affine) por grupos de 64; familia con builds BF16, MLX-4bit y GGUF |
| Idiomas soportados | no disponibles (el ajuste fino se centra en codigo Rust) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 2 ficheros: 5,32 GB y 2,78 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de la familia Qwen2, y se ha ajustado con el dataset propietario OpenInline/OpenInline-FIM para tareas de fill-in-the-middle en Rust. El checkpoint publicado es una cuantizacion MLX de 8 bits con pesos afin en grupos de 64, derivada del build BF16 OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16, con el adaptador LoRA ya fusionado. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, y la seccion de entrenamiento aparece truncada en la informacion disponible.

El uso previsto es mediante los marcadores FIM nativos de Qwen (prefijo, sufijo y punto medio), que el modelo consume directamente. La model card incluye un ejemplo con `mlx-lm` que coloca el cursor tras un signo `+` en una funcion Rust de dos argumentos y genera la continuacion. El autor advierte de un fallo conocido del decodificador en streaming de MLX, que en ocasiones elimina un espacio inicial; recomienda decodificar los IDs generados en conjunto y verificar la indentacion con el runtime propio.

## Capacidades

- Generacion de codigo Rust en modo fill-in-the-middle con marcadores FIM nativos de Qwen.
- Autocompletado inline en editor (integracion con la extension de VS Code OpenInline y servidor local oMLX).
- Detencion ante informacion faltante: el ajuste mejora la capacidad de no completar cuando falta un valor requerido (23 aciertos de 432 casos frente a 0 del base en la evaluacion del autor).
- Ediciones parciales y de sufijo sobre codigo existente.
- Generacion de texto conversacional segun el pipeline declarado (text-generation, conversational).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el ajuste esta orientado a Rust.

## Casos de uso

- Autocompletado en VS Code para proyectos Rust: el modelo se conecta a un servidor local oMLX en el endpoint `/v1` con plantilla `qwen`, y la extension OpenInline envia prefijo y sufijo del fichero para completar en el cursor sin salir de la maquina.
- Asistentes de codigo con privacidad estricta: al ejecutarse en local sobre Apple silicon, ninguna peticion de completado sale del equipo, lo que encaja en entornos con codigo propietario o requisitos de confidencialidad.
- Relleno de funciones a partir de firma y tests: el modelo completa el cuerpo de una funcion Rust dado el prefijo (firma, imports) y el sufijo (llamadas posteriores, tests), usando los marcadores FIM.
- Completado de expresiones y argumentos faltantes en tiempo real: en la evaluacion del autor, el modelo acierta el 129/160 de casos de hechos soportados y el 220/240 de paradas intactas en el build MLX-8bit, lo que lo hace adecuado para sugerencias de una linea con latencia baja.
- Integracion en pipelines de revision de codigo Rust: el modelo puede generar ediciones parciales sobre fragmentos existentes (118/192 aciertos en la categoria de ediciones de la evaluacion), utiles como sugerencia previa a revision humana en CI.
- Prototipado de utilidades Rust en portatiles Mac: con 8,09 GB de pesos, cabe en Macs con 16 GB o mas de memoria unificada, permitiendo completar funciones auxiliares sin GPU dedicada ni servicio en la nube.
- Evaluacion de modelos de codigo en investigacion: la familia de builds (BF16, MLX-8bit, MLX-4bit, GGUF) permite comparar el efecto de la cuantizacion sobre la calidad de completado FIM con la misma base.

## Benchmarks y rendimiento

Evaluacion del autor (OpenInline Quality Score v0.1, OQS, escala 0-100, mayor es mejor) sobre 2.256 casos de Rust, Mac Studio con OpenInline 0.11.0 y oMLX 0.8.5, una peticion a la vez y cache desactivada. OQS-250 exige decision correcta en menos de 250 ms:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 57,6 | 51,7 |
| Rust v0.1.0 | 65,7 | 59,5 |

Desglose por tarea (Qwen Base frente a v0.1.0):

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Functional /160 | 131 | 148 |
| Natural exact /512 | 194 | 240 |
| Supported facts /864 | 432 | 438 |
| Edits /192 | 102 | 118 |
| Missing information stops /432 | 0 | 23 |
| Intact stops /96 | 77 | 87 |

Mejoras reportadas: OQS +8,11 puntos (IC 95% +5,41 a +10,91) y OQS-250 +7,78 puntos (IC 95% +5,17 a +10,46). El autor advierte de que un unico seed de entrenamiento y un conjunto fijo de tareas limitan la generalizacion.

Verificacion especifica del build MLX-8bit (720 prompts replicados por los filtros del editor, MLX con precision coincidente):

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 41 | 111 | 149 | 0 |
| MLX-8bit | 50 | 129 | 220 | 0 |

El autor senala que el decodificador streaming de MLX omitio un espacio inicial en estas comprobaciones; al preservar ese espacio sobre los mismos tokens generados, los aciertos exactos naturales pasaron de 50 a 100 de 240. La tabla recoge el stream original.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 8,09 GB en 8 bits; el repo completo mide 8,1 GB. Con overhead de runtime y contexto, se recomienda al menos 12-16 GB de memoria unificada en Apple silicon.
- Plataforma: exclusivamente Apple silicon (MLX); no es ejecutable directamente en GPU NVIDIA/AMD en este formato.
- GPU recomendadas: Mac con chip M (series M1 a M4) con 16 GB o mas de memoria unificada; el autor midio en un Mac Studio.
- Cabe en consumer: si, en Macs de gama consumer con 16 GB o mas. Para NVIDIA consumer habria que usar el build GGUF o BF16 de la misma familia.
- Opciones de despliegue: `mlx-lm` (libreria declarada), servidor oMLX con endpoint `/v1` y plantilla `qwen`, extension de VS Code OpenInline; vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato MLX (la familia ofrece GGUF para llama.cpp/Ollama).
- Latencia y throughput: no se publican tokens/s; la metrica OQS-250 del autor exige completado correcto en menos de 250 ms y el modelo obtiene 59,5 frente a 51,7 del base, en un Mac Studio con una peticion simultanea y sin cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| OpenInline Rust FIM MLX-8bit (este) | 7B nominales | no disponible | FIM en Rust, ajuste fino propio | Apache 2.0 | MLX 8-bit |
| Qwen2.5-Coder-7B (base) | 7B | no disponible en la informacion | Codigo generalista | Apache 2.0 (segun la familia) | safetensors, GGUF |
| OpenInline Rust FIM BF16 | 7B nominales | no disponible | FIM en Rust, sin cuantizar | Apache 2.0 | safetensors BF16 |
| OpenInline Rust FIM MLX-4bit | 7B nominales | no disponible | FIM en Rust, 4 bits | Apache 2.0 | MLX 4-bit |

Frente al Qwen2.5-Coder-7B base, el ajuste de OpenInline mejora la evaluacion propia del autor (OQS 65,7 frente a 57,6; OQS-250 59,5 frente a 51,7) y anade comportamiento de parada ante informacion faltante (23/432 frente a 0/432). Frente a los otros builds de la misma familia, la diferencia es de precision (BF16, 8-bit, 4-bit) y formato de runtime (MLX frente a GGUF). No se dispone de comparaciones con otros modelos FIM de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ofrece codigo con frecuencia cuando falta un valor requerido; el autor recomienda verificar expectativas de test contra evidencia independiente, ya que una expresion repetida puede hacer pasar una asercion aunque el codigo sea incorrecto.
- Revisar comparaciones booleanas y overrides explicitos, especialmente cuando hay un valor por defecto visible en el contexto.
- El decodificador streaming de MLX puede omitir un espacio inicial; decodificar los IDs generados en conjunto y comprobar la indentacion con el runtime propio.
- Las mejoras reportadas provienen de una evaluacion del propio autor, con un unico seed de entrenamiento y un panel fijo de tareas, lo que limita la generalizacion de los resultados.
- La evaluacion incluye propietarios de codigo fuente presentes en el entrenamiento ("source owners also represented in training"), por lo que puede existir solapamiento entre entrenamiento y evaluacion.
- Especializacion estrecha en Rust y FIM: no hay datos de rendimiento en otros lenguajes ni en generacion de codigo libre fuera del modo FIM.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder tiene su propia licencia y condiciones que conviene verificar antes de redistribuir.
- Requiere Apple silicon; no hay ejecucion directa en CUDA con este formato.
- Idiomas soportados y longitud de contexto no estan documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16/tree/v0.1.0
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA/tree/v0.1.0
- Build MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit/tree/v0.1.0
- Build GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF/tree/v0.1.0
- Documentacion: https://docs.openinline.dev/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Especificacion de la metrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
