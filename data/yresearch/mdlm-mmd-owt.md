# yresearch/MDLM-MMD-OWT

## Resumen

MDLM-MMD-OWT es un modelo de lenguaje de tipo masked diffusion (MDLM) desarrollado por yresearch, obtenido tras un post-entrenamiento del modelo base kuleshov-group/mdlm-owt sobre el corpus OpenWebText. En lugar de la generacion autoregresiva clasica token a token, el modelo formula la generacion de texto como un proceso de difusion enmascarada en el que el denoiser predice tokens enmascarados condicionado por un paso temporal (timestep).

El entrenamiento adicional emplea recompensas MMD (Maximum Mean Discrepancy) en el espacio de representaciones, una tecnica de optimizacion que alinea la distribucion generada con la real sin necesidad de un discriminador adversarial. El checkpoint publicado corresponde a los pesos EMA en FP32 del paso 3.250, con 169.627.218 parametros y una ventana de contexto de 1.024 tokens, y utiliza el tokenizador de GPT-2.

Su relevancia es principalmente investigadora: sirve como referencia para estudiar el ajuste fino con recompensas de distribucion en modelos de difusion para texto, una familia alternativa a los transformers autoregresivos que esta ganando atencion por su capacidad de generacion paralela y de edicion global de secuencias. La licencia Apache 2.0 facilita su uso academico y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked diffusion language model (MDLM), denoiser sobre transformer con prediccion de tokens enmascarados condicionada por timestep |
| Parametros totales | 169.627.218 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (checkpoint publicado en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo model.safetensors con pesos EMA) y model.ckpt |

## Arquitectura y entrenamiento

El modelo es un MDLM (Masked Diffusion Language Model) de 169,6 millones de parametros. La generacion se plantea como un proceso de difusion sobre secuencias de tokens: en cada paso se enmascara una proporcion de tokens segun un calendario de ruido y el denoiser, que recibe `input_ids` y `timesteps`, predice los tokens originales. La inferencia requiere el sampler de difusion del proyecto (no una generacion autoregresiva estandar de Transformers) y el tokenizador de GPT-2 con contexto maximo de 1.024 tokens.

El post-entrenamiento se realizo sobre Skylion007/openwebtext aplicando recompensas MMD (Maximum Mean Discrepancy) en el espacio de representaciones, con un tamano de grupo MMD de 8. Este esquema ajusta el modelo para mejorar la fidelidad de la distribucion generada respecto a los datos reales, y los pesos publicados son los EMA en FP32 del paso 3.250. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO clasicos.

## Capacidades

