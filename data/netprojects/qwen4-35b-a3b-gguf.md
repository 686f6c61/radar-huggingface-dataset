# netprojects/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la distribucion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por NetProjects el 5 de diciembre de 2026 para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, con capacidad multimodal de entrada de imagen y texto. Los pesos completos del repo suman 56.376.690.560 parametros en los metadatos del Hub.

NetProjects construye cada tensor con su propio tipo de cuantizacion: mas bits en las capas sensibles y menos en las que no lo son, aplicando el layout dinamico de Unsloth sobre su propio BF16 e importance matrix. La familia incluye cuantizaciones desde 2 bits (27,1-28,0 GB) hasta Q8_0 (60,0 GB), con receta propietaria LayerFit en las variantes Q2_K_XL y Q3_K_XL, que ajusta las escalas de bloque contra las salidas del modelo original. El repo acumula 37.967 descargas y el modelo base se distribuye bajo licencia Apache 2.0.

La relevancia practica reside en que permite ejecutar un modelo MoE multimodal de 35B en GPU de consumo, y en que el build Q6_K_XL obtuvo la mejor fidelidad de su clase en QuantMark (97,33%), con Q8_0 en 97,58%. El 8 de diciembre de 2026 se actualizaron los ficheros con los pesos MTP (multi-token prediction) que Qwen publico el 7 de diciembre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun etiqueta del repo; incluye atencion lineal, expertos compartidos y hyper-connections (mencionado en la model card) |
| Parametros totales | 56.376.690.560 en los metadatos del Hub; el nombre comercial indica 35B |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa -c 32768 |
| Tipos de cuantizacion | IQ2_M, LayerFit-Q2_K_XL, IQ3_XXS, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL (recomendado), Q5_K_XL, Q6_K_XL, Q8_0 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj-Qwen4-35B-A3B-BF16.gguf (0,9 GB) en BF16 |

Tamano de cada fichero y fidelidad medida (KLD frente a Q8_0, 16 x 512 tokens; mismo top token en porcentaje):

| Fichero | Tamano | KLD | Mismo top token |
|---|---|---|---|
| IQ2_M | 27,1 GB | 0,0964 | 87,5% |
| LayerFit-Q2_K_XL | 28,0 GB | 0,0778 | 88,1% |
| IQ3_XXS | 28,7 GB | 0,0673 | 89,1% |
| LayerFit-Q3_K_XL | 30,9 GB | 0,0482 | 90,6% |
| Q4_K_M | 37,7 GB | 0,0275 | 93,6% |
| Q4_K_XL | 38,8 GB | 0,0236 | 93,8% |
| Q5_K_XL | 41,9 GB | 0,0183 | 94,8% |
| Q6_K_XL | 44,5 GB | 0,0157 | 95,4% |
| Q8_0 | 60,0 GB | 0,0124 | 95,4% |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card cita explicitamente atencion estandar, atencion lineal, experto compartido y hyper-connections, lo que apunta a un diseno hibrido con mezcla de mecanismos de atencion. Los ficheros incorporan los pesos MTP (multi-token prediction) que Qwen publico el 7 de diciembre de 2026, lo que habilita decodificacion especulativa en llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Sobre el proceso de cuantizacion: NetProjects convirtio los safetensors oficiales a GGUF en BF16 con el conversor de llama.cpp, calculo una importance matrix propia sobre texto general de calibracion (300 x 512 tokens) y aplico el layout por tensor de Unsloth (leido de las cabeceras de sus ficheros) sobre su propio BF16 e imatrix con llama.cpp estandar. En IQ2_M, LayerFit-Q2_K_XL y LayerFit-Q3_K_XL los pesos por los que pasa cada token (atencion, atencion lineal, experto compartido y hyper-connections) se mantienen en Q8_0. En los dos builds LayerFit, las escalas de bloque de esos pesos y de la capa de salida se ajustan contra las salidas del modelo original tras la cuantizacion.

