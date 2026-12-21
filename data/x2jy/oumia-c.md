# x2jy/Oumia.c

## Resumen

Oumia.c es un conjunto de modelos GGUF derivados de Qwen2.5-3B-Instruct, publicado por el usuario x2jy, orientado a despliegue en movil mediante llama.cpp. El paquete incluye variantes de texto con cuantizacion Q3_K_M (1,7 GiB cada una), variantes con vision basadas en Qwen2.5-VL-3B y Moondream2, y una familia "CodeMax" con un modelo de 3B y otro de 4B (base Qwen3.5-4B) para tareas de agente local.

La propuesta tecnica se apoya en tres ideas: una cadena de destilacion de codigo con LoRA de rango 8 sobre las proyecciones de atencion (attn_q/k/v/o) y perdida assistant-only entrenada en CPU; la insercion de un flujo de razonamiento en cinco pasos directamente en el `chat_template` (etiquetas think y system prompt por defecto, sin necesidad de `-sys`); y la optimizacion de cuantizacion de Q4_K_M a Q3_K_M, que segun el autor reduce el tamano un 18 % y aumenta la velocidad un 37 %.

Es relevante porque demuestra un flujo completo de adaptacion y cuantizacion reproducible en hardware modesto, con metricas concretas de rendimiento en CPU (AVX-512) y en telefonos de gama baja, y porque integra vision y orquestacion de agentes sin salir de llama.cpp. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct; variantes CodeMax sobre Qwen3.5-4B y Omni sobre Qwen2.5-VL-3B / Qwen3VL-2B) |
| Parametros totales | 3B (variante principal); 4B en CodeMax-4B; 2B en Omni-2B |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible de forma oficial; los ejemplos de uso emplean `-c 2048` con `--image-max-tokens 512` en modo vision |
| Tipos de cuantizacion | Q3_K_M (variantes de texto 3B), Q4_K_M (CodeMax-4B, Omni-3B/2B, Qwen2.5-VL-3B), F16/BF16 en adaptadores y proyectores multimodales |
| Idiomas soportados | No disponibles en la metadata; el modelo base Qwen2.5 soporta principalmente chino e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); proyectores multimodales en GGUF (mmproj) |

## Arquitectura y entrenamiento

La variante principal parte de Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parametros. El autor describe un pipeline de cuatro fases: destilacion de datos desde un modelo mayor para generar 66 ejemplos de codigo y razonamiento de alta calidad; ajuste fino con LoRA de rango 8 aplicado a las proyecciones de atencion (attn_q/k/v/o) con perdida assistant-only y entrenamiento en CPU; fusion del adaptador en el modelo base; y cuantizacion desde una copia maestra en F16 a Q3_K_M. No se indican el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de esos 66 ejemplos.

La innovacion principal es la modificacion del `tokenizer.chat_template`: el flujo de cinco pasos (analizar la entrada, aclarar la peticion, fijar el objetivo, pensar el plan y ejecutar) y el system prompt por defecto se incrustan en la plantilla, de modo que se activan en cada conversacion sin parametros adicionales. Las variantes CodeMax anaden ademas normas de estilo de codigo en la misma plantilla y usan como base Qwen3.5-4B, que incorpora etiquetas think nativas. Las variantes con vision se basan en una modificacion del codigo multimodal de llama.cpp (`llama-mtmd-cli`), con dos proyectores alternativos: Qwen2.5-VL-3B (orientado a OCR y descripcion) y Moondream2 (mas ligero para movil).

## Capacidades

- Generacion de texto conversacional con un system prompt por defecto conciso ("You are Oumia, a concise and helpful AI assistant. Be direct.").
- Razonamiento estructurado mediante el flujo de cinco pasos incrustado en la plantilla de chat, que se muestra explicitamente antes de la respuesta.
- Generacion de codigo con estructura fija "idea → complejidad → codigo", entrenada sobre 66 ejemplos destilados.
- Razonamiento matematico y de proposito general, heredado de Qwen2.5-3B-Instruct.
- Vision por computador en las variantes Oumia-Vision y Oumia-Omni: descripcion de imagenes, reconocimiento de formas y OCR, con soporte de hasta 512 tokens de imagen.
- Orquestacion de agentes en CodeMax: el modelo actua como cerebro y Oumia-VL como modulo de percepcion mediante un script (`agent/codemax-agent.sh`).
- Capacidad multimodal nativa en Oumia-Omni (conversacion, escritura, calculo, razonamiento e interpretacion de imagenes en un solo modelo).
- Compatibilidad con el ecosistema llama.cpp y con endpoints compatibles (etiqueta `endpoints_compatible`).
- Soporte de plantillas de chat personalizadas y de etiquetas think en las variantes CodeMax.

