# SC117/Qwen3.8-27B-Uncensored-FIT-GGUF

## Resumen

Qwen3.8-27B-Uncensored-FIT-GGUF es una coleccion de catorce cuantizaciones GGUF del modelo Qwen3.8-27B-Uncensored, publicado por el usuario SC117 sobre el modelo base `orcarouter/Qwen3.8-27B-Uncensored`. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos cuantizados para inferencia local con llama.cpp y derivados. El modelo subyacente tiene 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y esta etiquetado como variante "uncensored", es decir, con las capas de rechazo y alineamiento relajadas respecto al modelo original de la familia Qwen.

El valor diferencial del repositorio no esta en el modelo, sino en el metodo de cuantizacion: FIT-GGUF, una herramienta de codigo abierto que planifica la asignacion de precision a nivel de tensor de forma determinista. En lugar de elegir entre presets cerrados (Q4_K_M, Q5_K_M, etc.), FIT-GGUF parte del preset mas grande que cabe en el presupuesto de bytes solicitado y reparte el margen restante en mejoras de precision sobre tensores concretos. El resultado son catorce ficheros entre 7 y 13,5 GiB, cada uno con un tamano predicho y verificado.

Es relevante ahora porque permite desplegar un modelo de casi 27B en GPUs de consumo con un control fino del compromiso tamano/calidad, y porque la licencia Apache-2.0 del repositorio facilita su uso comercial. La model card indica que la cabeza MTP (multi-token prediction) fue eliminada de los ficheros, lo que simplifica el grafo de inferencia en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.8); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 14 niveles GGUF continuos entre 7 y 13,5 GiB, generados con FIT-GGUF sobre presets de llama.cpp; incluye imatrix |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.8 y su naturaleza decoder-only con 26,9B parametros. No se especifican numero de capas, dimensiones ocultas, tipo de atencion ni si emplea atencion lineal o hibrida. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de alineamiento (RLHF, DPO) del modelo original.

Lo que si esta documentado es el proceso de cuantizacion. FIT-GGUF opera como una capa de planificacion determinista sobre los presets de llama.cpp: calcula el tamano exacto de cada tensor, selecciona el preset base inferior al presupuesto de bytes y asigna el margen sobrante a tensores seleccionados con mayor precision. La model card indica verificacion "zero-byte" (cada fichero coincide con su tamano predicho), medicion de divergencia KL y de coincidencia same-top frente al modelo de referencia, y el uso de una matriz de importancia (imatrix) para guiar la cuantizacion. Se elimina la cabeza MTP de los ficheros publicados.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Generacion de texto en ingles y chino, los dos unicos idiomas declarados.
- Variante "uncensored": menor tasa de rechazos ante peticiones que el modelo alineado rechazaria; no implica capacidades adicionales de razonamiento.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo detras de APIs compatibles con OpenAI mediante llama.cpp o servidores derivados.
- Inferencia con llama.cpp y ecosistema GGUF (Ollama, LM Studio, llama-cpp-python).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: los niveles de 7 a 9 GiB permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM, utiles para prototipado sin coste de API.
- Generacion creativa sin filtros editoriales: la variante uncensored resulta adecuada para ficcion, guiones y ejercicios de escritura donde los rechazos del modelo alineado interrumpen el flujo.
- Procesamiento de texto bilingue ingles-chino: traduccion, resumen y reescritura en pares en-zh, aprovechando que son los idiomas declarados.
- Servicio de chat autoalojado: con la etiqueta `endpoints_compatible` puede exponerse tras una API compatible con OpenAI y sustituir llamadas a proveedores externos en entornos con requisitos de soberania del dato.
- Experimentacion en investigacion sobre cuantizacion: los catorce niveles con mediciones KL y same-top permiten estudiar la degradacion de calidad frente al tamano del fichero con puntos de medida reales.
- Fine-tuning ligero y evaluacion comparativa: el modelo base en safetensors sirve como referencia para comparar la salida cuantizada con la original en tareas concretas.
- Generacion de documentacion tecnica y borradores de codigo en ingles: uso generalista de asistencia textual donde no se requiere tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones internas de divergencia KL y coincidencia same-top por nivel de cuantizacion, pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: entre 7 y 13,5 GiB solo para los pesos, segun el nivel elegido; anadir entre 1 y 3 GiB para cache KV y contexto, dependiendo de la longitud de contexto configurada (no documentada).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super y RTX 4090 para los niveles altos; A100 o H100 si se busca throughput alto con contexto largo o varias instancias.
- Cabe en GPU de consumo: si, en todos los niveles; los ficheros de 7-9 GiB entran en GPUs de 8-12 GB con contexto moderado, y los de 12-13,5 GiB requieren 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI que acepten GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del nivel de cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-FIT-GGUF (este) | 26,9B | No disponible | Apache-2.0 | GGUF (14 niveles) | Cuantizacion con control de tamano y medicion KL |
| orcarouter/Qwen3.8-27B-Uncensored | 26,9B | No disponible | No disponible en la informacion | Safetensors | Modelo base sin cuantizar del que deriva este repositorio |
| Otros GGUF de la familia Qwen 27B | ~27B | No disponible | Variable | GGUF (presets fijos) | Sin niveles continuos ni verificacion de tamano documentada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" reduce los rechazos por alineamiento: puede producir contenido inapropiado, ofensivo o factualmente incorrecto sin aviso, y no es apta para productos dirigidos al publico general sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 27B sin datos de benchmarks publicados que permitan acotarlo.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de trabajo con contextos largos.
- La licencia Apache-2.0 se aplica al repositorio de cuantizacion; conviene verificar la licencia del modelo base `orcarouter/Qwen3.8-27B-Uncensored` antes de un uso comercial, ya que no consta en la informacion proporcionada.
- La cuantizacion introduce degradacion respecto al modelo en safetensors; los niveles bajos (7-8 GiB) son los mas expuestos, aunque la model card reporta mediciones KL y same-top por nivel.
- La eliminacion de la cabeza MTP impide usar decodificacion especulativa basada en multi-token prediction con estos ficheros.
- El autor del repositorio (SC117) es un publicador independiente, no el desarrollador original del modelo; no hay garantias de soporte ni de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/Qwen3.8-27B-Uncensored-FIT-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Herramienta FIT-GGUF: https://github.com/Scorp1o117/FIT-GGUF
- README en chino: https://huggingface.co/SC117/Qwen3.8-27B-Uncensored-FIT-GGUF/blob/main/README.zh-CN.md
