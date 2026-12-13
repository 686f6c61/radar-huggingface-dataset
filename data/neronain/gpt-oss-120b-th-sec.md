# neronain/gpt-oss-120b-th-sec

## Resumen

gpt-oss-120b-th-sec es un ajuste fino por QLoRA del modelo abierto gpt-oss-120b de OpenAI, especializado en ciberseguridad y orientado al idioma tailandes. Lo publica el usuario neronain en Hugging Face bajo licencia Apache-2.0. El modelo responde y razona en tailandes manteniendo la terminologia tecnica en ingles, y conserva las capacidades de razonamiento y de llamada a herramientas del modelo base. Su proposito declarado es asistir en trabajo de seguridad autorizado: pentesting con permiso, blue team, hardening, respuesta a incidentes y formacion.

La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) con 128 expertos, 116.829 millones de parametros totales y una ventana de contexto nativa de 131.072 tokens. El ajuste se realizo con Unsloth sobre una unica NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada, cargando el modelo base en 4 bits NF4 y entrenando adaptadores LoRA de rango 16 sobre atencion y expertos MoE, lo que supone 1.070 millones de parametros entrenables (0,91 % del total).

Es relevante porque cubre un nicho poco atendido: asistencia en ciberseguridad en tailandes con terminologia tecnica correcta y encuadre defensivo, sobre un modelo base abierto de gran tamano. El repositorio distribuye unicamente pesos cuantizados en formato GGUF MXFP4_MOE (unos 60 GB), listos para servir con llama.cpp mediante una API compatible con OpenAI, lo que facilita el despliegue en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 128 expertos; modelo base gpt-oss-120b |
| Parametros totales | 116.829.156.672 (116,8 B) |
| Parametros activos | no disponible (el modelo base gpt-oss-120b es MoE; la model card no detalla el numero de parametros activos por token) |
| Longitud de contexto | 131.072 tokens nativos |
| Tipos de cuantizacion | MXFP4_MOE (GGUF, ~60 GB); entrenamiento en 4-bit NF4; checkpoint bf16 (~218 GB) no publicado |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero gpt-oss-120b-th-sec-MXFP4_MOE.gguf); safetensors bf16 solo bajo peticion |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-120b de OpenAI: un transformer con capa de mezcla de expertos de 128 expertos, pensado para razonamiento y llamada a herramientas mediante el formato harmony. El ajuste fino se hizo con QLoRA sobre el modelo base cargado en 4 bits NF4 a traves del paquete unsloth/gpt-oss-120b. Los adaptadores LoRA usan rango 16 y alpha 32, y atacan tanto los modulos de atencion como los expertos MoE. Se entrenaron 1.070 millones de parametros sobre 117.900 millones totales (0,91 %).

El entrenamiento consistio en 2 epocas y 2.034 pasos, con tasa de aprendizaje 2e-4 lineal, optimizador adamw_8bit, longitud maxima de secuencia 4096 y precision bf16, ejecutado en una sola NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada. El conjunto de datos consta de aproximadamente 8.563 ejemplos (8.135 de entrenamiento y 428 de validacion), con una composicion aproximada del 39 % en tailandes, 34 % de seguridad y 25 % general. La perdida de entrenamiento bajo de aproximadamente 16 a aproximadamente 4. Todos los ejemplos de seguridad estan enmarcados en un ambito autorizado y acompanados de deteccion y mitigacion; la model card afirma que no se incluyen malware, C2 ni kits de phishing listos para usar. El repositorio incluye la receta de entrenamiento (train_unsloth_gpt_oss.py), el generador de dataset (build_dataset.py), un manifiesto y datos semilla en formato JSONL.

## Capacidades

- Generacion de texto y razonamiento en tailandes, manteniendo terminologia tecnica en ingles.
- Razonamiento tipo modelo pensante: requiere max_tokens alto (8000 o mas) para evitar respuestas con contenido vacio.
- Ciberseguridad en ambito autorizado: explicacion de vulnerabilidades y remedios, mapeo de tecnicas ofensivas a deteccion y mitigacion, soporte a blue team y redaccion de informes de pentest.
- Metodologia de seguridad: PTES, OWASP y MITRE ATT&CK, modelado de amenazas, hardening y respuesta a incidentes.
- Llamada a herramientas (tool calling) en formato harmony, apta para agentes; requiere servir con la opcion --jinja.
- Capacidades multilingues limitadas a tailandes e ingles.
- Solo texto: no dispone de vision en la version GGUF distribuida.

