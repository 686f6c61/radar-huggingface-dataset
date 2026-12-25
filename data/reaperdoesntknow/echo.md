# reaperdoesntknow/echo

## Resumen

**echo** es un checkpoint de lenguaje de la familia TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. El modelo emplea una arquitectura personalizada (`tamelm_two_axis`) que combina atención enrutada, atención de profundidad y un mezclador de expertos (MoE) sin descarte de tokens (dropless). Cuenta con aproximadamente 707 millones de parámetros en pesos completos, 12 capas, dimensión de embedding de 1024 y una ventana de contexto máxima configurada de 1024 tokens.

Se trata de un modelo conceptual de investigación orientado a explorar una configuración arquitectónica concreta, no a demostrar capacidad de razonamiento ni rendimiento en benchmarks. El propio autor advierte que los nombres de arquitectura y los campos de configuración describen la implementación, no habilidades demostradas. Su relevancia actual reside en el interés experimental de su diseño (atención de profundidad, MoE dropless y backend FlexAttention) más que en cifras de rendimiento publicadas.

El repositorio incluye pesos, tokenizador, `config.json` y código de modelo personalizado (`modeling_tamelm.py`). No se declara licencia, ni idiomas, ni receta de entrenamiento reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (tipo `tamelm_two_axis`): atención enrutada, atención de profundidad y MoE dropless |
| Parametros totales | 707.140.400 (metadatos del Hub) |
| Parametros activos | no disponible (configuración MoE con 4 expertos y top-k = 2, pero sin recuento de activos publicado) |
| Longitud de contexto | 1024 tokens (longitud máxima configurada) |
| Tipos de cuantizacion | no disponible (dtype configurado: float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no declarada en el repositorio) |
| Formato de pesos | safetensors (repo de 14,1 GB) |

Otros parámetros de la configuración publicada:

| Parametro | Valor |
|---|---|
| Capas | 12 |
| Dimension de embedding | 1024 |
| Cabeceras de consulta (query heads) | 16 |
| Cabeceras clave/valor (KV heads) | 4 |
| Expertos | 4 |
| Top-k de expertos | 2 |
| Dimension oculta de expertos | 4096 |
| Modo de profundidad | `attention` |
| Dimension de profundidad | 768 |
| Cabeceras de profundidad | 8 |
| Ranuras de profundidad (depth slots) | 16 |
| Backend de atencion | `flex` (FlexAttention) |
| Backend de expertos | `grouped` (grouped GEMM) |
| Vocabulario | 49152 |
| Dtype configurado | `float32` |
| Version de Transformers registrada | 5.5.0 |
| Uso de caché (`use cache`) | `false` |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura Transformer modificada denominada TAMELM, con dos ejes: por un lado, un mecanismo de atención enrutada con 16 cabeceras de consulta y 4 cabeceras clave/valor (agrupación de tipo GQA); por otro, un mecanismo de atención de profundidad con dimensión 768, 8 cabeceras y 16 ranuras. En paralelo, las capas de mezclador de expertos emplean una formulación MoE dropless con 4 expertos, top-k = 2 y dimensión oculta de 4096, con backend grouped GEMM. El export incluido selecciona el backend `flex` (FlexAttention/Triton); existe un export separado llamado `Echo_R` que selecciona el backend `dense`, pero el autor aclara que esa diferencia de configuración no establece linaje de entrenamiento ni equivalencia entre pesos.

El código de modelo (`modeling_tamelm.py`) es personalizado, no una arquitectura integrada en Transformers; mapea `AutoConfig` a `TAMEConfig` y `AutoModelForCausalLM` a `TAMELM`. Incluye alternativas densas de referencia y aceleración opcional con CUDA FlexAttention y grouped GEMM sobre Triton. No se documenta receta completa de entrenamiento: ni número de tokens, ni composición o licencias de los datasets, ni duración, optimizador, hardware o criterios de selección de checkpoints. Tampoco consta uso de RLHF, DPO ni similares. El valor `use cache: false` en la configuración indica que, en este export, no se emplea caché de clave/valor durante la generación.

## Capacidades

- Generación de texto autoregresiva con tokenizador propio de vocabulario 49152.
- Razonamiento y matemáticas: no disponible (el autor no afirma capacidades demostradas).
- Generación de código: no disponible.
- Vision o audio: no disponible.
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidad especial destacada: mecanismo de atención de profundidad (procesamiento iterativo sobre slotes de profundidad) y MoE dropless con backend grouped GEMM, orientados a investigación arquitectónica.

## Casos de uso

