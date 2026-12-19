# philipjohnbasile/Nonian-1.0-Turbo-MLX

## Resumen

Nonian 1.0 Turbo MLX es una build de inferencia y recuantizacion de `Qwen/Qwen4-35B-A3B` publicada por Wisp Science Lab (usuario de Hugging Face `philipjohnbasile`), orientada exclusivamente a Apple Silicon mediante la libreria MLX. No se trata de un modelo reentrenado: los pesos base se mantienen y el trabajo del autor consiste en recuantizar el modelo MoE a un esquema propio denominado Fast-MixQ 4/4/4, podar la cabeza de salida a 129.657 filas (variante denominada Fovea-EN) y empaquetar el resultado en nueve shards que suman 34,6 GB.

El modelo resuelve un problema muy concreto: obtener velocidades de decodificacion competitivas en Macs con memoria unificada cuando se sirve un MoE de gran tamano en precision reducida. Para ello se apoya en decodificacion especulativa con un modelo borrador de 4 bits (`Nonian-1.0-DFlash2-4bit`, 0,44 GB) y un runtime propio. Segun las mediciones del autor en un Apple M5 Max de 128 GB, la build alcanza 228,0 tok/s en MBPP y 257,1 tok/s en HumanEval, frente a 78,8 y 78,1 tok/s de la version stock de 4 bits en MLX-LM.

Su relevancia actual es acotada pero clara: es una de las pocas builds publicadas que documenta de forma auditable (con ledger de 1.720 prompts emparejados) el compromiso entre velocidad, memoria y fidelidad de salida en inferencia local sobre Apple Silicon. La licencia Apache-2.0 y el soporte de MLX estandar (sin loader trellis personalizado) facilitan su adopcion en entornos de desarrollo en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; recuantizacion Fast-MixQ 4/4/4 sobre MLX |
| Parametros totales | 35B (segun la denominacion del modelo base `Qwen/Qwen4-35B-A3B`; el recuento de parametros del repo no esta verificado) |
| Parametros activos | 3B (según la denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (Fast-MixQ 4/4/4); el ecosistema de la familia incluye variantes 8-bit trunk y borrador 4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX), 9 shards, 34,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token. Nonian 1.0 Turbo no modifica el entrenamiento: el autor indica explicitamente que "the base weights are not retrained". El proceso aplicado es de recuantizacion a un esquema propio llamado Fast-MixQ 4/4/4, acompanado de una poda de la cabeza de salida hasta 129.657 filas (vocabulario Fovea-EN, reducido respecto a las 248.320 filas del vocabulario completo que usa la variante Studio-MLX).

La innovacion tecnica destacable es el pipeline de decodificacion especulativa DFlash2: un modelo borrador de 4 bits de 0,44 GB que se acopla como complemento a esta build y al resto de la familia. El runtime solicita verificacion especulativa exacta, aunque el propio autor advierte que la salida no esta garantizada como identica a la decodificacion en serie; lo que si se verifico es que el runtime distribuido reprodujo 40 de 40 respuestas de MBPP byte a byte frente a la ejecucion emparejada previa. Se mencionan tambien mejoras de runtime como Wide-Spec Fast-Apply (`--wide-spec`, M=8..128) con 2,64x de aceleracion y coincidencia SHA-256 en modo greedy, y una reduccion de TTFT en prompts repetidos de entre 19,2x y 30,5x.

## Capacidades

- Generacion de texto conversacional y continuacion de codigo (pipeline `text-generation`).
- Razonamiento y resolucion de tareas de programacion: el autor reporta evaluaciones en MBPP (257 tareas) y HumanEval (164 tareas).
- Tool calling y function calling: incluido en la evaluacion de 16 tareas del autor (Coding, Fast-Apply & Tool-Calling Eval), con 11/16 (68,8%) de pass@1 en esta build.
- Decodificacion especulativa como capacidad de rendimiento: compatible con el borrador `Nonian-1.0-DFlash2-4bit`.
- Capacidades multilingues: limitadas al ingles; el vocabulario podado Fovea-EN descarta el resto de idiomas (para multilingue existe la build `Nonian-1.0-Studio-MLX` con vocabulario completo).
- Modo de razonamiento extendido: el runtime puede extender el razonamiento mas alla del limite solicitado de tokens de salida.
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla del tool calling evaluado.

