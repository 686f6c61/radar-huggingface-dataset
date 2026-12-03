# nightmedia/Qwen3.6-35B-A3B-Mirage-Deckard-mxfp8-mlx

## Resumen

Qwen3.6-35B-A3B-Mirage-Deckard-mxfp8-mlx es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) publicado por nightmedia, un laboratorio independiente que distribuye merges y fine-tunes experimentales sobre la familia Qwen. El modelo resulta de la fusion de dos linajes: nightmedia/Qwen3.6-35B-A3B-Mirage y DavidAU/Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune, ambos derivados de la arquitectura Qwen3.6 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token.

La variante aqui descrita se distribuye cuantizada en mxfp8 para el runtime MLX de Apple, lo que la orienta a inferencia local en hardware Apple Silicon. Segun los datos de la model card, la cuantizacion mxfp8 ocupa 42,65 GB de memoria pico y alcanza 1615 tokens por segundo, con una perplejidad de 3,712, ligeramente inferior a la del modelo base sin fusion (3,765) y muy por debajo de la del Qwen3.6-35B-A3B-Instruct de referencia (5,138).

La relevancia de esta publicacion es doble: por un lado, demuestra que los merges de modelos MoE sobre Qwen pueden mejorar metricas de razonamiento y conocimiento sin reentrenamiento adicional; por otro, evidencia el estado del ecosistema de cuantizacion para Apple Silicon, donde mxfp8 ofrece un equilibrio entre memoria y velocidad superior a bf16 en este tamano. El modelo incluye ademas un sistema de alternancia de modo de razonamiento mediante etiquetas de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.6) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8 (unica publicada en este repo); el modelo base ofrece bf16, q8-hi, mxfp8 y mxfp4 |
| Idiomas soportados | en, zh, ja, es |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (mxfp8); el linaje base incluye safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Runtime | MLX (Apple Silicon) |

## Arquitectura y entrenamiento

El modelo es un merge de dos fine-tunes sobre la misma base Qwen3.6-35B-A3B, una arquitectura MoE con 35.000 millones de parametros totales y unos 3.000 millones activos por token. La model card lista hasta diez modelos participantes en el linaje de fusion, entre ellos Qwen3.6-35B-A3B-Mirage, DavidAU/Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune, shunzou05/TerminalHorizon-35B-A3B, AllSpark-Research/Iris-mini, thomsonreuters/Thomson-1.0-Small, nightmedia/Qwen3.6-35B-A3B-Fable-Holo3.1, nightmedia/Qwen3.6-35B-A3B-FSM, Qwen/Qwen-AgentWorld-35B-A3B, orcarouter/Nex-N2.5-mini-Uncensored y Jiunsong/SuperQwen-AgentWorld-35B-A3B-abliterated. La fusion se realizo con mergekit.

El entrenamiento de los componentes incluye destilacion, chain-of-thought largo, SFT y LoRA, segun las etiquetas del repositorio, aunque la model card no detalla el numero de tokens ni la composicion del dataset. La innovacion tecnica mas destacable es la plantilla de chat corregida de froggeric/Qwen-Fixed-Chat-Templates, que permite alternar el modo de razonamiento mediante etiquetas de control think_on y think_off insertadas en el prompt de sistema o de usuario. La plantilla intercepta la etiqueta, la elimina del contexto antes de que el modelo la vea y conmuta el modo. Existe ademas un par de etiquetas think_forget y think_remember para gestionar el flag preserve_thinking. El uso de delimitadores de token de control de Qwen evita colisiones con texto real, a diferencia de plantillas anteriores que empleaban la cadena /think y rompian rutas de sistema como cd /mnt/project/think.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino, japones y espanol.
- Razonamiento con cadena de pensamiento larga (long-CoT), con modo de pensamiento conmutable mediante etiquetas de control.
- Capacidades matematicas y de STEM, segun las etiquetas del repositorio.
- Generacion de codigo, con soporte declarado para tareas de programacion.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de vision-lenguaje.
- Soporte de tool calling y function calling, heredado del linaje Qwen-AgentWorld.
- Capacidades orientadas a agentes y razonamiento multi-paso.
- Modo de humor y fabulacion creativa, segun las etiquetas fable y humour del merge.
- Alternancia entre modo de razonamiento explicito y respuesta directa sin cambiar de modelo.

## Casos de uso

- Asistente de razonamiento con contexto largo: el modelo puede alternar entre modo de pensamiento y respuesta directa segun la complejidad de la consulta, lo que permite usarlo en un unico endpoint para preguntas simples y para problemas de varios pasos.
- Analisis de documentos con imagen: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto a texto para extraer informacion estructurada en flujos de investigacion.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling permite integrarlo en agentes que consultan repositorios, ejecutan tests y proponen parches, con la ventaja de que el modo de razonamiento se puede desactivar para reducir latencia en tareas rutinarias.
- Atencion al cliente multilingue: cubre ingles, chino, japones y espanol, lo que lo hace adecuado para bases de usuarios internacionales con conversaciones multi-turno.
- Investigacion academica y prototipado: su licencia Apache 2.0 y su disponibilidad en MLX permiten experimentar en local sin coste de API, util para validar hipotesis antes de escalar a modelos mayores.
- Generacion creativa y escritura asistida: las etiquetas fable y humour del merge sugieren un ajuste orientado a narrativa y tono conversacional, aprovechable en herramientas de redaccion o generacion de guiones.
- Despliegue local en Apple Silicon: la cuantizacion mxfp8 con 42,65 GB de memoria pico y 1615 tokens por segundo permite servir el modelo en estaciones de trabajo Mac con memoria unificada alta.

## Benchmarks y rendimiento

