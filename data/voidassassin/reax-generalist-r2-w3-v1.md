# voidassassin/reax-generalist-r2-w3-v1

## Resumen

Reax-generalist-r2-w3-v1 es un modelo de lenguaje publicado por el usuario voidassassin en Hugging Face bajo licencia Apache 2.0. Se distribuye en formato safetensors con un total de 31.273.088.876 parametros (aproximadamente 31,3 mil millones), lo que lo situa en la categoria de modelos de gran tamano (~30B) aptos para tareas de razonamiento general, generacion de codigo y conversacion compleja. La etiqueta `gemma4` sugiere que se trata de un fine-tune o derivado de la familia Gemma de Google, si bien esta afiliacion no esta confirmada por documentacion oficial del autor.

El repositorio tiene un tamano de 62,6 GB, coherente con pesos en precision bf16/fp16 para 31,3B de parametros (unos 62,5 GB teoricos). El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. El modelo no cuenta con descargas ni likes en el momento de redactar esta ficha, y no se ha publicado informacion sobre pipeline, idiomas soportados, datos de entrenamiento ni benchmarks.

La relevancia de esta ficha es limitada por la ausencia de documentacion tecnica oficial: se trata de un checkpoint sin model card detallada, por lo que muchos campos deben marcarse como "no disponible". Se recomienda precaucion antes de usarlo en produccion hasta validar su comportamiento y procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `gemma4` sugiere familia Gemma; sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo mas alla de la etiqueta `gemma4`, que apunta a un transformer decoder-only derivado de la familia Gemma de Google. El numero de parametros (31,3B) es compatible con un transformer denso de gran tamano, aunque no se confirma si emplea attention lineal, decodificacion especulativa u otras innovaciones. Tampoco se detalla si es un modelo base o un instruct/chat fine-tuneado.

No hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo, matematicas o multilingue), ni sobre procesos de alineacion como RLHF, DPO o SFT. La ausencia de model card impide verificar la procedencia de los pesos, el proceso de destilacion o fine-tuning y cualquier tecnica de optimizacion aplicada. Toda afirmacion sobre el entrenamiento debe considerarse no verificada.

## Capacidades

- Generacion de texto: no confirmada documentalmente, pero esperable en un modelo de 31,3B.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

Dada la falta de documentacion y de benchmarks, los casos de uso son hipoteticos y deben validarse experimentalmente antes de adoptarlos:

- Experimentacion e investigacion: utilizar el checkpoint como base para fine-tuning supervisado en dominios concretos, aprovechando su tamano (~31B) y licencia Apache 2.0 permisiva.
- Evaluacion comparativa interna: incluirlo como referencia en pruebas A/B frente a otros modelos de ~30B para medir calidad en tareas propias de la organizacion.
- Generacion de texto asistida en entornos controlados: prototipos de resumen o redaccion donde se pueda revisar la salida manualmente y con contexto de longitud moderada.
- Destilacion hacia modelos mas pequenos: emplear sus salidas como datos sinteticos para entrenar modelos de 7B-13B en tareas especificas.
- Pruebas de infraestructura de despliegue: validar pipelines con vLLM o TGI a escala ~30B antes de comprometerse con modelos mas documentados.
- Investigacion sobre alineacion y sesgos: analizar el comportamiento de un checkpoint sin model card para estudiar riesgos de modelos opacos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~62,5 GB solo para pesos, mas overhead de KV cache; se recomienda un minimo de 80 GB.
- VRAM estimada en cuantizacion 8 bits: ~31-35 GB (no hay GGUF oficial; requeriria cuantizar manualmente).
- VRAM estimada en cuantizacion 4 bits: ~16-20 GB (cuantizacion no publicada; habria que generarla con llama.cpp o GPTQ/AWQ).
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer, configuraciones multi-GPU (2x RTX 4090 24 GB con tensor parallelism) o una RTX 4090 solo con cuantizacion 4 bits agresiva.
- Cabe en consumer GPU: solo con cuantizacion 4 bits y posiblemente con offloading; no en bf16.
- Opciones de despliegue: vLLM, TGI, TensorRT-LLM (previo conversion), llama.cpp/Ollama (requiere generar GGUF). No hay artefactos oficiales de despliegue.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks publicos |
|---|---|---|---|---|---|
| reax-generalist-r2-w3-v1 | ~31,3B | No disponible | Apache 2.0 | Gated en HF | No |
| Gemma 2 27B (Google) | 27B | 8K | Gemma Terms | Abierto en HF | Si |
| Qwen2.5 32B (Alibaba) | 32,5B | 128K | Apache 2.0 | Abierto en HF | Si |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | Abierto en HF | Si |

La comparativa es orientativa: los tres modelos de referencia cuentan con model cards, benchmarks publicados y ecosistema de cuantizaciones, mientras que reax-generalist-r2-w3-v1 carece de todos ellos.

## Limitaciones y advertencias

- Ausencia total de model card: no se puede verificar arquitectura, datos de entrenamiento ni proceso de alineacion.
- Riesgo elevado de alucinacion no cuantificado: sin benchmarks ni evaluaciones publicadas.
- Sesgos desconocidos: al no documentarse el corpus, no es posible estimar sesgos de genero, raza, idioma o dominio.
- Idiomas no declarados: no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; revisar los terminos antes de uso comercial.
- Licencia Apache 2.0 declarada, pero la procedencia de los pesos (posible derivado de Gemma) podria implicar obligaciones adicionales de los terminos originales de Google; conviene verificar antes de un uso comercial.
- Sin cuantizaciones oficiales ni integracion en frameworks: el coste de despliegue recae en el usuario.
- Cero adopcion (0 descargas, 0 likes): sin senales de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/voidassassin/reax-generalist-r2-w3-v1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
