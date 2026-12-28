# turkishai/gpt-oss-120b

## Resumen
`turkishai/gpt-oss-120b` es una réplica (espejo) de los pesos del modelo `openai/gpt-oss-120b`, publicada por la organizacion Turkish AI en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo entrenado por Turkish AI: la propia model card indica que los pesos son los originales de OpenAI y que el material anadido (ejemplos, imagenes y tarjetas de demostracion en turco) es aportado por Turkish AI. Su proposito practico es servir de punto de descarga regionalizado y con contenido de ejemplo en turco para evaluar capacidades de tool calling.

El modelo original es un transformer MoE de 117 000 millones de parametros totales con 5 100 millones activos, disenado para razonamiento, tareas agenticas y casos de uso generales en produccion, y cuantizado en MXFP4 para caber en una unica GPU de 80 GB (H100 o MI300X). Soporta esfuerzo de razonamiento configurable (bajo, medio, alto), cadena de pensamiento completa y uso nativo de herramientas.

Es relevante ahora porque combina una licencia permisiva (Apache 2.0, sin copyleft ni riesgo de patentes) con capacidad agentica de nivel produccion a un coste de inferencia reducido gracias a los 5,1 B de parametros activos. La copia de Turkish AI anade una guia de evaluacion de seleccion de herramientas en turco con un dataset de acompanamiento, lo que facilita pruebas de function calling en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); requiere el formato de respuesta harmony |
| Parametros totales | 117 B (117 000 millones) |
| Parametros activos | 5,1 B |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 en los pesos MoE (cuantizacion posterior al entrenamiento aplicada a los pesos del MoE); tag 8-bit |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; compatible con vLLM, transformers y endpoints compatibles con la API de OpenAI |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de mezcla de expertos (MoE) con 117 B de parametros totales y 5,1 B activos por token, lo que permite una inferencia mucho mas barata que un denso de tamano comparable. Los pesos del MoE fueron cuantizados en MXFP4 despues del entrenamiento, de modo que el modelo completo cabe en una sola GPU de 80 GB y todas las evaluaciones publicadas por OpenAI se realizaron con esa misma cuantizacion.

Fue entrenado con el formato de respuesta `harmony` (repositorio `openai/harmony`), que define la estructura de turnos, herramientas y razonamiento; la model card advierte explicitamente de que no funciona correctamente fuera de ese formato. Incluye razonamiento de esfuerzo configurable (low, medium, high) y cadena de pensamiento completa accesible. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion proporcionada. La copia de Turkish AI no modifica ni reentrena los pesos.

## Capacidades
- Generacion de texto y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Cadena de pensamiento completa accesible para depuracion y auditoria (no pensada para mostrarse al usuario final).
- Codigo y ejecucion de codigo Python en entornos agenticos.
- Function calling / tool calling nativo, con el formato de herramientas de `harmony`.
- Navegacion web en modo agente (segun la documentacion de OpenAI).
- Salidas estructuradas (Structured Outputs).
- Capacidades agenticas multi-paso.
- Ajuste fino de parametros permitido por la licencia.
- Demostracion en turco de seleccion de herramientas y gestion de informacion incompleta (anadida por Turkish AI, no una capacidad declarada del modelo).

## Casos de uso
- Atencion al cliente con agentes de herramientas: el modelo puede invocar funciones de consulta de pedidos, devoluciones o catalogo mediante el formato `harmony`; su naturaleza MoE con 5,1 B activos mantiene el coste por conversacion bajo.
- Automatizacion de compras y gestion de carrito: tal como ilustra la model card de Turkish AI, el modelo pide aclaracion antes de ejecutar una accion cuando falta un dato (por ejemplo, que libro eliminar), lo que reduce acciones erroneas en produccion.
- Generacion y revision de codigo con ejecucion de Python: ideal para pipelines donde el modelo escribe codigo, lo ejecuta y valida el resultado en bucle agentico.
- Extraccion de datos estructurados: con Structured Outputs se puede forzar JSON conforme a un esquema en tareas de enriquecimiento de datos y clasificacion.
- Asistentes de investigacion con navegacion web: el soporte nativo de navegacion permite resumir fuentes y citar informacion en flujos de analisis.
- Evaluacion comparativa de tool calling en turco: la copia incluye el dataset `abdullahdogan/turkish-tool-calling-test` para emparejar peticiones completas e incompletas y medir cuando el modelo pregunta antes de actuar.
- Despliegue on-premise con una GPU de 80 GB: por su cuantizacion MXFP4 y licencia Apache 2.0, es apto para sectores regulados que no pueden usar API externa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La informacion proporcionada no incluye tablas con MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware
- VRAM estimada: el modelo original esta disenado para caber en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X) gracias a la cuantizacion MXFP4 de los pesos MoE.
- GPU recomendadas: NVIDIA H100 de 80 GB, AMD MI300X; el modelo de 20 B hermano cabe en 16 GB.
- No cabe en GPUs consumer de gama media; la informacion no confirma si cabe en RTX 4090 (24 GB) — no disponible.
- Despliegue: vLLM (etiquetado explicitamente), transformers con el chat template, endpoints compatibles con la API de OpenAI y, en general, entornos que soporten MXFP4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Afinidad con esta copia |
|---|---|---|---|---|---|
| `openai/gpt-oss-120b` | 117 B | 5,1 B | No disponible | Apache 2.0 | Version original; esta copia conserva sus pesos |
| `openai/gpt-oss-20b` | 21 B | 3,6 B | No disponible | Apache 2.0 | Modelo hermano de menor latencia, cabe en 16 GB |
| `turkishai/gpt-oss-120b` (esta copia) | 117 B | 5,1 B | No disponible | Apache 2.0 | Replica con material en turco y dataset de tool calling |

## Limitaciones y advertencias
- Solo funciona correctamente con el formato de respuesta `harmony`; fuera de el, el comportamiento degrada.
- La cadena de pensamiento completa no debe mostrarse a usuarios finales.
- La copia de Turkish AI no declara lista de idiomas ni resultados propios; el rendimiento en turco no esta respaldado por benchmarks publicados.
- Riesgo de alucinacion en tareas agenticas cuando falta informacion: la model card aconseja verificar que el modelo pregunta antes de actuar.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion; se exige atribucion a la obra original.
- Las descargas (78) y likes (0) indican que la copia no tiene una verificacion comunitaria significativa; para uso serio conviene preferir el repositorio original de OpenAI y conservar la copia solo por los ejemplos turcos.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano real en disco ni la VRAM; el repositorio ocupa 195,8 GB.

## Enlaces
- Copia en Hugging Face: https://huggingface.co/turkishai/gpt-oss-120b
- Modelo original: https://huggingface.co/openai/gpt-oss-120b
- Modelo hermano de 20 B: https://huggingface.co/openai/gpt-oss-20b
- Dataset de prueba de tool calling en turco: https://huggingface.co/datasets/abdullahdogan/turkish-tool-calling-test
- Tarjeta de demostracion: https://turkishai-blog.static.hf.space/kartlar/gpt-oss-120b.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-arac-secimi.html
- Repositorio de OpenAI gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Paper / model card: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Sitio oficial: https://gpt-oss.com
