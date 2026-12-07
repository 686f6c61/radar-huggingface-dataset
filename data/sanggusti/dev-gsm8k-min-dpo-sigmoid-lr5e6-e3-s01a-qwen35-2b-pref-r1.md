# sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

El modelo `sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de aproximadamente 1.880 millones de parametros (1,88 B) publicado por el usuario sanggusti en Hugging Face. Por el nombre del identificador y las etiquetas del repositorio (`trl`, `dpo`, `qwen3_5_text`), se trata de un ajuste fino mediante DPO (Direct Preference Optimization) sobre una base de la familia Qwen 3.5 de 2 B, orientado a tareas de razonamiento matematico (la cadena `gsm8k` en el nombre sugiere entrenamiento o evaluacion sobre el dataset GSM8K) y con una variante de perdida sigmoidea y una tasa de aprendizaje de 5e-6 durante tres epocas.

El interes practico de esta ficha es limitado pero informativo: se trata de un experimento de investigacion mas que de un modelo listo para produccion. La model card es la plantilla autogenerada por Hugging Face y no aporta informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia. El repositorio acumula cero descargas y cero likes en el momento de la consulta, lo que confirma su caracter de checkpoint de trabajo personal.

A pesar de la escasez de documentacion, el modelo resulta relevante como ejemplo de pipeline de alineamiento con TRL sobre modelos pequenos (2 B), una tendencia creciente para abaratar el ajuste fino por preferencias en hardware de consumo. No obstante, cualquier uso en produccion requeriria una evaluacion independiente y la verificacion de la licencia heredada de la base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer decoder-only de la familia Qwen 3.5, segun el tag `qwen3_5_text` del repositorio. El nombre del checkpoint indica un ajuste fino con DPO usando una variante de perdida sigmoidea (sigmoig), tasa de aprendizaje 5e-6, tres epocas y un dataset derivado de GSM8K (probablemente pares de preferencia construidos a partir de soluciones correctas e incorrectas a problemas de aritmetica de primaria). El prefijo `pref-r1` podria referirse a un formato de preferencias inspirado en el estilo de razonamiento de DeepSeek-R1, aunque esto no se confirma en la documentacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de preferencias, el uso de RLHF adicional, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card no incluye hiperparametros, curvas de perdida ni detalles del proceso de alineamiento mas alla de lo deducible del identificador. Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, presumiblemente reforzado mediante DPO.
- Generacion de cadenas de razonamiento paso a paso, si el dataset de preferencias sigue el formato de estilo R1.
- Soporte de tool calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion academica con DPO: el checkpoint sirve como referencia para reproducir o comparar variantes de perdida (sigmoidea frente a estandar) en modelos de 2 B, dentro de un entorno de investigacion controlado.
- Evaluacion de alineamiento en modelos pequenos: util para medir como afecta el DPO a la precision aritmetica en GSM8K frente al modelo base Qwen 3.5 2 B, con el objetivo de detectar regresiones.
- Generacion de soluciones matematicas paso a paso en entornos educativos de bajo coste: el modelo, al tener 1,88 B de parametros, puede desplegarse en una GPU de consumo y servir como tutor de aritmetica basica, siempre con validacion humana.
- Prototipado de pipelines TRL: sirve como ejemplo de configuracion de entrenamiento DPO (learning rate 5e-6, tres epocas) para equipos que quieran replicar el flujo con sus propios datasets de preferencias.
- Base para ajustes posteriores: al ser un checkpoint intermedio, puede emplearse como punto de partida para un segundo ciclo de DPO o SFT sobre dominios especificos, dado su bajo coste computacional.
- Pruebas de regresion en infraestructura de inferencia: su tamano reducido permite validar despliegues con vLLM, TGI o llama.cpp antes de escalar a modelos mayores de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 5-7 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): alrededor de 1,1-1,3 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para bf16; RTX 4090 o A100/H100 para lotes grandes o contextos largos.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB o mas segun cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1 | 1,88 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen 3.5 2 B (base) | ~2 B | no disponible en esta ficha | segun licencia Qwen | Hugging Face |
| Gemma 2 2 B | 2,6 B | 8.192 tokens | Gemma Terms | Hugging Face |
| Llama 3.2 1 B | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos de 1-3 B) es dificil porque no se dispone de datos de rendimiento del checkpoint. Frente a Gemma 2 2 B y Llama 3.2 1 B, este modelo parte de una base Qwen 3.5 y anade un ajuste DPO especifico para GSM8K, pero carece de documentacion publica que permita verificar mejoras medibles.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada por Hugging Face y no documenta sesgos, riesgos ni limitaciones.
- Riesgo elevado de alucinacion en matematicas fuera del dominio GSM8K, al no haber evaluacion publicada.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; debe verificarse la licencia heredada de Qwen 3.5.
- No se documentan los idiomas soportados; se desconoce el comportamiento fuera del ingles.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones con documentos largos.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente.
- Checkpoint de investigacion sin garantias de estabilidad; no recomendado para produccion sin evaluacion propia.
- El nombre del modelo sugiere un entrenamiento muy especifico (GSM8K, perdida sigmoidea, tres epocas), por lo que el rendimiento en tareas generales puede haberse degradado respecto a la base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- Paper de DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
