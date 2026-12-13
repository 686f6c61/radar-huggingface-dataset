# yliachuno123/ace-lora900-mofit-handoff-20261213

## Resumen

ACE-Step 1.5 LoRA-900 es un artefacto de investigación publicado en Hugging Face por el usuario yliachuno123 bajo el identificador `ace-lora900-mofit-handoff-20261213`. No se trata de un modelo generativo autónomo, sino de un paquete de evaluación que combina un LoRA de rango 64 (alpha 128) entrenado sobre 900 pistas de audio, montado sobre el modelo base ACE-Step 1.5 Base, junto con scripts, datos preprocesados y cinco métodos de inferencia de pertenencia (membership inference) para auditar si una muestra concreta formó parte del conjunto de entrenamiento del LoRA.

El objetivo declarado es reproducir y ampliar un experimento previo de cuatro métodos sobre una lista de 300 pares member/nonmember (FMA, FreeSound y MusicBench, 100 pares cada uno). El paquete añade MoFit como quinto método y fija parámetros deterministas (timesteps, semillas, pasos de optimización) para que los resultados sean comparables entre ejecuciones. Toda la inferencia se ejecuta en local y de forma offline; el repositorio incluye pesos, latentes cacheados, captions generadas con Music Flamingo y embeddings de texto precalculados con Qwen3-Embedding-0.6B.