Datos publicados en la model card para la variante mxfp8 de este merge, comparados con el modelo base y con el Instruct de referencia. Las metricas brainwaves corresponden a ARC, ARC/e, BoolQ, HellaSwag, OpenBookQA, PIQA y Winogrande.

| Modelo | ARC | ARC/e | BoolQ | HellaSwag | OBKQA | PIQA | Wino |
|---|---|---|---|---|---|---|---|
| Mirage-Deckard mxfp8 | 0,675 | 0,867 | 0,901 | 0,773 | 0,446 | 0,814 | 0,733 |
| Mirage bf16 | 0,677 | 0,868 | 0,903 | 0,770 | 0,454 | 0,820 | 0,714 |
| Mirage mxfp8 | 0,677 | 0,876 | 0,906 | 0,771 | 0,454 | 0,819 | 0,717 |
| Heavy-Deckard mxfp8 | 0,614 | 0,785 | 0,895 | no disponible | no disponible | no disponible | no disponible |
| Qwen3.6-35B-A3B-Instruct mxfp8 | 0,581 | 0,757 | 0,892 | 0,751 | 0,428 | 0,803 | 0,688 |

| Modelo | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|
| Mirage-Deckard mxfp8 | 3,712 ± 0,022 | 42,65 GB | 1615 |
| Mirage bf16 | 3,765 ± 0,023 | 76,22 GB | 1697 |
| Mirage mxfp8 | 3,776 ± 0,023 | 42,65 GB | 1480 |
| Mirage mxfp4 | 3,968 ± 0,025 | 25,33 GB | 1728 |
| Heavy-Deckard mxfp8 | 3,952 ± 0,025 | 42,65 GB | 1498 |
| Qwen3.6-35B-A3B-Instruct mxfp8 | 5,138 ± 0,037 | 42,65 GB | 1201 |

El merge mejora al Instruct de referencia en todas las metricas brainwaves y reduce la perplejidad en mas de 1,4 puntos. Frente a sus componentes individuales, el merge supera a Heavy-Deckard en ARC y ARC/e, y queda ligeramente por debajo de Mirage puro en la mayoria de tareas, con la excepcion de Winogrande (0,733 frente a 0,714).

## Requisitos de hardware

- VRAM o memoria unificada estimada: 42,65 GB en mxfp8 (dato medido en la model card). En mxfp4 el linaje base baja a 25,33 GB, aunque esta variante no se publica en ese formato.
- Hardware objetivo: Apple Silicon con memoria unificada de al menos 48-64 GB. El runtime MLX solo funciona en macOS sobre chips M-series.
- GPU NVIDIA: no es el objetivo de esta variante; para CUDA habria que usar el modelo base en safetensors con vLLM, TGI o llama.cpp.
- Cabe en consumer GPU: no en el sentido habitual; 42,65 GB excede la VRAM de una RTX 4090 (24 GB). Requiere Mac Studio, MacBook Pro con M3/M4 Max de 64 GB o superior, o GPUs profesionales con 48 GB o mas si se convierte el formato.
- Opciones de despliegue: MLX en Apple Silicon; para otras plataformas, el linaje base en transformers, vLLM, llama.cpp u Ollama.
- Throughput medido: 1615 tokens por segundo en mxfp8 para este merge, superior a los 1480 del componente Mirage en el mismo formato y a los 1201 del Instruct de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (mxfp8) | Tokens/s | Licencia |
|---|---|---|---|---|---|
| Mirage-Deckard (este) | 35B totales, 3B activos | no disponible | 3,712 | 1615 | Apache 2.0 |
| Qwen3.6-35B-A3B-Mirage | 35B totales, 3B activos | no disponible | 3,776 | 1480 | Apache 2.0 |
| Qwen3.6-35B-A3B-Instruct | 35B totales, 3B activos | no disponible | 5,138 | 1201 | Apache 2.0 |
| Heavy-Deckard Fine-Tune | 35B totales, 3B activos | no disponible | 3,952 | 1498 | Apache 2.0 |

La comparativa se limita al linaje directo porque la model card no aporta datos frente a modelos de otros laboratorios. El merge se situa como la variante con menor perplejidad y mayor throughput del conjunto, a costa de una ligera perdida en algunas tareas de conocimiento respecto a Mirage puro.

## Limitaciones y advertencias

- Modelo experimental: las etiquetas experimental, merge y fable indican un ajuste no validado en produccion. No se han publicado evaluaciones de seguridad ni de sesgo.
- Riesgo de alucinacion: la perplejidad baja no garantiza veracidad; los merges pueden amplificar errores factuales de sus componentes.
- Idiomas: solo se declaran en, zh, ja y es. El rendimiento en espanol no esta cuantificado en la model card.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar despliegues con ventanas largas.
- Formato: la variante publicada es exclusivamente MLX mxfp8, atada a Apple Silicon. No hay pesos safetensors ni GGUF en este repositorio.
- Licencia: Apache 2.0 permite uso comercial, pero los modelos base y participantes pueden tener condiciones adicionales que conviene revisar antes de redistribuir.
- Contenido: el linaje incluye un modelo etiquetado como uncensored (Nex-N2.5-mini-Uncensored) y una variante abliterated, lo que puede reducir los filtros de seguridad del modelo resultante.
- Sin soporte de la comunidad: cero descargas y cero likes en el momento de la consulta, sin issues ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.6-35B-A3B-Mirage-Deckard-mxfp8-mlx
- Modelo base Mirage: https://huggingface.co/nightmedia/Qwen3.6-35B-A3B-Mirage
- Fine-tune Heavy-Deckard: https://huggingface.co/DavidAU/Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune
- Plantilla de chat corregida: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Apoyo al autor: https://buymeacoffee.com/nightmedia
