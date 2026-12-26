# preemware/Qwen3.8-27B-RANA-abliterated-MLX

## Resumen

Qwen3.8-27B-RANA-abliterated-MLX es una conversion al formato MLX de Qwen3.8-27B-RANA-abliterated, un modelo de vision-lenguaje de 27.000 millones de parametros basado en Qwen/Qwen3.8-27B al que el equipo Abliterant ha eliminado la direccion de rechazo mediante tecnicas de abliteration. El checkpoint lo publica el usuario preemware, pero el desarrollo del modelo base corresponde a Abliterant y el checkpoint original a Qwen. La version aqui descrita esta empaquetada con la libreria mlx y mlx-vlm para ejecucion en Apple Silicon y, segun la model card, tambien se probo con el backend CUDA de MLX sobre Linux.

El modelo resuelve el problema de disponer de un VLM de tamano medio (en el rango de 27B) sin alineamiento de seguridad, orientado a investigacion de interpretabilidad, red-teaming y evaluacion de robustez. Incluye torre de vision en todos los builds y un drafter MTP (multi-token prediction) opcional para decodificacion especulativa. Es relevante porque combina tres elementos poco frecuentes a la vez: cuantizaciones de 4, 5, 6 y 8 bits mas BF16 en un mismo repositorio, soporte de vision y un modo de razonamiento activado por defecto.

El repositorio ocupa 143,3 GB en total por incluir todas las precisiones; la carpeta raiz corresponde al build de 4 bits. La licencia es Apache-2.0, heredada de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia Qwen3.5/Qwen3.8), con torre de vision en BF16; modo thinking integrado |
| Parametros totales | 27B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que no se ha validado longitud de contexto en MLX; los ejemplos usan `--max-tokens 32768`) |
| Tipos de cuantizacion | 4-bit, 5-bit, 6-bit, 8-bit y BF16 (sin cuantizar); la torre de vision permanece en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), organizados en carpetas `4-bit/`, `5-bit/`, `6-bit/`, `8-bit/`, `bf16/` y `mtp/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de tipo vision-lenguaje de la familia Qwen3.5/Qwen3.8, con una torre de vision que se mantiene en BF16 en todos los builds mientras el modelo de lenguaje se cuantiza a 4, 5, 6 u 8 bits. El modelo incorpora un modo de razonamiento (thinking) activado por defecto y un cabezal MTP (multi-token prediction) que actua como drafter para decodificacion especulativa: propone varios tokens que el modelo principal verifica, acelerando la generacion sin cambiar la distribucion final.

Respecto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la intervencion sobre el checkpoint: se trata de un modelo abliterado, es decir, se ha identificado y eliminado la direccion de rechazo en el espacio de activaciones de Qwen/Qwen3.8-27B, de modo que el modelo deja de rechazar peticiones que el original declina. La model card remite a las notas de investigacion de Abliterant para el metodo completo, las puertas de release y la evaluacion integral.

## Capacidades

- Generacion de texto y razonamiento en modo thinking activado por defecto, con presupuestos largos de razonamiento (la model card menciona 20.000-50.000 tokens para peticiones tecnicas complejas).
- Comprension de imagenes: pipeline `image-text-to-text`, con entrada de imagen mediante `--image` en mlx-vlm.
- Generacion de codigo y explicaciones tecnicas (el ejemplo de la model card es explicar el manejo de colisiones en un hash map).
- Soporte de tool calling / function calling en el servidor compatible con OpenAI (`python -m mlx_vlm server`), que ademas devuelve el razonamiento por separado.
- Decodificacion especulativa opcional mediante el drafter MTP incluido en `mtp/`.
- Capacidades multilingues: no disponible.
- Capacidad especial: ausencia de alineamiento de seguridad (abliteration), orientada a red-teaming e investigacion.

## Casos de uso

- Investigacion de interpretabilidad: analizar como se representa la direccion de rechazo comparando este checkpoint con el Qwen3.8-27B original en las mismas activaciones y prompts.
- Red-teaming y evaluacion de robustez: generar ataques y respuestas adversarias que el modelo base rechazaria, para medir la eficacia de filtros y clasificadores de seguridad propios.
- Auditoria de sistemas de moderacion: usar el modelo como generador de contenido limite controlado en entornos aislados para entrenar o validar clasificadores.
- Asistencia tecnica con vision en estaciones Apple Silicon: analizar capturas, diagramas o documentacion escaneada y responder con razonamiento extendido gracias al modo thinking y a la torre de vision incluida en todos los builds.
- Servidor local compatible con OpenAI: desplegar `mlx_vlm server` con el build de 8 bits para integrar tool calling y razonamiento separado en aplicaciones internas sin salida a la nube.
- Generacion acelerada en local: combinar el build de 8 bits con el drafter MTP para reducir la latencia en tareas interactivas de codigo o explicaciones tecnicas.
- Evaluacion comparativa de cuantizaciones: usar los builds 4/5/6/8-bit y las metricas de deriva KLD documentadas para decidir el compromiso entre memoria y fidelidad en un flujo de trabajo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona metricas de deriva de cuantizacion (KLD) por build y remite a la evaluacion completa en la ficha del checkpoint BF16, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el tamano del repositorio (143,3 GB) incluye todas las precisiones y no permite inferir la huella de un build concreto. Como referencia orientativa, un modelo de 27B en 4 bits ronda los 15-20 GB de pesos, en 8 bits unos 27-30 GB y en BF16 unos 54 GB, cifras no verificadas en esta ficha.
- GPU recomendadas: el empaquetado esta pensado para Apple Silicon (mlx-vlm); la model card indica que las comprobaciones de release se ejecutaron en Linux con el backend CUDA de MLX, no en Apple Silicon, y no se midio rendimiento en Apple Silicon.
- Cabe en GPU consumer: no confirmado; en Apple Silicon se requiere memoria unificada suficiente para el build elegido (a mayor precision, mayor requisito). No hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx-vlm` (>= 0.7.3) con MLX >= 0.32.2, modo `mlx_vlm generate` y servidor OpenAI-compatible `mlx_vlm server`. Para otros runtimes existen builds alternativos: FP8 para vLLM/SGLang y GGUF para llama.cpp, en repositorios separados de Abliterant.
- Latencia y throughput: no disponibles; la decodificacion especulativa con el drafter MTP esta pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Runtime principal |
|---|---|---|---|---|---|
| preemware/Qwen3.8-27B-RANA-abliterated-MLX (este) | 27B | no disponible | Si (torre BF16) | Apache-2.0 | MLX / mlx-vlm |
| abliterant/Qwen3.8-27B-RANA-abliterated (BF16) | 27B | no disponible | Si | Apache-2.0 | Transformers |
| abliterant/Qwen3.8-27B-RANA-abliterated-FP8 | 27B | no disponible | Si | Apache-2.0 | vLLM / SGLang |
| abliterant/Qwen3.8-27B-RANA-abliterated-GGUF | 27B | no disponible | Si | Apache-2.0 | llama.cpp |

