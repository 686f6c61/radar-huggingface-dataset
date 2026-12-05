# nvidia/Nemotron-Labs-Sigma-8B

## Resumen

Nemotron-Labs-Sigma-8B es un modelo de lenguaje de 8.000 millones de parametros desarrollado por NVIDIA Labs que emplea un paradigma de difusion continua en lugar de la generacion autorregresiva token a token. El modelo elimina ruido gaussiano en un espacio continuo de embeddings de tokens de 16 dimensiones, donde el denoiser y los embeddings se aprenden conjuntamente mediante optimizacion de verosimilitud. La decodificacion es paralela por bloques: cada bloque de tokens se refina durante un numero configurable de pasos de denoising (muestreadores DDPM o DDIM) con self-conditioning, reutilizando los tokens ya comprometidos mediante una cache KV estandar.

Esta es la variante *base* (preentrenada), no un asistente instruido: esta pensada como punto de partida para investigacion en generacion paralela, fine-tuning y destilacion. Para chat e instrucciones existe una variante instruct separada. Su relevancia actual radica en que demuestra que la difusion continua a escala 8B alcanza precision de razonamiento competitiva con los mejores modelos de difusion enmascarada (discretos), manteniendo la ventaja de velocidad del decodificado paralelo.

El modelo usa una arquitectura Transformer decoder-only estilo Ministral (grouped-query attention, SwiGLU, rotary position embeddings) con una cabeza de generacion de difusion continua. El contexto maximo es de 4.096 tokens (prompt mas generacion) y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE) con cabeza de difusion continua (DDPM/DDIM) |
| Parametros totales | 8.492.044.322 (~8,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt + generacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License (license: other) |
| Formato de pesos | safetensors (carga via transformers con trust_remote_code) |

## Arquitectura y entrenamiento

El modelo combina un backbone Transformer decoder-only con grouped-query attention, activaciones SwiGLU y rotary position embeddings, al que se anade una cabeza de difusion continua. En lugar de predecir el siguiente token de forma autorregresiva, el modelo opera en un espacio continuo de embeddings de tokens de 16 dimensiones: el denoiser y los embeddings se aprenden conjuntamente optimizando la verosimilitud. La generacion es por bloques paralelos (por defecto 64 tokens por bloque), cada uno refinado con un numero configurable de pasos de denoising; el numero de evaluaciones de funcion (NFE) por bloque es igual a pasos + 1. Se emplean muestreadores DDPM o DDIM con self-conditioning y, opcionalmente, classifier-free guidance. Los tokens ya comprometidos se reutilizan via cache KV estandar.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Si se indica que la representacion continua y suave facilita la destilacion a pocos pasos y el *trajectory steering*, y que la calidad de muestreo se mantiene bien incluso con muy pocos pasos de denoising por bloque. La implementacion de los muestreadores es PyTorch puro, sin kernels personalizados ni flash-attention, y no requiere framework de entrenamiento adicional para inferencia.

## Capacidades

- Generacion de texto mediante decodificado paralelo por bloques con difusion continua.
- Razonamiento: la model card indica precision competitiva con modelos de difusion enmascarada de ultima generacion (sin cifras publicadas).
- Few-shot prompting y prompting estilo benchmark (uso recomendado para el modelo base).
- Muestreo configurable: numero de pasos de denoising por bloque, muestreadores DDPM/DDIM, self-conditioning y classifier-free guidance opcional.
- Destilacion a pocos pasos y *trajectory steering* (aplicable en investigacion).
- Soporte multilingue: solo ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible; el modelo base no es un asistente instruido.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Investigacion en generacion de texto por difusion: el modelo sirve como base preentrenada para estudiar muestreadores, schedules de denoising y decodificado paralelo, con implementacion en PyTorch puro facil de modificar.
- Destilacion a pocos pasos: gracias a la representacion continua suave, se puede entrenar una version que genere con muy pocos pasos de denoising por bloque, reduciendo el coste computacional en produccion.
- Fine-tuning en tareas de dominio: al ser un modelo base de calidad de preentrenamiento, es punto de partida para adaptar a tareas especificas (clasificacion, extraccion, generacion restringida) mediante fine-tuning supervisado.
- Evaluacion comparativa de paradigmas: util para benchmarks que comparen difusion continua frente a difusion enmascarada y modelos autorregresivos en tareas de razonamiento.
- Generacion por lotes con restricciones de latencia: el decodificado paralelo por bloques (64 tokens por bloque) permite ajustar el numero de pasos para priorizar velocidad frente a calidad en entornos con GPU NVIDIA Ampere, Hopper, Lovelace o Blackwell.
- Investigacion sobre *trajectory steering*: la geometria continua del espacio de embeddings facilita experimentos de control de la generacion sin reentrenar el modelo.
- Prototipado de pipelines de generacion en ingles: con 4.096 tokens de contexto, adecuado para tareas de completado y few-shot de documentos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que la precision de razonamiento es competitiva con modelos de difusion enmascarada de ultima generacion, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17 GB solo para pesos (8,5B parametros x 2 bytes); con cache KV y overhead del sampler, prever del orden de 20-24 GB.
- GPU recomendadas: NVIDIA Ampere, Hopper, Lovelace y Blackwell (compatibilidad declarada). Una RTX 4090 (24 GB) es el minimo consumer razonable en bfloat16.
- GPU consumer: cabe en RTX 4090 y posiblemente en GPUs de 24 GB; no se documentan opciones de cuantizacion para reducir requisitos.
- Despliegue: PyTorch >= 2.4 con transformers >= 4.55 y `trust_remote_code=True`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; la implementacion es PyTorch puro.
- CPU: no soportada; el sampler de difusion se degrada numericamente y produce salidas inutilizables.
- Latencia y throughput: no disponibles; dependen del numero de pasos de denoising por bloque y del tamano de bloque (por defecto 64 tokens, NFE = pasos + 1 por bloque).
- Sistema operativo: Linux.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de difusion continua o enmascarada a escala 8B que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un modelo base, no un asistente instruido: no sigue instrucciones de forma fiable; para chat debe usarse la variante instruct.
- Solo soporta ingles.
- Contexto limitado a 4.096 tokens en total (prompt mas generacion).
- Inferencia solo en GPU NVIDIA con CUDA en bfloat16; la CPU produce salidas inutilizables.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible; al ser un modelo preentrenado, puede reproducir sesgos del corpus.
- Reducir el numero de pasos de denoising degrada la calidad de forma controlada; requiere ajuste por caso de uso.
- Licencia NVIDIA Nemotron Open Model License: permite uso comercial y no comercial segun la model card, pero conviene revisar los terminos completos del acuerdo antes de desplegar.
- No se documentan integraciones con motores de serving optimizados (vLLM, TGI), lo que puede limitar el throughput en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar antes de usar en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B
- Variante instruct: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct
- Paper (arXiv:2610.02665, Large Language Continuous Diffusion Models): https://arxiv.org/abs/2610.02665
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Web de NVIDIA: https://www.nvidia.com/
