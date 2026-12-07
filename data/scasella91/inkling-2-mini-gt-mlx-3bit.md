# scasella91/Inkling-2-Mini-GT-MLX-3bit

## Resumen

Inkling-2-Mini-GT-MLX-3bit es una cuantizacion a 3 bits del modelo multimodal thinkingmachines/Inkling-2-Mini (26.400 millones de parametros totales, 5.400 millones activos en su configuracion MoE con lazo), publicada por el usuario scasella91 para ejecucion nativa en Apple Silicon mediante la libreria MLX y el stack mlx-vlm. El checkpoint emplea una estrategia de asignacion de bits por modulo denominada "Loop-Torque", disenada especificamente para transformadores con lazo (looped transformers) en los que el tronco se recorre entre 24 y 48 veces, un escenario en el que la cuantizacion uniforme degrada el rendimiento de forma desproporcionada.

El modelo resuelve el problema de desplegar un VLM MoE de 26.400 millones de parametros en equipos con memoria unificada de 24 GB o mas, manteniendo una calidad cercana al profesor original. Segun la model card, el checkpoint ocupa 11,91 GiB en el tronco principal (12,50 GiB incluyendo la cabeza MTP de decodificacion especulativa) y alcanza un pico de 14,36 GiB en Metal durante la inferencia, con una velocidad de decodificacion de 29,9 tok/s a 2K de contexto.

Es relevante ahora porque combina tres tendencias: cuantizacion de precision mixta adaptada a arquitecturas no convencionales, soporte de contexto largo de hasta 128K mediante un motor KV propio (GT-KV) y despliegue sin codigo de modelo personalizado sobre mlx-vlm, lo que reduce la friccion de integracion. La licencia Apache-2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con lazo (looped transformer) y mezcla de expertos (MoE) |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 5,4B (segun model card) |
| Longitud de contexto | 128K con motor GT-KV (linea base de 2K medida en benchmarks) |
| Tipos de cuantizacion | 3 bits con asignacion de bits por modulo (Loop-Torque), group_size=64 afin |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 13,5 GB |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, desarrollado por Thinking Machines Lab, es un transformer con lazo: un tronco compartido que se ejecuta de forma iterativa entre 24 y 48 pasadas, combinado con una capa de mezcla de expertos que activa aproximadamente 5,4B de los 26,4B parametros totales por token. Esta arquitectura reduce el coste por parametro almacenado pero penaliza la cuantizacion uniforme, ya que los errores se acumulan en cada pasada del lazo.

La cuantizacion GT-MLX aborda ese problema asignando precision de forma no uniforme por modulo: los modulos sensibles a la iteracion reciben mas bits mientras que los robustos se comprimen mas agresivamente. El resultado declarado es un KL respecto al profesor de 0,02133 nats y un 93,98% de acuerdo top-1, el valor mas bajo de KL entre los checkpoints comparados en la model card. El checkpoint incluye ademas una cabeza MTP (Multi-Token Prediction) de 606,35 MiB para decodificacion especulativa, empaquetada pero no indexada en el manifiesto principal, y un motor KV opcional (GT-KV) que aplica cuantizacion de 4 bits sobre una proyeccion SO(4) con 8 pasadas globales para sostener 128K de contexto. No se detalla en la informacion disponible la composicion del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, acepta imagenes y texto como entrada.
- Razonamiento matematico: 86,67% en GSM8K segun la model card.
- Generacion de codigo: 68,75% pass@1 en MBPP-Verified.
- Razonamiento cientifico y STEM: 78,12% en el conjunto ARC+STEM.
- Tool calling / function calling: 92,50% en el benchmark Tool-JSON.
- Contexto largo: soporte de hasta 128K tokens mediante el motor GT-KV opcional.
- Decodificacion especulativa: cabeza MTP incluida (no verificada en runtimes externos segun la model card).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo en local: con 68,75% de pass@1 en MBPP-Verified y soporte de tool calling, el modelo puede integrarse en editores o pipelines de CI/CD que necesiten generar y validar parches sin enviar codigo a la nube, ejecutandose en un Mac de 24 GB.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o PDFs renderizados, con contexto suficiente para documentos extensos gracias a los 128K tokens.
- Razonamiento matematico asistido: el 86,67% en GSM8K lo hace adecuado para tutoria o verificacion de calculos paso a paso en entornos educativos o financieros donde la privacidad impide usar APIs externas.
- Agentes multi-paso con llamadas a herramientas: el 92,50% en Tool-JSON y la ventana de 128K permiten mantener historiales largos de interaccion con APIs, util para automatizacion de tareas administrativas o de investigacion.
- Prototipado e investigacion en Apple Silicon: investigadores que estudian transformadores con lazo o tecnicas de cuantizacion pueden usar este checkpoint como referencia reproducible con el motor GT-KV y el codigo abierto asociado.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse completamente en local sobre MLX con licencia Apache-2.0, encaja en escenarios sanitarios, legales o industriales donde los datos no pueden salir del dispositivo.
- Evaluacion comparativa de cuantizaciones: sirve como punto de referencia para medir el impacto de la precision mixta frente a cuantizaciones uniformes en arquitecturas MoE con lazo.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre Apple M4 Pro de 24 GB, subprocesos aislados, N=400 tareas agrupadas:

