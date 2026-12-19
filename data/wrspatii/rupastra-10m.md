# wrspatii/rupastra-10M

## Resumen

RUPASTRA Text-to-Image 10M es un modelo compacto de generacion de imagen a partir de texto, desarrollado por el usuario wrspatii y publicado en Hugging Face. Genera personajes de estilo pixel-art a 128x128 píxeles RGB con una estetica inspirada en los personajes Nouns, partiendo de descripciones textuales en ingles. Con 10.234.624 parametros (unos 10,23 millones), el modelo se entrena desde cero sobre el conjunto de datos `m1guelpf/nouns`.

Su interes radica en que explora la generacion de imagen autoregresiva a muy pequena escala, empleando una arquitectura propia denominada Grouped Query Dual-Attention (GQDA), embeddings posicionales rotatorios 2D multimodales (RoPE-2D), decodificacion espacial por parches de 2x2 y un decodificador VQ-VAE. Es un proyecto de investigacion orientado a experimentar con arquitecturas de atencion agrupada y decodificacion de tokens de imagen, no un sistema listo para produccion.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y codigo personalizado que requiere `trust_remote_code` para su ejecucion en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GQDA personalizado (`GQDATextToImageForConditionalGeneration`) |
| Parametros totales | 10.234.624 (~10,23 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de texto; 256 pasos autoregresivos de imagen (secuencia expandida de 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, ~40 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

Datos adicionales de configuracion: 8 capas de transformer, `d_model` = 288, 8 cabezas de query, 2 cabezas key-value, `ffn_dim` = 768 con activacion SwiGLU, tokenizador BPE propio con vocabulario de 828 tokens, rejilla latente de 16x16 y decodificador VQ-VAE con codebook de 8.192 entradas.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer propia con atencion Grouped Query Dual-Attention (GQDA), configurada con 8 cabezas de query y 2 cabezas key-value. La informacion posicional se gestiona mediante RoPE-2D multimodal, que cubre tanto la secuencia de texto como la rejilla espacial de tokens de imagen. La generacion de imagen es autoregresiva sobre una rejilla latente de 16x16 (256 pasos), con decodificacion espacial por parches de 2x2 que expande la secuencia a 32x32 (1.024 tokens de imagen). Los tokens latentes se decodifican a RGB 128x128 mediante un VQ-VAE tomado de `CompVis/ldm-super-resolution-4x-openimages` (subcarpeta `vqvae`, codebook de 8.192 entradas). Ademas, aplica weight tying en embeddings para reducir parametros.

El entrenamiento se realizo desde cero sobre el dataset `m1guelpf/nouns` durante 12 epocas y 9.348 pasos totales, con un dropout de Classifier-Free Guidance (CFG) de 0,1. La perdida final de entrenamiento fue 1,1018 y la de evaluacion 0,9337. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO; el autor advierte que estas perdidas no deben interpretarse como medidas directas de calidad de imagen ni de alineacion con el prompt.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en resolucion 128x128 RGB.
- Generacion de personajes de estilo pixel-art inspirados en Nouns (cabezas de formas diversas, colores de cuerpo y fondos).
- Condicionamiento textual mediante prompts descriptivos en ingles (forma de cabeza, color de cuerpo, tipo de fondo).
- Generacion autoregresiva de tokens de imagen con decodificacion espacial por parches 2x2.
- Soporte de Classifier-Free Guidance (CFG) durante la inferencia, segun la configuracion de entrenamiento.
- Capacidad de extraccion de caracteristicas (tag `feature-extraction`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en generacion de imagen autoregresiva compacta: sirve como banco de pruebas para estudiar como se comporta un transformer de ~10 M de parametros con decodificacion por parches y RoPE-2D en tareas text-to-image.
- Generacion de avatares pixel-art para prototipos: el modelo produce personajes Nouns-like a 128x128 a partir de prompts simples, util para demos, pruebas de interfaz o material de prototipado.
- Experimentacion con arquitecturas GQDA: permite validar variantes de atencion agrupada (8 query / 2 kv heads) en un modelo pequeno y entrenable en recursos modestos.
- Estudio de embeddings posicionales multimodales: RoPE-2D aplicado conjuntamente a texto y rejilla espacial ofrece un caso concreto para analizar el efecto de la codificacion posicional en generacion de imagen.
- Docencia y aprendizaje: con ~40 MB de pesos y 10 M de parametros, es un modelo manejable para ilustrar pipelines completos de text-to-image (tokenizador, transformer autoregresivo y VQ-VAE) en entornos educativos.
- Generacion de sprites para juegos indie en fase conceptual: puede aportar ideas visuales rapidas de personajes pixel-art antes de un trabajo de arte final.
- Evaluacion de decodificadores VQ-VAE: al reutilizar el VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages`, permite comparar el impacto del decodificador en la calidad final de imagenes 128x128.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdidas de entrenamiento (1,1018) y evaluacion (0,9337), sin metricas estandarizadas de generacion de imagen (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan aproximadamente 40 MB en safetensors, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso con menos de 1 GB de VRAM libre, sumando el VQ-VAE decodificador).
- GPU recomendadas: cualquier GPU moderna consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere la implementacion GQDA personalizada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Con 256 pasos autoregresivos y un modelo de 10 M de parametros, la generacion deberia ser rapida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia cualitativa de categoria (modelos text-to-image muy compactos orientados a pixel-art o dominios acotados), no se han encontrado alternativas directas con especificaciones verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RUPASTRA 10M | 10,23 M | 64 tokens texto / 256 pasos imagen | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental de investigacion: el autor indica explicitamente que no esta establecido como sistema de generacion de imagen listo para produccion.
- Dominio muy acotado: entrenado solo con `m1guelpf/nouns`, por lo que las salidas reflejan la distribucion visual y tematica de ese dataset (personajes Nouns-like).
- Resolucion limitada: 128x128 RGB, insuficiente para aplicaciones que requieran detalle fino.
- Sensibilidad al prompt: la calidad y la adherencia al prompt pueden variar segun la redaccion y complejidad de la descripcion; solo se soporta ingles.
- Evaluacion limitada: no hay benchmarks estandarizados de calidad de imagen ni estudios de sesgo.
- Arquitectura personalizada: requiere cargar codigo propio (`custom_code`, `trust_remote_code`), lo que anade riesgo de mantenimiento y compatibilidad con versiones de transformers.
- Riesgo de alucinacion visual: al ser un modelo generativo pequeno, puede producir atributos no solicitados o incoherencias entre prompt y resultado.
- Licencia Apache 2.0: permite uso comercial, pero al reutilizar el VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages` conviene revisar las condiciones de ese checkpoint decodificador.
- Repositorio con 0 likes y 75 descargas en el momento de la consulta: comunidad y soporte muy reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/wrspatii/rupastra-10M
- Dataset de entrenamiento: https://huggingface.co/datasets/m1guelpf/nouns
- Decodificador VQ-VAE: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
