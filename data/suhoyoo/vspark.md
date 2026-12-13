# suhoyoo/VSpark

## Resumen

VSpark es un conjunto de tres modelos borrador (draft models) disenados para acelerar la decodificacion especulativa de modelos vision-language-action (VLA) autorregresivos en tareas de robotica. Lo desarrolla un equipo academico liderado por Suho Yoo (con Jang, Cho, Lee, Jeong y Chung como coautores) y se publica junto al articulo arXiv:2611.22666. El problema que resuelve es la latencia inherente a la generacion autorregresiva de secuencias de acciones en politicas roboticas: cada token de accion requiere una pasada completa del modelo objetivo, lo que limita la frecuencia de control en entornos reales.

Cada borrador es especifico de un modelo objetivo concreto: `vspark_pi0_fast.pt` acelera lerobot/pi0fast-libero, `vspark_actioncodec.pt` acelera SmolVLM2-2.2B-ActionCodec-AR-LIBERO y `vspark_starvla.pt` acelera Qwen2.5-VL-FAST-LIBERO-4in1. La verificacion se mantiene exacta, de modo que la decodificacion es sin perdida (lossless): el resultado es identico al del modelo objetivo, solo que mas rapido. Los incrementos de velocidad medidos sobre los cuatro suites de LIBERO en una RTX 4090 son de 1,93x, 2,10x y 1,61x respectivamente.

El repositorio pesa 1,9 GB y contiene pesos en formato PyTorch (`.pt`). No se trata de un modelo de lenguaje general, sino de un componente de inferencia para pipelines de robotica; su relevancia actual radica en que la decodificacion especulativa, ampliamente adoptada en LLMs, se traslada aqui al dominio VLA con garantias de correccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos borrador para decodificacion especulativa sobre VLA autorregresivos (transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, sin variantes GGUF/AWQ documentadas) |
| Idiomas soportados | no disponible |
| Licencia | multiple segun borrador: Gemma Terms of Use (pi0_fast), Apache 2.0 (actioncodec), Qwen Research License no comercial (starvla); codigo VSpark bajo Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

VSpark implementa decodificacion especulativa para modelos VLA autorregresivos. El esquema clasico consiste en un modelo borrador ligero que propone varios tokens de accion por paso y un modelo objetivo que verifica en paralelo; VSpark mantiene la verificacion exacta, por lo que la salida es identica a la del objetivo (lossless). Cada borrador incorpora las filas de tokens de accion del cabezal de salida de su modelo objetivo, lo que explica que herede la licencia del objetivo y que deba emparejarse estrictamente con el.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de destilacion o si se empleo RLHF/DPO. El entrenamiento esta orientado a las cuatro suites de LIBERO (libero_goal, libero_object, libero_spatial, libero_10) y las aceleraciones reportadas se promedian sobre ellas en una unica RTX 4090. El codigo de entrenamiento e inferencia esta en el repositorio GitHub del proyecto.

## Capacidades

- Aceleracion de inferencia para politicas VLA autorregresivas mediante decodificacion especulativa.
- Verificacion exacta: la decodificacion es sin perdida, la salida coincide con la del modelo objetivo.
- Soporte de tres objetivos concretos: pi0_fast (PaliGemma), SmolVLM2-2.2B-ActionCodec-AR y Qwen2.5-VL-FAST (3B).
- Evaluacion integrada en el benchmark LIBERO con script `inference/eval_libero.py`.
- Generacion de secuencias de acciones para manipulacion robotica (no genera texto libre ni codigo).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM general.
- Capacidades multilingues: no aplica; el modelo opera sobre observaciones visuales y tokens de accion.

## Casos de uso

- Control de robot manipulador en tiempo real: usar el borrador emparejado con el objetivo para reducir la latencia por paso de accion, permitiendo frecuencias de control mas altas en tareas LIBERO sin alterar la politica aprendida.
- Evaluacion comparativa de politicas VLA: medir el coste real de inferencia de pi0_fast, SmolVLM2-ActionCodec o Qwen2.5-VL-FAST con y sin decodificacion especulativa sobre las cuatro suites de LIBERO.
- Despliegue en hardware de consumo: al caber en una RTX 4090, permite ejecutar pipelines VLA acelerados en estaciones de trabajo con GPU unica en lugar de clusters.
- Investigacion en decodificacion especulativa aplicada a robotica: el codigo Apache 2.0 permite adaptar el esquema a nuevos objetivos VLA y estudiar el equilibrio entre velocidad y exactitud.
- Prototipado de aplicaciones de robotica de bajo coste: usar el borrador Apache 2.0 (actioncodec) como base para experimentos sin restricciones comerciales.
- Benchmarking reproducible: el script de evaluacion y los checkpoints permiten replicar los numeros de speedup publicados en el paper.