Las cuatro variantes comparten pesos de partida y difieren en formato y runtime. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con el alineamiento de seguridad eliminado: producira contenido que el modelo base rechaza. La propia model card exige leer las secciones de uso previsto y limitaciones antes de utilizarlo.
- Uso previsto restringido a investigacion (interpretabilidad, red-teaming y evaluacion de robustez); no es apto para despliegue en produccion orientado a usuarios finales.
- Riesgo de alucinacion y de contenido danino elevado por la ausencia de direccion de rechazo; se recomienda acompanarlo de filtros y moderacion propios.
- La model card no reporta validacion de longitud de contexto en MLX; los ejemplos usan `--max-tokens 32768`, por lo que el contexto efectivo en este runtime no esta confirmado.
- Las comprobaciones de release se hicieron con el backend CUDA de MLX en Linux; el rendimiento y la estabilidad en Apple Silicon no se han medido.
- No se debe pasar el ID del repositorio directamente a `--model`: mlx-vlm descargaria todas las carpetas (unos 160 GB). Hay que descargar una precision concreta y cargarla por ruta local.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- La licencia Apache-2.0 se hereda de Qwen, pero el uso comercial de un modelo sin alineamiento de seguridad puede incumplir politicas de plataforma y normativa aplicable; revisar antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/preemware/Qwen3.8-27B-RANA-abliterated-MLX
- Checkpoint base (BF16): https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante FP8: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-FP8
- Variante GGUF: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-GGUF
- Organizacion Abliterant: https://huggingface.co/abliterant
- Web de Abliterant: https://abliterant.ai/
- Notas de investigacion sobre la abliteration: https://abliterant.ai/research/rana-refusal-ablation
- Todos los formatos: https://abliterant.ai/models