## Casos de uso

- Asistente de codigo en movil: la variante de 3B en Q3_K_M ocupa 1,7 GiB y rinde entre 4 y 5 tokens por segundo en un Snapdragon 4 Gen 1, suficiente para autocompletar y explicar fragmentos de codigo sin conexion.
- Atencion al cliente en dispositivos empotrados: el system prompt conciso y el flujo de cinco pasos reducen respuestas divagatorias, y el modelo cabe en telefonos de 8 GB de RAM.
- OCR y lectura de documentos en el borde: Oumia-Vision con Qwen2.5-VL-3B reconoce texto y formas en imagenes; con `-c 2048` y `--image-max-tokens 512` puede procesar capturas de pantalla o etiquetas.
- Agente local con percepcion visual: CodeMax como planificador y Oumia-VL como vision permite ejecutar tareas de varios pasos sobre imagenes mediante `agent/codemax-agent.sh`.
- Prototipado de RAG en local: el proyecto GitHub asociado incluye un esquema de RAG que se puede combinar con el modelo cuantizado en llama.cpp para busqueda documental sin servicios externos.
- Educacion y tutoria de programacion: la salida estructurada "idea → complejidad → codigo" facilita explicar algoritmos (por ejemplo, ordenacion rapida en Python) con el razonamiento visible.
- Evaluacion y experimentacion en CPU: el pipeline de LoRA en CPU y cuantizacion a Q3_K_M sirve como referencia reproducible para investigadores que quieran adaptar modelos pequenos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de velocidad de inferencia:

| Escenario | Modelo | Throughput |
|---|---|---|
| CPU AVX-512, 5 hilos | Oumia 3B Q3_K_M | ~20 t/s |
| CPU AVX-512 | CodeMax 3B | 12,5 t/s |
| CPU AVX-512 | CodeMax 4B | 8,6 t/s |
| Snapdragon 4 Gen 1 | CodeMax 3B | 4-5 t/s |
| Snapdragon 4 Gen 1 | CodeMax 4B | 2-3 t/s |
| CPU AVX-512 | Omni 2B/3B | 24,97 t/s |
| Movil | Omni | 7-10 t/s |

Mejora declarada por el autor al pasar de Q4_K_M a Q3_K_M: +37 % de velocidad y -18 % de tamano.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1,7 GiB para las variantes 3B en Q3_K_M, 2,9 GiB para CodeMax-4B en Q4_K_M, 1,8 GiB para Omni-3B y 1,1 GiB para Omni-2B, mas 0,8-1,3 GiB adicionales para el proyector multimodal.
- GPU recomendadas: no se especifican; el proyecto esta optimizado para CPU con AVX-512 y para moviles. En GPU consumer (RTX 4090, etc.) caben con holgura, pero no hay datos de rendimiento.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM; en moviles con 8 GB de RAM funciona con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` modificado para vision), Ollama y servidores compatibles con endpoints; no se mencionan vLLM ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en vision con 8 GB de memoria es necesario reducir el contexto y limitar los tokens de imagen para evitar OOM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oumia.c (3B) | 3B | No disponible (ejemplos con 2048) | ~20 t/s en CPU AVX-512; sin benchmarks de calidad | Apache 2.0 | Hugging Face + GitHub |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (segun el modelo base) | Sin datos en esta ficha | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-3B | 3B | No disponible | Sin datos en esta ficha | Apache 2.0 | Hugging Face |
| Moondream2 | ~1,9B | No disponible | Sin datos en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos base y auxiliares citados en la model card; no hay datos de calidad comparativa publicados para Oumia.c.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados; el ajuste se hizo con solo 66 ejemplos, por lo que el riesgo de sobreajuste y de alucinacion en dominios fuera del codigo es alto.
- Los idiomas soportados no estan documentados; el modelo base Qwen2.5 esta orientado a chino e ingles, por lo que el rendimiento en castellano no esta verificado.
- El flujo de cinco pasos y el system prompt estan incrustados en la plantilla de chat; pueden interferir con integraciones que esperen otro formato y anaden tokens de salida.
- Las variantes con vision requieren una version modificada de `llama-mtmd-cli` (parche en GitHub), lo que complica el despliegue estandar.
- En dispositivos de 8 GB de RAM es necesario reducir contexto y tokens de imagen para evitar OOM.
- El repo ocupa 18,9 GB por incluir multiples variantes y proyectores; conviene descargar solo los archivos necesarios.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen conviene revisar las condiciones del modelo base.
- El recuento de parametros de la metadata no esta verificado; los tamanos indicados provienen de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/x2jy/Oumia.c
- GitHub (codigo fuente y RAG): https://github.com/xjywetyv/Oumia.c
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
