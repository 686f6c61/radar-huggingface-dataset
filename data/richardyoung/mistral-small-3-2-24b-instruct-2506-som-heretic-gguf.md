# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF del modelo Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic, una variante "abliterated" (tambien etiquetada como "heretic" y "uncensored") del Mistral Small 3.2 24B Instruct de Mistral AI, publicada por el usuario richardyoung. El modelo original es un transformer denso de 24B parametros con capacidad de vision y una ventana de contexto de 128.000 tokens; esta version ha sido modificada mediante tecnicas de abliteration para eliminar los mecanismos de rechazo, de ahi las etiquetas uncensored y heretic.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la familia Mistral Small 3.x, que es una de las opciones densas de 24B mas eficientes para despliegue en una sola GPU; por otro, advierte de que se trata de una modificacion no oficial con fines de investigacion, distribuida unicamente en formato GGUF para llama.cpp y Ollama, con acceso restringido (gated) y sin datos de benchmarks publicados en la informacion disponible.

El autor no proporciona model card detallada en la informacion disponible: los datos tecnicos que se recogen a continuacion provienen de las etiquetas del repositorio, del modelo base declarado y de las caracteristicas conocidas de la familia Mistral Small 3.x. Cualquier dato no confirmado se marca explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral Small 3.x), con vision; detalles exactos de capas y atencion no disponibles |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado del Mistral Small 3.2 base; no confirmado en esta cuantizacion) |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos no disponibles en la informacion proporcionada |
| Idiomas soportados | en (segun etiqueta del repo); el modelo base es multilingue, pero esta ficha solo declara ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); repo de 56,2 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Modelo base | richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic |
| Descargas / likes | 202 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Mistral Small 3.x: un transformer denso de aproximadamente 24.000 millones de parametros, disenado para inferencia de baja latencia en una sola GPU, con soporte de entrada de imagen (vision) y una ventana de contexto de 128.000 tokens. Sobre esa base, el autor ha aplicado un proceso de abliteration (eliminacion de direcciones de activacion asociadas al rechazo) que da lugar a la variante "heretic", y posteriormente ha generado cuantizaciones GGUF con imatrix, el metodo de cuantizacion con matriz de importancia de llama.cpp que reduce la perdida de calidad en bits bajos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en esta variante concreta. Tampoco se documenta el procedimiento exacto de abliteration (capas intervenidas, magnitud de la proyeccion, calibracion). El modelo base Mistral Small 3.2 Instruct si incorpora un post-entrenamiento orientado a instrucciones y function calling por parte de Mistral AI, pero las modificaciones posteriores del autor no estan descritas en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con el formato Mistral Instruct.
- Razonamiento y matematicas de nivel medio-alto, heredados del modelo base de 24B.
- Generacion de codigo y soporte de function calling / tool calling (capacidad del base; no verificada tras la modificacion).
- Capacidad de vision en el modelo base (Mistral Small 3.2 es multimodal); la preservacion de esta capacidad en la cuantizacion GGUF no esta confirmada en la informacion disponible.
- Multilingue en el modelo original; este repo declara solo ingles en sus etiquetas.
- Modo "uncensored": la abliteration elimina parte de los rechazos del modelo original, lo que cambia el perfil de respuesta en temas sensibles.
- No se documenta modo thinking explicito ni etiquetas think en este repositorio.

## Casos de uso

