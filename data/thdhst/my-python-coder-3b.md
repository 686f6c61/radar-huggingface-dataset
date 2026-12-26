# thdhst/my-python-coder-3b

## Resumen

`my-python-coder-3b` es un ajuste fino (fine-tune) publicado por el usuario `thdhst` sobre el modelo base `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit`. La model card lo describe como un modelo derivado del coder Qwen2.5 de 3.000 millones de parametros, entrenado mediante TRL y la tecnica GRPO (Group Relative Policy Optimization, presentada en el paper de DeepSeekMath). El sufijo "python-coder" sugiere una especializacion hacia generacion de codigo Python, aunque la model card no documenta explicitamente el dataset ni el objetivo de entrenamiento.

El modelo se publica en formato transformers con pesos safetensors y un tamano de repositorio de 0,1 GB, lo que indica que solo se suben los pesos del adaptador o una version compacta derivada de una base cuantizada a 4 bits. Se trata de un modelo experimental con 0 descargas y 0 likes en el momento de la consulta, sin licencia especificada y sin documentacion de idiomas, benchmarks ni datos de entrenamiento. Su relevancia es limitada: resulta un ejemplo de pipeline GRPO aplicado a un coder pequeno, util para experimentacion, pero no un modelo listo para produccion.

Al no existir informacion detallada del autor sobre hiperparametros, datos de entrenamiento o evaluaciones, esta ficha marca como "no disponible" todos los campos no documentados y advierte de que las capacidades heredadas del modelo base no estan verificadas en este fine-tune concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct; no detallada en la model card) |
| Parametros totales | 3B (segun el nombre del modelo y el base_model) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-Coder-3B-Instruct soporta 32.768 tokens, dato del modelo base, no confirmado en este fine-tune) |
| Tipos de cuantizacion | Base en bnb-4bit (bitsandbytes 4 bits); el repo usa safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles (model card sin lista de idiomas) |
| Licencia | no disponible (la model card declara `licence: license` sin concretar; la licencia del modelo base Qwen2.5-Coder es Apache 2.0, pero no se traslada automaticamente) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo deriva de `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit`, un Qwen2.5-Coder de 3B instruct cuantizado a 4 bits con bitsandbytes y distribuido por Unsloth. La arquitectura subyacente es la de Qwen2.5-Coder: transformer decoder-only con atencion causal, RoPE y capas de atencion de clave/valor agrupadas (GQA). La model card no detalla configuracion de capas, dimensiones ocultas ni cabezas.

El entrenamiento se realizo con TRL 1.20.0 y la tecnica GRPO, un metodo de aprendizaje por refuerzo sin modelo critico propuesto en DeepSeekMath (arXiv:2402.03300), que compara recompensas dentro de un grupo de muestras generadas para una misma pregunta y actualiza la politica con la ventaja relativa. La model card no indica el dataset, el numero de pasos, la recompensa utilizada (por ejemplo, tests unitarios o matching de codigo) ni si hubo fases previas de SFT. Se documentan las versiones del stack: Transformers 5.18.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. El tamano del repo (0,1 GB) sugiere que se publican pesos compactos (posiblemente adaptador LoRA o pesos 4-bit fusionados), pero no hay inventario de ficheros para confirmarlo.

## Capacidades

- Generacion de texto y codigo, presumiblemente orientada a Python por el nombre del modelo; no hay evaluacion publicada que lo verifique.
- Razonamiento de multiples pasos mediante el esquema de GRPO, siempre que el fine-tune haya recibido senales de recompensa coherentes.
- Capacidad de seguir instrucciones heredada del modelo base instruct (no confirmada tras el fine-tune).
- Soporte de tool calling y function calling: heredado teoricamente del base Qwen2.5-Coder, no documentado en este fine-tune.
- Soporte de agentes: no documentado.
- Capacidades multilingues: no documentadas.
- Modo de razonamiento explicito (etiquetas think): no documentado en la model card.

## Casos de uso

