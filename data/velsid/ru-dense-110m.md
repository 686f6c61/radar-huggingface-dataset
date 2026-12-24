# Velsid/ru-dense-110m

## Resumen

Dense 110M es un modelo de lenguaje en ruso de 110 millones de parametros entrenado desde cero por el autor Velsid, concebido como referencia densa dentro de un experimento controlado que compara arquitecturas densas y Mixture-of-Experts (MoE) con el mismo presupuesto computacional por token. Comparte tokenizador BPE de 32k, corpus, profundidad, anchura, optimizador y presupuesto de tokens con los modelos MoE de la misma familia; la unica diferencia es el bloque MLP.

El modelo consta de 12 capas con dimension 768, 12 cabezas de atencion, RoPE, QK-norm, activacion ReLU² y embeddings atados, con una ventana de contexto de 1024 tokens. Se entrena sobre 3.000 millones de tokens de Wikipedia en ruso y FineWeb-2 (rus_Cyrl) y se publica en dos variantes: `base/` (solo preentrenamiento) y `chat/` (tras SFT v3 y DPO).

Su relevancia es metodologica: permite aislar el efecto de la arquitectura MoE frente a una densa equivalente en un caso real de idioma con pocos recursos, con resultados de evaluacion factual comparables entre variantes y un codigo de entrenamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso: 12 capas, d=768, 12 cabezas, RoPE, QK-norm, ReLU², embeddings atados, MLP denso de 3072 |
| Parametros totales | 110.100.480 |
| Parametros activos | 110.100.480 (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en embedding fp32 y capas lineales bf16) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`safetensors`), modulo propio, no compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 12 capas con dimension 768, 12 cabezas de atencion, RoPE, QK-norm y activacion ReLU² en el MLP (dimension oculta 3072). Los embeddings estan atados a la cabeza de salida. El tokenizador es un BPE propio de 32k con tokens de chat `<|user|>`, `<|assistant|>` y `<|endoftext|>`. La implementacion es un modulo PyTorch propio (`arch/model_arch.py`) y no usa la arquitectura de `transformers`; los modelos MoE de la comparativa emplean un kernel Triton grouped-GEMM en GPU y una ruta PyTorch pura en CPU.

El preentrenamiento usa 3,00B de tokens de Wikipedia en ruso y FineWeb-2 (rus_Cyrl) en la version sin filtrar (`ru110`). El ajuste se divide en dos fases: SFT v3 sobre todos los pesos (lr 0,0001, 1 epoca) con 110.488 ejemplos de `d0rj/alpaca-cleaned-ru` y `t-tech/T-Wix` (respuestas de hasta 700 tokens) mas 20.497 preguntas y respuestas factuales cortas destiladas de la API de DeepSeek, introduciendo un lote de preentrenamiento cada ocho micro-lotes; y DPO sobre 4.423 pares de preferencias (β=0,1, lr 1e-6, NLL sobre la respuesta elegida α=1,0, 276 pasos), donde la respuesta elegida es la referencia corta de DeepSeek y la rechazada es una respuesta erronea generada por el propio modelo.

## Capacidades

- Generacion de texto en ruso con completado de frases y respuesta a preguntas factuales cortas.
- Modo chat tras SFT y DPO, con deteccion de turnos mediante tokens especiales.
- Razonamiento factual rudimentario: el modelo responde preguntas de conocimiento general en ruso hasta 48 tokens en modo codicioso.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agentes, razonamiento multi-paso ni modo de pensamiento.
- Sin vision ni audio.
- Monolingue: solo ruso.

## Casos de uso

- Banco de pruebas de arquitectura: comparar el rendimiento de una densa de 110M con variantes MoE de igual coste computacional por token sobre el mismo corpus y tokenizador.
- Completado de texto corto en ruso: el modelo predice continuaciones de frases con ventana de 1024 tokens, adecuado para tareas de validacion de modelos de lenguaje de baja latencia.
- Experimentos academicos de alineacion: la receta SFT + DPO esta documentada con hiperparametros y datos, lo que permite reproducir o modificar la fase de preferencias.
- Evaluacion de tokenizadores BPE rusos: el tokenizador de 32k es reutilizable para medir compresion y cobertura en el idioma.
- Base para investigacion de modelos pequenos: 110M parametros en bf16 caben con holgura en VRAM consumer y sirven como linea base para ablaciones.
- Docencia de entrenamiento desde cero: el repositorio incluye el codigo de entrenamiento y el script de generacion, util para explicar el impacto de MoE frente a densa.