| Modelo | KL profesor (nats) | Top-1 agree | GSM8K (N=120) | MBPP-Ver. pass@1 (N=80) | ARC+STEM (N=160) | Tool-JSON (N=40) | Pooled-400 | Decode (tok/s) | Pico Metal |
|---|---|---|---|---|---|---|---|---|---|
| VI Uniform 2bit | 0,10930 | 86,58% | 39,17% | 63,75% | 73,75% | 100,00% | 64,00% | 28,5 | 11,53 GiB |
| GT-MLX 2bit | 0,07506 | 89,32% | 91,67% | 62,50% | 78,75% | 90,00% | 80,50% | 29,6 | 11,52 GiB |
| VI Uniform 3bit | 0,02296 | 93,84% | 65,83% | 66,25% | 78,75% | 100,00% | 74,50% | 28,8 | 14,37 GiB |
| GT-MLX 3bit (este) | 0,02133 | 93,98% | 86,67% | 68,75% | 78,12% | 92,50% | 80,25% | 29,9 | 14,36 GiB |

La model card reporta una mejora de +20,83 pp sobre VisualInference/Inkling-2-Mini-MLX-3bit en GSM8K (p de McNemar = 1,62e-06) y de +5,75 pp en Pooled-400 (p = 8,24e-04). El prefill a 2K se situa en 370,3 tok/s. A 128K con GT-KV, la decodificacion baja a 28,1 tok/s con un pico de 14,19 GiB.

## Requisitos de hardware

- VRAM / memoria unificada: 14,36 GiB de pico en Metal a 2K de contexto; 14,19 GiB a 128K con GT-KV. El tronco principal en disco ocupa 11,91 GiB y 12,50 GiB con la cabeza MTP.
- Equipos recomendados: Mac con Apple Silicon de 24 GB o mas (M4 Pro medido). Para equipos de 16-18 GB existe la variante de 2 bits (9,06 GiB de tronco, 11,52 GiB de pico).
- GPU consumer: no aplica directamente; el checkpoint es nativo de MLX y esta pensado para memoria unificada de Apple Silicon, no para GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-vlm (carga directa, sin codigo de modelo personalizado), CLI GT-KV incluida en el repositorio de codigo, y potencialmente oMLX o mlx-lm (la model card indica que la ejecucion especulativa MTP en estos runtimes no se verifico).
- Rendimiento medido: 370,3 tok/s de prefill a 2K, 29,9 tok/s de decodificacion a 2K y 28,1 tok/s a 128K con GT-KV en M4 Pro de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Pooled-400 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-GT-MLX-3bit | 26,4B totales / 5,4B activos | 128K (GT-KV) | 86,67% | 80,25% | Apache-2.0 | Hugging Face |
| VisualInference/Inkling-2-Mini-MLX-3bit | 26,4B totales / 5,4B activos | no disponible | 65,83% | 74,50% | Apache-2.0 (base) | Hugging Face |
| Inkling-2-Mini-GT-MLX-2bit | 26,4B totales / 5,4B activos | 128K (GT-KV) | 91,67% | 80,50% | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base sin cuantizar) | 26,4B totales / 5,4B activos | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint esta disenado exclusivamente para Apple Silicon con MLX; no es portable a CUDA sin conversion adicional.
- La ejecucion de la cabeza MTP para decodificacion especulativa no fue verificada en runtimes externos como oMLX o mlx-lm, solo en mlx-vlm nativo.
- Los benchmarks se midieron en un unico equipo (M4 Pro de 24 GB) y con N=400 tareas agrupadas; el rendimiento puede variar en otros chips o configuraciones de memoria.
- No se detalla la composicion del dataset de entrenamiento ni los idiomas soportados, por lo que el comportamiento multilingue es incierto.
- Riesgo de alucinacion inherente a los modelos generativos; el 92,50% en Tool-JSON implica que aproximadamente 1 de cada 13 llamadas a herramientas puede tener formato incorrecto.
- El contexto de 128K depende del motor GT-KV opcional; sin el, la ventana efectiva medida en benchmarks es de 2K.
- La licencia Apache-2.0 permite uso comercial, pero el autor del checkpoint no ofrece garantias explicitas sobre la calidad del proceso de cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/scasella91/Inkling-2-Mini-GT-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante de 2 bits: https://huggingface.co/scasella91/Inkling-2-Mini-GT-MLX-2bit
- Checkpoint comparado de VisualInference: https://huggingface.co/VisualInference/Inkling-2-Mini-MLX-3bit
- Codigo y motor GT-KV: https://github.com/scasella/gt-mlx-inkling2
- Observatorio interactivo (GitHub Pages): https://scasella.github.io/gt-mlx-inkling2/
- Space de demostracion: https://huggingface.co/spaces/scasella91/Inkling-2-Mini-GT-MLX-Observatory