- Investigación de arquitecturas de atención: el modelo sirve como banco de pruebas para estudiar atención enrutada, atención de profundidad y MoE dropless en un modelo de ~707 M de parámetros, comparando su comportamiento con variantes densas (`Echo_R`).
- Experimentos de reproducibilidad en entornos de investigación: al incluir `modeling_tamelm.py` y `config.json`, permite auditar la implementación y fijar una revisión concreta del repositorio para réplicas controladas.
- Evaluación comparativa de backends de atención: la presencia de rutas `flex` (FlexAttention/Triton) y `dense` en el mismo código permite medir diferencias de rendimiento y corrección entre ambos backends en hardware con CUDA compatible.
- Pruebas de mecanismos MoE en modelos pequeños: el MoE dropless con 4 expertos y top-k = 2 facilita estudiar enrutado experto y balanceo de carga sin modelos de miles de millones de parámetros.
- Docencia y formación: se puede emplear como ejemplo didáctico de código de modelo personalizado en Transformers, mostrando el mapeo `auto_map`, la configuración y las alternativas de backend.
- Exploración de atención de profundidad: con 16 ranuras y dimensión 768, el modelo permite analizar el efecto de iteraciones de profundidad sobre el estado oculto y su impacto en la generación de texto.
- Ideal para entornos de prototipado en los que se requiera inspeccionar el estado interno del modelo (atención, rutas de expertos) más que obtener calidad de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no asserta puntuaciones de MMLU, HumanEval, GSM8K ni comparativas; además, no existe receta de evaluación reproducible, por lo que no se pueden establecer cifras cuantitativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: con 707.140.400 parámetros y pesos en `float32`, la carga completa ocuparía aproximadamente 2,8 GB de VRAM (unos 4 bytes por parámetro). Si se convierte a `float16` o `bfloat16`, el requisito baja a unos 1,4 GB; a `int8`, alrededor de 0,7 GB. No obstante, el autor indica que el export selecciona backend `flex` y `use cache: false`, lo que condiciona el uso de memoria y la ejecución.
- GPU recomendadas: no hay recomendaciones publicadas. Dado que el backend `flex` requiere soporte de FlexAttention (Triton/CUDA), es esperable que funcione en GPU con soporte de FlashAttention/FlexAttention (por ejemplo, A100, H100, GPUs Ada/Hopper). El backend `dense` sería la alternativa sin dependencias de Triton.
- Cabida en GPU de consumo: por tamaño, cabría cómodamente en GPUs de consumo con al menos 4-6 GB de VRAM (RTX 3060, RTX 4070, RTX 4090), aunque la disponibilidad del backend `flex` depende de la versión de PyTorch/Triton y del hardware; el backend `dense` sería el más seguro.
- Opciones de despliegue: se distribuye en safetensors con código personalizado; requiere `transformers` con ejecución de código remoto (`trust_remote_code=True`) o cargar `modeling_tamelm.py` explícitamente. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, ya que la arquitectura TAMELM es custom y no está integrada en esas herramientas.
- Latencia y throughput estimados: no disponible. No hay datos publicados de rendimiento, precisión de inferencia ni tiempos de generación.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa de rendimiento. Se comparan solo características estructurales con alternativas de tamaño y construcción divergentes; las cifras de calidad no están disponibles para ninguno de los modelos mencionados en el contexto del presente sencillo.

| Modelo | Parametros | Contexto | Licencia | Arquitectura destacada |
|---|---|---|---|---|
| echo (TAMELM) | ~707 M | 1024 | no disponible | Atención de profundidad + MoE dropless |
| Alternativas de tamaño ~700 M | no disponible en esta ficha | no disponible | no disponible | Transformer denso habitual |
| Modelos MoE pequeños públicos | no disponible en esta ficha | no disponible | no disponible | MoE con enrutado top-k |

No se dispone de modelos comparables documentados dentro de la información proporcionada; se recomienda evaluar `echo` frente a transformadores densos de ~700 M en condiciones experimentales controladas antes de cualquier decisión.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no asigna licencia; es imprescindible consultar con el propietario antes de redistribuir o desplegar, y no debe inferirse una licencia a partir del framework o de las dependencias.
- Sin receta de entrenamiento: se desconocen datos de entrenamiento, número de tokens, composición, preprocesado y criterios de selección de checkpoints. No hay evidencia de alineamiento (RLHF/DPO) ni de filtro de contenidos.
- Riesgo de alucinación y sesgos: no evaluados. El autor advierte que la salida del modelo puede ser incorrecta, sesgada o insegura, y que no debe usarse en decisiones de consecuencias sin verificación independiente.
- Ventana de contexto corta: 1024 tokens, con `use cache: false`; no es adecuado para tareas de contexto largo ni conversaciones multi-turno extensas.
- Idiomas no declarados: no hay evidencia de capacidades multilingües.
- Código personalizado: requiere revisar `modeling_tamelm.py` antes de habilitar `trust_remote_code`; se recomienda fijar una revisión del repositorio para reproducibilidad.
- Compatibilidad de backend: el export `flex` depende del runtime (CUDA, Triton, versiones de PyTorch); no existe una garantía de inferencia independiente del hardware.
- Calidad no demostrada: el autor explicita que no hay informe de evaluación reproducible ni afirmaciones de producción; se trata de un modelo conceptual de investigación.
- Tamaño del repositorio de 14,1 GB para ~707 M de parámetros, lo que sugiere que los pesos pueden estar en formatos o precisiones que ocupan más espacio de lo esperable por los metadatos; verificar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/echo
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/echo/tree/main
- Configuración publicada (`config.json`): https://huggingface.co/reaperdoesntknow/echo/blob/main/config.json
- Implementación personalizada (`modeling_tamelm.py`): https://huggingface.co/reaperdoesntknow/echo/blob/main/modeling_tamelm.py
