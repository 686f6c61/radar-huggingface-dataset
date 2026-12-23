# pjhauser/zweck-rust

## Resumen

zweck Rust v0.1 es un adaptador LoRA experimental en formato GGUF (80,6 MB) desarrollado por pjhauser para la generacion de codigo Rust con el modelo base Qwen4-35B-A3B en cuantizacion UD-IQ2_XXS. No es un modelo independiente: requiere descargar los dos shards de la cuantizacion de 2 bits de unsloth/Qwen4-35B-A3B-GGUF (revision 85a51187d937d87d799be9a10fa30732ee31432c) y aplicarlo mediante llama.cpp con soporte de LoRA fusionado.

El proyecto nace como un estudio de aprendizaje por refuerzo (GRPO con recorte) sobre una GPU de consumo (una RTX 3090), con el base congelado y un LoRA de rango 16 entrenado en dos rondas. Los datos de entrenamiento son 32 sistemas Bevy ECS y 24 funciones de procesamiento de slices generadas por el propio proyecto, con recompensa binaria derivada de compilador y tests de comportamiento.

Su relevancia es metodologica mas que de rendimiento: documenta de forma transparente un pipeline completo de RL sobre un modelo MoE cuantizado a 2 bits, incluyendo los resultados negativos y la varianza observada (cambiar el orden de reintento reduce el total de Bevy de 31 a 29). El autor advierte explicitamente de que los resultados no establecen una mejora general en Rust ni equivalencia con cuantizaciones mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre Qwen4-35B-A3B (MoE, segun el modelo base) |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (35B totales segun su denominacion) |
| Parametros activos | No disponible (el base es MoE, A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa `-c 2048` |
| Tipos de cuantizacion | Adaptador en GGUF; base requerido en UD-IQ2_XXS (2 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`zweck-rust-grpo.gguf`, nombre interno `Bevy policy`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado sobre el modelo base Qwen4-35B-A3B congelado en su cuantizacion de 2 bits (UD-IQ2_XXS). El entrenamiento consistio en dos rondas de GRPO con recorte (clipped GRPO), cuatro muestras por problema y recompensa binaria obtenida de la compilacion y de tests de comportamiento. El conjunto de datos fueron 32 sistemas Bevy ECS y 24 funciones de procesamiento de slices creadas por el proyecto. Solo 23 de los 56 grupos mezclaron intentos exitosos y fallidos, lo que produjo 23 pasos de optimizador. El pico de memoria reservada por PyTorch durante la optimizacion fue de 14,45 GiB con offload a host; la generacion se ejecuto por separado.

La innovacion tecnica principal es el propio protocolo experimental: RL con GRPO sobre un base MoE cuantizado a 2 bits en una unica RTX 3090, con evaluacion mediante reintento diagnostico unico y decodificacion greedy con thinking desactivado. El adaptador se aplica una sola vez con escala 1.0 en llama.cpp con soporte `qwen4exp` y LoRA fusionado.

## Capacidades

- Generacion de codigo Rust, en particular sistemas Bevy ECS y funciones de procesamiento de slices.
- Razonamiento de codigo limitado: el ejemplo de despliegue usa `--reasoning off` (etiquetas think desactivadas).
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (`en`) en la metadata; el codigo generado es Rust.
- Capacidad especial: adaptador LoRA aplicable en caliente sobre el base cuantizado, sin necesidad de fusionar pesos.

## Casos de uso

- Estudio de RL sobre modelos MoE cuantizados: el repositorio incluye codigo de entrenamiento y metodos, y sirve como referencia reproducible para experimentar con GRPO en una GPU de consumo.
- Generacion asistida de sistemas Bevy ECS: el adaptador mejora el numero de tareas Bevy resueltas frente al base de 2 bits (26 a 31 tras reintento), por lo que es util como punto de partida en prototipos de juegos con Bevy.
- Evaluacion de adaptadores LoRA en llama.cpp: permite validar el flujo de carga de LoRA fusionado con `llama-server` y el flag `--lora` sobre un base de 2 bits.
- Investigacion sobre varianza en evaluacion de codigo: el autor documenta que cambiar el orden de reintento altera el total de Bevy de 31 a 29, lo que lo convierte en un caso de estudio sobre robustez de benchmarks.
- Generacion de funciones Rust pequenas en entornos aislados: funciones como `first_repeat` sobre slices, siempre con revision humana y tests en un entorno desechable sin red.
- Comparacion de cuantizaciones: el adaptador se evalua frente a bases de 2, 4 y 8 bits en Polyglot Rust, Bevy ECS y HumanEval Rust, lo que permite estudiar el efecto de la cuantizacion en tareas de codigo.

## Benchmarks y rendimiento

| Modelo | Polyglot Rust /30 | Bevy ECS /48 | HumanEval Rust /156 |
|---|---:|---:|---:|
| Base 2 bits | 3 → 6 | 20 → 26 | 127 → 141 |
| zweck Rust v0.1 | 3 → 5 | 22 → 31 | 127 → 139 |
| Base 4 bits | 7 → 10 | 19 → 30 | 128 → 139 |
| Base 8 bits | 6 → 9 | 20 → 29 | 128 → 146 |

Cada celda muestra primeros aciertos → total tras como maximo un reintento diagnostico. Las cuatro ejecuciones usaron prompts emparejados, decodificacion greedy, thinking desactivado y los mismos limites de tokens. Se permitio un unico bloque de codigo Markdown en Bevy y Polyglot. Solo 15 de las primeras respuestas del adaptador en Bevy pasaron tal cual. En una comprobacion separada, cambiar el orden de reintento redujo el total de Bevy de 31 a 29. El autor senala que estas tareas informaron experimentos anteriores y que problemas publicos podrian aparecer en el pretraining.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; los requisitos de GPU y memoria host dependen de la colocacion y de la longitud de contexto. El base de 2 bits en dos shards ocupa aproximadamente 23,5 GB de disco junto con el adaptador.
- GPU recomendadas: el entrenamiento se realizo en una RTX 3090 con 14,45 GiB de pico reservado por PyTorch con offload a host. Para inferencia no se especifica GPU concreta.
- Cabe en GPU de consumo: si, el entrenamiento cupo en una RTX 3090 con offload; la inferencia del base de 2 bits requiere comprobar la colocacion segun VRAM disponible.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp` y LoRA fusionado (build de referencia en el commit a4e5552dbbb8128d5a3335b7dafba40a45a24eac), mediante `llama-server -m ... --lora zweck-rust-grpo.gguf --reasoning off --cache-ram 0 -c 2048 -np 1`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Rust | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zweck Rust v0.1 (LoRA sobre base 2 bits) | LoRA rango 16 sobre Qwen4-35B-A3B | No disponible (ejemplo con 2048) | Bevy 22 → 31; HumanEval 127 → 139; Polyglot 3 → 5 | Apache 2.0 | GGUF en Hugging Face (0 descargas) |
| Base Qwen4-35B-A3B UD-IQ2_XXS | 35B (MoE, A3B) | No disponible | Bevy 20 → 26; HumanEval 127 → 141; Polyglot 3 → 6 | Apache 2.0 | GGUF en unsloth |
| Base Qwen4-35B-A3B 4 bits | 35B (MoE, A3B) | No disponible | Bevy 19 → 30; HumanEval 128 → 139; Polyglot 7 → 10 | Apache 2.0 | GGUF en unsloth |
| Base Qwen4-35B-A3B 8 bits | 35B (MoE, A3B) | No disponible | Bevy 20 → 29; HumanEval 128 → 146; Polyglot 6 → 9 | Apache 2.0 | GGUF en unsloth |

No se dispone de otros adaptadores LoRA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados no establecen una mejora general en Rust ni equivalencia con una cuantizacion mayor; frente al base de 8 bits en bibliotecas completas, el adaptador queda cuatro por detras.
- Frente al base de 2 bits, el adaptador resuelve cinco tareas Bevy mas, dos funciones HumanEval menos y una biblioteca completa menos tras feedback.
- Alta varianza en la evaluacion: cambiar el orden de reintento reduce el total de Bevy de 31 a 29; solo 15 de las primeras respuestas Bevy pasaron tal cual.
- Tres respuestas recompensadas fallaron tests adicionales anadidos despues del entrenamiento.
- Riesgo de contaminacion: problemas publicos podrian aparecer en el pretraining del base.
- El adaptador solo funciona con la revision y cuantizacion concretas del base (UD-IQ2_XXS, revision 85a51187d937d87d799be9a10fa30732ee31432c); requiere ambos shards.
- Idioma limitado al ingles en la metadata; no se documentan capacidades multilingues.
- Uso comercial permitido por Apache 2.0, pero el autor recomienda revisar el codigo generado y ejecutar tests en un entorno aislado sin red, secretos ni directorios de host escribibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto experimental sin validacion externa.
- No se documentan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/pjhauser/zweck-rust
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizacion UD-IQ2_XXS: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ2_XXS
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Descarga y documentacion del proyecto: https://zweck.github.io/zweck-qwen-code/
- Codigo de entrenamiento y metodos: https://github.com/zweck/zweck-qwen-code
- Resultados interactivos: https://zweck.github.io/zweck-qwen-code/benchmarks.html
- Post de investigacion: https://zweck.github.io/zweck-qwen-code/experiment.html
- llama.cpp de referencia: https://github.com/ggml-org/llama.cpp/tree/a4e5552dbbb8128d5a3335b7dafba40a45a24eac
