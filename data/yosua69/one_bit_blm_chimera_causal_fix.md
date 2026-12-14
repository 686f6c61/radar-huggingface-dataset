# Yosua69/one_bit_blm_chimera_causal_fix

## Resumen

One-Bit BLM Chimera — Causal Fix es un modelo experimental de generacion de texto desarrollado por el usuario Yosua69, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de lenguaje a nivel de byte (byte-level) que combina una capa de mezcla de secuencias basada en GRU multicapa causal con un nucleo de mezcla de expertos (MoE) de cuatro bloques, cuyas capas lineales emplean cuantizacion de 1 bit mediante el esquema AbsMean de BitNet. El modelo se entrena por destilacion de conocimiento (knowledge distillation) a partir del profesor Qwen/Qwen2.5-14B en cuantizacion de 4 bits.

El checkpoint publicado corresponde al epoch 1 de un plan de 50 epochs, por lo que se trata de un artefacto en estado temprano de entrenamiento y no de un modelo listo para produccion. El repositorio ocupa 0,4 GB y el peso se distribuye en formato PyTorch (`.pth`), no en safetensors ni GGUF. El vocabulario es de 257 tokens (bytes crudos mas un token EOS), lo que elimina la dependencia de un tokenizador subword y permite procesar cualquier secuencia de bytes.