## Casos de uso

- Redaccion de informes de pentest en tailandes: el modelo estructura hallazgos, impacto y recomendaciones en tailandes con terminos tecnicos en ingles, aprovechando su entrenamiento especifico en metodologia y reporte.
- Soporte a equipos blue team: traduce tecnicas ofensivas descritas en ATT&CK a reglas de deteccion y medidas de mitigacion, util para ingenieria de deteccion en organizaciones tailandesas.
- Formacion y concienciacion en seguridad: explica conceptos como inyeccion SQL, XSS o movimiento lateral en tailandes, con contexto educativo y encuadre defensivo.
- Analisis de vulnerabilidades y remediacion: a partir de una descripcion de CVE o configuracion, propone pasos de verificacion y parcheo; conviene validar los detalles de version y CVE por el riesgo de alucinacion.
- Modelado de amenazas: genera matrices de amenazas y escenarios de abuso para un sistema descrito, apoyandose en la ventana de 131.072 tokens para incorporar arquitecturas y documentacion extensas.
- Asistente agente con tool calling: integrado en pipelines de triaje de alertas o consulta de bases de conocimiento mediante herramientas, gracias al formato harmony y a la API compatible con OpenAI que expone llama.cpp.
- Atencion a desarrolladores en tailandes: resuelve dudas de seguridad de aplicaciones (autenticacion, gestion de secretos, configuracion TLS) manteniendo la terminologia tecnica en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: aproximadamente 70 GB de VRAM o memoria unificada libres para servir el GGUF MXFP4_MOE (~60 GB).
- GPU de datacenter: A100 de 80 GB, H100 de 80 GB o superiores; tambien validas configuraciones multi-GPU.
- Memoria unificada: el propio entrenamiento se hizo en una NVIDIA DGX Spark (GB10) con 128 GB, que sirve como referencia de hardware capaz de ejecutar el modelo.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni de 32 GB; requiere al menos un dispositivo con ~70 GB disponibles.
- Despliegue: llama.cpp (llama-server) con soporte CUDA y gpt-oss, flash-attention y --jinja; API compatible con OpenAI en el puerto 8011. El checkpoint bf16 (~218 GB) solo esta disponible bajo peticion para reentrenamiento o conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b-th-sec | 116,8 B (MoE, 128 expertos) | 131.072 | Ciberseguridad en tailandes (QLoRA) | Apache-2.0 | GGUF MXFP4_MOE en HF |
| openai/gpt-oss-120b (base) | 116,8 B (MoE) | 131.072 | Proposito general, razonamiento y tool calling | Apache-2.0 | Pesos abiertos en HF |
| Ajustes especializados en seguridad de menor tamano | no disponible | no disponible | Seguridad (generico) | variable | variable |

La comparacion cuantitativa de rendimiento frente al modelo base o a otros ajustes de seguridad no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de razonamiento: con max_tokens bajo puede devolver contenido vacio; se recomienda 8000 o mas.
- Riesgo de alucinacion en detalles de CVE, versiones y configuraciones; hay que verificar los hallazgos antes de actuar.
- La cobertura en seguridad es mas solida en los dominios ajustados; fuera de ellos puede degradarse.
- Solo texto: no hay vision en el GGUF distribuido.
- Ambito de uso restringido por el autor: trabajo autorizado, defensivo y educativo; no debe usarse para intrusion no autorizada ni para producir herramientas de ataque listas para usar.
- Responsabilidad legal del usuario: cumplimiento de la legislacion aplicable (por ejemplo, la Computer Crime Act y la PDPA de Tailandia) y autorizacion escrita antes de probar cualquier sistema.
- El autor no ofrece garantia alguna y declina responsabilidad por mal uso; si se despliega como servicio, deben anadirse controles de autorizacion, registro y moderacion.
- Idiomas limitados a tailandes e ingles; el rendimiento en castellano no esta garantizado.
- El checkpoint bf16 completo no esta publicado, lo que limita el reentrenamiento o la conversion a otros formatos sin solicitarlo al autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neronain/gpt-oss-120b-th-sec
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Unsloth (framework de ajuste fino): https://github.com/unslothai/unsloth
- llama.cpp (servidor de inferencia): https://github.com/ggml-org/llama.cpp
