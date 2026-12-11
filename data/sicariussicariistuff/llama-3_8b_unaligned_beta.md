# SicariusSicariiStuff/LLAMA-3_8B_Unaligned_BETA

## Resumen

LLAMA-3_8B_Unaligned_BETA es un ajuste fino (fine-tune) del modelo Llama 3.1 de 8.000 millones de parametros, desarrollado por el usuario independiente SicariusSicariiStuff. Su objetivo es eliminar los mecanismos de rechazo y censura del modelo base para tareas de escritura creativa, role-play y generacion de ficcion sin restricciones tematicas. Forma parte de un proyecto mas amplio (LLAMA-3_8B_Unaligned) que comenzo con una version Alpha y que, segun el autor, sigue en desarrollo activo.

El modelo conserva la arquitectura transformer densa del Llama 3.1 original, con 8.030.277.632 parametros en pesos bfloat16, y se distribuye en formato safetensors. El autor indica que fue entrenado con aproximadamente 50 millones de tokens, mayoritariamente unicos y con mas del 50 % de contenido escrito por humanos, a una longitud de contexto efectiva de 16K tokens durante el entrenamiento.

Su relevancia actual es de nicho: se dirige a quienes necesitan un modelo sin filtros para narrativa, juegos de rol por texto o generacion de ficcion larga, aceptando el compromiso de menor coherencia en generaciones extremadamente largas y la presencia de datos sinteticos que el autor reconoce como "slop" pendiente de depuracion. La licencia heredada es llama3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1) |
| Parametros totales | 8.030.277.632 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16K tokens efectivos durante el entrenamiento; el modelo base Llama 3.1 soporta hasta 128K |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors bfloat16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.1 8B, un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, del que hereda toda la estructura de capas y el tokenizador. El ajuste fino se realizo sobre aproximadamente 50 millones de tokens, de los cuales mas del 50 % son de autoria humana; el resto corresponde a datos sinteticos que el autor describe como trabajo en progreso y que planea depurar ("de-slop") en la version final. El entrenamiento se hizo a una longitud de contexto real de 16K tokens.

El autor menciona el uso de "diferentes tecnicas y experimentos" para reducir la censura preservando o mejorando las capacidades cognitivas del modelo, pero no detalla en la model card ni el dataset exacto, ni si hubo RLHF, DPO o una combinacion. Tampoco se especifican hiperparametros, numero de epocas ni la composicion pormenorizada del corpus. La informacion tecnica adicional se remite a un blog del autor alojado en Hugging Face.

## Capacidades

- Generacion de texto creativo en ingles: narrativa, ficcion, fan fiction y escritura de estilo literario.
- Role-play multi-turno sin rechazos ni advertencias moralizantes (nivel de censura declarado: ninguno).
- Generacion de textos muy largos: el autor documenta salidas de hasta 50 KB de texto plano manteniendo continuidad, aunque advierte perdida de coherencia en extensiones extremas.
- Tareas generales de lenguaje heredadas del modelo base (resumen, reescritura, conversacion).
- Capacidad multilingue limitada: la model card solo declara ingles; no se garantiza un rendimiento solido en castellano u otros idiomas.
- Soporte de tool calling o function calling: no documentado en la model card.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Vision y audio: no disponibles.

## Casos de uso

