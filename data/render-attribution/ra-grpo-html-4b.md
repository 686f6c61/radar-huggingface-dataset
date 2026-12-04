# render-attribution/RA-GRPO-HTML-4B

## Resumen

RA-GRPO-HTML-4B es un adaptador LoRA publicado por el grupo render-attribution que convierte capturas de pantalla de paginas web en codigo HTML con CSS en linea. Se monta sobre el modelo base render-attribution/Qwen3-VL-4B-SFT-HTML, un Qwen3-VL de 4.000 millones de parametros ya ajustado para la tarea de image-to-code, y anade un entrenamiento de refuerzo con una senal de credito novedosa: la atribucion de render.

La innovacion central es RA-GRPO (render-attributed GRPO): en lugar de repartir la recompensa a nivel de secuencia completa, cada elemento renderizado se rastrea hasta el fragmento de codigo que lo dibujo, se empareja con el elemento de referencia que deberia reproducir y se puntua. Los tokens responsables reciben esa puntuacion, estandarizada sobre 8 muestras y mezclada al 50 % con la ventaja GRPO clasica. El adaptador se entreno durante 300 pasos con rango 32 sobre el modelo de lenguaje.

Es relevante porque ataca un cuello de botella concreto de la generacion de codigo a partir de imagenes: la asignacion difusa de culpa cuando la salida es un documento largo y estructurado. Los resultados en Design2Code muestran mejoras sustanciales sobre GRPO estandar en las cuatro metricas de similitud visual, y el adaptador es ligero (0,3 GB en el repositorio) y compatible con vLLM sin fusionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32 en el modelo de lenguaje) sobre Qwen3-VL-4B-SFT-HTML, transformer multimodal vision-lenguaje |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA anade una fraccion no especificada (repositorio de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de despliegue del ejemplo (max_model_len) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se distribuye en safetensors y se aplica sin fusionar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 sobre las capas del modelo de lenguaje de Qwen3-VL-4B-SFT-HTML, un transformer multimodal que procesa imagen y texto y genera HTML. El adaptador se evalua siempre sin fusionar con el modelo base, tal como se describe en el paper. La entrada es una captura de pantalla de una pagina web de 1280 pixeles de ancho y la salida es un documento HTML completo con CSS en linea.

El entrenamiento usa RA-GRPO durante 300 pasos. La senal de recompensa se construye en tres fases: renderizado del HTML generado, trazado de cada elemento renderizado hasta el codigo que lo produjo y emparejamiento con el elemento de referencia correspondiente para puntuar la similitud. Esa puntuacion por elemento se estandariza sobre 8 muestras por prompt y se combina al 50 % con la ventaja GRPO convencional. El resultado es una asignacion de credito a nivel de token mucho mas fina que la recompensa de secuencia completa, lo que permite al modelo corregir errores localizados de bloque, texto, posicion o color sin penalizar globalmente salidas mayoritariamente correctas. La configuracion de entrenamiento se reproduce con `train/configs/html.yaml ragrpo` en el repositorio de codigo.

## Capacidades

- Generacion de codigo HTML con CSS en linea a partir de una imagen de pagina web (image-to-code).
- Reproduccion de estructura de bloques, contenido textual, posicionamiento y color de los elementos de la pagina.
- Procesamiento multimodal imagen-texto con prompts en lenguaje natural que especifican restricciones de la tarea (por ejemplo, ancho de pagina de 1280 pixeles).
- Decodificacion determinista soportada (temperature 0) con hasta 8192 tokens de salida.
- Integracion con vLLM mediante LoRARequest, con soporte de multiples adaptadores.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, agentes, audio ni modo thinking.

## Casos de uso

- Prototipado rapido de interfaces: dada una captura de un mockup o de una web de referencia, el modelo genera un documento HTML con CSS en linea listo para revisar, lo que acelera la conversion de disenos a codigo en equipos de frontend.
- Migracion y reconstruccion de paginas legacy: a partir de capturas de pantalla de sistemas antiguos se obtiene marcado moderno que sirve como punto de partida para la reescritura, aprovechando la fidelidad en bloques y posiciones que mide Design2Code.
- Generacion de fixtures y tests visuales: el HTML producido puede alimentar pipelines de regresion visual, comparando el render del codigo generado con la imagen original mediante las mismas metricas de bloque, texto, posicion y color.
- Automatizacion de documentacion de UI: conversion de capturas de componentes en fragmentos HTML embebibles en guias de estilo o catalogos de componentes, con CSS en linea que evita dependencias externas.
- Extraccion estructurada de contenido visual: reconstruir la jerarquia de una pagina (cabeceras, parrafos, tablas, botones) como marcado semantico para tareas posteriores de scraping o analisis.
- Evaluacion de sistemas de image-to-code: el adaptador sirve como referencia reproducible (decodificacion exacta via `eval/decode.py`) para comparar nuevas tecnicas de RL o de generacion de codigo visual sobre la misma base Qwen3-VL-4B.
- Despliegue en infraestructura modesta: al ser un LoRA de 0,3 GB sobre una base de 4B, permite servir la tarea con una sola GPU consumer de gama alta y vLLM con `enforce_eager`.

## Benchmarks y rendimiento

Resultados en Design2Code reportados en la model card (puntuaciones x100):

| Metrica | GRPO | RA-GRPO |
|---|---|---|
| Block | 69,0 | 77,4 |
| Text | 74,2 | 82,9 |
| Position | 64,8 | 72,9 |
| Color | 65,7 | 73,2 |

Las tablas completas, incluida la comparacion con otros metodos, estan en el paper (arXiv:2612.00307). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; una base de 4.000 millones de parametros en precision bf16 requiere del orden de 8-10 GB solo para pesos, mas cache KV para 16.384 tokens y el adaptador LoRA.
- GPU recomendadas: A100 o H100 para lotes grandes y maxima longitud de contexto; RTX 4090 (24 GB) como opcion consumer viable para una sola peticion.
- Cabe en GPU consumer: previsiblemente en RTX 4090 y tarjetas con 24 GB o mas; en tarjetas de 16 GB requeriria cuantizacion del modelo base, no documentada en la informacion disponible.
- Despliegue: vLLM con `enable_lora=True`, `max_lora_rank=32`, `max_model_len=16384` y `enforce_eager=True`, segun el ejemplo oficial. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion puede alcanzar 8192 tokens de salida por peticion, lo que condiciona los tiempos en funcion del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RA-GRPO-HTML-4B | 4B (base) + LoRA r32 | 16.384 en despliegue | Image-to-code HTML con RL por atribucion de render | Apache 2.0 | Hugging Face, adaptador PEFT |
| Qwen3-VL-4B-SFT-HTML (base) | 4B | no disponible | Image-to-code HTML con SFT | Apache 2.0 | Hugging Face |
| GRPO sobre la misma base | 4B (base) + LoRA | no disponible | Image-to-code HTML con RL estandar | no disponible | Referencia en el paper |

La comparacion directa disponible es la del propio paper: RA-GRPO supera a GRPO en las cuatro metricas de Design2Code sobre la misma base. No se dispone de datos para comparar con otros sistemas de image-to-code de proposito general.

## Limitaciones y advertencias

- Tarea acotada: el adaptador esta entrenado exclusivamente para generar HTML a partir de capturas de paginas web de 1280 pixeles de ancho; su uso fuera de ese dominio no esta validado.
- Dependencia del modelo base: requiere cargar render-attribution/Qwen3-VL-4B-SFT-HTML; el adaptador no funciona de forma autonoma.
- Evaluacion limitada a Design2Code: las mejoras reportadas se miden con metricas de similitud visual (bloque, texto, posicion, color), no con correccion funcional del HTML ni con validacion en navegador.
- Riesgo de alucinacion: como generador de codigo, puede inventar texto, estructuras o estilos no presentes en la imagen, especialmente en paginas densas o con tipografias poco comunes.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al heredar el modelo base, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Idiomas: no se especifican los idiomas soportados; el prompt de referencia esta en ingles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de desplegar en produccion.
- Despliegue: el ejemplo oficial exige `enforce_eager=True` en vLLM, lo que puede reducir el rendimiento frente a modos con CUDA graphs; no hay recetas para otros motores de inferencia.
- Madurez: 20 descargas y ninguna valoracion en el momento de la consulta; el modelo es reciente y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/render-attribution/RA-GRPO-HTML-4B
- Modelo base: https://huggingface.co/render-attribution/Qwen3-VL-4B-SFT-HTML
- Paper: https://arxiv.org/abs/2612.00307
- Codigo: https://github.com/render-attribution/render-attribution
- Pagina del proyecto: https://render-attribution.github.io