## Benchmarks y rendimiento

Evaluacion sobre 500 preguntas factuales en ruso. En negrita, respuestas evaluadas por significado con un LLM ciego; entre parentesis, la comprobacion por palabra clave. `cloze` es el completado del modelo preentrenado; `t48` es la respuesta de chat con decodificacion codiciosa de hasta 48 tokens.

| Modelo | Parametros | Val loss (orig) | Val loss (clean) | Pretrain cloze | SFT v3 t48 | Chat (DPO) t48 |
|---|---|---|---|---|---|---|
| Dense 110M | 110M | 2,8201 | 2,7972 | 83 (89) | 96 (104) | 106 (111) |
| MoE-24 (224M total, ~110M activos) | 224M | 2,7898 | 2,745 | 112 (118) | 123 (127) | 122 (130) |
| MoE-64 (507M total, ~110M activos) | 507M | 2,7765 | 2,7308 | 111 (118) | 109 (114) | 115 (121) |
| MoE-64, segunda epoca de preentrenamiento | 507M | 2,6945 | 2,6487 | 128 (137) | 127 (134) | 151 (157) |

Una sola semilla por modelo; se estima una variacion de generacion de aproximadamente ±5 respuestas entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan unos 0,22 GB en bf16 (110M parametros), mas el estado del tokenizador y los buffers de atencion. Con contexto de 1024 es viable en cualquier GPU consumer.
- GPU recomendadas: ninguna especifica; el modelo cabe en GTX 1660, RTX 3060, RTX 4060 y superiores, y puede ejecutarse en CPU con una ruta PyTorch pura.
- Caben en GPU consumer: si, practicamente todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: script `generate.py` del repositorio `https://github.com/vel5id/ru-moe-vs-dense`; no es un modelo de `transformers`, por lo que vLLM, TGI, llama.cpp, Ollama y plataformas equivalentes no son compatibles sin adaptacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Velsid/ru-dense-110m | 110M | 1024 | Apache-2.0 | Hugging Face, modulo PyTorch propio |
| Velsid MoE-24 | 224M (~110M activos) | 1024 | Apache-2.0 (misma familia) | Hugging Face, modulo PyTorch propio |
| Velsid MoE-64 | 507M (~110M activos) | 1024 | Apache-2.0 (misma familia) | Hugging Face, modulo PyTorch propio |
| Modelos rusos de 110M externos | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es interna a la familia: con el mismo presupuesto de tokens, las variantes MoE obtienen mejor perdida de validacion y mas respuestas correctas en la evaluacion factual que la densa, a costa de un mayor numero de parametros totales.

## Limitaciones y advertencias

- Modelo de investigacion: la model card advierte explicitamente de que alucina hechos con seguridad y que no es seguro para uso en produccion.
- Solo ruso; el ingles y el codigo estan fuera de distribucion.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de respuestas factuales incorrectas con alta confianza, como muestran las diferencias entre la evaluacion por palabra clave y la evaluacion por significado.
- Sin soporte de tool calling, agentes ni modos de pensamiento.
- Licencia de pesos Apache-2.0, pero los datos de entrenamiento conservan sus propias licencias: FineWeb-2 y T-Wix (ODC-By), alpaca-cleaned-ru (CC BY 4.0) y Wikipedia (CC BY-SA). Parte de los datos SFT se generaron con la API de DeepSeek, lo que puede afectar a usos comerciales segun los terminos de ese proveedor.
- Integracion no estandar: requiere el codigo del autor, sin compatibilidad con ecosistemas como vLLM, llama.cpp u Ollama.
- Repositorio con datos minimos de comunidad (0 descargas, 1 like en el momento de la consulta), lo que reduce la validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Velsid/ru-dense-110m
- Repositorio de codigo: https://github.com/vel5id/ru-moe-vs-dense
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset alpaca-cleaned-ru: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru
- Dataset T-Wix: https://huggingface.co/datasets/t-tech/T-Wix
- Dataset Wikipedia ruso: https://huggingface.co/datasets/danasone/wikipedia_ru
