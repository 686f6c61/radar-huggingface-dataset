# sjoe1244/Huihui-Qwen3.5-9B-abliterated-exl3-6.0bpw-h8-vb8

## Resumen

Esta ficha describe una cuantizacion EXL3 del modelo Huihui-Qwen3.5-9B-abliterated, publicada por el usuario sjoe1244. Se trata de una version "abliterated" (con el mecanismo de rechazo eliminado) del modelo Qwen3.5-9B de Alibaba, desarrollada originalmente por huihui-ai y posteriormente cuantizada con ExLlamaV3 a 6.0 bits por peso en el decodificador, con cabecera de salida y codificador de vision a 8 bits. El objetivo es ofrecer una version de alta eficiencia de memoria para despliegue en GPU de consumo, manteniendo las capacidades multimodales (entrada de imagen) del modelo original.

El modelo es multimodal de tipo imagen-texto-a-texto: acepta imagenes como entrada y genera texto. El repositorio incluye el decodificador, la cabecera lm_head, el codificador de vision y una cabecera MTP (multi-token prediction) a 4 bits, que actua como capa de borrador para decodificacion especulativa. Aunque la etiqueta del modelo indica "9B", el recuento real de parametros en los safetensors es de 4.528.868.736, dato que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta publicacion radica en su enfoque practico: permite ejecutar un modelo multimodal de ~4.500 millones de parametros con contexto de 16.384 tokens en una unica GPU de consumo (se reporta funcionamiento en una RTX 3090 Ti). La licencia Apache 2.0 facilita su uso comercial, aunque la eliminacion del filtrado de seguridad es un factor critico a considerar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador + codificador de vision), con cabecera MTP para decodificacion especulativa; cuantizado en EXL3 |
| Parametros totales | 4.528.868.736 (segun safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16.384 tokens (configurado en las pruebas reportadas) |
| Tipos de cuantizacion | EXL3: decodificador 6.0 bpw, lm_head 8 bpw, vision 8 bpw, MTP 4 bpw; codebook mul1; escalas de salida automaticas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de Qwen3.5, con un decodificador de lenguaje y un codificador de vision que procesa imagenes de entrada. El modelo incluye una cabecera MTP (multi-token prediction) integrada en Qwen3.5, que actua como capa de borrador para decodificacion especulativa y acelera la generacion. Esta cuantizacion conserva todas las partes: decodificador, lm_head, codificador de vision y cabecera MTP, cada una a una precision distinta segun su sensibilidad.

El proceso de cuantizacion se realizo con ExLlamaV3 version 1.6.9, usando un conjunto de calibracion de 250 filas por 2048 columnas (mezcla de calibracion incluida en exllamav3). El decodificador se cuantizo a 6.0 bpw, la cabecera de salida y las capas de vision a 8 bpw, y la cabecera MTP a 4 bpw. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La "abliteracion" (eliminacion del mecanismo de rechazo) fue realizada por huihui-ai sobre el modelo base Qwen3.5-9B; no se detalla la tecnica exacta empleada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada de imagen (image-text-to-text): descripcion de imagenes, identificacion de personas, ropa, objetos y entorno.
- Modo "thinking" activable mediante el parametro de plantilla de chat `enable_thinking`; permite respuestas directas cuando se desactiva.
- Decodificacion especulativa mediante la cabecera MTP incluida.
- Capacidades de razonamiento y codigo heredadas del modelo Qwen3.5 base (no verificadas de forma independiente en esta cuantizacion).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Sin soporte de audio ni generacion de imagenes (segun la model card).

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede procesar imagenes y generar descripciones detalladas (personas, ropa, objetos, entorno) con el codificador de vision a 8 bits, adecuado para catalogacion de imagenes o accesibilidad.
- Asistente conversacional sin filtros: para entornos de investigacion que requieren estudiar el comportamiento de modelos sin mecanismos de rechazo, util en analisis de sesgos y seguridad.
- Despliegue en GPU de consumo: con ~7 GB de VRAM en modo texto y 16K de contexto, permite ejecutar un modelo multimodal en una unica RTX 3090 Ti u otras GPU con 12-16 GB, ideal para prototipado local.
- Generacion de texto de alta velocidad: los ~115 tokens/s reportados en una RTX 3090 Ti lo hacen adecuado para aplicaciones interactivas de chat o generacion de contenido en tiempo real.
- Procesamiento por lotes con TabbyAPI: la integracion con TabbyAPI y ExLlamaV3 permite servir el modelo como API compatible con OpenAI para pipelines internos.
- Analisis de documentos con imagenes: al aceptar entrada de imagen y texto, puede emplearse para extraer informacion de capturas, diagramas o fotografias combinadas con instrucciones textuales.
- Experimentacion con decodificacion especulativa: la cabecera MTP a 4 bits permite estudiar el rendimiento de tecnicas de borrador en modelos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados son de las pruebas del autor en TabbyAPI (exllamav3 1.6.9) sobre una RTX 3090 Ti con contexto de 16K y cache KV 8/6:

| Metrica | Valor reportado |
|---|---|
| Generacion de texto (thinking off) | ~115 tokens/s |
| VRAM en modo texto | ~7 GB |
| Descripcion de imagen | precisa (personas, ropa, objetos, entorno) |

## Requisitos de hardware

- VRAM estimada: ~7 GB en modo texto (reportado por el autor); el modo vision anade la VRAM del codificador de vision a 8 bits (no cuantificada en la informacion disponible).
- GPU recomendadas: RTX 3090 Ti (probada); cualquier GPU con al menos 12 GB de VRAM deberia poder cargar el modo texto con margen para cache KV.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas (RTX 3090, 4080, 4090, etc.).
- Opciones de despliegue: TabbyAPI con ExLlamaV3 (probado); no es compatible con llama.cpp, Ollama ni TGI, ya que el formato EXL3 requiere ExLlamaV3.
- Latencia y throughput: ~115 tokens/s de generacion en RTX 3090 Ti con 16K de contexto y cache KV 8/6.
- Configuracion recomendada: `max_seq_len: 16384`, `cache_mode: "8,6"` (claves a 8 bits, valores a 6 bits), `vision: true` o `false` segun necesidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Huihui-Qwen3.5-9B-abliterated EXL3 6.0 bpw) | 4.528.868.736 | 16.384 (configurado) | EXL3 / safetensors | Apache 2.0 | Multimodal, sin filtrado de seguridad, solo ExLlamaV3 |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated (BF16) | no disponible | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar; requiere mucha mas VRAM |
| Qwen/Qwen3.5-9B (original) | no disponible | no disponible | safetensors | Apache 2.0 | Modelo original con filtrado de seguridad |
| Otras cuantizaciones GGUF del mismo modelo | no disponible | no disponible | GGUF | Apache 2.0 | Compatibles con llama.cpp/Ollama, pero no equivalentes en formato |

No se dispone de datos de benchmarks que permitan una comparacion de rendimiento cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo es "abliterated": el filtrado de seguridad esta practicamente eliminado, por lo que puede generar contenido sensible o inapropiado. El usuario es responsable de su uso.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- La cuantizacion a 6.0 bpw puede introducir degradacion respecto al modelo BF16 original; no se han publicado metricas comparativas.
- El formato EXL3 solo es compatible con ExLlamaV3 y TabbyAPI; no funciona con llama.cpp, Ollama, vLLM ni TGI.
- El recuento real de parametros (4.528.868.736) difiere de la denominacion "9B" del nombre del modelo; conviene verificar los requisitos de VRAM reales.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- No se confirma soporte de tool calling ni de razonamiento agente multi-paso.
- El contexto maximo probado es de 16.384 tokens; no se documenta si el modelo soporta ventanas mayores.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtrado de seguridad puede incumplir politicas de plataformas o requisitos regulatorios en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjoe1244/Huihui-Qwen3.5-9B-abliterated-exl3-6.0bpw-h8-vb8
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
