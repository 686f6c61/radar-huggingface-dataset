# neodium02/fdm27b-archive-envsft

## Resumen

`neodium02/fdm27b-archive-envsft` es un checkpoint de un modelo de lenguaje de gran tamano alojado en Hugging Face por el usuario `neodium02`. El identificador sugiere un modelo de aproximadamente 27.000 millones de parametros (27B) afinado mediante aprendizaje supervisado (SFT) sobre un conjunto de datos o entorno denominado "env", y archivado bajo la etiqueta "archive". El repositorio ocupa 107,6 GB en formato safetensors, lo que es coherente con un modelo denso de ~27B en precision de 16 bits (unos 54 GB de pesos) junto con posibles checkpoints adicionales o estados de optimizador.

La relevancia de esta ficha es limitada: se trata de un repositorio con 0 descargas y 0 "likes", acceso restringido (gated) y sin model card publica con detalles de arquitectura, entrenamiento o evaluacion. La informacion disponible procede exclusivamente de los metadatos de Hugging Face, por lo que la mayoria de especificaciones tecnicas deben marcarse como no disponibles.

A efectos practicos, este modelo no debe considerarse para uso en produccion sin una evaluacion propia: no hay benchmarks publicados, no se declaran idiomas soportados y la licencia es "other" con acceso condicionado, lo que anade incertidumbre juridica y operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer denso de ~27B, sin confirmar) |
| Parametros totales | no disponible (inferido ~27B por el identificador "27b") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones declaradas) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 107,6 GB |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en los metadatos disponibles. El sufijo "envsft" del identificador sugiere un ajuste supervisado (SFT) sobre datos de entorno o de interaccion con entornos, pero no hay model card que confirme la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF, DPO u otras.

El tamano del repositorio (107,6 GB) es aproximadamente el doble de lo esperado para pesos de 27B en bf16/fp16 (~54 GB), lo que podria indicar la presencia de multiples checkpoints, pesos en fp32 o artefactos adicionales de entrenamiento; no es posible determinarlo sin inspeccionar el repositorio, al que el acceso esta restringido.

## Capacidades

- Generacion de texto: capacidad esperada en un modelo de ~27B, pero no verificada ni documentada.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo de razonamiento con etiquetas think, vision, audio): no disponible.

## Casos de uso

- Evaluacion interna de checkpoints archivados: el repositorio puede servir como referencia para comparar el efecto de un SFT sobre entornos frente a un modelo base, siempre que se obtenga acceso y se documente la receta de entrenamiento.
- Experimentacion en investigacion sobre agentes: si el SFT se hizo sobre datos de entorno, podria emplearse para estudiar comportamiento en tareas interactivas, aunque sin benchmarks publicados el resultado seria meramente exploratorio.
- Reproduccion de experimentos: util si el autor publica la receta asociada; en caso contrario, el valor de reproduccion es bajo.
- Fine-tuning posterior: los pesos safetensors pueden servir como punto de partida para ajustes adicionales, sujeto a los terminos de la licencia "other".
- Analisis de artefactos de entrenamiento: el tamano del repositorio permite estudiar que se almacena en checkpoints de este tipo (pesos, estados de optimizador, etc.).
- Uso docente o de auditoria: como ejemplo de repositorio gated con licencia no estandar y ausencia de documentacion, para ilustrar buenas y malas practicas de publicacion de modelos.

No se recomienda ningun caso de uso en produccion con la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de ~27B en bf16, se necesitarian del orden de 54-60 GB de VRAM solo para pesos, mas memoria para KV cache; en cuantizacion de 8 bits, unos 27-30 GB; en 4 bits, unos 14-16 GB. Estas cifras son estimaciones basadas en el tamano inferido y no en datos del repositorio.
- GPU recomendadas: no disponible. Por tamano, un modelo de ~27B en bf16 requeriria GPUs de 80 GB (A100, H100) o configuraciones multi-GPU; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB.
- Cabe en consumer GPU: posible solo con cuantizacion agresiva (4 bits), aunque no se publican pesos cuantizados en el repositorio.
- Opciones de despliegue: no disponible. Al publicarse solo en safetensors, seria necesario convertirlo a GGUF para llama.cpp/Ollama o cargarlo con vLLM/TGI si la arquitectura es compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No hay informacion suficiente sobre el modelo (arquitectura, contexto, licencia efectiva, rendimiento) para establecer una comparativa rigurosa con alternativas de ~27B como Gemma 2 27B, Qwen2.5 32B o Mistral Small 24B. Cualquier comparacion seria especulativa.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan arquitectura, datos de entrenamiento, idiomas ni evaluaciones.
- Licencia "other" con acceso restringido (gated): es imprescindible revisar los terminos antes de cualquier uso, especialmente comercial; la licencia podria prohibir el uso comercial o imponer condiciones adicionales.
- Riesgo de alucinacion: desconocido, al no existir evaluaciones publicadas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Repositorio con 0 descargas y 0 "likes": no hay evidencia de uso ni de validacion por parte de la comunidad.
- El tamano del repositorio (107,6 GB) sugiere artefactos extra; conviene inspeccionar el contenido antes de descargar.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en hardware consumer.
- Fecha de creacion en 2026: verificar la procedencia y la integridad de los pesos antes de cualquier uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neodium02/fdm27b-archive-envsft
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados en la informacion disponible.
