# solitariusai/solita-hydra-59m

## Resumen

Solita Hydra 59M Base es un modelo de lenguaje causal experimental de 59.352.064 parametros desarrollado por solitariusai, disenado especificamente para continuar texto en tailandes a partir de un prompt plano. Se trata de un modelo base sin ajuste por instrucciones ni plantilla de chat, orientado a tareas de generacion de texto y a servir como punto de partida para entrenamiento continuado.

Arquitectura transformer pre-norm de 16 bloques con 16 cabezas de atencion, anchura oculta de 512 y anchura feed-forward de 2.048, con activacion GELU, embeddings posicionales aprendidos y proyeccion de salida atada. El tokenizador es un BPE a nivel de bytes con 16.384 tokens y la longitud de contexto es de 1.024 tokens.

Su relevancia radica en ser un modelo pequeno (59M) con licencia Apache 2.0, pesos en FP32 (237,4 MB) y codigo de inferencia y reanudacion de entrenamiento incluido en el repositorio, lo que facilita experimentacion en hardware modesto y estudio de tecnicas de extension de contexto en un idioma de recursos limitados como el tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal pre-norm, 16 bloques, 16 cabezas, hidden 512, FFN 2.048, GELU, embeddings posicionales aprendidos, output projection atada |
| Parametros totales | 59.352.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 237,4 MB); repo total 1,4 GB incluyendo estado de entrenamiento |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal estandar con normalizacion previa (pre-norm) en 16 bloques. Cada bloque emplea 16 cabezas de atencion con anchura oculta de 512 y una red feed-forward de anchura 2.048 con activacion GELU. Utiliza embeddings posicionales aprendidos (no rotatorios) y ata la proyeccion de salida a la matriz de embeddings de entrada. El tokenizador es un BPE a nivel de bytes con un vocabulario de 16.384 tokens.

El entrenamiento consta de dos fases documentadas. El preentrenamiento inicial alcanzo el paso 250.075 con una longitud de contexto de 128 tokens. Posteriormente, una fase de cooldown extendio el contexto a 1.024 tokens durante 200.015.872 tokens adicionales, finalizando en el paso 12.208 de esa fase. El repositorio incluye el estado completo de entrenamiento (momentos de AdamW para las 196 matrices de parametros, estado del scheduler con siguiente learning rate de 1e-5, estado del gradient scaler, estados RNG de CPU y CUDA, cursor de datos y configuracion de la ejecucion) para permitir reanudar el entrenamiento. No se documenta el corpus de entrenamiento, que no esta incluido en el repositorio, ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en tailandes por continuacion de prompt (modelo base, sin instrucciones).
- Continuacion de texto libre con decodificacion por temperatura (por defecto 0,8) y top-k (40), o decodificacion greedy con temperatura 0.
- Manejo de contexto de hasta 1.024 tokens con tokens especiales de inicio y fin de secuencia.
- Reanudacion de entrenamiento con estado de optimizador, scheduler y RNG preservados.
- No dispone de ajuste por instrucciones ni plantilla de chat.
- No soporta tool calling, function calling ni modo de razonamiento explicito.
- No soporta vision, audio ni multimodalidad.
- No soporta agentes ni razonamiento multi-paso de forma nativa.

## Casos de uso

- Experimentacion academica en modelos de lenguaje de bajo coste: el modelo cabe en CPU y permite estudiar el efecto de la extension de contexto (de 128 a 1.024 tokens) y del cooldown en un idioma de recursos limitados, con codigo de entrenamiento reanudable incluido.
- Generacion de texto en tailandes para prototipos: continuacion de frases o parrafos en aplicaciones de demostracion donde no se requiere calidad de produccion, usando el script de inferencia incluido y pesos de 237,4 MB.
- Punto de partida para fine-tuning: al ser un modelo base Apache 2.0 con estado de entrenamiento completo, sirve como inicializacion para ajuste supervisado o instruccional en tareas especificas en tailandes.
- Investigacion en tokenizacion BPE a nivel de bytes: el tokenizador de 16.384 tokens permite analizar el comportamiento de modelos pequenos con vocabularios reducidos en idiomas no latinos.
- Educacion y formacion en IA: la arquitectura sencilla (16 bloques, 512 de anchura) y el codigo PyTorch nativo facilitan la comprension del ciclo completo de entrenamiento e inferencia de un transformer causal.
- Integracion en entornos con recursos muy limitados: la inferencia en CPU con pesos FP32 de 237,4 MB permite desplegar generacion de texto basica en dispositivos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP32 (237,4 MB de pesos mas activaciones y KV cache para 1.024 tokens); no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB de VRAM es suficiente; el modelo esta pensado para ejecutarse en CPU por defecto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) con margen amplio.
- Opciones de despliegue: implementacion PyTorch nativa incluida en el repositorio (`model.py`, `generate.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de transformers causales pequenos (decenas de millones de parametros) especializados en un unico idioma, con contexto de 1.024 tokens y licencia Apache 2.0. No se identifican en la informacion disponible modelos comparables concretos con los que contrastar parametros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni plantilla de chat: no responde a ordenes, solo continua texto.
- El texto generado puede repetirse o contener errores factuales, segun advierte la propia model card.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte exclusivo de tailandes; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion inherente a un modelo de 59M sin alineacion.
- No se documenta la composicion del corpus de entrenamiento, por lo que no se pueden evaluar sesgos conocidos.
- La reanudacion exacta del entrenamiento requiere los shards originales, la logica de empaquetado y un entorno compatible, no incluidos en el repositorio.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.
- No apto para produccion sin evaluacion previa y sin ajuste adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solitariusai/solita-hydra-59m
- Checkpoint original empaquetado en el historial: https://huggingface.co/solitariusai/solita-hydra-59m/tree/f4e6130a838622aacde42cba97ff5c601c261c7e
