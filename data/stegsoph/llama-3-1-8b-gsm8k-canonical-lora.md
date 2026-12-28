# stegsoph/llama-3.1-8b-gsm8k-canonical-lora

## Resumen

`llama-3.1-8b-gsm8k-canonical-lora` es un adaptador LoRA (PEFT) publicado por el usuario stegsoph sobre el modelo base `meta-llama/Llama-3.1-8B`. El adaptador se ha entrenado durante 200 pasos de optimizador sobre el conjunto de datos `openai/gsm8k` (problemas aritmeticos de nivel escolar en ingles) empleando tokenizaciones canonicas, segun el articulo arXiv:2604.16037 "Stochasticity in Tokenization Improves Robustness".

Es relevante como ejemplo reproducible de ajuste fino ligero sobre un modelo de 8.000 millones de parametros en formato denso de tipo transformer, con un repositorio de solo 0,1 GB (los pesos del adaptador, no del modelo completo). No esta pensado para uso generalista, sino para evaluar la robustez de la aritmetica de varios pasos bajo variaciones de tokenizacion y para servir de punto de partida a quien quiera reproducir el experimento.

El prompt de referencia es `Question: <problem>\nAnswer:` y la respuesta final se lee como el numero que sigue a `####`. El adaptador hereda la licencia `llama3.1` del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Llama 3.1 8B |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base Llama 3.1 8B tiene 8.000 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion; el modelo base Llama 3.1 8B soporta hasta 131.072 tokens |
| Tipos de cuantizacion | No disponible en la informacion |
| Idiomas soportados | No disponibles (GSM8K es en ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye en safetensors y GGUF |

## Arquitectura y entrenamiento

El componente publicado es un adaptador LoRA que modifica capas del modelo base `meta-llama/Llama-3.1-8B`, un transformer denso de 8.000 millones de parametros con atencion de tipo GQA y ventana de contexto nominal de 131.072 tokens. No se especifican en la informacion el rango `r`, las capas objetivo ni el `alpha` del adaptador.

El ajuste se ha realizado durante 200 pasos de optimizador sobre `openai/gsm8k` con "tokenizaciones canonicas", un termino definido en el articulo arXiv:2604.16037 sobre estocasticidad en la tokenizacion. No consta en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset mas alla del propio GSM8K, la existencia de RLHF/DPO ni la configuracion de hiperparametros del entrenamiento.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama 3.1 8B.
- Resolucion de problemas aritmeticos de varios pasos en formato GSM8K, con salida final marcada tras `####`.
- Razonamiento paso a paso en cadena de pensamiento sencilla: el formato `Question: ... Answer:` produce la traza intermedia y el resultado final.
- Capacidades generales del modelo base: generacion de codigo, comprension lectora y multilingues, aunque el adaptador no las refuerza.
- Soporte de tool calling y de agentes: heredado del modelo base, no evaluado ni documentado en el adaptador.
- Capacidades de vision, audio o modo thinking: no soportadas (modelo solo de texto).
- Sensibilidad experimental a la tokenizacion: el adaptador se ha entrenado especificamente para estudiar robustez ante variaciones de tokenizacion.

## Casos de uso

- Evaluacion de robustez de tokenizacion: usar el adaptador junto al modelo base para medir la precision en GSM8K bajo distintas segmentaciones de tokens (tokenizaciones canonicas frente a no canonicas), reproduciendo el experimento del articulo.
- Investigacion sobre LoRA y ajuste fino ligero: caso de estudio de bajo coste (200 pasos de optimizador, adaptador de 0,1 GB) para comparar rango, capas objetivo y precauciones de fusion.
- Prototipado de tutores aritmeticos en ingles: el adaptador puede integrarse en un asistente que resuelva problemas tipo problema de primaria y devuelva la traza de calculo en un formato fijo.
- Pipeline de evaluacion automatica: servir el adaptador con PEFT sobre el modelo base y medir `exact match` sobre un split de GSM8K para controlar regresiones al cambiar de checkpoint.
- Analisis de por que fallan los modelos en matematicas: comparar el comportamiento del modelo base frente al adaptador sobre el mismo conjunto de problemas, aislando el efecto del entrenamiento en la tokenizacion.
- Base para fine-tuning especifico de dominio aritmetico: partir de este adaptador para extender el ajuste con datos propios manteniendo el formato de prompt documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el numero de pasos (200), el dataset (`openai/gsm8k`) y referencia el articulo, sin tablas de exactitud, MMLU, HumanEval ni comparaciones.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; la inferencia requiere cargar el modelo base Llama 3.1 8B completo, de aproximadamente 16 GB en FP16/BF16.
- VRAM estimada: ~17-18 GB en BF16 con overhead de activaciones; ~5-6 GB con cuantizacion 4 bits; ~10-11 GB con cuantizacion 8 bits.
- GPU recomendadas para el caso completo: A100 40 GB, H100 80 GB, L40S, RTX A6000 48 GB.
- Cabe en GPU consumer: RTX 4090 24 GB en 8 bits o 4 bits; RTX 4080 16 GB solo con cuantizacion 4 bits; incluso GPU de 12 GB con cuantizacion 4 bits y contextos cortos.
- Opciones de despliegue: llama.cpp (requiere fusionar el adaptador y exportar a GGUF), Ollama (mismo procedimiento con `merge_and_unload`), vLLM y TGI (soportan PEFT en algunos casos, pero la ruta estable es la fusion). No se conoce integracion con LM Studio ni TensorRT-LLM.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| stegsoph/llama-3.1-8b-gsm8k-canonical-lora | Adaptador LoRA sobre Llama 3.1 8B | No disponible | llama3.1 | HF (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B (base) | 8.000 M | 131.072 tokens | llama3.1 | HF, ampliamente distribuido |
| Otras LoRA sobre Llama 3.1 8B en GSM8K | No disponible | No disponible | llama3.1 | HF (varias) |

No se dispone de datos de rendimiento comparados en la informacion proporcionada. Dado que este adaptador apenas tiene descargas y una model card muy reducida, la comparativa se limita a mostrarlo como adaptador de investigacion sobre un modelo base muy conocido, sin datos empiricos que permitan ordenarlo frente a alternativas.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion; funciona como artefacto de investigacion.
- Prompt muy sensible: solo se documenta el formato `Question: <problem>\nAnswer:` y extraccion del numero tras `####`; cualquier otro formato puede degradar la precision.
- Cobertura limitada al ingles y a problemas tipo GSM8K; no documenta multilingue ni dominios distintos.
- Riesgo de alucinacion: al ser un modelo de ~8B ajustado en un dataset pequeno, es esperable que invente pasos de calculo, especialmente con cuantizacion 4 bits o contextos anidados.
- Requiere cargar el modelo base Llama 3.1 8B (16 GB en BF16) para poder inferir; el adaptador no es autonomo.
- Licencia `llama3.1` del modelo base: impone obligaciones de atribucion y condiciones de uso comercial de la Llama 3.1 Community License, que deben revisarse antes de cualquier despliegue.
- No se documentan hiperparametros de entrenamiento (rango, alpha, capas objetivo, learning rate) ni el número de tokens vistos: dificulta la reproducibilidad.
- No hay evaluacion de seguridad, sesgos ni toxicidad en la informacion disponible.
- El articulo referenciado (arXiv:2604.16037) puede no estar revisado por pares; la validez del procedimiento de "tokenizaciones canonicas" queda sujeta a su publicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stegsoph/llama-3.1-8b-gsm8k-canonical-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Articulo referenciado: https://arxiv.org/abs/2604.16037
