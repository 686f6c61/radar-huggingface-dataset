# philipjohnbasile/Nonian-1.0-Studio-MLX

## Resumen

Nonian 1.0 Studio (MLX) es una redistribucion cuantizada del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por Wisp Science Lab (bajo el identificador philipjohnbasile) para su ejecucion en Apple Silicon mediante la libreria MLX. No se trata de un modelo entrenado desde cero: los pesos base no se reentrenan, sino que se recuantizan a un esquema de precision mixta denominado Fast-MixQ 4/4/4, conservando la cabeza de salida completa de 248.320 filas correspondiente al vocabulario extendido del modelo original.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo de Apple con memoria unificada, ofreciendo un paquete de 34,88 GB en nueve shards listo para servirse con el runtime propio del autor. Su interes actual radica en que demuestra una ruta practica de cuantizacion y servicio especulativo sobre un modelo multilingue de ultima generacion, con metricas de calidad reportadas por el propio laboratorio (IFEval) frente a la version stock en 4 bits.

La relevancia es doble: por un lado, valida el ecosistema MLX para modelos MoE de ~56.000 millones de parametros totales; por otro, documenta de forma transparente las limitaciones de su evaluacion (una sola maquina medida, M5 Max de 128 GB, y una puerta de cualificacion estricta registrada como FAIL por 9 respuestas truncadas). La licencia Apache-2.0 del modelo base se mantiene, con aviso de modificacion conforme a la seccion 4(b).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (model_type `qwen4_exp`), pesos en MLX |
| Parametros totales | 55.964.637.075 (~56B) |
| Parametros activos | no disponible (el nombre del base indica A3B, ~3B activos, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Fast-MixQ 4/4/4 (precision mixta, 8-bit declarado en tags); previamente MixQ 4/6/8 |
| Idiomas soportados | en, zh, ja, ko, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (9 shards, 34,88 GB) para MLX |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de Alibaba Cloud. Nonian 1.0 Studio no modifica la arquitectura ni reentrena pesos: aplica una recuantizacion de precision mixta en dos fases (primero MixQ 4/6/8 y despues Fast-MixQ 4/4/4) sobre los pesos originales, manteniendo integra la cabeza de salida de 248.320 filas que cubre el vocabulario multilingue completo. El resultado se empaqueta en formato MLX con `model_type` `qwen4_exp` para su carga nativa en Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card se centra en el proceso de cuantizacion y servicio. La innovacion tecnica destacable de esta release es el esquema Fast-MixQ, que asigna precision variable por capa o tensor para reducir huella de memoria manteniendo la cabeza de vocabulario completa, y el soporte previsto de decodificacion especulativa DFlash2, que en la version 1.0 queda diferido a la 1.0.1 para el build de 248K. En esta version el decode es autoregresivo plano.

## Capacidades

- Generacion de texto conversacional multilingue en siete idiomas (en, zh, ja, ko, fr, de, es).
- Razonamiento y generacion de codigo, segun se indica en la model card (remite a la variante Turbo para trabajo en ingles y codigo).
- Capacidad multilingue reforzada: la particion de idioma de respuesta de IFEval alcanza 31/31 frente a 24/31 del stock en 4 bits.
- Servicio local en Apple Silicon mediante runtime CLI propio (`nonian_cli.py mlx-serve`).
- Compatibilidad con el ecosistema MLX (`mlx`, `mlx-lm`, `mlx-vlm`).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking, vision o audio: no disponible en la informacion.

## Casos de uso

- Asistencia conversacional multilingue en local: el modelo gestiona conversaciones en siete idiomas sobre hardware Apple, adecuado para prototipos y demos que requieran privacidad de datos sin depender de la nube.
- Investigacion en cuantizacion: sirve como referencia reproducible para estudiar el impacto de Fast-MixQ 4/4/4 sobre un MoE de ~56B, comparando contra los pesos stock en 4 bits con el mismo conjunto de prompts.
- Desarrollo en Mac con memoria unificada: permite ejecutar un modelo de gran tamano en un M5 Max de 128 GB con un RSS estable de 21,8 GiB, util para entornos de desarrollo sin GPU dedicada.
- Evaluacion de calidad multilingue: su particion de idioma de respuesta en IFEval lo hace util para auditar el comportamiento idiomatico de variantes cuantizadas frente al original.
- Servicio de inferencia local para equipos pequenos: el runtime CLI permite levantar un endpoint de generacion de texto en una estacion de trabajo Apple Silicon.
- Reproducibilidad de papers: al publicar SHA256SUMS y un informe tecnico (WSL-TR-2026-01), facilita la replicacion de experimentos de recuantizacion y servicio especulativo.
- Generacion de codigo y texto en ingles: la model card remite a la variante Turbo para estos flujos, por lo que Studio se orienta a escenarios multilingues mas que a codigo puro.

## Benchmarks y rendimiento

Datos reportados por el autor (autoevaluados, una sola maquina M5 Max 128 GB, `langdetect 1.0.9`, comparados contra Qwen4-35B-A3B stock en 4 bits):

| Particion | Studio 248K | Stock 4-bit | Delta pp | McNemar p (exacto) |
|---|---|---|---|---|
| Idioma de respuesta (31) | 31/31 (100,0%) | 24/31 (77,4%) | +22,6 | 0,016 |
| IFEval completo (541) | 440/541 (81,3%) | 389/541 (71,9%) | +9,4 | 7,0e-6 |

Rendimiento adicional: 4,01x menos tiempo de reloj por respuesta correcta que el stock (12,8 s frente a 51,46 s), 0 errores de transporte y 9 respuestas que terminaron en el limite de longitud. La puerta estricta de cualificacion (cero finalizaciones por longitud) se registra como FAIL; las tres puertas de precision se superaron. El ratio de velocidad es indicativo porque las mediciones del stock son de otro dia y con otra carga de CPU.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas; medido con 21,8 GiB de RSS estable y 33,3 GiB de pico en carga en frio.
- Hardware medido: solo Apple M5 Max con 128 GB.
- Requisitos de software: Apple Silicon, macOS 15 o superior, Python 3.12, mlx 0.32.5, mlx-lm (commit 0d4d3d0), mlx-vlm (fork Neywa-Labs, commit 36494b4), transformers 5.25.1, tokenizers 0.23.3, numpy 2.3.5, safetensors 0.8.0.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete MLX.
- Despliegue: runtime propio `nonian_cli.py mlx-serve`; no se documenta vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: 12,8 s por respuesta correcta en IFEval frente a 51,46 s del stock 4-bit (ratio indicativo de 4,01x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nonian 1.0 Studio (MLX) | ~56B totales (MoE) | no disponible | Apache-2.0 | MLX, Apple Silicon | Fast-MixQ 4/4/4, 34,88 GB |
| Qwen4-35B-A3B (stock 4-bit) | ~56B totales (MoE) | no disponible | Apache-2.0 | multi-formato | Referencia de comparacion del autor |
| Nonian 1.0 Turbo (MLX) | no disponible | no disponible | Apache-2.0 | MLX, Apple Silicon | Orientado a ingles y codigo |
| Nonian 1.0 (runtime) | no disponible | no disponible | Apache-2.0 | runtime CLI | Distribucion principal del laboratorio |

No se dispone de datos de benchmarks de terceros ni de comparaciones con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion limitada a una sola maquina (M5 Max 128 GB) y autoevaluada; no hay validacion independiente.
- La puerta estricta de cualificacion se registra como FAIL por 9 respuestas truncadas en el limite de longitud.
- El ratio de velocidad de 4,01x es indicativo: las mediciones del stock se tomaron otro dia y con otra carga de CPU.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto mas alla de las propias del modelo base.
- El contexto maximo no se especifica en la model card.
- La decodificacion especulativa DFlash2 no esta disponible en 1.0; queda diferida a 1.0.1 para el build de 248K.
- No se incluye lock file de dependencias, lo que puede complicar la reproducibilidad exacta del entorno.
- La licencia Apache-2.0 permite uso comercial, pero se debe respetar el aviso de modificacion de la seccion 4(b) y los NOTICE y THIRD_PARTY_NOTICES del proyecto.
- El paquete es especifico de MLX y Apple Silicon; no es portable a CUDA ni a otros backends sin conversion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-Studio-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Turbo: https://huggingface.co/philipjohnbasile/Nonian-1.0-Turbo-MLX
- Runtime y distribucion principal: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Model card de Nonian 1.0: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Informe tecnico: https://wisp.science/research/wsl-tr-2026-01/
- Laboratorio: https://wisp.science/
