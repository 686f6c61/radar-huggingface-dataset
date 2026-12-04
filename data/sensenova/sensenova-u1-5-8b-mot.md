# sensenova/SenseNova-U1.5-8B-MoT

## Resumen

SenseNova-U1.5-8B-MoT es un modelo multimodal nativo unificado desarrollado por SenseTime (SenseNova) bajo la arquitectura NEO-unify. Se trata de la version 1.5 de la familia U1, orientada a generacion y edicion de imagen de alta calidad, con capacidad any-to-any (entrada y salida en multiples modalidades, incluyendo texto e imagen). El checkpoint pesa 17.532.854.464 parametros reales segun los safetensors publicados, pese a la denominacion "8B" del identificador, que probablemente hace referencia a los parametros activos o al tronco del modelo.

El modelo resuelve el problema de la creacion visual unificada: generacion de imagen desde texto, edicion de imagen con instrucciones, generacion nativa en 4K, renderizado de texto e infografias, y control visual preciso mediante cajas delimitadoras y marcadores. Es relevante porque integra en un unico checkpoint tareas que tradicionalmente requieren modelos separados (difusion para generacion, modelos de edicion para inpainting, LLM para seguimiento de instrucciones), con licencia Apache 2.0 y pesos abiertos.

La version 1.5 mejora sobre la U1 original en calidad de composicion y color, legibilidad de texto chino e ingles, eficiencia en generacion 4K nativa, preservacion de identidad en edicion, seguimiento de instrucciones complejas y control regional. Existe una variante TailSteer que mejora la estabilidad en edicion multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NEO-unify (multimodal nativa unificada) |
| Parametros totales | 17.532.854.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura NEO-unify, descrita en el blog oficial de SenseNova. Se trata de un diseno multimodal nativo en el que las modalidades de texto e imagen comparten representacion interna, en lugar de acoplar un LLM con un modulo de difusion externo. La model card menciona mejoras especificas en las capas de patchify, la calidad y distribucion de los datos, la formulacion de tareas, la mejora de prompts y el pipeline de post-entrenamiento respecto a la version U1.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el post-entrenamiento fue reforzado, pero sin detallar el metodo. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. La etiqueta "MoT" del identificador sugiere Mixture of Transformers, aunque no se confirma en el texto disponible.

## Capacidades

- Generacion de imagen desde texto con mejor composicion, armonia cromatica, renderizado de materiales, iluminacion natural y detalle local.
- Generacion nativa en 4K con estructura global coherente y mayor eficiencia.
- Edicion de imagen con instrucciones: edicion local, edicion de texto, edicion multi-referencia, insercion y reemplazo de objetos, con preservacion de identidad del sujeto y del contenido no editado.
- Renderizado de texto en chino e ingles con jerarquia de informacion clara en posters, infografias y activos de marca.
- Seguimiento de instrucciones complejas: conteo de objetos, relaciones espaciales, layouts, estilos y multiples restricciones en una sola peticion.
- Control visual preciso mediante cajas delimitadoras, marcadores visuales y referencias de una o varias imagenes.
- Capacidad any-to-any: entrada y salida combinando texto e imagen.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de activos de marca: el modelo produce posters, infografias y piezas con texto legible en chino e ingles y jerarquia visual clara, adecuado para equipos de diseno que necesitan variaciones rapidas con control de layout.
- Edicion de producto en e-commerce: permite reemplazar fondos, insertar objetos y modificar materiales preservando la identidad del producto gracias a su capacidad de edicion multi-referencia y local.
- Creacion de material editorial en 4K: la generacion nativa en alta resolucion con estructura global coherente sirve para portadas, ilustraciones y material impreso sin reescalado posterior.
- Flujos creativos multi-turno: la variante TailSteer esta disenada para sesiones de edicion encadenadas (hasta diez turnos documentados) manteniendo la coherencia de la escena, util en preproduccion audiovisual y conceptualizacion.
- Control regional preciso: el uso de cajas delimitadoras y marcadores visuales permite indicar exactamente donde debe aparecer cada objeto, util en maquetacion automatizada y generacion de escenas con restricciones espaciales.
- Prototipado de interfaces y mockups: la generacion de texto legible y la capacidad de seguir layouts permite crear mockups de UI, wireframes visuales y presentaciones con contenido textual integrado.
- Generacion de material didactico e infografias: la mejora en renderizado de texto y jerarquia de informacion facilita la produccion de material explicativo bilingue ingles-chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la etiqueta eval-results y referencias a dos papers (arXiv:2605.12500 y arXiv:2609.11929), pero no se proporcionan tablas con metricas numericas (MMLU, HumanEval, GSM8K, FID, CLIPScore, etc.) en el material accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 17.532.854.464 parametros en precision completa (fp16/bf16) se requieren aproximadamente 35 GB solo para pesos, mas memoria para activaciones y buffers de imagen; en cuantizacion de 8 bits rondaria 18-20 GB y en 4 bits unos 10-12 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB o H100 para inferencia en precision completa y generacion 4K; A100 40 GB o L40S para fp16 con lote pequeno.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) con cuantizacion de 8 o 4 bits, aunque no hay confirmacion oficial ni recetas publicadas.
- Opciones de despliegue: la libreria indicada es transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al tratarse de un modelo multimodal con codigo personalizado (custom_code) es probable que requiera el repositorio oficial.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.5-8B-MoT | 17.532.854.464 | no disponible | Apache 2.0 | any-to-any (texto + imagen) | Hugging Face, ModelScope |
| SenseNova-U1.5-8B-MoT-TailSteer | no disponible | no disponible | Apache 2.0 (presumible) | any-to-any, edicion multi-turno mejorada | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes sobre modelos comparables de la misma categoria (multimodal unificado any-to-any con generacion y edicion de imagen) para establecer una comparativa con cifras verificables.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se documenta soporte de castellano ni de otras lenguas, lo que puede degradar el renderizado de texto en espanol.
- Riesgo de alucinacion visual: en generacion de infografias y texto denso pueden aparecer caracteres mal formados o datos inventados, especialmente fuera de los idiomas soportados.
- Deriva en edicion multi-turno: la model card de la variante TailSteer documenta que el modelo base acumula artefactos tras varios turnos de edicion (por ejemplo, grano sobre rostros y paredes en el turno 10), lo que desaconseja cadenas largas sin la variante mejorada.
- Sesgos conocidos: no se documentan en la informacion disponible; cabe esperar los sesgos presentes en los datos de entrenamiento, no detallados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se especifican terminos adicionales sobre los datos de entrenamiento ni sobre las imagenes generadas.
- Requiere codigo personalizado (custom_code) y no se documentan recetas para motores de inferencia estandar, lo que complica el despliegue en produccion.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su uso como LLM generalista.
- El tamano real de pesos (17.500 millones de parametros) contradice la denominacion "8B" del identificador; conviene verificar el consumo de memoria antes de planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT
- Variante TailSteer: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT-TailSteer
- Repositorio GitHub: https://github.com/OpenSenseNova/SenseNova-U1
- Blog de arquitectura NEO-unify: https://huggingface.co/blog/sensenova/neo-unify
- Coleccion SenseNova-U1.5 en Hugging Face: https://huggingface.co/collections/sensenova/sensenova-u15
- Modelo en ModelScope: https://modelscope.cn/models/SenseNova/SenseNova-U1.5-8B-MoT
- Demo: https://unify.light-ai.top/
- Paper 1: arXiv:2605.12500
- Paper 2: arXiv:2609.11929
- Licencia en el repositorio: https://github.com/OpenSenseNova/SenseNova-U1/blob/refs/heads/feat/u1.5/LICENSE
