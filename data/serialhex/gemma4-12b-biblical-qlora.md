# serialhex/gemma4-12b-biblical-qlora

## Resumen

gemma4-12b-biblical-qlora es un ajuste fino mediante QLoRA y SFT (con la libreria TRL) sobre el modelo base google/gemma-4-12B-it, desarrollado por el usuario serialhex. El objetivo declarado es especializar al modelo en razonamiento teologico cristiano a nivel de pasaje (pericopa), evitando dos fallos habituales de los chatbots generalistas: responder a partir de un unico versiculo aislado de su contexto, o producir respuestas evasivas que no abordan realmente la pregunta.

El modelo se entrena para leer el pasaje completo antes de responder, mostrar una traza de razonamiento explicita (etiquetas think) y reconocer los puntos donde la tradicion cristiana mantiene desacuerdos legitimos, presentando la forma del debate en lugar de elegir una denominacion. El dataset de entrenamiento es publico y esta liberado bajo CC0, compuesto por la World English Bible (dominio publico), los credos antiguos, la Didache, escritos patristicos y textos de logica y filosofia clasica.

El repositorio ocupa 73,9 GB y se distribuye en formato safetensors para transformers, con variantes GGUF cuantizadas para ejecucion local. La licencia del modelo es CC0-1.0. No se han publicado resultados de benchmarks en la informacion disponible, y el modelo no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B-it); detalles internos no disponibles |
| Parametros totales | 12B (segun el nombre del modelo base); recuento exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; version Q4_K_M publicada en el repositorio GGUF asociado |
| Idiomas soportados | no disponible (el dataset de entrenamiento esta en ingles) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio gemma4-12b-biblical-gguf |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer de 12.000 millones de parametros ajustado para instrucciones. Sobre esa base se aplica un ajuste fino supervisado (SFT) con TRL usando QLoRA, es decir, cuantizacion de bajo rango de los pesos base durante el entrenamiento para reducir requisitos de memoria. El resultado es un adaptador fusionado o un checkpoint completo en safetensors, tal como indica la etiqueta generated_from_trainer.

