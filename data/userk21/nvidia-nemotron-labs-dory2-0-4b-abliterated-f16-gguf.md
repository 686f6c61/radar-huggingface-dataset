# Userk21/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-F16.gguf

## Resumen

Dory 2.0 4B es una variante derivada de la familia Nemotron de NVIDIA, publicada en este repositorio como un GGUF cuantizado en F16 por el usuario Userk21. El nombre indica que se trata de una version "abliterated", es decir, con la direccion de rechazo (safety refusal) parcialmente suprimida del modelo base mediante tecnicas de edicion de pesos, lo que permite obtener respuestas sin las restricciones aprendidas por alineamiento. El modelo tiene aproximadamente 4.000 millones de parametros y se distribuye en formato GGUF, pensado para inferencia local con llama.cpp y herramientas compatibles.

La relevancia de este repositorio es acotada: se trata de una publicacion de la comunidad con cero descargas y cero marcas de "me gusta" en el momento de la consulta, sin model card descriptiva mas alla de la declaracion de licencia Apache 2.0. La informacion oficial sobre arquitectura, datos de entrenamiento y capacidades del modelo base no esta disponible en este repositorio, por lo que la ficha se limita a documentar lo verificable.

Se desconoce tambien el pipeline declarado, los idiomas soportados y cualquier resultado de evaluacion, por lo que las secciones tecnicas siguientes marcan estos datos como no disponibles en lugar de suponer atributos de la familia Nemotron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de la familia Nemotron de NVIDIA segun el nombre del repositorio) |
| Parametros totales | aproximadamente 4.000 millones (segun el identificador del modelo: "4B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF); no se listan otras variantes en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion publicada en el repositorio sobre la arquitectura interna del modelo base: no se especifica si emplea transformer denso, atencion con ventana deslizante, atencion lineal o algun esquema hibrido, ni el tipo de tokenizador. El identificador sugiere que desciende de un modelo Dory 2.0 de 4B asociado a NVIDIA Nemotron Labs, pero esta ficha no puede confirmar los detalles de esa arquitectura sin la model card del modelo original.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del corpus, uso de datos sinteticos, tecnicas de alineamiento como RLHF, DPO o instruccion supervisada. La variante "abliterated" implica una edicion posterior de pesos para reducir la direccion de rechazo, pero el repositorio no documenta que metodo se aplico (por ejemplo, ortogonalizacion o abliteration clasica con un vector calculado sobre datos maliciosos), ni que impacto tuvo sobre el rendimiento general. El GGUF en F16 se corresponde con los pesos en precision media, lo que facilita la conversion posterior a cuantizaciones menores (Q8_0, Q6_K, Q4_K_M, etc.) mediante `llama-quantize`.

## Capacidades

- Generacion de texto autoregresiva en punto flotante F16 mediante motores compatibles con GGUF.
- Razonamiento y comprension de instrucciones: presumiblemente al ser un modelo de la familia Nemotron, pero no esta verificado en el repositorio.
- Suprime parcialmente las respuestas de rechazo aprendidas en alineamiento, dado el sufijo "abliterated".
- Tool calling / function calling: no disponible en la informacion del repositorio.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Capacidades multimodales (vision, audio) o modo de pensamiento: no disponibles.

## Casos de uso

- Prototipado local de chatbots en GPU consumer: con unos 4B de parametros en F16 el modelo ocupa aproximadamente 8 GB, por lo que cabe en tarjetas de 12 GB o mas y permite experimentar con generacion de texto sin depender de la nube.
- Investigacion sobre seguridad de modelos: la variante abliterated sirve como caso de estudio para medir el impacto de la edicion de pesos sobre los rechazos y sobre la calidad general del modelo.
- Evaluacion de tecnicas de cuantizacion: el F16 GGUF es una referencia de alta precision para medir la degradacion al convertir a Q4_K_M, Q5_K_M o Q8_0 con llama.cpp.
- Generacion de texto creativo y redaccion libre en entornos personales, donde la ausencia de filtro de rechazo puede facilitar borradores que un modelo alineado bloquearia.
- Integracion en pipelines de prueba con motores GGUF (llama.cpp, Ollama, llamafile) para validar latencia y throughput en un hardware dado antes de desplegar modelos mayores.
- Base para fine-tuning o ediciones adicionales en proyectos de investigacion universitaria o aficionada, gracias a la licencia Apache 2.0 permisiva y a un tamano manejable en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 8,5-9 GB, considerando 4B de parametros a 2 bytes por peso mas overhead de contexto KV.
- VRAM estimada tras cuantizacion a Q4_K_M: alrededor de 2,5-3,5 GB; a Q8_0: en torno a 4,5-5 GB.
- GPU recomendadas para F16: RTX 4080/4090 (16-24 GB), A100 40/80 GB, L40S, H100; cabe con margen en cualquiera de ellas.
- Cabe en GPU consumer: si en tarjetas de 12 GB o superiores en F16 (RTX 3060 12 GB, RTX 4070, RTX 4080/4090); en 8 GB solo tras cuantizar a Q4/Q5/Q6.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, llamafile, KoboldCpp, LM Studio y cualquier runtime que soporte GGUF. vLLM o TGI requeririan conversion previa a safetensors con arquitectura compatible, lo cual no esta confirmado en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Dory 2.0 4B abliterated F16 (este) | ~4B | no disponible | Apache 2.0 | GGUF comunitario, 0 descargas | no disponible |
| Modelo base Dory 2.0 4B (NVIDIA Nemotron Labs) | ~4B | no disponible | no disponible en este repositorio | no confirmado | no disponible |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama Community License | Amplia en GGUF y safetensors | Publicado con benchmarks |
| Qwen2.5 3B Instruct | 3B | 32K | Apache 2.0 | Amplia en GGUF y safetensors | Publicado con benchmarks |

La comparativa con Llama 3.2 3B y Qwen2.5 3B se ofrece como referencia de categoria y no implica equivalencia funcional: este repositorio carece de evaluaciones que permitan afirmar si Dory 2.0 4B abliterated se aproxima a esos modelos en tareas estandar.

## Limitaciones y advertencias

- La abliteration elimina parcialmente los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido ofensivo, peligroso o ilegal; no es apto para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion propio de un modelo de 4B sin evaluaciones publicadas; no se ha documentado su comportamiento en tareas factuales.
- No hay datos sobre idiomas soportados; no se debe asumir un buen funcionamiento en castellano sin validacion previa.
- Repositorio con cero descargas y cero "me gusta": sin evidencia de uso ni verificacion por parte de la comunidad; se desconoce si los pesos coinciden con el modelo anunciado.
- No se especifica el pipeline ni la longitud de contexto, por lo que el comportamiento con prompts largos es impredecible.
- La licencia Apache 2.0 es permisiva para uso comercial, pero el derivado puede heredar restricciones del modelo base si este no es Apache 2.0; conviene verificar los terminos de NVIDIA Nemotron Labs antes de desplegarlo en produccion.
- El repositorio solo contiene F16 GGUF; en entornos con VRAM limitada sera necesario cuantizar, lo cual degrada la calidad y no esta evaluado aqui.
- No apto como sustituto directo del modelo base en sistemas con requisitos de seguridad o cumplimiento normativo estrictos (RGPD, normativa de contenidos, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/Userk21/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-F16.gguf
- Model card original de NVIDIA Nemotron Labs Dory 2.0 4B: no disponible en la informacion proporcionada.
- Paper tecnico: no disponible.
- Repositorio de codigo: no disponible.
- Demos: no disponibles.