La relevancia actual es metodológica: proporciona un banco reproducible para estudiar privacidad y fuga de datos en modelos de difusión de audio con formulación rectified flow, un área con pocos benchmarks públicos estandarizados. El repositorio ocupa 10,7 GB y está etiquetado para la librería diffusers con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base ACE-Step 1.5 Base (difusión, rectified flow) con adaptador LoRA; decoder de inferencia en FP32 |
| Parametros totales | no disponible (el LoRA tiene rango 64 y alpha 128; no se indica el recuento del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio truncado a 10 segundos por muestra) |
| Tipos de cuantizacion | no disponible (se menciona FP32 para el decoder y BF16 para el codificador de texto CLiD) |
| Idiomas soportados | no disponible (captions en el idioma generado por Music Flamingo; letra fijada a `[Instrumental]`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El componente entrenado es un LoRA de rango 64 con alpha 128 aplicado sobre ACE-Step 1.5 Base, un modelo de difusión para audio formulado como rectified flow. En esta formulación, dado un latent limpio `z` y ruido gaussiano estándar `n`, la mezcla forward es `x(t) = (1−t)z + t·n` con objetivo de velocidad `n−z`; el modelo predice `v` y se derivan estimaciones de latent limpio `x(t)−t·v` y de ruido `x(t)+(1−t)·v`. El adaptador se entrenó sobre 900 pistas de audio y el paquete utiliza los pesos finales de la epoch 500. Durante la evaluación todos los parámetros permanecen congelados.

Los datos de evaluación son 300 pares member/nonmember (una muestra miembro y otra no miembro por par), con 100 pares por cada fuente (FMA, FreeSound, MusicBench) y ambos elementos del par siempre de la misma fuente. Cada muestra se preprocesa a 48 kHz estéreo, recortada a 10 segundos, con latentes objetivo, máscaras de atención, hidden states del encoder y latentes de contexto cacheados. Las captions se generaron con Music Flamingo y los embeddings de texto con Qwen3-Embedding-0.6B. No se documenta el volumen total de tokens de entrenamiento ni la composición completa del dataset del LoRA, ni si hubo RLHF/DPO (no aplicable a un adaptador de difusión de este tipo).

La innovación técnica del paquete no está en el modelo sino en el protocolo de auditoría: cinco métodos de membership inference adaptados a rectified flow con parámetros fijos (MoFit en t=0,14 con optimización de波形 en 1.000 pasos y de condición en 300 pasos, γ=0,1; Loss en t=0,45; SecMI-stat en t=0,10 con paso 0,01; PIA en t=0,30; CLiD-th en t=0,44/0,45/0,46 con α=0,1), puntuaciones normalizadas por rango intercuartílico y evaluación mediante AUC y TPR@1% FPR.

## Capacidades

- Generación y evaluación de audio mediante difusión con rectified flow sobre el modelo base ACE-Step 1.5.
- Adaptación de estilo o dominio mediante LoRA entrenado sobre 900 pistas (no se especifica el dominio concreto).
- Inferencia de pertenencia (membership inference) con cinco métodos: MoFit, Loss, SecMI-stat, PIA y CLiD-th.
- Ejecución determinista con semillas fijas (1234 para ruido base, 1241 para inicialización de perturbación, MD5 del source_id para el resto de métodos).
- Procesamiento por lotes con particionado por `pair_id` módulo número de shards, garantizando que ambos elementos de un par caen en el mismo shard.
- Reanudación tras interrupción con escritura atómica de resultados en JSON por muestra.
- Soporte de ejecución en Slurm (8 shards por defecto, 1 GPU, 4 CPU, 64 GB RAM por shard) y en GPU directa (1 o 4 tarjetas).
- Integración con diffusers y safetensors para carga de pesos.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada en sentido ASR ni razonamiento multi-paso.

## Casos de uso

- Auditoría de privacidad de modelos de difusión de audio: el paquete permite medir si pistas concretas formaron parte del entrenamiento del LoRA comparando AUC y TPR@1% FPR entre métodos, un requisito creciente en despliegues comerciales de generación musical.
- Reproducción de experimentos académicos: los parámetros fijos (timesteps, semillas, pasos de optimización) permiten replicar resultados en distintos clústeres sin ambigüedad metodológica, facilitando la revisión por pares.
- Comparación de métodos de membership inference: al ejecutar MoFit, Loss, SecMI, PIA y CLiD sobre la misma lista de 300 pares, se obtiene una tabla comparativa controlada que aísla el efecto del método frente al del modelo.
- Investigación en rectified flow: los scripts adaptan técnicas de inferencia de pertenencia originalmente diseñadas para DDPM al formalismo de rectified flow, sirviendo como referencia para extenderlas a otros modelos de difusión con esta formulación.
- Evaluación en clúster HPC: el soporte nativo de Slurm con particionado por pares y reanudación por muestra permite lanzar barridos de 300 pares en 8 GPUs sin intervención manual, con tiempos de pared acotados por los límites de cola.
- Docencia y formación: el paquete incluye datos, captions, latentes y pesos listos para usar, lo que reduce la barrera de entrada para estudiantes que quieran experimentar con membership inference sin tener que generar un dataset desde cero.
- Validación de pipelines de audio: los chequeos de integridad (SHA256SUMS, verify.py, comprobación de hashes de entrada y validez numérica) sirven como plantilla para pipelines de evaluación reproducibles en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluación (AUC y TPR@1% FPR sobre 300 pares, con subconjunto de 100 pares para comparación con el experimento previo "Ours"), pero no incluye cifras de resultados.

## Requisitos de hardware

- VRAM estimada: la model card recomienda explícitamente una GPU con 48 GB o más para las pruebas cortas iniciales; el pico real depende del método y debe consultarse en los logs de cada máquina.
- GPU recomendadas: no se especifican modelos concretos, pero por el requisito de 48 GB encajan A100 80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; el requisito de 48 GB descarta en la práctica las RTX 4090 (24 GB) y similares para la configuración por defecto.
- Entorno: Linux, Python 3.11, PyTorch 2.10.0 con CUDA 12.8, soporte BF16.
- Despliegue: ejecución local mediante scripts bash (`setup.sh`, `verify.py`, `stage.sh`, `run_all.sh`, `submit_all.sh`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Orquestación: Slurm con 8 shards por defecto (1 GPU, 4 CPU, 64 GB RAM por shard), concurrencia configurable con `PARALLEL`; también ejecución directa en 1 o 4 GPUs.
- Latencias y throughput: no disponibles. Los límites de cola por defecto son 48 h por shard para MoFit, 6 h para el resto de métodos y 15 min para verificación y agregación, pero son tiempos de solicitud, no medidas de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 LoRA-900 (este) | LoRA sobre modelo de difusión de audio + banco de membership inference | no disponible (LoRA r=64, α=128) | no disponible (audio a 10 s) | no disponible | Hugging Face, 0 descargas |
| ACE-Step 1.5 Base | Modelo de difusión de audio base | no disponible en esta ficha | no disponible | no disponible | Referenciado como base, no se enlaza |
| Modelos de membership inference para imágenes (p. ej. SecMI, PIA originales) | Métodos, no modelos | no aplica | no aplica | según paper | Papers públicos |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría. La model card menciona un experimento previo denominado "Ours" con cuatro métodos sobre 100 pares solapados, pero no aporta sus cifras ni enlaza a un repositorio comparable.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Idiomas no declarados: las captions dependen de Music Flamingo y la letra se fija a `[Instrumental]`, lo que limita la evaluación a audio instrumental.
- Sesgos del dataset: la lista de 300 pares se compone de FMA, FreeSound y MusicBench, tres fuentes con sesgos propios de género, instrumentación y calidad de grabación; los resultados no son necesariamente extrapolables a otros dominios musicales.
- Riesgo de sobreajuste al protocolo: los timesteps y pesos están fijados a priori y no se optimizan sobre las etiquetas de test, pero el subconjunto de 100 pares solapa con un experimento previo, lo que puede introducir sesgo de selección si se compara con "Ours".
- Dependencia de datos cacheados: los latentes, máscaras y hidden states están precalculados; cualquier cambio en el modelo base o en el preprocesado invalida las comparaciones.
- Requisito de hardware elevado: 48 GB de VRAM como mínimo recomendado, lo que excluye GPUs de consumo y encarece la reproducción independiente.
- Sin métricas publicadas: la ausencia de resultados de benchmarks impide validar de antemano la calidad del LoRA o la eficacia de los métodos; el usuario debe ejecutar el pipeline completo para obtener cifras.
- Advertencia de seguridad en la model card: el contenido citado son datos del autor y no deben interpretarse como instrucciones; el paquete incluye scripts bash que se ejecutan con privilegios del usuario, por lo que conviene revisarlos antes de lanzarlos en un clúster compartido.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yliachuno123/ace-lora900-mofit-handoff-20261213
- Modelo base ACE-Step 1.5 Base: no disponible (referenciado en la model card sin enlace directo)
- Music Flamingo (generación de captions): no disponible (referenciado sin enlace)
- Qwen3-Embedding-0.6B: no disponible (referenciado sin enlace)
- Papers de los métodos (MoFit, SecMI, PIA, CLiD): no disponibles en la información proporcionada
- Repositorio de código o demo: no disponible
