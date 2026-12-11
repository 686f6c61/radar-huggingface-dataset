# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8` es un ajuste fino por DPO (Direct Preference Optimization) de un modelo base de la familia Qwen 3.5, con aproximadamente 1.880 millones de parametros (1,88 B). El autor identificado en el repositorio es `sanggusti` y el modelo se publico en Hugging Face el 10 de diciembre de 2026. El nombre del checkpoint sugiere que el entrenamiento se ha orientado al dataset GSM8K (problemas aritmeticos de primaria), dentro de una campana experimental etiquetada como `s01c` y con un nivel de calidad o dificultad "medium", usando LoRA de rango 8 (`r8`) sobre el modelo base.

La relevancia de este checkpoint es acotada: se trata de un experimento de investigacion con cero descargas y cero "likes" en el momento de redactar esta ficha, y la model card es la plantilla automatica de Hugging Face sin contenido sustantivo. No obstante, su interes tecnico radica en que ejemplifica el flujo habitual de alineamiento mediante DPO sobre modelos pequenos (por debajo de 2 B) para tareas de razonamiento matematico, un patron cada vez mas comun para desplegar modelos ligeros en entornos con recursos limitados.

El modelo se distribuye en formato `safetensors` con la libreria `transformers` y la arquitectura declarada `qwen3_5_text`, lo que indica que hereda la configuracion de texto de Qwen 3.5 sin componentes multimodales. No se dispone de informacion publicada sobre licencia, idiomas soportados, contexto maximo ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, variante `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Metodo de ajuste | DPO con LoRA de rango 8 (segun el identificador del modelo) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint de la familia Qwen 3.5 en su variante exclusivamente de texto (`qwen3_5_text`), es decir, un transformer decoder-only con atencion causal estandar. El tamano de 1,88 B de parametros situa al modelo en la gama ligera, por debajo de los 2 B, lo que lo hace apto para inferencia en GPU de consumo. El identificador del repositorio indica que el ajuste se realizo con DPO (Direct Preference Optimization) sobre pares de preferencia, con adaptadores LoRA de rango 8 (`r8`), y que el dataset de entrenamiento esta vinculado a GSM8K, el conjunto de problemas matematicos de nivel escolar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preferencias, hiperparametros de DPO (beta, learning rate, numero de pasos) ni sobre si se aplico RLHF adicional. La model card no documenta el procedimiento, y no se han publicado notas tecnicas asociadas al checkpoint. Tampoco consta si el adaptador LoRA se ha fusionado con los pesos base o si se distribuye por separado; el tamano del repositorio (3,9 GB) es coherente con pesos en precision bf16/fp16 fusionados para un modelo de 1,88 B de parametros.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta preparado para dialogos multi-turno en formato chat.
- Razonamiento matematico: el ajuste esta orientado a problemas aritmeticos tipo GSM8K, por lo que se espera un rendimiento superior al del base en ese dominio concreto, aunque no hay evaluacion publicada que lo confirme.
- Generacion de codigo: capacidad heredada del modelo base Qwen 3.5, no verificada en este checkpoint.
- Tool calling / function calling: no disponible; no se documenta soporte explicito.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingues: no disponible; el modelo base Qwen 3.5 es multilingue, pero no se especifica que se haya conservado en este ajuste.
- Modo "thinking" o etiquetas think: no disponible; no se menciona en la informacion proporcionada.
- Vision, audio u otras modalidades: no soportadas (variante `text`).

## Casos de uso

- Experimentacion academica con DPO: el checkpoint sirve como referencia para reproducir o comparar pipelines de alineamiento con LoRA de rango 8 sobre modelos pequenos, especialmente en tareas de razonamiento aritmetico.
- Evaluacion de tecnicas de ajuste en GSM8K: util para medir el impacto de DPO frente a SFT en un modelo de 1,88 B, comparando tasas de acierto en problemas de primaria.
- Prototipado de tutores de matematicas: con un modelo de este tamano es viable desplegar un asistente educativo local que resuelva problemas paso a paso, siempre que se valide su calidad con evaluacion propia.
- Investigacion sobre olvido catastrofico: permite estudiar como un ajuste DPO especifico de matematicas afecta a las capacidades generales del modelo base (generacion libre, codigo, etc.).
- Base para nuevos ajustes: al ser un modelo ligero con licencia no confirmada, puede servir como punto de partida para experimentos de destilacion o de ajuste con otros datasets de preferencias.
- Despliegue en entornos con recursos limitados: con 1,88 B de parametros cabe en GPU de consumo, lo que permite probar pipelines de inferencia (vLLM, llama.cpp tras conversion) en estaciones de trabajo sin aceleradores de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tabla de evaluacion, y no hay datos de MMLU, GSM8K, HumanEval ni metricas equivalentes para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 3,8-4,5 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 2,5-3 GB; en 4 bits, alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070). Para cuantizacion 4 bits, es viable en GPUs con 4-6 GB (GTX 1650 Super, RTX 3050).
- Cabe en GPU de consumo: si, practicamente en toda la gama media y alta actual.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`; conversion a GGUF para llama.cpp y Ollama; vLLM y TGI si se confirma compatibilidad con la arquitectura `qwen3_5_text`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa para un modelo de 1,88 B en una RTX 4090 con vLLM en bf16, cabria esperar decenas de miles de tokens por segundo en batch, pero no hay medicion publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8` | 1,88 B | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste DPO especifico de GSM8K |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Amplia, muy usado | Modelo base generalista, sin ajuste especifico de matematicas |
| Qwen 2.5 Math 1.5B | 1,54 B | 32.768 tokens | Apache 2.0 | Amplia | Especializado en matematicas con datos de razonamiento |
| SmolLM2 1.7B Instruct | 1,71 B | 8.192 tokens | Apache 2.0 | Amplia | Alternativa ligera para generacion general |

La comparativa es orientativa: no hay datos publicados de rendimiento para el checkpoint de `sanggusti`, por lo que la eleccion frente a alternativas debe basarse en evaluacion propia sobre el caso de uso concreto.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla automatica de Hugging Face y no describe datos, hiperparametros, licencia ni limitaciones.
- Licencia no disponible: no se puede garantizar el uso comercial. Es imprescindible contactar con el autor o verificar la licencia del modelo base Qwen 3.5 antes de cualquier despliegue en produccion.
- Riesgo de sobreajuste al dominio: al estar ajustado con DPO sobre GSM8K, es probable que haya degradado capacidades generales (conversacion abierta, codigo, otros idiomas) respecto al modelo base; no hay evaluacion que lo cuantifique.
- Riesgo de alucinacion: como cualquier modelo de 1,88 B, tiende a inventar pasos intermedios en razonamientos largos y a producir respuestas plausibles pero incorrectas en matematicas fuera del dominio de entrenamiento.
- Idiomas no confirmados: no se especifica que idiomas conserva el ajuste; el uso en castellano no esta validado.
- Contexto no confirmado: se desconoce la ventana maxima efectiva tras el ajuste; no se debe asumir la del modelo base sin verificacion.
- Sesgos: no documentados; heredados previsiblemente del corpus del modelo base.
- Reproducibilidad: sin datos de entrenamiento ni semillas, el checkpoint no es reproducible.
- Estado del repositorio: cero descargas y cero "likes" en el momento de la consulta; no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8
- Paper de DPO (referenciado en el identificador del metodo): https://arxiv.org/abs/2305.18290
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto de carbono (Lacoste et al., 2019, citada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
