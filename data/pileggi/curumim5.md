# Pileggi/curumim5

## Resumen

curumim5 es un modelo de lenguaje causal en portugués brasileño desarrollado por el usuario Pileggi, entrenado desde cero (preentrenamiento más SFT) y orientado a respuestas cortas y conocimiento factual. Se trata de un transformer decoder-only de aproximadamente 152 millones de parámetros, con 16 capas, dimensión de modelo de 768 y 12 cabezas de atención, que emplea LayerNorm, RoPE, SwiGLU y weight tying. Su vocabulario es de 24.000 tokens BPE y su ventana de contexto alcanza los 1.024 tokens.

El modelo se distribuye en formato safetensors con pesos en bf16 (unos 305 MB) y emplea una arquitectura propia, por lo que no es compatible con `AutoModel` de Transformers: requiere la librería `curumim` incluida en el repositorio para cargar y ejecutar la inferencia. Está etiquetado como `text-generation` y `causal-lm`, y su idioma declarado es únicamente el portugués.

Su relevancia es acotada pero clara: se trata de un experimento de entrenamiento desde cero en un idioma distinto del inglés, con un tamaño que permite ejecución en hardware modesto. La licencia CC BY-NC-SA 4.0 y la composición de sus datos de entrenamiento (Alpaca-PT y Wikipedia, entre otros) limitan su uso comercial, lo que conviene tener en cuenta antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con LayerNorm, RoPE, SwiGLU y weight tying |
| Parametros totales | 152.258.048 (~152M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Portugues (pt), mayoritariamente PT-BR |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (bf16, ~305 MB) |

## Arquitectura y entrenamiento

curumim5 es un transformer decoder-only de 16 capas con d_model de 768 y 12 cabezas de atencion. Incorpora LayerNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU y weight tying entre la capa de embedding y la de salida. El tokenizador es un BPE propio con un vocabulario de 24.000 tokens, y el contexto maximo es de 1.024 tokens.

El modelo fue entrenado desde cero en dos fases: preentrenamiento y ajuste supervisado (SFT). La model card no especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque menciona que se emplearon datos de licencias variadas, incluyendo Alpaca-PT (CC BY-NC) y Wikipedia (CC BY-SA). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La arquitectura es propia, lo que implica que la carga del modelo debe hacerse con el codigo de la libreria `curumim` en lugar de las clases estandar de Transformers.

## Capacidades

- Generacion de texto causal en portugués brasileño, con enfasis en respuestas cortas.
- Respuesta a instrucciones mediante un formato de prompt con secciones `### Instrução:` y `### Resposta:`.
- Conocimiento factual basico, limitado por el tamano del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al portugues; el modelo puede ser debil en otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en portugues: el modelo puede gestionar intercambios de una o varias vueltas dentro de su ventana de 1.024 tokens, adecuado para demos y pruebas de concepto en entornos de investigacion.
- Generacion de respuestas factuales breves: util para preguntas directas sobre temas cubiertos en sus datos de entrenamiento, como definiciones o datos enciclopedicos sencillos.
- Experimentacion academica en entrenamiento desde cero: sirve como base reproducible para estudiar preentrenamiento y SFT en un idioma de recursos medios como el portugues.
- Fine-tuning ligero en tareas de dominio acotado: su tamano de 152M permite ajustarlo en una sola GPU consumer para tareas de clasificacion o generacion especifica.
- Educacion y divulgacion: adecuado para demostrar el ciclo completo de entrenamiento de un LLM en hardware modesto, dado su reducido peso en bf16.
- Evaluacion comparativa de tokenizadores BPE en portugues: su vocabulario de 24.000 tokens permite analizar el impacto de la tokenizacion en idiomas distintos del ingles.
- Generacion de texto asistida en entornos sin conexion: al caber en GPUs de gama media, puede desplegarse localmente para tareas de redaccion breve en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,6 GB en bf16 (pesos de ~305 MB mas estados de activacion y cache KV para 1.024 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria propia `curumim`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| curumim5 | ~152M | 1.024 | Portugues | CC BY-NC-SA 4.0 | Hugging Face, libreria propia |
| Modelos comparables de ~150M en portugues | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos alternativos directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento factual limitado por sus 152M de parametros; puede alucinar en temas fuera de sus datos de entrenamiento.
- Entrenado mayoritariamente en PT-BR, por lo que su rendimiento en otros idiomas o variantes del portugues puede ser deficiente.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia.
- Los datos de entrenamiento incluyen fuentes con licencias restrictivas (Alpaca-PT CC BY-NC, Wikipedia CC BY-SA), lo que exige verificar los terminos de las fuentes antes de cualquier uso, especialmente comercial.
- Arquitectura propia no compatible con `AutoModel`; requiere el codigo de la libreria `curumim`, lo que limita la portabilidad y la integracion con herramientas estandar.
- No se documentan sesgos especificos, pero al entrenarse con datos de licencias variadas puede heredar sesgos de dichas fuentes.
- Sin soporte documentado de tool calling, agentes ni cuantizacion, lo que restringe su uso en pipelines de produccion complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Pileggi/curumim5
