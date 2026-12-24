# richardyoung/Qwen2.5-32B-Instruct-SOM-heretic-GGUF

## Resumen

`richardyoung/Qwen2.5-32B-Instruct-SOM-heretic-GGUF` es una cuantizacion en formato GGUF del modelo derivado `Qwen2.5-32B-Instruct-SOM-heretic`, una variante del Qwen2.5-32B-Instruct de Alibaba sometida a una modificacion de tipo "abliterated" (eliminacion de las direcciones de rechazo mediante tecnicas de abliteracion/heretic) y a un ajuste adicional que el autor identifica como SOM. El modelo se publica como repositorio GGUF orientado a su uso en llama.cpp y Ollama, con cuantizaciones generadas mediante imatrix (matriz de importancia) para preservar la precision en los rangos bajos de bits.

Con 32.763.876.352 parametros en el modelo base y un repositorio de 95,7 GB, se trata de un modelo de gran tamano dentro de la familia Qwen2.5, pensado para investigadores que necesitan evaluar el efecto de la abliteracion sobre la capacidad de rechazo y el rendimiento general del modelo sin depender de infraestructura propietaria. La licencia declarada es Apache-2.0 y el acceso al repositorio esta restringido (gated).

Su relevancia actual reside en dos factores: por un lado, la tecnica de abliteracion permite eliminar capas de rechazo sin reentrenar el modelo, lo que interesa a quienes investigan alineamiento y seguridad en modelos abiertos; por otro, el formato GGUF con cuantizaciones imatrix facilita desplegar un modelo de 32B en hardware de consumo con cadenas de calidad razonables. El repositorio indica un articulo asociado (arXiv 2611.17846) sobre el metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen2.5-32B-Instruct); sin confirmacion de arquitectura modificada por SOM |
| Parametros totales | 32.763.876.352 (aproximadamente 32,8 mil millones) |
| Parametros activos | No disponible (no es un modelo MoE; la familia Qwen2.5-32B es densa) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-32B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix; niveles concretos no disponibles |
| Idiomas soportados | Ingles (`en`); el modelo base Qwen2.5 soporta varios idiomas, pero esta variante declara solo ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (orientado a llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B-Instruct: un transformer decoder-only denso de 32,8 mil millones de parametros, con tokenizacion BPE y atencion por grupos de consultas (GQA). Sobre esta base, el autor ha aplicado una modificacion de tipo abliterated/uncensored, que consiste en identificar y eliminar (o proyectar fuera) las direcciones latentes responsables de la conducta de rechazo. La variante anadida "SOM" no se describe en la informacion disponible, por lo que no es posible detallar en que consiste el ajuste adicional ni si supone un fine-tune, un merging de modelos o una modificacion de pesos.

Los datos de entrenamiento del modelo base (Qwen2.5-32B-Instruct) incluyen un corpus masivo de preentrenamiento y fases de ajuste supervisado y preferencia (RLHF/DPO), pero la ficha del repositorio no proporciona cifras de tokens, composicion del dataset ni detalles del proceso de abliteracion mas alla de las etiquetas declaradas. La cuantizacion GGUF se ha realizado con imatrix, tecnica que estima la importancia de cada matriz de pesos para asignar mas bits a los canales mas sensibles y mantener la perplejidad en cuantizaciones de 2 a 4 bits.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento de multiples pasos y resolucion de problemas tecnicos, heredado de la familia Qwen2.5-Instruct.
- Generacion y revision de codigo, con soporte de lenguajes de programacion habituales (capacidad del modelo base, no verificada en esta variante).
- Capacidad reducida o eliminada de rechazo ante peticiones sensibles, segun la naturaleza abliterated del modelo.
- Formato de chat compatible con plantillas Qwen2.5 (ChatML) en llama.cpp y Ollama.
- Capacidades multilingues limitadas segun el metadato `en`: el modelo declarado trabaja en ingles.
- Sin soporte de vision ni audio confirmado (el modelo base Qwen2.5-32B-Instruct es solo texto).
- Soporte de tool calling: no disponible en la informacion de la ficha.

## Casos de uso

- Investigacion sobre abliteracion y alineamiento: el modelo permite comparar la conducta de rechazo del Qwen2.5-32B-Instruct original con la de la variante heretic en un mismo conjunto de prompts, lo que sirve para medir el coste de la abliteracion en rendimiento y seguridad.
- Evaluacion de cuantizaciones imatrix: al ofrecer GGUF con importancia calculada, el modelo es adecuado para medir la perdida de perplejidad y de precision en tareas de razonamiento al bajar de bits.
- Generacion de codigo en pipelines locales: el formato GGUF se integra en llama.cpp y Ollama, lo que permite ejecutar generacion de codigo en maquinas sin GPU de centro de datos para prototipos y revision de parches.
- Aplicaciones de redaccion tecnica en ingles: el modelo puede redactar documentacion, resumenes y descripciones de cambios en inglés con el formato de chat Qwen2.5.
- Experimentos de seguridad adversaria: al no rechazar peticiones, puede utilizarse en entornos controlados para estudiar prompts de jailbreak y diseñar contramedidas.
- Analisis de datos y generacion de consultas SQL en ingles, integrado en herramientas internas que consuman la API de Ollama.
- Destilacion y evaluacion comparativa de modelos: el modelo sirve como referencia de la familia Qwen2.5-32B para comparar contra variantes mas pequeñas o cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; por tamano y formato GGUF, un modelo de 32,8 mil millones de parametros en cuantizacion Q4_K_M ocupa aproximadamente 19-20 GB y en Q5_K_M en torno a 23 GB; en Q8_0 ronda los 34-35 GB.
- GPU recomendadas: no disponibles en la ficha; para inferencia completa en F16 se necesitan varias GPU de 24 GB o una A100/H100 de 80 GB; con cuantizacion Q4 puede executarse en una RTX 4090 (24 GB) o en una unica GPU de 24 GB.
- Cabe en consumer GPU: si, en configuraciones de 24 GB con cuantizaciones Q4 o Q5; en tarjetas de 12-16 GB solo con cuantizaciones bajas y offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (Los tags del repo incluyen `ollama`, `llama.cpp`). No consta compatibilidad con vLLM/TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles. Como referencia de orden, un modelo de 32B en Q4 en una RTX 4090 suele quedar por debajo de 10 tokens/s, pero no hay datos medidos en la informacion proporcionada.
- Repositorio de 95,7 GB: conviene espacio en disco para descargar el conjunto de cuantizaciones del repo, aunque solo se descargan los ficheros seleccionados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-32B-Instruct-SOM-heretic-GGUF | 32,8B | No disponible | GGUF (imatrix) | Apache-2.0 | Variante abliterated, acceso restringido, solo ingles declarado |
| Qwen/Qwen2.5-32B-Instruct | 32,8B | No disponible en esta ficha (modelo base estandar) | Safetensors | Apache-2.0 | Modelo original alineado, multilingue, con rechazo |
| Qwen2.5-Coder-32B-Instruct | 32,8B | No disponible | Safetensors / GGUF | Apache-2.0 | Orientado a codigo, con alineamiento estandar |
| richardyoung/Qwen2.5-32B-Instruct-SOM-heretic | 32,8B | No disponible | Safetensors (segun base_model) | Apache-2.0 | Version sin cuantizar del mismo modelo |

La comparativa se limita a la familia Qwen2.5-32B; las cifras de contexto y benchmarks de los modelos alternativos no se han dado en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado la conducta de rechazo, por lo que puede generar contenido sensible, peligroso o incorrecto sin advertencias. No es recomendable para aplicaciones de cara al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion: inherente a los modelos de 32B; la abliteracion puede aumentar la propension a responder con seguridad a peticiones en las que el modelo base preferiria abstenerse.
- Sesgos: heredados del modelo base Qwen2.5 y no evaluados en esta variante; la informacion disponible no documenta evaluaciones de sesgo.
- Idioma: el metadato declara solo ingles; el rendimiento en castellano no esta verificado y puede degradarse frente al modelo base.
- Licencia: Apache-2.0 declarada, pero el repositorio tiene acceso restringido (gated) y requiere aceptar condiciones; conviene revisar si la aceptacion impone restricciones adicionales sobre el uso comercial.
- Producion: el TAG "research" y la ausencia de benchmarks y de datos sobre la naturaleza del ajuste SOM hacen aconsejable tratarlo como modelo experimental y no como base para sistemas criticos sin evaluacion previa.
- Soporte: el repo no documenta tool calling, contexto extendido ni cuantizaciones concretas; verificar las etiquetas en el archivo de configuracion de Ollama antes de usarlo en produccion.
- Datos de rendimiento: no hay metricas publicadas de latencia o throughput, y el repo no incluye informacion de contexto; los requisitos de VRAM son estimaciones basadas en el tamano de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-SOM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-SOM-heretic
- Articulo asociado (segun tag del repositorio): arxiv:2611.17846 (enlace no disponible en la informacion proporcionada)