- Escritura de ficcion larga: el modelo puede generar relatos de decenas de miles de caracteres manteniendo personajes y trama, adecuado para novelas por entregas o borradores narrativos donde la coherencia a muy largo plazo no es critica.
- Role-play por texto sin filtros: sirve para chatbots de personajes y experiencias interactivas de rol que requieren dialogos adultos o temas sensibles sin bloqueos, gracias a la ausencia de capa de rechazo.
- Generacion de fan fiction y contenido derivado: el ejemplo documentado en la model card (una historia en el universo de Juego de Tronos) muestra su idoneidad para continuar consignas complejas con multiples parrafos.
- Prototipado de narrativa interactiva: util en videojuegos o plataformas de ficcion interactiva donde se necesita un modelo local de 8B que quepa en una GPU de consumo y no aplique politicas de contenido.
- Experimentacion en investigacion sobre alineacion y censura: como caso de estudio de un fine-tune "unaligned", permite analizar como se degradan o preservan capacidades al eliminar el entrenamiento de seguridad.
- Generacion de dialogos para guiones y doblaje: para producciones que abordan temas maduros y necesitan texto sin restricciones tematicas, con revision humana posterior.
- Despliegue local en estaciones de trabajo: al ser un modelo de 8B en bfloat16, se puede servir con llama.cpp u Ollama en equipos con GPU de gama alta de consumo para uso personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos; solo aporta una valoracion subjetiva de censura (10/10) y ejemplos cualitativos de generacion.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de contexto KV; en la practica requiere 18-20 GB para contextos moderados.
- VRAM en cuantizacion de 8 bits: unos 8-9 GB; en 4 bits (GGUF Q4_K_M): unos 5-6 GB.
- GPU recomendadas: A100 40 GB, H100 o L40S para bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090/4090 en bfloat16 y en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070) usando cuantizacion de 4-8 bits.
- Opciones de despliegue: llama.cpp y Ollama para cuantizaciones GGUF; vLLM y TGI para safetensors en bfloat16; el autor menciona el uso con text-generation-webui (oobabooga) y decodificacion con min_p.
- Latencia y throughput: no disponibles; al ser un 8B denso, el throughput en una RTX 4090 con vLLM suele situarse en el orden de decenas de tokens por segundo, pero no hay cifras publicadas para este fine-tune concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLAMA-3_8B_Unaligned_BETA | 8,03B | 16K entrenamiento (128K base) | Fine-tune sin censura para ficcion y rol | llama3.1 | Hugging Face |
| Llama 3.1 8B Instruct (Meta) | 8,03B | 128K | Asistente general alineado | llama3.1 | Hugging Face, amplia adopcion |
| Dolphin 2.9 Llama 3 8B (Cognitive Computations) | 8,03B | 8K-128K segun variante | Fine-tune "uncensored" orientado a instrucciones | llama3 | Hugging Face |
| Mistral 7B Instruct | 7,24B | 32K | Asistente general con licencia permisiva | Apache 2.0 | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este modelo que permitan contrastarlo con las alternativas en MMLU, HumanEval u otras pruebas estandar.

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: puede generar contenido violento, sexual o danino sin advertencia; no es apto para aplicaciones orientadas al publico general sin una capa de moderacion externa.
- Riesgo elevado de alucinacion y de perdida de coherencia en generaciones extremadamente largas, segun reconoce el propio autor.
- Presencia de datos sinteticos no depurados en el entrenamiento, lo que puede producir texto repetitivo o de baja calidad en algunos dominios.
- Soporte idiomatico limitado al ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto efectivo de entrenamiento de 16K tokens, inferior a los 128K del modelo base; no se debe asumir que conserva el rendimiento nativo en contextos largos.
- Licencia llama3.1: permite uso comercial con condiciones (atribucion, limites de usuarios mensuales para ciertos supuestos y politicas de uso aceptable de Meta); conviene revisar el texto completo antes de desplegar en produccion.
- Modelo de nicho con 131 descargas y 54 likes en el momento de la consulta: comunidad pequena, sin garantias de mantenimiento ni soporte.
- El autor lo etiqueta como BETA y advierte de que el proyecto sigue en desarrollo, por lo que pueden aparecer versiones con cambios sustanciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/LLAMA-3_8B_Unaligned_BETA
- Version Alpha: https://huggingface.co/SicariusSicariiStuff/LLAMA-3_8B_Unaligned_Alpha
- Proyecto original: https://huggingface.co/SicariusSicariiStuff/LLAMA-3_8B_Unaligned
- Blog y actualizaciones del autor: https://huggingface.co/SicariusSicariiStuff/Blog_And_Updates
- Imagen del modelo: https://huggingface.co/SicariusSicariiStuff/LLAMA-3_8B_Unaligned_BETA/resolve/main/Images/LLAMA-3_8B_Unaligned_BETA.png
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
