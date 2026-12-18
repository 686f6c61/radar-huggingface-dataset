# RikkaBotan/NexteraBERTv2-JaEn-base-toxicity-gguf

## Resumen

NexteraBERTv2-JaEn-base-toxicity-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-base-toxicity, un encoder de la familia NexteraBERTv2 afinado para clasificacion de texto (secuencia) con foco en toxicidad, en japones e ingles. Lo publica el investigador independiente RikkaBotan y esta pensado para tareas de moderacion de contenido y clasificacion binaria o multietiqueta de toxicidad en entornos bilingues ja/en.

El repositorio ofrece seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con la herramienta NexteraBERTv2.cpp. Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. Es relevante porque permite ejecutar el modelo con un footprint de memoria muy reducido (112,4 MiB en Q4_K_M) manteniendo una concordancia del 100% con el modelo fp32 en las pruebas publicadas.

Una advertencia importante: estos GGUF no son compatibles con llama.cpp pese a usar su contenedor y sus formatos de cuantizacion, ya que llama.cpp no conoce esta arquitectura. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos al modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (familia NexteraBERTv2) |
| Parametros totales | No disponible (el peso F32 ocupa 633,5 MiB, lo que sugiere del orden de ~150-170M parametros, dato no confirmado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), autocontenido con tokenizador y cabeza |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline `text-classification`). La model card del repositorio cuantizado no detalla la arquitectura interna (numero de capas, dimensiones de atencion, atencion lineal o estandar) ni el proceso de entrenamiento, por lo que esos datos no estan disponibles en la informacion proporcionada. Tampoco se especifica el dataset de afinado, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un encoder de clasificacion, lo habitual es un ajuste supervisado sobre datos etiquetados de toxicidad, pero esto no se confirma en la documentacion.

La innovacion tecnica destacable del repositorio es el pipeline de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones K-type requieren filas con un numero de pesos multiplo de 256, aplicando la regla de llama.cpp para el resto. Las pruebas publicadas contra el modelo fp32 sobre 500 ejemplos de validacion muestran una concordancia del 100,00% en todas las variantes y una similitud coseno de 1,0000 (0,9999 en Q4_K_M).

## Capacidades

- Clasificacion de texto (secuencia) para deteccion de toxicidad en japones e ingles.
- Clasificacion de pares de frases: el ejemplo de uso del tokenizador acepta dos oraciones (o una sola), lo que sugiere soporte para tareas de similitud o clasificacion de pares, aunque la model card no lo detalla.
- Salida de logits de clasificacion directamente desde la cabeza incluida en el GGUF.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a ja y en.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de comentarios en plataformas bilingues ja/en: el modelo clasifica cada texto y devuelve logits de toxicidad que se umbralizan para filtrar o marcar contenido antes de publicarse.
- Filtrado previo en pipelines de datos de entrenamiento: al ejecutarse con 112,4 MiB en Q4_K_M, puede procesar grandes volumenes de texto para eliminar muestras toxicas antes de entrenar otros modelos.
- Moderacion en foros y comunidades de videojuegos con publico japones: la combinacion ja/en cubre el caso frecuente de mensajes mezclados en ambos idiomas.
- Sistemas de alerta temprana en chat en vivo: la inferencia de un encoder pequeno permite clasificar mensajes con baja latencia en entornos con recursos limitados.
- Clasificacion por lotes en CPU: al no requerir GPU y caber en memoria modesta, es adecuado para tareas offline de auditoria de contenido historico.
- Componente de un pipeline de safety en aplicaciones LLM: se usa como filtro de entrada o salida para detectar toxicidad antes o despues de un modelo generativo.
- Investigacion academica sobre toxicidad cross-lingue ja/en: sirve como baseline cuantizado reproducible con licencia MIT.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo fp32 (500 ejemplos de validacion):

| Variante | Concordancia con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 1,0000 |
| Q5_K_M | 100,00 | 1,0000 |
| Q4_K_M | 100,00 | 0,9999 |

No se han publicado resultados de benchmarks de clasificacion (F1, precision, recall, AUC) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32) solo para los pesos; hay que sumar el overhead de PyTorch y del proceso de desquantizacion.
- Cabe en cualquier GPU consumer, incluidas integradas y GPUs de gama baja (GTX 1650, RTX 3050, etc.), y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con >=1 GB de VRAM es suficiente. En servidores, A100/H100 no aportan ventaja significativa dado el tamano.
- Opciones de despliegue: no es compatible con llama.cpp, llama-server, llama-embedding, Ollama, vLLM ni TGI. La unica via documentada es el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que carga el GGUF y desquantiza a PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-toxicity-gguf | No disponible (~150-170M estimado por tamano F32) | No disponible | MIT | GGUF | Clasificacion de toxicidad ja/en, cuantizado |
| NexteraBERTv2-JaEn-base-toxicity (base) | No disponible | No disponible | MIT | PyTorch/safetensors (no confirmado) | Version sin cuantizar del mismo modelo |
| Modelos BERT multilingues de toxicidad (p. ej. variantes de multilingual BERT afinadas) | ~110-180M | 512 tokens tipico | Variable | PyTorch/ONNX | No disponibles datos concretos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es compatible con llama.cpp ni con las herramientas estandar del ecosistema GGUF (Ollama, llama-server, vLLM, TGI); requiere el script especifico de NexteraBERTv2.cpp.
- Solo cubre japones e ingles; el rendimiento en otros idiomas no esta documentado.
- La model card no detalla el dataset de entrenamiento ni las metricas de clasificacion, por lo que no se puede evaluar el riesgo de sesgos ni la tasa de falsos positivos/negativos en produccion.
- Al ser un clasificador de toxicidad, hereda los sesgos tipicos de este tipo de modelos (sobre-marcado de ciertos registros linguisticos, variacion entre idiomas); no hay informacion publicada sobre auditorias de sesgo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos o sarcasticos.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base y los datos de entrenamiento podrian tener condiciones adicionales no documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento real.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-toxicity-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-toxicity
- Repositorio de la herramienta de cuantizacion e inferencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
