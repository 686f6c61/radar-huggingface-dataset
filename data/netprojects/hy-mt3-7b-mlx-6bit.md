# netprojects/Hy-MT3-7B-MLX-6bit

## Resumen
Hy-MT3-7B-MLX-6bit es la conversion a formato MLX, cuantizada a 6 bits (cuantizacion afina con grupo de 64), del modelo de traduccion multilingue tencent/Hy-MT3-7B. Lo publica NetProjects (Internet Projects Ltd), no afiliada a Tencent, y esta pensado para ejecutar el modelo en Apple Silicon mediante la libreria mlx-lm. El modelo base pertenece a la familia Hy-MT3 de Tencent, presentada el 24 de noviembre de 2026 en tres tamanos (1.8B, 7B y 30B-A3B); esta variante de 7B es el modelo denso de tamano medio, con 32 capas.

El proposito del modelo es la traduccion automatica entre aproximadamente 100 idiomas y dialectos, incluyendo los 33 idiomas de Hy-MT2, cinco lenguas minoritarias y dialectos chinos y 64 idiomas anadidos como griego, rumano, hungaro y las lenguas nordicas y balticas. El repo ocupa 6,1 GB y el pipeline declarado es translation. Su relevancia practica es que permite traduccion neuronal de 7B de parametros en Macs de 16 GB o mas, sin necesidad de GPU dedicada.

Segun la model card, el build de 6 bits reproduce el siguiente token mas probable del modelo bf16 en el 100,0% de las posiciones evaluadas y supera 10/10 en la prueba de humo de traduccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense), 32 capas |
| Parametros totales | no disponible (recuento sin verificar; el modelo base se denomina 7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la model card indica entradas de hasta unos 8K tokens y hasta 4.096 tokens nuevos) |
| Tipos de cuantizacion | 6 bits, cuantizacion afina (affine) con grupo de 64 |
| Idiomas soportados | aproximadamente 100 idiomas y dialectos, segun la model card del modelo base |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), biblioteca mlx-lm |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 32 capas, con arquitectura identificada en el repo como hunyuan_v1_dense. La conversion a MLX se realizo con mlx-lm (version 0.32.2 en las pruebas del autor de la conversion) a partir de la revision f83bea8 de tencent/Hy-MT3-7B, aplicando cuantizacion de 6 bits con grupo de 64 y generando un paquete de 6,1 GB. No se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO.

Tencent reporta frente a Hy-MT2 una reduccion del 43% en errores de traduccion, del 74% en omisiones o anadidos y del 40% en errores de seguimiento de instrucciones sobre datos del mundo real. La model card tambien describe plantillas de prompt para glosarios de terminologia, estilos obligatorios, preferencias personales, traduccion que preserva delimitadores y traduccion de datos estructurados (JSON, XML). El informe tecnico citado es arXiv 2611.27673.

## Capacidades
- Traduccion automatica multilingue entre aproximadamente 100 idiomas y dialectos, con soporte de griego, rumano, hungaro, lenguas nordicas y balticas, ademas de cinco lenguas minoritarias y dialectos chinos.
- Instrucciones de traduccion con requisitos de estilo, tono y preferencias del usuario.
- Traduccion guiada por glosarios de terminologia mediante plantillas del tipo "`term` translates to `translation`".
- Preservacion de delimitadores y traduccion de datos estructurados en JSON y XML.
- Generacion condicionada por plantilla de chat (apply_chat_template) y modo servidor compatible con OpenAI via mlx_lm.server.
- No se documentan capacidades de vision, audio, tool calling, razonamiento de multiples pasos ni modo de pensamiento en la informacion disponible.

## Casos de uso
- Traduccion de documentacion tecnica en el portatil de un desarrollador: con 6,1 GB de peso en memoria y prompts de hasta unos 8K tokens, se puede traducir documentacion o manuales completos por secciones en un Mac de 16 GB sin enviar datos a servicios externos.
- Localizacion de productos con glosario: la plantilla de terminologia permite fijar equivalencias obligatorias de marcas o terminos tecnicos, reduciendo inconsistencias entre lotes de cadenas traducidas.
- Traduccion de datos estructurados: la capacidad de preservar delimitadores y traducir JSON o XML permite localizar ficheros de recursos de interfaz manteniendo la validez del formato.
- Atencion al cliente multilingue con datos sensibles: el despliegue local via mlx_lm.server (API compatible con OpenAI) permite integrar traduccion en el backend de un chatbot sin salida de datos a terceros.
- Traduccion de contenidos a idiomas europeos menos cubiertos por modelos generalistas: los 64 idiomas anadidos (griego, rumano, hungaro, nordicos y balticos) convierten al modelo en opcion para traduccion entre pares de idiomas no ingles.
- Traduccion de correo y documentacion interna en entornos regulados: al ejecutarse en Apple Silicon con licencia Apache-2.0, es adecuado para organizaciones que exigen procesamiento on-device sin dependencia de nubes.
- Prototipado de pipelines de traduccion con la misma API de mlx-lm en Python, usando los ajustes recomendados de temperatura 0.7, top_p 0.6, top_k 20 y penalizacion de repeticion 1.05.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos aportados por la conversion son interno, respecto al modelo bf16:

| Build | Tamano | Coincidencia de siguiente token con bf16 | Prueba de humo de traduccion | Memoria de Mac sugerida |
|---|---|---|---|---|
| 6-bit (este build) | 6,1 GB | 100,0% | 10/10 | 16 GB+ |
| 8-bit | 8,0 GB | 99,5% | 10/10 | 16 GB+ |
| 4-bit | 4,2 GB | 97,7% | 10/10 | 16 GB+ |

Las pruebas se realizaron en un MacBook Pro M5 Max de 128 GB el 24 de noviembre de 2026 con mlx-lm 0.32.2; la coincidencia se evaluo en modo greedy sobre 217 posiciones generadas con 10 prompts a traves de griego, chino, japones, aleman, frances, espanol, arabe, ruso y desde griego y chino a ingles.

## Requisitos de hardware
- Memoria unificada: 16 GB o mas en Mac para este build, segun el autor de la conversion (el tamano de descarga es como maximo aproximadamente el 60% de la memoria).
- Mac de 8 GB: usar Hy-MT3-1.8B-MLX-8bit (1,9 GB) o 1.8B 4-bit (1,0 GB); el 7B 4-bit (4,2 GB) tambien cabe segun la tabla del autor.
- Mac de 32 GB o mas: el autor recomienda el 30B-A3B 4-bit (16,9 GB); 48 GB para el 30B-A3B 6-bit (24,4 GB) y 64 GB o mas para el 30B-A3B 8-bit (32,0 GB).
- Despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.server` para servidor compatible con OpenAI). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversion MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Documentos largos requieren mas memoria que la prueba de humo; el autor indica que la memoria sugerida cubre el pico visto en las pruebas mas 2 GB.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Hy-MT3-7B-MLX-6bit | 7B (sin verificar) | no disponible | 100,0% de coincidencia con bf16; 10/10 en prueba de humo | Apache-2.0 | MLX, Apple Silicon |
| netprojects/Hy-MT3-7B-MLX-8bit | 7B | no disponible | 99,5% de coincidencia con bf16; 8,0 GB | Apache-2.0 | MLX, Apple Silicon |
| netprojects/Hy-MT3-7B-MLX-4bit | 7B | no disponible | 97,7% de coincidencia con bf16; 4,2 GB | Apache-2.0 | MLX, Apple Silicon |
| tencent/Hy-MT3-7B (bf16) | 7B | no disponible | referencia de la familia; reporta 43% menos errores de traduccion que Hy-MT2 | Apache-2.0 | pesos bf16 originales |

No se dispone en la informacion de comparativas con modelos de traduccion de terceros ni de resultados de benchmarks publicos.

## Limitaciones y advertencias
- Sesgos conocidos: no hay informacion sobre sesgos en la documentacion disponible; al tratarse de un modelo de traduccion multilingue, los sesgos del corpus del modelo base son posibles.
- Riesgo de alucinacion: la model card advierte de errores de seguimiento de instrucciones (Tencent reporta una reduccion del 40% frente a Hy-MT2), por lo que conviene validar salidas en produccion; los prompts de ejemplo piden explicitamente no anadir explicaciones.
- Limites de contexto: entradas de hasta unos 8K tokens y hasta 4.096 tokens nuevos; documentos largos requieren mas memoria y pueden superar ese limite.
- Cuantizacion: la coincidencia de siguiente token con bf16 es del 100,0% en las 217 posiciones evaluadas, pero la evaluacion es acotada; en textos fuera de esos dominios puede haber desviaciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la conversion debe conservar el LICENSE.txt de Tencent y el archivo NOTICE que describe la conversion.
- Plataforma: el formato MLX solo es utilizable en Apple Silicon con mlx-lm; no es portable a CUDA ni a otros entornos de inferencia sin reconvertir.
- Alcance de tareas: el modelo esta especializado en traduccion; no se documentan capacidades de razonamiento general, agentes o tool calling.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Informe tecnico (referencia arXiv citada en la model card): arXiv 2611.27673
- Variante 8 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Variante 4 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Variantes 1.8B: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit y https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Variantes 30B-A3B: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit y https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Catalogo del autor de la conversion: https://huggingface.co/netprojects
- Sitio del autor de la conversion: https://netprojects.com