## Casos de uso

- Asistente de programacion local en Mac: con 228-257 tok/s en tareas de codigo y tool calling verificado, el modelo es adecuado para autocompletado y generacion de funciones dentro de un IDE o plugin local, sin depender de la nube.
- Servidor de inferencia personal en Apple Silicon: la build funciona con MLX estandar (sin loader trellis personalizado) y un pico de 23,24 GiB en las ejecuciones emparejadas, lo que permite desplegarla en un Mac de 48 GB o mas como endpoint de texto para herramientas internas.
- Evaluacion y benchmarking reproducible: al ser la build exacta detras del benchmark emparejado de 1.720 prompts, sirve como linea base auditable para comparar cuantizaciones, runtimes o modelos alternativos con el ledger publicado.
- Pipelines de generacion de codigo con limites de salida ajustados: la reduccion de respuestas cortadas por limite de salida (de 151 a 8 en seis suites) la hace adecuada para tareas donde el presupuesto de tokens es ajustado, como relleno de codigo o completado de tests.
- Prototipado de decodificacion especulativa: combinada con `Nonian-1.0-DFlash2-4bit`, permite experimentar con verificacion especulativa y medir aceptacion (79,34% reportado) en un entorno controlado.
- Investigacion sobre cuantizacion de MoE: el esquema Fast-MixQ 4/4/4 y la poda de cabeza de salida son un caso de estudio concreto para quienes investigan compresion de modelos en memoria unificada.
- Atencion al cliente en ingles con contexto conversacional: el pipeline `text-generation` conversacional y la licencia Apache-2.0 permiten integrarlo en chatbots de soporte en ingles, siempre que el contexto requerido quepa en la ventana del modelo base.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B 4-bit (stock, MLX-LM) | Nonian 1.0 Turbo + DFlash2 | Mejora |
|---|---|---|---|
| MBPP (257 tareas), tok/s medios | 78,8 | 228,0 | 2,90x |
| MBPP, tiempo por respuesta correcta | 18,97 s | 4,34 s | 4,37x menos |
| HumanEval (164 tareas), tok/s medios | 78,1 | 257,1 | 3,29x |
| Respuestas cortadas por limite de salida (6 suites, 1.720 items) | 151 | 8 | - |
| Memoria pico (RSS del servidor en ejecuciones emparejadas) | 30,43 GiB | 23,24 GiB | - |
| Eval de 16 tareas (Coding, Fast-Apply & Tool-Calling) | no disponible | 11/16 (68,8%), pass@1, 154,5 tok/s | - |

Condiciones de medida declaradas por el autor: un Apple M5 Max con 128 GB, temperatura 0, una pasada por item, build de servidor `a6226f60`. La build stock es `mlx-community/Qwen4-35B-A3B-4bit-text` sobre MLX-LM. Turbo solicito 2.048 tokens de salida (el runtime puede extender el razonamiento) y la stock 12.288. Ledger: `gate1_paired_ledger.json` en el repo `Nonian-1.0`.

Otros datos de runtime medidos en el mismo equipo: `oMLX v0.8.6rc2` Step A alcanza 303,71 tok/s (k=7, lru_cache, 76,70% de aceptacion, 20,93 GiB pico Metal, 18/18 ejecuciones exactas); el hotfix de runtime reporta 19,2x-30,5x de mejora de TTFT en prompts repetidos y 207,73 tok/s de decodificacion con 79,34% de aceptacion. La comparativa `oQ4h-8BitTrunk` frente a Turbo en la eval de 16 tareas da 12/16 (75,0%) a 170,6 tok/s frente a 11/16 (68,8%) a 154,5 tok/s.

## Requisitos de hardware

