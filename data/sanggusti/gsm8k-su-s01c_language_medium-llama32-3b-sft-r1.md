# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el conjunto de datos GSM8K (problemas aritmeticos de nivel escolar) bajo una configuracion experimental identificada como "s01c", con un nivel de idioma "medium" y orientado a razonamiento tipo R1. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers.

Se trata de un modelo derivado de la familia Llama 3.2, una arquitectura transformer densa con 3.212.749.824 parametros totales, segun los datos reales de los pesos. El repositorio ocupa 6,5 GB, lo que corresponde a pesos en precision bf16 o fp16. La model card es la plantilla automatica de Hugging Face sin rellenar, por lo que la mayoria de los detalles de entrenamiento, datos, licencia e idiomas no estan documentados por el autor.

La relevancia de este modelo es limitada y experimental: se publica sin documentacion tecnica, sin resultados de evaluacion y sin licencia declarada, lo que lo convierte en un artefacto de investigacion mas que en un modelo listo para produccion. Resulta util como ejemplo de ajuste fino de Llama 3.2 3B para tareas de razonamiento matematico, pero requiere validacion propia antes de cualquier uso serio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 soporta 131.072 tokens, pero no se confirma en este ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B, un transformer denso con atencion por grupos (GQA) y tokenizador BPE de Llama 3. Sobre esta base se ha aplicado un ajuste fino supervisado (SFT) mediante la libreria TRL, segun las etiquetas del repositorio (`trl`, `sft`). El nombre del repositorio indica que el dataset de entrenamiento es GSM8K, un conjunto de problemas matematicos de nivel escolar, y que el ajuste sigue un esquema de razonamiento tipo R1 (probablemente con cadenas de razonamiento y etiquetas think en las respuestas).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, uso de RLHF/DPO ni innovaciones tecnicas adicionales. La model card no documenta ningun detalle del procedimiento. El identificador "s01c_language_medium" sugiere una variante experimental dentro de una serie de pruebas del autor, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 3.2 3B.
- Razonamiento matematico de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K.
- Razonamiento paso a paso con etiquetas think, segun sugiere el sufijo "r1" del nombre.
- Soporte de tool calling y function calling: no confirmado en este ajuste (el base Llama 3.2 lo soporta, pero el SFT puede haber alterado este comportamiento).
- Capacidades multilingues: no documentadas; el base Llama 3.2 soporta oficialmente 8 idiomas, pero no se confirma en este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Experimentacion academica con ajuste fino de Llama 3.2 3B: el modelo sirve como referencia para comparar estrategias de SFT sobre GSM8K y reproducir variantes del esquema "s01c".
- Evaluacion de razonamiento aritmetico en modelos pequenos: util para medir hasta que punto un modelo de 3B puede resolver problemas de GSM8K tras un SFT especifico.
- Generacion de cadenas de razonamiento para destilacion: las respuestas con etiquetas think pueden usarse como datos sinteticos para entrenar modelos mayores o para estudiar la calidad del razonamiento.
- Prototipado de tutores matematicos: con validacion previa, podria emplearse en entornos educativos controlados para resolver problemas paso a paso.
- Base para nuevos ajustes: al ser un checkpoint SFT, puede servir como punto de partida para RLHF, DPO o ajustes especificos de dominio.
- Pruebas de robustez y seguridad: util para analizar como un SFT sobre un dataset estrecho (GSM8K) afecta al comportamiento general del modelo base en otras tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (cuantizaciones no publicadas por el autor, habria que generarlas).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para experimentacion.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB o superiores en bf16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (estos dos ultimos requieren convertir los pesos a GGUF, ya que el autor no publica cuantizaciones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1 | 3,21 B | no disponible | no disponible | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 131.072 tokens | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 B | 131.072 tokens | MIT | Hugging Face |

El modelo comparado es un ajuste derivado del primero de la tabla; los demas son alternativas de tamano similar con documentacion completa, licencia clara y benchmarks publicados. La comparacion de rendimiento no es posible porque este ajuste no publica resultados.

## Limitaciones y advertencias

- La model card es la plantilla automatica sin rellenar: no hay informacion sobre datos, hiperparametros, evaluacion ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial permitido; ademas, el modelo base Llama 3.2 tiene su propia licencia comunitaria que puede imponer restricciones adicionales.
- El ajuste sobre GSM8K puede degradar capacidades generales del modelo base (olvido catastrofico), especialmente en conversacion, codigo o tool calling.
- Riesgo de alucinacion elevado en tareas fuera del dominio matematico de entrenamiento.
- Idiomas soportados no documentados; el ajuste podria haber reducido el multilingueismo del base.
- Sin benchmarks publicados: imposible evaluar su calidad frente al base o a alternativas.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion exhaustiva propia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML (citada en la model card): https://mlco2.github.io/impact#compute
