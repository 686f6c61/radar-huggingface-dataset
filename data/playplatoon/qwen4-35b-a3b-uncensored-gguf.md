# playplatoon/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario playplatoon y cuantizada por AtomicChat. El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. La variante "Uncensored" se ha obtenido mediante tecnicas de abliteration, que eliminan direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo a peticiones que el modelo original filtro.

El repositorio ofrece cuantizaciones GGUF en ocho formatos (desde AD-IQ2_XXS hasta niveles superiores), con dos versiones: v1.8 (original) y v6 (actual, con un Repair LoRA separado). Ademas, el pipeline image-text-to-text indica que el modelo base tiene capacidad de vision. La licencia es Apache 2.0, lo que facilita su uso comercial, y el modelo esta pensado para ejecutarse localmente con llama.cpp o Atomic Chat.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B con solo 3B activos en hardware de consumo, manteniendo capacidades de vision y texto, y con una variante sin censura orientada a casos de uso donde los filtros del modelo original resultan limitantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer (inferida de la nomenclatura A3B; no detallada en la model card) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS y formatos adicionales GGUF (ocho formatos en total); tambien BF16, FP8 y NVFP4 en safetensors (v1.8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16/FP8/NVFP4 en v1.8), MLX 4-bit disponible en otro repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La variante Uncensored se ha generado mediante abliteration, una tecnica que identifica y elimina direcciones en el espacio de activaciones asociadas al rechazo, permitiendo que el modelo responda a peticiones que el modelo original rechazaria. La cuantizacion GGUF se ha realizado con imatrix (importance matrix), que mejora la calidad de las cuantizaciones de baja precision ponderando los pesos segun su importancia. La version v6 incorpora un Repair LoRA separado que, segun el autor, reduce el numero de tokens de salida en un 19,1% y el tiempo de respuesta en un 17,1% frente a v1.8 en 2.400 ejecuciones emparejadas.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidad de vision (pipeline image-text-to-text), lo que permite entrada de imagenes y texto.
- Soporte de tool calling y function calling (inferido de la arquitectura Qwen4; no confirmado explicitamente en la model card).
- Soporte de agentes y razonamiento multi-paso (inferido; no confirmado explicitamente).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Variante sin censura (abliteration) que reduce los rechazos del modelo original.
- Ejecucion local con llama.cpp, Atomic Chat y MLX (4-bit).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, aunque la longitud de contexto no esta disponible en la informacion proporcionada. La variante sin censura evita rechazos innecesarios en consultas sensibles.
- Generacion de codigo en produccion: al ser un MoE de 3B activos, ofrece un equilibrio entre calidad y coste computacional, adecuado para integrarse en pipelines de CI/CD y asistentes de codigo.
- Analisis de imagenes y documentos: gracias al pipeline image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Investigacion en seguridad de IA: la variante abliterated permite estudiar el comportamiento de modelos sin filtros y comparar con el modelo original.
- Despliegue en hardware de consumo: las cuantizaciones GGUF de baja precision (AD-IQ2_XXS, AD-IQ2_XS) permiten ejecutar el modelo en GPUs consumer con VRAM limitada.
- Prototipado rapido de agentes: la combinacion de tool calling y ejecucion local con llama.cpp facilita iterar sobre agentes sin depender de APIs externas.
- Fine-tuning y experimentacion: la disponibilidad de safetensors en BF16/FP8/NVFP4 (v1.8) permite ajustar el modelo o aplicar LoRAs adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparativa de rendimiento entre v6 con Repair LoRA y v1.8 en 2.400 ejecuciones emparejadas (19,1% menos tokens de salida y 17,1% menos tiempo), pero no incluye metricas de calidad tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un MoE de 35B en cuantizacion de 2 bits (AD-IQ2_XXS) ocuparia aproximadamente 9-10 GB de pesos, y en 4 bits (AD-IQ4_XS) alrededor de 18-20 GB, aunque estos calculos son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo, GPUs como RTX 4090 (24 GB) podrian ejecutar cuantizaciones de 4 bits; A100/H100 para cuantizaciones mayores o BF16.
- Cabe en consumer GPU: previsiblemente si en cuantizaciones de 2-4 bits en GPUs de 16-24 GB, aunque no confirmado.
- Opciones de despliegue: llama.cpp, Atomic Chat, MLX (4-bit), y presumiblemente otros motores compatibles con GGUF (Ollama, vLLM, TGI) aunque no se mencionan explicitamente.
- Latencia y throughput estimados: no disponible. La model card indica una reduccion del 17,1% en tiempo para v6 con Repair LoRA frente a v1.8, pero sin valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF, safetensors, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors |
| Qwen3.8-27B (mencionado en enlaces) | 27B (no confirmado) | no disponible | no disponible | GGUF |

No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoria. El modelo base Qwen4-35B-A3B es la referencia directa; la variante Uncensored se diferencia por la abliteration y las cuantizaciones GGUF optimizadas.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades del modelo, especialmente en tareas que requieren matices eticos o de seguridad; no se han publicado evaluaciones de calidad que cuantifiquen esta perdida.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan documentados en la model card.
- Aunque la licencia es Apache 2.0, el uso de una variante sin censura puede tener implicaciones legales o de politica de contenido en determinados contextos; el usuario debe evaluar la idoneidad para su caso.
- El repositorio tiene un tamano de 517,5 GB, lo que refleja la multiplicidad de cuantizaciones; descargar solo los shards necesarios.
- La model card no detalla el proceso de abliteration ni los datos de entrenamiento, lo que limita la reproducibilidad.
- El pipeline image-text-to-text sugiere vision, pero no se documentan las capacidades exactas de procesamiento de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/playplatoon/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio AtomicChat (GGUF v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/v6
- Repositorio AtomicChat (GGUF v1.8): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/v1.8
- Repair LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Coleccion Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- API gratuita: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
