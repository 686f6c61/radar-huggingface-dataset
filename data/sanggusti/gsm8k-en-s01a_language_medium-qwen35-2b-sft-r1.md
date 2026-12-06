# sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1` es un ajuste fino supervisado (SFT) publicado por el usuario sanggusti sobre una base Qwen 3.5 de aproximadamente 2B parametros (1.881.825.088 parametros reales segun safetensors), orientado a la resolucion de problemas matematicos de tipo GSM8K en ingles. El nombre del repositorio sugiere un experimento de investigacion sobre el efecto del idioma del razonamiento (language_medium) en el entrenamiento, con la variante "r1" haciendo referencia probable a un formato de razonamiento estilo DeepSeek-R1.

El modelo se distribuye en formato safetensors con la libreria transformers y la arquitectura declarada `qwen3_5_text`, lo que indica que se trata de un modelo de texto puro (sin torre de vision) derivado de la familia Qwen 3.5. El entrenamiento se realizo con TRL (SFTTrainer), segun los tags del repositorio, y el modelo esta marcado como conversational y compatible con endpoints de inferencia.

La relevancia de esta ficha es limitada pero concreta: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, cuya model card es la plantilla autogenerada de Hugging Face sin informacion sustantiva. No hay datos publicados sobre dataset de entrenamiento, hiperparametros, licencia ni evaluacion, por lo que cualquier uso en produccion debe considerarse experimental y bajo propia responsabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen 3.5 (tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible (entrenamiento aparentemente en ingles por el prefijo `gsm8k-en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,7 GB |
| Libreria | transformers |
| Metodo de ajuste | SFT (TRL) |
| Fecha de creacion | 2026-12-06 |
| Fecha de actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen 3.5 en su variante de texto (`qwen3_5_text`), un transformer decoder-only con atencion causal estandar. El checkpoint tiene 1,88B parametros, lo que encaja con la variante pequena de la familia. No se dispone de informacion sobre el numero de capas, dimension oculta, cabezas de atencion ni sobre el uso de mecanismos como atencion lineal, decodificacion especulativa o capas hibridas SSM en esta variante concreta.

El entrenamiento se realizo mediante SFT con la libreria TRL. Por el nombre del repositorio (`gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1`) se infiere que el dataset de ajuste es GSM8K en ingles, con una configuracion experimental etiquetada como `s01a` y `language_medium`, y que el formato de salida sigue el estilo de razonamiento de DeepSeek-R1 (etiquetas think). No hay informacion publicada sobre numero de tokens de entrenamiento, composicion del dataset, hiperparametros (learning rate, batch size, epochs), ni sobre si se aplico RLHF o DPO posterior. Tampoco se documenta el modelo base exacto del que parte el ajuste.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matematico de nivel escolar, orientado especificamente a problemas tipo GSM8K.
- Razonamiento multi-paso con formato de cadena de pensamiento (etiquetas think, segun el sufijo `r1` del nombre).
- Generacion de texto autoregresiva estandar via transformers.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible; el entrenamiento parece limitado a ingles.
- Vision o audio: no, es un modelo de texto (`qwen3_5_text`).

## Casos de uso

- Evaluacion academica de metodos de SFT: el checkpoint sirve como referencia para comparar el efecto del idioma del razonamiento en el ajuste de modelos pequenos sobre GSM8K, dentro de un pipeline de investigacion reproducible con TRL.
- Prototipado de tutoria matematica en ingles: para generar explicaciones paso a paso de problemas aritmeticos de primaria y secundaria, con la salvedad de que no hay evaluacion publicada de su calidad.
- Baseline en experimentos de razonamiento: util como punto de partida (modelo de ~2B ajustado con SFT) frente al que comparar tecnicas como DPO, RLVR o destilacion de cadenas de pensamiento.
- Generacion de datos sinteticos de razonamiento matematico: el modelo puede producir trazas de solucion en formato think que luego se filtran y se usan para entrenar modelos mayores o para aumentar datasets de GSM8K.
- Pruebas de infraestructura de inferencia: con 1,88B parametros y pesos safetensors de 7,7 GB, es adecuado para validar despliegues con vLLM o TGI en una sola GPU consumer antes de escalar a modelos mayores.
- Analisis de robustez en dominios acotados: estudiar como un modelo pequeno ajustado en un unico dataset se degrada fuera de distribucion (problemas no matematicos, otros idiomas), como caso de estudio de sobreajuste a tarea.
- Fine-tuning posterior: al ser un checkpoint SFT abierto en formato transformers, se puede continuar el entrenamiento con LoRA o QLoRA para adaptarlo a otros dominios numericos (contabilidad, fisica basica) sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y el repositorio no referencia ningun leaderboard ni metrica de exactitud sobre GSM8K test.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 4 GB solo para pesos (1,88B x 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 5 y 8 GB para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 2 GB para pesos; en 4 bits (si se generan pesos GGUF/AWQ a partir del safetensors), alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4); A100 o H100 no son necesarias para inferencia individual, aunque pueden usarse para servir en lote.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para servido con batching, llama.cpp/Ollama solo si se convierten previamente los pesos a GGUF (no hay GGUF publicado en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gsm8k-en-s01a...qwen35-2b-sft-r1) | 1,88B | no disponible | SFT sobre GSM8K en ingles | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 4K (32K con YaRN) | Modelo matematico especializado de Alibaba | Apache 2.0 | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32K (131K con config) | Destilacion de razonamiento R1 sobre Qwen2.5 | MIT | Hugging Face, muy popular |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Instruct generalista | Apache 2.0 | Hugging Face |

La comparativa es orientativa: este checkpoint no publica metricas, por lo que no se puede afirmar superioridad ni equivalencia frente a los modelos de referencia de su misma categoria. La principal diferencia practica es la ausencia de licencia declarada y de evaluacion, frente a alternativas con licencias permisivas y benchmarks publicos.

## Limitaciones y advertencias

- Model card autogenerada sin informacion: no hay datos de autores, dataset, hiperparametros ni evaluacion; el uso en produccion carece de trazabilidad.
- Licencia no declarada: sin licencia explicita no se puede asumir permiso para uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de sobreajuste a GSM8K: al estar ajustado sobre un unico dataset en ingles, es probable que su rendimiento fuera de esa distribucion (otros dominios, otros idiomas) sea deficiente.
- Riesgo de alucinacion: como cualquier modelo pequeno con SFT sobre razonamiento, puede producir cadenas de pensamiento plausibles pero incorrectas, especialmente en problemas con mas pasos de los vistos en entrenamiento.
- Sesgos: no documentados; al no haber informacion sobre el dataset de ajuste, no se pueden evaluar sesgos de genero, culturales o linguisticos.
- Idioma: probablemente limitado a ingles; no se declara soporte multilingue.
- Contexto: no disponible; no se debe asumir una ventana larga sin verificarla en la configuracion del modelo.
- Madurez: cero descargas y cero likes en el momento de la consulta; no hay evidencia comunitaria de funcionamiento correcto.
- Formato de pesos: solo safetensors; no hay GGUF ni cuantizaciones publicadas, lo que anade trabajo si se quiere ejecutar en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1
- Paper de TRL (referencia del framework de SFT): https://arxiv.org/abs/1910.09700 (referencia citada en los tags del repositorio, correspondiente al calculo de impacto medioambiental de Lacoste et al.)
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Documentacion de TRL SFTTrainer: https://huggingface.co/docs/trl/sft_trainer
- Documentacion de transformers: https://huggingface.co/docs/transformers