- Investigacion sobre abliteration y alineacion: permite estudiar como cambia el comportamiento del modelo al eliminar direcciones de rechazo, comparando respuestas con el Mistral Small 3.2 Instruct original en el mismo conjunto de prompts.
- Evaluacion de robustez y red teaming: util para medir la eficacia de filtros de seguridad externos, ya que el modelo genera contenido que el base rechazaria; debe desplegarse en entornos aislados.
- Despliegue local en una sola GPU consumer o workstation: al estar en GGUF, se puede ejecutar con llama.cpp u Ollama en equipos con 24-48 GB de VRAM segun cuantizacion, sin necesidad de infraestructura de datacenter.
- Generacion de texto creativo sin restricciones editoriales: escritura de ficcion, guiones o narrativa con temas adultos, donde los rechazos del modelo alineado resultan un obstaculo.
- Prototipado rapido de asistentes conversacionales: la ventana de 128.000 tokens del base permite mantener historiales largos en pruebas de concepto locales.
- Analisis de documentos extensos en local: si se confirma la ventana de contexto completa, se pueden procesar contratos o informes largos en un portatil con GPU dedicada, sin enviar datos a la nube.
- Fine-tuning ligero y experimentacion con LoRA sobre la base GGUF/transformers del autor, para adaptar el estilo de respuesta a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14-16 GB en cuantizacion Q4_K_M, 18-20 GB en Q5_K_M, 24-26 GB en Q8_0 y en torno a 48 GB en FP16 (pesos de 23,57B parametros).
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5, RTX 3090 (24 GB) para Q4, A6000 (48 GB) o A100 40/80 GB para Q8 o FP16; H100 para despliegues con alto throughput.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 Super (16 GB, solo cuantizaciones bajas tipo Q3/Q4 con contexto reducido) y en Mac con memoria unificada de 32 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta explicita del repo), y servidores compatibles con endpoints (etiqueta endpoints_compatible); vLLM y TGI requeririan los pesos en safetensors del modelo base, no incluidos aqui.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, un denso de 24B en Q4 en una RTX 4090 suele quedar en decenas de tokens por segundo, pero no hay medicion publicada para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Mistral Small 3.2 24B heretic GGUF) | 23,57B | 128k (heredado, no confirmado) | Si en el base, no confirmado | Apache 2.0 | GGUF | Abliterated, acceso gated, solo ingles declarado |
| Mistral Small 3.2 24B Instruct (oficial) | 23,57B | 128k | Si | Apache 2.0 | Safetensors, GGUF | Alineado, con rechazos, benchmarks publicados por Mistral |
| Mistral Small 3.1 24B Instruct | 23,57B | 128k | Si | Apache 2.0 | Safetensors, GGUF | Version anterior, sin algunas mejoras de 3.2 |
| Gemma 3 27B Instruct | 27B | 128k | Si | Gemma license | Safetensors, GGUF | Alternativa densa de tamano similar, licencia mas restrictiva |
| Qwen2.5 32B Instruct | 32,5B | 128k | No | Apache 2.0 | Safetensors, GGUF | Algo mas grande, sin vision |

Los datos de rendimiento comparado no estan disponibles para esta variante; las cifras oficiales del Mistral Small 3.2 Instruct no son extrapolables a una version abliterated y cuantizada.

## Limitaciones y advertencias

- La abliteration degrada la alineacion de seguridad: el modelo puede generar contenido que el original rechazaria, incluido material sensible, y no debe exponerse directamente a usuarios finales sin filtros externos.
- Riesgo de alucinacion inherente a los modelos de 24B, agravado por la cuantizacion y por la posible perdida de calidad tras la modificacion; no hay evaluaciones publicadas que lo cuantifiquen.
- Solo se declara ingles en las etiquetas del repositorio; el multilingue del base puede estar degradado o no garantizado.
- La capacidad de vision y la ventana completa de 128.000 tokens no estan confirmadas en esta cuantizacion GGUF.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion para uso en produccion y para la redistribucion.
- Aunque la licencia declarada es Apache 2.0, la modificacion no es oficial de Mistral AI; conviene revisar las condiciones del modelo base y del acceso gated antes de un uso comercial.
- No hay benchmarks, model card detallada ni garantias de soporte; es un artefacto de investigacion con 202 descargas y 0 likes, sin validacion comunitaria.
- El uso de contenido generado sin censura puede incumplir politicas de plataformas y legislacion aplicable; la responsabilidad recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic-GGUF
- Modelo base (variante heretic): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic
- Mistral Small 3.2 oficial (referencia de la familia): https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales especificos de esta cuantizacion.