Los datos de entrenamiento provienen del dataset publico Open-Biblical-Dataset (CC0), que combina la World English Bible, los credos antiguos, la Didache, escritos patristicos y textos de logica y filosofia clasica. Cada ejemplo incluye una traza de razonamiento en etiquetas think que modela el proceso de lectura del pasaje, descarte de interpretaciones y conclusion. La variante Grug-Think reescribe esas trazas para hacerlas mas densas y declarativas, reduciendo el numero de tokens generados sin cambiar el contenido de las respuestas. No se especifican el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento teologico a nivel de pasaje, con atencion explicita al contexto literario (quien habla, a quien, que precede y que sigue).
- Traza de razonamiento visible mediante etiquetas think, que permite auditar el proceso de interpretacion y no solo la conclusion.
- Manejo de cuestiones teologicas contestadas (predestinacion, naturaleza de la gracia, teologia sacramental) presentando las posturas historicas en tension en lugar de imponer una.
- Razonamiento sobre textos clasicos de logica y filosofia, gracias a la composicion del dataset.
- Uso recomendado en combinacion con recuperacion (RAG): el modelo razona sobre el pasaje inyectado en contexto, no como motor de memorizacion biblica.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales, de audio o de agente multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio biblico personal asistido: el usuario plantea una duda sobre un pasaje y el modelo responde leyendo la pericopa completa, lo que resulta adecuado para quien busca contexto y no un versiculo aislado.
- Preparacion de predicaciones y estudios: el modelo puede desglosar la estructura argumental de un pasaje y senalar las interpretaciones historicas en disputa, util para predicadores que necesitan presentar el debate con honestidad.
- Educacion teologica y catequesis: sirve como apoyo para explicar por que existen desacuerdos entre tradiciones, mostrando la forma del debate en lugar de una respuesta denominacional unica.
- Analisis de textos patristicos y credos: al haberse entrenado con escritos patristicos y los credos antiguos, puede ayudar a contextualizar formulaciones doctrinales historicas.
- Despliegue local con RAG: la version GGUF Q4_K_M permite ejecutar el modelo en un portatil con llama.cpp u Ollama, inyectando el texto del capitulo relevante en el contexto antes de la consulta, lo que encaja en flujos donde la privacidad importa.
- Investigacion sobre razonamiento con trazas auditables: las etiquetas think permiten estudiar como un modelo especializado construye inferencias a partir de un texto, util para evaluar tecnicas de chain-of-thought en dominios acotados.
- Prototipos de asistentes de contenido religioso: la licencia CC0 facilita su integracion en productos comerciales sin obligaciones de atribucion, siempre que se respeten las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 24 GB para un modelo de 12B, mas overhead de contexto; cifra estimada, no confirmada por el autor.
- VRAM estimada con cuantizacion de 8 bits: en torno a 13-14 GB; con 4 bits, en torno a 7-8 GB (estimaciones orientativas para 12B, no verificadas).
- GPU recomendadas: A100 o H100 para servicio en precision completa; RTX 4090 (24 GB) para fp16 ajustado; RTX 3090 o 4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, mediante la version GGUF Q4_K_M, que el autor indica que funciona en un portatil.
- Opciones de despliegue: transformers (pipeline de text-generation), llama.cpp y Ollama para la variante GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; la variante Grug-Think se presenta como la opcion de menor coste por respuesta al reducir tokens de razonamiento, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-12b-biblical-qlora | 12B | no disponible | Teologia cristiana, razonamiento por pasaje | CC0-1.0 | Hugging Face (safetensors, GGUF) |
| gemma4-12b-biblical-qlora-gt | 12B | no disponible | Igual, con trazas de razonamiento mas breves | CC0-1.0 | Hugging Face |
| gemma4-26b-biblical-qlora | 26B (MoE, A4B) | no disponible | Teologia cristiana, modelo base mayor | CC0-1.0 | Hugging Face |
| google/gemma-4-12B-it | 12B | no disponible | Proposito general, ajustado a instrucciones | licencia del modelo base (no disponible en la informacion) | Hugging Face |

## Limitaciones y advertencias

- No es un motor de memorizacion biblica: el propio autor advierte que el recuerdo exacto de citas y referencias cruzadas se degrada como en cualquier LLM, por lo que conviene usar RAG para inyectar el texto del pasaje.
- Riesgo de alucinacion en citas textuales, referencias cruzadas y atribuciones patristicas; la traza think ayuda a auditar pero no elimina el riesgo.
- Sesgo de dominio: el entrenamiento se apoya en la World English Bible y fuentes cristianas de tradicion occidental; la cobertura de otras tradiciones o idiomas no esta documentada.
- Idiomas soportados no especificados; el dataset de entrenamiento esta en ingles, por lo que el rendimiento en castellano no esta garantizado.
- El modelo aborda deliberadamente cuestiones teologicas contestadas; en contextos pastorales o docentes debe presentarse como herramienta de estudio, no como autoridad doctrinal.
- Licencia CC0-1.0 para este ajuste, pero el uso comercial debe verificar tambien las condiciones del modelo base google/gemma-4-12B-it, no detalladas en la informacion disponible.
- Sin descargas ni validacion comunitaria registrada; no hay benchmarks publicados que respalden las afirmaciones de calidad del autor.
- El repositorio ocupa 73,9 GB, lo que implica requisitos de almacenamiento considerables para el checkpoint completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/serialhex/gemma4-12b-biblical-qlora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante Grug-Think: https://huggingface.co/serialhex/gemma4-12b-biblical-qlora-gt
- Version GGUF: https://huggingface.co/serialhex/gemma4-12b-biblical-gguf
- Version GGUF Grug-Think: https://huggingface.co/serialhex/gemma4-12b-biblical-gguf-gt
- Variante 26B: https://huggingface.co/serialhex/gemma4-26b-biblical-qlora
- Dataset de entrenamiento: https://huggingface.co/datasets/serialhex/Open-Biblical-Dataset
- Dataset Grug-Think: https://huggingface.co/datasets/serialhex/Open-Biblical-Dataset-GT
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