Su relevancia actual es principalmente de investigacion: explora la viabilidad de combinar modelos byte-level, MoE y cuantizacion extrema de 1 bit con destilacion desde un profesor grande, y documenta un esquema de entrenamiento con dos GPU separadas (una dedicada a inferencia del profesor, otra al entrenamiento del alumno). No obstante, al estar en el epoch 1 de 50 y contar con 8 descargas y 0 likes, no debe considerarse un modelo validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: GRU multicapa causal para mezcla de secuencias + 4 bloques MoE por posicion con capas lineales de 1 bit (BitNet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 4 expertos por bloque, sin datos de parametros por experto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento nativo con cuantizacion de 1 bit AbsMean (BitNet) en capas lineales; pesos publicados en precision PyTorch (`.pth`) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`), con checkpoints por epoch (`pytorch_model_epochN.pth`) y copia del ultimo en `pytorch_model.pth` |

## Arquitectura y entrenamiento

La arquitectura se aparta del transformer convencional. La mezcla de secuencias se realiza mediante una GRU multicapa de tipo causal, que procesa la entrada a nivel de byte y mantiene un estado oculto que se cachea para la generacion incremental. Sobre esa representacion se aplican cuatro bloques MoE por posicion, cada uno con cuatro expertos. Las capas lineales de estos bloques usan cuantizacion AbsMean de 1 bit, el esquema propuesto en BitNet, lo que reduce drasticamente el coste de almacenamiento y de operaciones de multiplicacion-acumulacion. El vocabulario de entrada son bytes crudos (257 simbolos incluido EOS), sin tokenizador subword.

El entrenamiento se basa en destilacion de conocimiento desde Qwen/Qwen2.5-14B en cuantizacion de 4 bits, usado exclusivamente en modo inferencia. El autor describe un montaje con dos GPU separadas: una dedicada al profesor y otra al alumno (forward, backward y optimizador), sin replicacion de datos en paralelo. Para evitar el colapso de expertos en el MoE se anade una perdida de balanceo de carga basada en importance loss (Shazeer et al.) en cada capa MoE. El checkpoint publicado es el epoch 1 de 50 planificados, por lo que el modelo ha visto una fraccion minima del entrenamiento previsto. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de byte en ingles, con capacidad teorica de representar cualquier secuencia de bytes sin errores de tokenizacion.
- Generacion incremental con cache de estado oculto, segun la model card.
- Razonamiento, codigo y matematicas: no hay evidencia publicada de estas capacidades; al estar en el epoch 1 de 50, no se puede afirmar que las tenga.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card; el enfoque byte-level permitiria en teoria procesar otros idiomas, pero no hay validacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre cuantizacion de 1 bit: el modelo sirve como banco de pruebas para estudiar el comportamiento de capas lineales AbsMean en un LM byte-level con MoE, comparando checkpoints por epoch.
- Estudio de destilacion desde profesores grandes: permite analizar como un alumno de 1 bit absorbe el conocimiento de Qwen2.5-14B en 4 bits y que senales se pierden en las primeras epochs.
- Experimentos con modelos byte-level: util para evaluar si un vocabulario de 257 bytes es suficiente para tareas de generacion en ingles sin tokenizador subword.
- Analisis de balanceo de carga en MoE: la inclusion de importance loss en cada capa permite reproducir y medir el efecto de esta perdida sobre la distribucion de expertos.
- Docencia y divulgacion: como ejemplo didactico de arquitectura hibrida GRU + MoE + BitNet con codigo de inferencia autocontenido en `inference.py`.
- Pruebas de infraestructura de entrenamiento con dos GPU: el esquema profesor/alumno descrito es replicable para validar pipelines de destilacion en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,4 GB, lo que sugiere que los pesos caben holgadamente en cualquier GPU consumer, pero el tamano real del modelo en memoria no se documenta.
- GPU recomendadas: no disponible. El autor menciona un montaje de dos GPU separadas para entrenamiento, sin especificar modelos.
- Compatibilidad con GPU consumer: probable por el tamano del repositorio (0,4 GB), pero no confirmada en la model card.
- Opciones de despliegue: el autor proporciona `inference.py` con las funciones `load_from_hub` y `generate`, que se ejecutan via `exec` sobre el fichero descargado con `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni pesos en GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| One-Bit BLM Chimera — Causal Fix | no disponible | no disponible | 1 bit (BitNet) en lineales | Apache 2.0 | Hugging Face, 8 descargas |
| BitNet b1.58 (Microsoft) | 700M / 1.3B / 3B (variantes publicadas) | 2048 tokens en las variantes conocidas | 1,58 bits ternario | MIT (repositorio de referencia) | Hugging Face, ampliamente descargado |
| Qwen2.5-14B (profesor) | 14B | 32.768 tokens | 4 bits en la variante usada como profesor | Apache 2.0 | Hugging Face, muy extendido |

La comparacion con BitNet b1.58 es la mas directa por el uso de cuantizacion extrema, aunque las arquitecturas difieren: BitNet b1.58 es un transformer con pesos ternarios, mientras que este modelo usa GRU causal y MoE. Frente a su profesor Qwen2.5-14B, el alumno busca una reduccion de coste de ordenes de magnitud, pero no hay datos publicados que cuantifiquen la degradacion.

## Limitaciones y advertencias

- Estado de entrenamiento muy temprano: solo 1 epoch de 50 planificados, por lo que la calidad de generacion es previsiblemente baja y no representativa del objetivo final.
- Ausencia total de benchmarks: no hay MMLU, HumanEval, GSM8K ni ninguna otra metrica publicada.
- Idiomas: solo se declara ingles; el enfoque byte-level no garantiza un rendimiento multilingue aceptable.
- Longitud de contexto no documentada, lo que impide planificar usos con contexto largo.
- Riesgo de alucinacion: no evaluado; en un modelo en epoch 1 la generacion puede ser incoherente o repetitiva.
- Sesgos conocidos: no documentados; al destilar de Qwen2.5-14B, podria heredar sesgos del profesor, pero no hay analisis publicado.
- Formato de pesos no estandar: `.pth` cargado mediante `exec` de un script remoto, lo que introduce riesgos de seguridad y complica la integracion en pipelines convencionales.
- Sin soporte de tool calling, agentes ni cuantizaciones GGUF/AWQ/GPTQ publicadas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion desaconseja cualquier despliegue en produccion.
- El esquema de carga via `exec(open(hf_hub_download(...)).read())` ejecuta codigo arbitrario del repositorio; debe auditarse antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yosua69/one_bit_blm_chimera_causal_fix
- Profesor Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- BitNet (repositorio de referencia de Microsoft Research): https://github.com/microsoft/BitNet
- Paper de BitNet b1.58: https://arxiv.org/abs/2402.17764
- Paper de outragely large neural networks con MoE y load balancing (Shazeer et al.): https://arxiv.org/abs/1701.06538