## Benchmarks y rendimiento

Aceleraciones medidas sobre los cuatro suites de LIBERO, promediadas, en una RTX 4090 (datos de la model card):

| Borrador | Modelo objetivo | Speedup LIBERO |
|---|---|---|
| `vspark_pi0_fast.pt` | lerobot/pi0fast-libero | 1,93x |
| `vspark_actioncodec.pt` | ZibinDong/SmolVLM2-2.2B-ActionCodec-AR-LIBERO | 2,10x |
| `vspark_starvla.pt` | StarVLA/Qwen2.5-VL-FAST-LIBERO-4in1 | 1,61x |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (tasas de exito por suite, MMLU, HumanEval, GSM8K) ni metricas de latencia absoluta o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 1,9 GB, por lo que los pesos de cada borrador son una fraccion de esa cifra y deben sumarse a los del modelo objetivo correspondiente.
- GPU de referencia en las mediciones: una RTX 4090, lo que indica que el pipeline completo cabe en una GPU de consumo de gama alta.
- GPU recomendadas: RTX 4090 (validada); A100/H100 no documentadas pero compatibles por mayor VRAM.
- Cabe en GPU de consumo: si, segun la model card (RTX 4090).
- Opciones de despliegue: el codigo propio del proyecto (`inference/eval_libero.py`) y el repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en terminos absolutos; solo se publican los factores de speedup relativos.

## Comparativa con modelos similares

No se dispone de informacion sobre otros conjuntos de borradores de decodificacion especulativa para VLA en la documentacion proporcionada. La comparacion natural es contra la inferencia sin aceleracion de los propios objetivos:

| Configuracion | Speedup vs. objetivo sin borrador | Licencia | Disponibilidad |
|---|---|---|---|
| VSpark + pi0_fast | 1,93x | Gemma Terms of Use | Hugging Face |
| VSpark + SmolVLM2-ActionCodec | 2,10x | Apache 2.0 | Hugging Face |
| VSpark + Qwen2.5-VL-FAST | 1,61x | Qwen Research License (no comercial) | Hugging Face |

## Limitaciones y advertencias

- Cada borrador solo funciona emparejado con su objetivo concreto; no son intercambiables ni reutilizables con otros VLA.
- La licencia es multiple y restrictiva en dos de los tres casos: el borrador de pi0_fast hereda Gemma Terms of Use y el de starvla hereda la Qwen Research License, que prohibe uso comercial.
- Solo el borrador `vspark_actioncodec.pt` es Apache 2.0 y apto para uso comercial (sujeto a la licencia del objetivo SmolVLM2).
- Los speedups reportados se midieron unicamente en LIBERO y en una RTX 4090; el rendimiento en otras tareas, robots o GPUs puede diferir.
- No hay datos publicados sobre sesgos, alucinacion o robustez fuera de las suites evaluadas.
- No se documentan idiomas soportados ni capacidades de texto general; no debe usarse como sustituto de un LLM.
- Al ser pesos `.pt` sin cuantizaciones publicadas, el despliegue depende del framework PyTorch y del codigo del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suhoyoo/VSpark
- Pagina del proyecto: https://suho-yoo.github.io/VSpark/
- Paper: https://arxiv.org/abs/2611.22666
- Codigo: https://github.com/suho-yoo/VSpark
- Objetivo pi0_fast: https://huggingface.co/lerobot/pi0fast-libero
- Objetivo SmolVLM2-ActionCodec: https://huggingface.co/ZibinDong/SmolVLM2-2.2B-ActionCodec-AR-LIBERO
- Objetivo StarVLA: https://huggingface.co/StarVLA/Qwen2.5-VL-FAST-LIBERO-4in1
- Licencia Qwen2.5-VL-3B: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Terminos de Gemma: https://ai.google.dev/gemma/terms
