# WiTi4Bit/llama3-8b-cpt-sahabatai-v1-instruct-qnm

## Resumen

El modelo `WiTi4Bit/llama3-8b-cpt-sahabatai-v1-instruct-qnm` es una adaptacion del modelo Llama 3 de 8.000 millones de parametros, publicada por el usuario WiTi4Bit en Hugging Face. Por el nombre se deduce que se trata de un fine-tuning por continuacion de preentrenamiento (CPT) sobre la base Llama 3 8B, posteriormente ajustado para instrucciones y finalmente cuantizado (el sufijo "qnm" sugiere una cuantizacion de tipo QNN o similar, no confirmada). El nombre intermedio "sahabatai" apunta a un proyecto o conjunto de datos de origen no documentado en la model card.

La relevancia de esta publicacion es limitada en el momento de redactar esta ficha: el repositorio no incluye pipeline declarado, no especifica idiomas soportados y no aporta resultados de evaluacion. La model card se reduce a la linea de licencia `llama3`, sin descripcion tecnica, sin datos de entrenamiento ni instrucciones de uso. El tamano del repositorio (4,7 GB) es coherente con pesos cuantizados de un modelo de 8B, pero no permite determinar con certeza el esquema exacto de cuantizacion.

Se trata, por tanto, de un artefacto derivado de Llama 3 8B Instruct sobre el que no existe informacion publica verificable mas alla de su existencia, su licencia y su volumen. Cualquier evaluacion de capacidades debe hacerse por inferencia a partir del modelo base y no de los datos aportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3 8B; no confirmada en la model card) |
| Parametros totales | 8.000 millones (inferido del nombre; no confirmado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3 8B soporta 8.192 tokens, no confirmado para este fine-tuning) |
| Tipos de cuantizacion | no disponible (el sufijo "qnm" sugiere cuantizacion, esquema no especificado) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | no disponible (repo de 4,7 GB, compatible con pesos cuantizados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. Por el nombre del repositorio se infiere que parte de Llama 3 8B, un transformer decoder-only con atencion por grupos (GQA), RoPE y activacion SwiGLU, pero el autor no documenta ninguna modificacion estructural. El sufijo "cpt" sugiere una fase de continuacion de preentrenamiento sobre el checkpoint base antes del ajuste a instrucciones, practica habitual para adaptar modelos a dominios o idiomas concretos.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato objetivo es el tamano del repositorio (4,7 GB), que apunta a pesos cuantizados y no a los pesos completos en `safetensors` (que para un 8B rondarian los 16 GB en FP16).

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Llama 3 8B Instruct (no verificados en esta variante).
- Generacion de codigo y matematicas basicas, presumiblemente conservadas del ajuste instruct original.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido en local: al tratarse de un modelo de 8B cuantizado, puede ejecutarse en una GPU de consumo para experimentar con generacion de texto sin infraestructura dedicada.
- Experimentacion academica con fine-tuning CPT: sirve como punto de partida para estudiar el efecto de la continuacion de preentrenamiento sobre Llama 3 8B, aunque sin datos de entrenamiento publicados la reproducibilidad es nula.
- Generacion de texto en entornos con requisitos de licencia Llama 3: utilizable en productos que ya cumplan la Llama 3 Community License.
- Tareas de resumen y reescritura de documentos cortos: asumiendo un contexto de 8K tokens heredado del base, adecuado para articulos y correos.
- Asistente conversacional de baja latencia en hardware modesto: el tamano cuantizado permite respuestas interactivas en GPUs de 8-12 GB de VRAM.
- Evaluacion comparativa de variantes comunitarias de Llama 3: como muestra adicional en estudios sobre degradacion por cuantizacion y fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 y 6 GB en cuantizacion de 4 bits (estimacion a partir de 8B parametros y 4,7 GB de pesos); en FP16 requeriria unos 16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 para despliegue en produccion a gran escala.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 8 GB o mas de VRAM si la cuantizacion es de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI, siempre que el formato de pesos sea compatible (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WiTi4Bit/llama3-8b-cpt-sahabatai-v1-instruct-qnm | 8B (inferido) | no disponible | Llama 3 | Hugging Face, sin descargas ni likes |
| Meta-Llama-3-8B-Instruct | 8B | 8.192 tokens | Llama 3 | Hugging Face, ampliamente utilizado |
| Mistral-7B-Instruct-v0.2 | 7,3B | 32.768 tokens | Apache 2.0 | Hugging Face, muy extendido |
| Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens | Apache 2.0 | Hugging Face, con benchmarks publicos |

La comparativa se limita a parametros y licencia: no hay datos de rendimiento de esta variante que permitan una comparacion cuantitativa con los modelos citados.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe datos de entrenamiento, idiomas ni intencion del fine-tuning, lo que impide evaluar sesgos o calidad.
- Riesgo elevado de alucinacion no caracterizada, al no existir evaluaciones publicadas.
- Posible degradacion respecto al modelo base por la cuantizacion y por un CPT no documentado.
- Idiomas soportados desconocidos: no se puede garantizar un rendimiento aceptable en castellano.
- Restricciones de licencia: la Llama 3 Community License impone condiciones de uso comercial, obligaciones de atribucion y limites para empresas con mas de 700 millones de usuarios mensuales; debe revisarse antes de produccion.
- Cero traccion comunitaria (0 descargas, 0 likes): no hay evidencia de uso real ni de validacion por terceros.
- Formato de pesos no confirmado: puede requerir conversion antes de usarse con llama.cpp, vLLM u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/WiTi4Bit/llama3-8b-cpt-sahabatai-v1-instruct-qnm
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
