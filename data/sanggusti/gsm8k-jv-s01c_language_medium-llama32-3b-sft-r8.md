# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el conjunto de datos GSM8K (problemas aritmeticos de nivel escolar) en una variante identificada como "jv" (posiblemente javanes), con una configuracion de entrenamiento etiquetada como "s01c_language_medium" y rango LoRA 8 (r8). La model card, sin embargo, es la plantilla autogenerada por Hugging Face y no aporta informacion sustantiva sobre datos, hiperparametros ni evaluacion.

El modelo se distribuye en formato safetensors con 3.212.749.824 parametros y un tamano de repositorio de 6,5 GB, lo que corresponde a pesos en precision bf16/fp16. La libreria declarada es transformers y las etiquetas incluyen trl y sft, lo que confirma que el ajuste se realizo con la libreria TRL de Hugging Face mediante entrenamiento supervisado. No se especifican licencia, idiomas ni resultados de evaluacion.

Su relevancia practica es limitada y muy especifica: se trata de un experimento de ajuste fino de bajo rango sobre un modelo pequeno, probablemente orientado a mejorar el razonamiento aritmetico en un idioma o dominio concreto. No debe considerarse un modelo de proposito general ni un sustituto de Llama 3.2 3B Instruct, sino una variante especializada cuyo comportamiento real solo puede verificarse mediante evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino con SFT sobre LoRA de rango 8 |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 131.072 tokens, pero no se confirma que el ajuste lo preserve) |
| Tipos de cuantizacion | no disponible en el repositorio; al ser safetensors, admite conversion a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (el nombre sugiere posible enfoque en javanes, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,5 GB |
| Libreria | transformers (entrenado con TRL) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, preentrenado por Meta. Sobre esa base, el autor ha aplicado un ajuste fino supervisado (SFT) mediante TRL, segun indican las etiquetas del repositorio. El sufijo "r8" del nombre apunta a LoRA de rango 8, aunque no se especifica si los pesos publicados son los adaptadores LoRA fusionados con el modelo base o los adaptadores por separado; el tamano de 6,5 GB sugiere pesos completos fusionados en bf16.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO, la precision usada (fp16, bf16, fp8) ni la configuracion de hiperparametros. El nombre del repositorio menciona GSM8K, lo que indica que el corpus de ajuste probablemente consiste en problemas aritmeticos con soluciones paso a paso, pero no se confirma el volumen ni el idioma de los datos. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modos de razonamiento explicito, etc.).

## Capacidades

- Generacion de texto conversacional en el formato de chat de Llama 3.2, siempre que el ajuste no haya degradado la plantilla original.
- Razonamiento aritmetico de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K, aunque sin metricas publicadas que lo confirmen.
- Resolucion de problemas matematicos paso a paso, si el dataset de entrenamiento contenia cadenas de razonamiento.
- Capacidad multilingue heredada del modelo base, no verificada tras el ajuste.
- Soporte de tool calling y function calling: no confirmado; el ajuste SFT sobre GSM8K probablemente no lo preserve ni lo refuerce.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Modo thinking explicito: no disponible.
- Vision y audio: no soportados (el modelo base Llama 3.2 3B es solo texto).

## Casos de uso

- Experimentacion academica con ajuste fino de bajo rango: util como referencia para reproducir pipelines SFT con TRL sobre Llama 3.2 3B y comparar el efecto del rango LoRA en tareas aritmeticas.
- Evaluacion de tecnicas de destilacion de razonamiento: el modelo puede emplearse como punto de partida para medir cuanto mejora un 3B en GSM8K tras un ajuste SFT ligero, siempre con un conjunto de validacion propio.
- Generacion de explicaciones paso a paso en problemas aritmeticos simples: adecuado para prototipos de tutoria matematica en entornos controlados, dado su tamano reducido y su coste de inferencia bajo.
- Base para comparativas de ajustes especificos por idioma: si se confirma el enfoque en javanes, sirve para estudiar como un SFT pequeno afecta al rendimiento en un idioma de bajos recursos frente al modelo base.
- Pruebas de regresion en pipelines de evaluacion: al ser un modelo pequeno con pesos safetensors, es comodo para validar infraestructura de evaluacion (lm-evaluation-harness, vLLM) antes de escalar a modelos mayores.
- Fine-tuning posterior en dominios concretos: al derivar de Llama 3.2 3B, puede servir como inicializacion para nuevos ajustes SFT en tareas de matematicas o logica, con la ventaja de partir de un checkpoint ya especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M): en torno a 2-2,5 GB, con margen para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion con batching; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para inferencia local en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits (RTX 3060, RTX 4060, incluso iGPU con suficiente memoria unificada).
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF, y SGLang. La compatibilidad con text-generation-inference esta declarada en las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa del modelo base de 3B en una RTX 4090 en bf16, cabria esperar decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8 | 3,21 B | no disponible | SFT sobre GSM8K (posible javanes) | no disponible | Hugging Face, 0 descargas |
| Llama 3.2 3B Instruct (Meta) | 3,21 B | 131.072 tokens | Proposito general, alineado con RLHF | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5 3B Instruct | 3,09 B | 32.768 tokens (128K en variantes) | Proposito general, multilingue | Apache 2.0 (la mayoria de variantes) | Hugging Face, muy usado |
| Phi-3.5-mini Instruct | 3,82 B | 128.000 tokens | Proposito general, razonamiento | MIT | Hugging Face, muy usado |

La comparacion directa en rendimiento no es posible porque el modelo no publica metricas. Frente a las alternativas, su principal desventaja es la ausencia de licencia declarada, de idiomas documentados y de evaluacion; su ventaja es el tamano reducido y la posibilidad de inspeccionar el efecto de un SFT especifico sobre GSM8K.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada de Hugging Face: no documenta datos, hiperparametros, evaluacion ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; en la practica, debe tratarse como no apto para produccion hasta aclararlo.
- No se especifican los idiomas soportados; el sufijo "jv" sugiere javanes, pero no esta confirmado y el ajuste podria haber degradado el multilingüismo del modelo base.
- Riesgo elevado de alucinacion y de sobreajuste al formato de GSM8K: es probable que el modelo responda con cadenas de razonamiento aritmetico incluso ante preguntas que no lo requieran.
- No hay evidencia de que conserve tool calling, function calling ni el formato de chat de Llama 3.2 tras el ajuste.
- El contexto maximo efectivo no esta verificado; asumir 131.072 tokens sin pruebas puede provocar degradacion en ventanas largas.
- Cero descargas y cero likes en el momento de la consulta: no hay senales de uso comunitario ni de validacion externa.
- El ajuste LoRA de rango 8 sobre un dataset probablemente pequeno puede inducir olvido catastrofico de capacidades generales del modelo base.
- No se han publicado resultados de benchmarks; cualquier afirmacion sobre su calidad matematica carece de respaldo empirico.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Libreria TRL: https://huggingface.co/docs/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