- Generacion de texto no condicionada en ingles mediante muestreo por difusion (requiere el sampler del proyecto).
- Rellenado de texto enmascarado (pipeline `fill-mask`) gracias a la naturaleza denoising del modelo.
- Modelado de lenguaje enmascarado y evaluacion de perplejidad generativa y entropia de tokens.
- Edicion y reconstruccion de secuencias aprovechando el enmascarado arbitrario de tokens.
- No dispone de soporte documentado de tool calling, function calling ni de razonamiento multi-paso orientado a agentes.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en modelos de difusion para texto: el modelo sirve como baseline reproducible para experimentar con samplers de difusion y comparar su perplejidad generativa frente a modelos autoregresivos de tamano similar. La disponibilidad de script de evaluacion (`scripts/generation_mmd_mdlm.sh`) facilita la replicacion.
- Estudio de ajuste fino con recompensas distribucionales: permite analizar el efecto de recompensas MMD en el espacio de representaciones sobre la calidad de la generacion, usando el checkpoint base kuleshov-group/mdlm-owt como referencia.
- Rellenado de huecos en textos en ingles: la prediccion de tokens enmascarados permite reconstruir fragmentos ocultos en parrafos de hasta 1.024 tokens, util en tareas de data augmentation o limpieza de corpus.
- Generacion de datos sinteticos para entrenamiento: con 169,6 millones de parametros y pesos FP32 de 2,7 GB, el modelo puede ejecutarse en una sola GPU para producir corpus sinteticos en ingles destinados a experimentos de destilacion o aumento de datos.
- Experimentos de edicion de texto global: al enmascarar regiones y denoising condicionado, se pueden estudiar tecnicas de reescritura o correccion que requieren reconsiderar toda la secuencia en lugar de generar de izquierda a derecha.
- Comparativa arquitectonica en articulos y tesis: el modelo proporciona una implementacion concreta de difusion enmascarada de ~170 millones de parametros para contrastar la eficiencia y la calidad frente a transformers autoregresivos del mismo orden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card unicamente describe un procedimiento de evaluacion (script `scripts/generation_mmd_mdlm.sh` que descarga `model.ckpt` y guarda perplejidad generativa y entropia de tokens en `owt_eval.json`), sin incluir las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,7 GB solo para los pesos (169,6 millones de parametros), mas memoria de activaciones y del sampler de difusion; un uso realista parte de unos 2-4 GB dependiendo de la longitud de secuencia y del numero de pasos de difusion.
- GPU recomendadas: GPU de NVIDIA con al menos 8 GB de VRAM; el modelo cabe holgadamente en una RTX 3090, RTX 4090, A100 40/80 GB o H100.
- GPU de consumo: si cabe en GPU de consumo (RTX 3060 de 12 GB o superiores en adelante); el cuello de botella sera mas de activaciones y del proceso iterativo de difusion que de capacidad de pesos.
- Opciones de despliegue: carga mediante `transformers` con `AutoModelForMaskedLM` y `trust_remote_code=True`; la generacion requiere el sampler de difusion del repositorio yandex-research/dlm-mmd (rama `mdlm-mmd`). No se documentan integraciones con vLLM, llama.cpp ni Ollama, y al ser una arquitectura de difusion con codigo custom no es compatible con servidores de inferencia autoregresivos estandar.
- Latencia y throughput: no disponibles; dependen del numero de pasos del sampler de difusion y de la longitud secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| yresearch/MDLM-MMD-OWT | 169.627.218 | 1.024 tokens | MDLM (difusion enmascarada) | Apache 2.0 | Post-entrenado con recompensas MMD |
| kuleshov-group/mdlm-owt | No disponible en la informacion | No disponible en la informacion | MDLM (difusion enmascarada) | No disponible en la informacion | Modelo base del que deriva este checkpoint |
| Modelos autoregresivos en ingles de ~125-170M (por ejemplo, familia GPT-2) | ~125-170M | 1.024 tokens | Transformer autoregresivo decoder-only | Variable segun modelo | Referencia natural de tamano y contexto, sin datos de comparacion directa en esta ficha |

No se dispone en la informacion proporcionada de cifras de rendimiento que permitan una comparativa cuantitativa con modelos similares.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgos; al entrenarse sobre OpenWebText (texto web en ingles), es previsible la presencia de sesgos y toxicidad propios del corpus, aunque no se cuantifican en la informacion disponible.
- Riesgo de alucinacion: no se ha evaluado en el material disponible; un modelo de 169,6 millones de parametros entrenado sin datos de instrucciones ni RLHF tiene inducidas tasas de coherencia y factualidad limitadas.
- Limitaciones de contexto e idioma: contexto maximo de 1.024 tokens y soporte unicamente de ingles.
- Restricciones de licencia: Apache 2.0 permitiria uso comercial, aunque el modelo es de proposito experimental (generacion no condicionada con difusion) y no esta orientado a produccion.
- Caveat tecnico: la inferencia depende de codigo custom (`trust_remote_code=True`) y de un sampler de difusion externo del repositorio yandex-research/dlm-mmd; no es un modelo autoregresivo y no funciona con `model.generate()` estandar ni con servidores de inferencia convencionales.
- No se documentan versiones cuantizadas ni pruebas de despliegue en produccion; solo se verifico la carga con PyTorch 2.3.1 y Transformers 4.38.2.
- El pipeline declarado en el Hub es `fill-mask`, por lo que la generacion libre no es el uso directo soportado por Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yresearch/MDLM-MMD-OWT
- Modelo base: https://huggingface.co/kuleshov-group/mdlm-owt
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Tokenizador GPT-2: https://huggingface.co/openai-community/gpt2
- Repositorio de evaluacion y sampler (rama `mdlm-mmd`): https://github.com/yandex-research/dlm-mmd/tree/mdlm-mmd
- Metadatos de exportacion: https://huggingface.co/yresearch/MDLM-MMD-OWT/blob/main/export_metadata.json
- Licencia: https://huggingface.co/yresearch/MDLM-MMD-OWT/blob/main/LICENSE
- Aviso legal: https://huggingface.co/yresearch/MDLM-MMD-OWT/blob/main/NOTICE
