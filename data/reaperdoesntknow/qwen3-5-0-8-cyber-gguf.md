# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen

Qwen3.5-0.8-Cyber-GGUF es una publicacion de cuantizaciones en formato GGUF del modelo Qwen/Qwen3.5-0.8B, alojada por el usuario reaperdoesntknow dentro de su coleccion CIx de modelos de ciberseguridad. El repositorio no entrena un modelo nuevo: empaqueta el modelo base de Qwen en una escalera de niveles de cuantizacion pensada para inferencia local con llama.cpp y Ollama en entornos con recursos limitados.

El modelo base tiene 752.393.024 parametros de pesos completos segun los metadatos del Hub y esta orientado a generacion de texto conversacional en el borde (edge). La etiqueta "Cyber" es el nombre de la variante del repositorio, no una capacidad verificada: la propia model card advierte de que no se documentan ni el dataset de ajuste fino ni resultados de evaluacion.

Su relevancia practica es doble: por un lado ofrece una version de 529 MB (Q4_K_M) y otra de 484 MB (Q2_K_L) que caben en memoria de CPU y permiten prototipado reproductible; por otro, incluye un proyector multimodal BF16 (mmproj) que sugiere soporte de vision en la configuracion, aunque el autor no confirma que la ruta multimodal haya sido validada de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family Qwen3.5; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 752.393.024 (pesos completos, metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L, mas proyector BF16-mmproj |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con Unsloth / llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene pesos cuantizados de un transformer de la familia Qwen3.5 con 752 millones de parametros. El modelo base es Qwen/Qwen3.5-0.8B. La model card no detalla la arquitectura interna del backbone (numero de capas, dimensiones, atencion), ni el numero de tokens de entrenamiento, ni si hubo ajuste con RLHF o DPO.

El proceso de publicacion consiste en conversion y cuantizacion mediante tooling de Unsloth / llama.cpp. Se ofrecen seis artefactos: BF16 (1,52 GB) como referencia de maxima fidelidad, Q8_0 (812 MB), Q6_K (630 MB), Q4_K_M (529 MB, recomendado por el autor como punto de partida), Q2_K_L (484 MB, de minima huella) y un proyector BF16-mmproj (207 MB) para vision. La propia model card aclara que no documenta el dataset de ajuste fino ni la receta de entrenamiento, por lo que no hay evidencia publicada sobre un entrenamiento especifico de ciberseguridad.

## Capacidades

- Generacion de texto conversacional en ingles según la model card ("conversational").
- Inferencia local en llama.cpp y Ollama.
- Posible soporte multimodal: el repositorio incluye un proyector BF16-mmproj y la configuracion incluye componentes de vision, pero el autor advierte de que la ruta de extremo a extremo no esta validada.
- Compatible con endpoints (tag "endpoints_compatible").
- Capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematicas o codigo: no documentadas en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Prototipado en CPU: con Q4_K_M (529 MB) o Q2_K_L (484 MB) el modelo puede ejecutarse en portatiles o servidores sin GPU para pruebas de generacion de texto.
- Comparacion reproductible de cuantizaciones: la escalera BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L permite medir la degradacion de calidad frente a la huella de memoria en una misma arquitectura.
- Inferencia en el borde (edge): para entornos con menos de 1 GB de RAM disponible, encaja en dispositivos empotrados o aplicaciones de escritorio locales.
- Integracion via Ollama: usando `ollama run hf.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF:Q4_K_M` se puede servir un endpoint local para asistentes de desarrollo en local.
- Experimentacion con vision: cargando el proyector BF16-mmproj en llama.cpp, se puede probar la ruta multimodal para tareas de descripcion o analisis de imagenes, siempre que se valide previamente la compatibilidad de entrada.
- Nodos de bajo coste en pipelines de texto: por su tamano minimo puede actuar como filtro o generador de borradores en pipelines que luego escalan a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun el artefacto: BF16 ~1,52 GB de pesos, Q8_0 ~812 MB, Q6_K ~630 MB, Q4_K_M ~529 MB, Q2_K_L ~484 MB; a esos valores hay que anadir la memoria de contexto y de work buffers (el repositorio completo ocupa 4,4 GB).
- Con Q4_K_M o Q2_K_L cabe en CPU sin GPU dedicada.
- GPU de consumo: cabe en GPUs de cualquier generacion con al menos 1 GB de memoria libre (por ejemplo GTX 1050/1650, RTX 3050 o superiores); no se dispone de datos especificos de latencia por modelo de GPU.
- Despliegue: llama.cpp (por ejemplo `llama-cli -hf reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF:Q4_K_M --jinja`) y Ollama. vLLM y TGI no estan mencionados en la informacion disponible para este repo GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8-Cyber-GGUF | 752.393.024 | no disponible | GGUF (BF16 a Q2_K_L) | Apache-2.0 | Cuantizaciones de Qwen/Qwen3.5-0.8B por reaperdoesntknow |
| Qwen/Qwen3.5-0.8B | 752.393.024 (mismo base) | no disponible | Sarfensors/original del autor del base | Apache-2.0 | Modelo base sobre el que se construye este repo |
| Otros modelos del ecosistema Qwen3.5 cuantizados | no disponible | no disponible | GGUF | Apache-2.0 | No se dispone de datos comparativos en la informacion |
| Alternativas de ~1B parametros | no disponible | no disponible | GGUF | no disponible | No se dispone de comparativa concreta en la informacion |

## Limitaciones y advertencias

- La etiqueta "Cyber" no esta respaldada por benchmarks ni por dataset publicado: no debe interpretarse como una capacidad de ciberseguridad verificada.
- No se ha documentado el dataset ni la receta de entrenamiento; no hay garantia de que el modelo base haya sido ajustado.
- No se publican benchmarks: cualquier comparativa de calidad frente a otros modelos carece de respaldo.
- La ruta multimodal debe verificarse en local; la mera presencia del proyector BF16-mmproj no implica que el pipeline funcione de extremo a extremo.
- La cuantizacion reduce la memoria a costa de cambiar la calidad de salida; Q2_K_L, en particular, es el nivel de mayor perdida.
- Las salidas pueden ser incorrectas, incompletas, sesgadas o inseguras, segun advierte el propio autor.
- No se ha documentado el soporte de idiomas; se desconoce si el modelo funciona correctamente en castellano.
- No usar el modelo como fuente autoritativa para decisiones de seguridad, legales, medicas u operativas.
- La licencia Apache-2.0 no impone restricciones de uso comercial, pero la ausencia de evaluacion y de documentacion de datos aumenta el riesgo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