La model card incluye comparativas de KLD: en IQ2_M, frente al build estandar IQ2_M (0,3892), baja un 75%; en LayerFit-Q2_K_XL, frente a Q2_K (1,1871), baja un 93%; en LayerFit-Q3_K_XL, frente a Q3_K_M (0,7454), baja un 94%; en Q4_K_XL, frente a Q4_K_M (0,0581), baja un 59%.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-Qwen4-35B-A3B-BF16.gguf, compatible con todos los ficheros de la familia.
- Descripcion de imagenes verificada en el test de subida de cada fichero.
- Tool calling y function calling: cada build paso un test de llamada a herramienta con llama-server antes de publicarse.
- Procesamiento de contexto largo: el ejemplo de la model card usa 32.768 tokens de ventana.
- Decodificacion especulativa con pesos MTP.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno que incluyan capturas o fotos del producto (por ejemplo, un formulario de error o una etiqueta), gracias al proyector de vision y a una ventana de 32.768 tokens. Con Q4_K_XL en 38,8 GB, cabe en una GPU de 48 GB.
- Agentes con llamada a herramientas: el soporte de tool calling verificado permite integrar el modelo como planificador de agentes que seleccionan funciones en multi-step reasoning, usando el build Q5_K_XL o Q6_K_XL para minimizar deriva en el formato de la llamada.
- Generacion de codigo en produccion: al pasar un test de tool call y trabajar bajo llama-server con plantilla --jinja, puede servir como endpoint de completado de codigo o revisor de parches en pipelines de CI/CD.
- Despliegue en estacion de trabajo con GPU de 24 GB: con IQ2_M (27,1 GB) o LayerFit-Q2_K_XL (28,0 GB) y offload parcial a CPU o memoria unificada, se puede ejecutar el modelo en equipos de consumo para prototipado y tareas de evaluacion.
- Procesado documental con imagenes: analisis de capturas, diagramas o paginas escaneadas usando el proyector BF16 de 0,9 GB junto con el modelo cuantizado y decodificacion especulativa MTP para acelerar respuestas largas.
- Servidor QA interno autoalojado: con licencia Apache 2.0, se puede desplegar en infraestructura propia como asistente de recuperacion aumentada (RAG) sobre documentacion tecnica, con Q4_K_M (37,7 GB, KLD 0,0275) como compromiso entre calidad y memoria.
- Investigacion sobre cuantizacion: el repositorio publica KLD, coincidencia de top token y comparativa frente a builds estandar, lo que permite usarlo como caso de estudio reproducible para evaluar tecnicas de cuantizacion por tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion frente a Q8_0 (KLD y coincidencia de top token), recogidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM estimada: entre 27,1 GB (IQ2_M) y 60,0 GB (Q8_0) solo para pesos; el build recomendado Q4_K_XL ocupa 38,8 GB y Q4_K_M 37,7 GB.
- Campo de atencion (KV cache) no cuantizado: no disponible en la informacion proporcionada; para ventanas de 32.768 tokens conviene reservar varios GB adicionales segun el backend.
- GPU recomendadas: A100 80 GB, H100 o cualquier GPU de 48 GB (L40S, RTX A6000 48 GB) para Q6_K_XL y Q8_0. Una RTX 4090 de 24 GB no puede alojar los pesos completos de ningun fichero (el minimo es 27,1 GB), por lo que requiere offload parcial a CPU o memoria unificada; los ficheros LayerFit-Q2_K_XL e IQ2_M estan pensados para esa clase de configuracion.
- Proyector multimodal: 0,9 GB adicionales de VRAM en BF16 para entrada de imagen.
- Opciones de despliegue: llama.cpp (probado con el build b12974, llama-server con --jinja -ngl 99 -c 32768), Ollama, LM Studio u otros frontales basados en llama.cpp que consuman GGUF. El modelo es compatible con endpoints. Para Apple Silicon el autor ofrece builds MLX de 2,5 a 8 bits en repositorios separados.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con pesos MTP deberia reducir el coste por token frente a decodificacion autoregresiva estandar, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-GGUF (este repo) | 35B totales / 3B activos | No disponible (ejemplo con 32.768) | KLD 0,0157 en Q6_K_XL (97,33% de fidelidad QuantMark); KLD 0,0124 en Q8_0 (97,58%) | Apache 2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | No disponible | No disponible en la informacion proporcionada | Apache 2.0 (mismo modelo base) | GGUF en Hugging Face; su layout dinamico es la referencia usada por NetProjects |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX (2,5 a 8 bits) | 35B / 3B activos | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | MLX en Hugging Face; exclusivo para Apple Silicon |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B activos | No disponible | Referencia BF16 sin cuantizar | Apache 2.0 | Safetensors en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo no documenta evaluaciones de sesgo en este repositorio.
- Riesgo de alucinacion: no hay evaluaciones publicadas en la informacion proporcionada; en las cuantizaciones de 2 y 3 bits el KLD asciende a 0,0778-0,0964, con coincidencia de top token del 87,5-89,1%, por lo que el riesgo de deriva frente al modelo original es mayor en esos builds.
- Idiomas: no disponible; la model card no detalla cobertura linguistica, por lo que conviene validar el castellano antes de produccion.
- Licencia: Apache 2.0, permisiva para uso comercial; el fichero LICENSE del repo rige el mismo termino que el modelo original. El modelo base es de Qwen (equipo de Alibaba) y la cuantizacion de NetProjects, sin afiliacion con Alibaba; LayerFit es marca registrada de NetProjects.
- Fichero Q6_K_XL en 44,5 GB y Q8_0 en 60,0 GB exigen GPU de 48 GB o superior o descarga a memoria unificada/CPU; el repo completo pesa 397,6 GB, por lo que descargar todo no es practico.
- Los tests de subida cubren solo una respuesta de texto, una llamada a herramienta y una descripcion de imagen; no se documentan pruebas con ventanas de contexto maximales ni con cuantizacion del KV cache.
- Las versiones previas de Q2_K_XL y Q3_K_XL estan en la rama older-files y difieren de las actuales; fijar siempre el fichero concreto por nombre.
- La informacion de parametros activos (3B) y arquitectura MoE proviene de la nomenclatura y las etiquetas del repo, no de una ficha tecnica detallada del modelo base en esta fuente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base con los pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Builds GGUF de Unsloth (layout dinamico de referencia): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Metodologia LayerFit: https://github.com/internet-projects/layerfit
- Evaluacion QuantMark del modelo: https://kindlingai.github.io/quantmark/models/qwen4/
- Builds MLX LayerFit para Apple Silicon: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit (2,5 bits), https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Proyector multimodal: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Rama de ficheros anteriores: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF/tree/older-files
- Sitio del autor: https://netprojects.com
