# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent. El modelo base es un Qwen3 de 4B parametros afinado con RL para seguridad (SafeRL); esta version reempaqueta sus pesos en formatos de bloque de coma flotante (block floating point, BFP) que el hardware Tensix puede consumir directamente mediante la pila tt-metal y ttnn. El repositorio incluye dos variantes en carpetas separadas: `bfp4/` (decoder en bfloat4_b, resto en bf16) y `bfp8/` (decoder en bfloat8_b, resto en bf16).

La relevancia de esta ficha es doble. Por un lado, demuestra un flujo de cuantizacion post-entrenamiento (GPTQ-style) aplicado a formatos propietarios de aceleradores, no a los habituales GGUF o AWQ. Por otro, publica una metrica de fidelidad poco frecuente en cuantizaciones: la divergencia KL media frente al modelo BF16 original, medida sobre 16.240 posiciones puntuadas en textos en ingles y coreano. Para `bfp4/` la KL media es 0,0672, ligeramente peor que un Q4_K_M emparejado (0,0614); para `bfp8/` baja a 0,00115.

El modelo hereda del base Qwen3-4B-SafeRL la ventana de contexto, el tokenizador y las capacidades de generacion de texto, incluyendo el modo de razonamiento con etiquetas think. Los idiomas declarados son ingles y coreano. La licencia es Apache 2.0. El tamano del repo completo es de 16,1 GB, aunque la carpeta `bfp4/` empaquetada ocupa 2,822 GB y la `bfp8/` 4,639 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-SafeRL); pesos cuantizados en formato block floating point para Tensix |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-SafeRL) |
| Tipos de cuantizacion | bfloat4_b (BFP4) en decoder, resto bf16; bfloat8_b (BFP8) en decoder, resto bf16 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` / index de shards para ttnn) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3-4B-SafeRL, que a su vez es un transformer decoder-only de la familia Qwen3 con 4.411 millones de parametros. Xylolabs no reentrena el modelo: aplica un pipeline propio, tensix-bfp-gptq v0.1.0, que convierte las matrices del decoder a formatos block floating point (bfloat4_b y bfloat8_b) compatibles con ttnn, dejando el resto de pesos en bf16. Cada carpeta incluye un fichero `quant4.json` que describe el formato por capa y un `model.safetensors.index.json` con el mapa de shards, ademas de scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar la ida y vuelta de los valores en la NPU.

El autor no publica detalles sobre el dataset de calibracion ni sobre el numero de tokens usados en el proceso GPTQ. Lo que si aporta es una evaluacion de fidelidad: la KL media frente al BF16 original sobre 16.240 posiciones puntuadas, con cuatro fragmentos de texto crudo y de chat en ingles y coreano. Los resultados son 0,0672 para BFP4 y 0,00115 para BFP8, frente a 0,0614 de un Q4_K_M emparejado. Esto sugiere que BFP4 queda en un regimen de fidelidad comparable a una cuantizacion de 4 bits convencional, mientras que BFP8 es practicamente indistinguible del BF16 en la metrica reportada.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Modo de razonamiento con etiquetas think, desactivable mediante `enable_thinking=False` en el chat template.
- Conversacion multi-turno mediante `apply_chat_template`.
- Generacion determinista con `do_sample=False` (greedy), tal como muestra el ejemplo de la model card.
- Inferencia en NPU Tensix mediante ttnn, con conversion directa de tensores a `ttnn.bfloat4_b` o `ttnn.bfloat8_b`.
- Verificacion de fidelidad numerica de los pesos empaquetados (`verify_grid.py`, `--device` para round-trip).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni matematica avanzada mas alla de lo heredado del base.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Cargar `bfp4/` o `bfp8/` en una NPU Tensix permite ejecutar el modelo sin pasar por GPU convencional, usando ttnn para el empaquetado de matrices y tt-metal como pila de bajo nivel.
- Evaluacion de cuantizacion en aceleradores: el repo sirve como referencia para medir el impacto de BFP4 frente a BFP8 en calidad, gracias a la KL publicada y a los scripts de verificacion.
- Prototipado de asistentes en ingles y coreano: el modelo base SafeRL esta afinado para respuestas seguras, lo que resulta util en demos de atencion al cliente o moderacion en esos dos idiomas.
- Investigacion en formatos block floating point: comparar la KL de BFP4 (0,0672) con la de Q4_K_M (0,0614) permite estudiar si el formato Tensix es competitivo con cuantizaciones de 4 bits estandar en tareas de generacion.
- Pipelines de CI para pesos cuantizados: `pack_tensix.py` y `verify_grid.py` se pueden integrar en pruebas automatizadas que comprueben que el empaquetado y el desempaquetado en la NPU son identicos bit a bit.
- Generacion de texto offline en entornos con NPU: al ocupar 2,8 GB en BFP4, el modelo cabe en memoria de dispositivo modesta y puede usarse para tareas de resumen o clasificacion sin depender de GPU.
- Base para fine-tuning posterior: al ser Apache 2.0 y derivar de Qwen3-4B, se puede reutilizar como punto de partida, aunque la cuantizacion BFP limita el entrenamiento directo sobre estos pesos.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo publica la divergencia KL frente al BF16 original:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| `bfp4/` (decoder bfloat4_b) | 2,822 | 0,067215654 |
| `bfp8/` (decoder bfloat8_b) | 4,639 | 0,001148298 |
| BF16 original | no disponible | 0 |
| Q4_K_M emparejado | no disponible | 0,061407450 |

La KL se calcula sobre 16.240 posiciones puntuadas, con cuatro fragmentos de texto crudo y de chat en ingles y coreano. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: 2,822 GB para `bfp4/` y 4,639 GB para `bfp8/` en formato empaquetado; el repo completo ocupa 16,1 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent, accesible mediante ttnn y tt-metal. No se documenta soporte CUDA nativo para estos pesos BFP.
- GPU convencionales: la model card muestra un ejemplo con `AutoModelForCausalLM` y `dtype="bfloat16"`, lo que sugiere que los pesos pueden cargarse en PyTorch/Transformers, pero no se especifica que GPU ni que VRAM se necesita en ese modo.
- Consumer GPU: no disponible en la informacion proporcionada.
- Despliegue: Transformers 5.23.0 con PyTorch para el ejemplo de carga; ttnn para la NPU; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 (este) | 4,41 B | no disponible | safetensors BFP4/BFP8 | Apache 2.0 | Cuantizado para NPU Tensix; KL 0,0672 (BFP4) |
| Qwen/Qwen3-4B-SafeRL (base) | 4,41 B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| Q4_K_M emparejado (mencionado en la card) | 4,41 B | no disponible | GGUF | Apache 2.0 (heredada) | KL 0,0614; formato para llama.cpp, no para Tensix |
| Otras cuantizaciones BFP de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | No se han encontrado alternativas comparables en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida de fidelidad medible (KL 0,0672), ligeramente superior a la de un Q4_K_M emparejado (0,0614); en tareas sensibles a la precision conviene usar `bfp8/` (KL 0,00115).
- El modelo esta pensado para NPU Tensix; fuera de ese hardware, el rendimiento y el soporte de los formatos BFP no estan garantizados.
- Solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado.
- No se publican benchmarks de tareas, por lo que no se puede evaluar la degradacion en MMLU, HumanEval u otras pruebas mas alla de la KL.
- Al derivar de un modelo SafeRL, hereda los sesgos y las limitaciones del base Qwen3-4B-SafeRL, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no se aportan datos especificos.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia del modelo original y documenta los cambios en `NOTICE`; conviene revisar ambos.
- El ejemplo de la model card usa Transformers 5.23.0, una version concreta; otras versiones pueden no cargar los metadatos de cuantizacion correctamente.
- El repositorio se reorganizo el 2026-11-27 (BFP4 y BFP8 unificados), por lo que enlaces antiguos a repos separados pueden estar obsoletos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas (pack_tensix.py, verify_grid.py): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix/blob/main/LICENSE