- VRAM/memoria unificada: pico de 23,24 GiB en las ejecuciones emparejadas; la carga en frio llega a unos 33-34 GiB. El autor recomienda 48 GB o mas.
- GPU: exclusivamente Apple Silicon (MLX); el autor solo midio un Apple M5 Max de 128 GB. No hay datos para M1/M2/M3/M4 ni para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs Apple Silicon con memoria unificada de 48 GB o superior.
- Opciones de despliegue: MLX y MLX-LM (build de MLX estandar, sin loader trellis personalizado); runtime propio de la familia Nonian y `oMLX` (>= 0.8.6rc2 para la variante oQ4h). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 228-257 tok/s en tareas de codigo; TTFT de 20,25 ms en prompts repetidos (`chat_repeat`) y 19,42 ms en `fim_repeat` tras el hotfix; 303,71 tok/s con oMLX en Step A.
- Swap: las mediciones reportan 0,0 MiB de delta de swap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nonian 1.0 Turbo MLX | 35B totales / 3B activos (MoE) | no disponible | 228,0 tok/s MBPP; 257,1 tok/s HumanEval; 11/16 en eval de 16 tareas | Apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B 4-bit (mlx-community) | 35B totales / 3B activos (MoE) | no disponible | 78,8 tok/s MBPP; 78,1 tok/s HumanEval | Apache-2.0 (modelo base) | Hugging Face, MLX-LM |
| Nonian 1.0 oQ4h-8BitTrunk-Fovea-EN | 35B totales / 3B activos (MoE) | no disponible | 170,6 tok/s y 12/16 en eval de 16 tareas; 182-200 tok/s con DFlash2 | Apache-2.0 | Hugging Face, requiere oMLX >= 0.8.6rc2 |
| Nonian 1.0 Studio-MLX | 35B totales / 3B activos (MoE) | no disponible | 31/31 en IFEval de idiomas (greedy) | Apache-2.0 | Hugging Face, MLX |

La comparativa se limita a variantes de la misma familia y al modelo base stock, que son los unicos datos disponibles en la informacion proporcionada. No hay datos de modelos de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- La salida de la decodificacion especulativa no esta garantizada como identica a la decodificacion en serie; el autor documenta diferencias en una prueba de prompt separada.
- Solo soporta ingles: el vocabulario Fovea-EN de 129.657 filas excluye otros idiomas. Para cargas multilingues hay que usar `Nonian-1.0-Studio-MLX`.
- Requiere Apple Silicon y MLX; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- La memoria en carga en frio (33-34 GiB) supera el pico en caliente (23,24 GiB); en Macs de 32 GB el margen es muy ajustado.
- Las mediciones provienen de un unico equipo (M5 Max de 128 GB) y una unica pasada por item; no hay datos de varianza ni de otros chips.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad factual en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las builds derivadas pueden tener condiciones adicionales no detalladas aqui; conviene revisar la licencia del modelo base `Qwen/Qwen4-35B-A3B`.
- El modelo no ha sido reentrenado: hereda las limitaciones del modelo base, incluidas las de contexto y conocimiento.
- El runtime propio y las variantes oQ4h dependen de versiones concretas (`oMLX >= 0.8.6rc2`); esta build Turbo esta pensada para MLX estandar, pero el rendimiento maximo reportado usa el runtime de la familia.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-Turbo-MLX
- Repo hub de la familia: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Variante recomendada 8-bit trunk: https://huggingface.co/philipjohnbasile/Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN
- Modelo borrador especulativo: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Variante multilingue: https://huggingface.co/philipjohnbasile/Nonian-1.0-Studio-MLX
- Coleccion Nonian 1.0: https://huggingface.co/collections/philipjohnbasile/nonian-10-6b1ea8660a6b14db7ff8f91f
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build stock de comparacion: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Ledger del benchmark emparejado: https://huggingface.co/philipjohnbasile/Nonian-1.0/blob/main/receipts/gate1_paired_ledger.json
- Wisp Science Lab: https://wisp.science/