- Generacion asistida de codigo Python en entornos educativos: el modelo puede sugerir funciones y explicar fragmentos en cuadernos interactivos gracias a su tamano de 3B, que permite ejecucion local en GPUs de consumo.
- Prototipado rapido en scripts de automatizacion: util para completar funciones sueltas de procesamiento de datos o de logica de ficheros en un IDE, dado su caracter de coder especializado.
- Experimentacion con RL para codigo: sirve como punto de partida para reproducir pipelines GRPO con TRL sobre un coder pequeno, comparando recompensas y configuraciones antes de escalar a modelos mayores.
- Base para ajustes por dominio: al ser un fine-tune ligero sobre un base cuantizado, puede reentrenarse con conjuntos pequenos de tests o ejemplos especificos de una libreria interna.
- Evaluacion de modelos cuantizados: permite estudiar el comportamiento de un coder 4-bit tras un post-entrenamiento por refuerzo, midiendo la degradacion frente al base en ejecucion de codigo.
- Chatbot de ayuda con ejemplos de codigo en aplicaciones de escritorio: su reducido consumo de VRAM facilita integrarlo en clientes locales con `transformers` y `device_map="auto"`.
- Generacion de tests unitarios sencillos: util como generador de borradores que luego se validan manualmente o con CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, MBPP, GSM8K ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada en inferencia: al partir de una base en bnb-4bit, aproximadamente 3-4 GB para los pesos cuantizados mas 1-2 GB de overhead de KV cache y activaciones, es decir, en torno a 4-6 GB en cuantizacion 4 bits.
- GPU recomendadas: GPU con al menos 6 GB de VRAM; RTX 3060/4060 Ti, RTX 4070, A10, L4; para mayor throughput, A100 o H100 aunque el modelo queda infrautilizado.
- GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y similares con cuantizacion 4 bits.
- Opciones de despliegue: `transformers` con bitsandbytes (camino documentado en la model card), vLLM si se convierte a formato compatible, llama.cpp/Ollama si se generan GGUF a partir de los pesos (no publicados en el repo).
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thdhst/my-python-coder-3b` | 3B | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| `Qwen/Qwen2.5-Coder-3B-Instruct` | 3B | 32.768 tokens | Si, en su model card (HumanEval, MBPP, LiveCodeBench) | Apache 2.0 | Hugging Face, ampliamente usado |
| `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit` | 3B (4 bits) | 32.768 tokens | Heredados del base Qwen2.5-Coder | Apache 2.0 (segun base) | Hugging Face, distribución Unsloth |
| `Qwen/Qwen2.5-Coder-7B-Instruct` | 7B | 32.768 tokens | Si, en su model card | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo derivado carece de evaluaciones y licencia explicitas frente a los modelos base oficiales, que si publican benchmarks y condiciones de uso.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al heredar del modelo base pueden persistir sesgos de codigo y de idioma del corpus de entrenamiento de Qwen2.5-Coder.
- Riesgo de alucinacion: elevado en tareas de codigo si el fine-tune GRPO introdujo deriva respecto al base; no hay evaluaciones que lo cuantifiquen.
- Limites de contexto e idioma: la model card no declara ventana de contexto ni idiomas; no debe asumirse el contexto de 32.768 tokens del base sin verificacion empírica.
- Licencia: `licence: license` sin texto; no esta claro que la licencia Apache 2.0 del base Qwen2.5-Coder se aplique a los pesos derivados, por lo que el uso comercial queda sin garantia legal.
- Reproducibilidad: no se documentan dataset, hiperparametros ni recompensas de GRPO; resulta imposible reproducir el ajuste.
- Estado experimental: 0 descargas y 0 likes; no hay evidencia de validacion externa.
- Formato: al haberse entrenado sobre una base en bnb-4bit, el modelo puede requerir `bitsandbytes` y no es directamente compatible con llama.cpp sin conversion.
- Produccion: no se recomienda su uso en sistemas en produccion sin evaluacion previa frente al base oficial y sin aclarar la licencia.

## Enlaces

- Ficha de Hugging Face: https://huggingface.co/thdhst/my-python-coder-3b
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
- Paper de DeepSeekMath (GRPO): https://huggingface.co/papers/2402.03300
- Repositorio de TRL: https://github.com/huggingface/trl
