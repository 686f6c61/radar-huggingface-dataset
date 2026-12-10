# olaverse/YellowMIST-Encoder-15M-ET

## Resumen

YellowMIST-Encoder-15M-ET es un encoder de caracteres de muy pequeno tamano (14.977.488 parametros) desarrollado por olaverse para tareas de etiquetado y correccion de texto sobre escritura etiopica (Ge'ez). Forma parte de la familia YellowMIST, un conjunto de encoders minimos pensados para ejecutarse en dispositivo (on-device) y afinarse para tareas concretas como deteccion de code-switching, segmentacion de palabras, autocorreccion, restauracion de marcas tonales, puntuacion, mayusculas o NER de alcance limitado. Este checkpoint concreto cubre dos idiomas: amharico (amh_Ethi) y tigrina (tir_Ethi).

La arquitectura es un hibrido denso de 6 capas denominado `dew-1-enc-hybrid` (preset GGAGGA), que combina 4 capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambos sentidos) con 2 capas de atencion, cada una con un bloque feed-forward SwiGLU denso y tamano oculto 320. El modelo lee caracteres (puntos de codigo NFC) en lugar de tokens, por lo que no necesita tokenizer y tolera cualquier variante ortografica o marca tonal de su escritura. El contexto de entrenamiento es de 512 caracteres y el primer token de cada secuencia es una etiqueta de idioma.

El modelo es relevante porque demuestra que un encoder de 15M puede resolver tareas de normalizacion linguistica en escrituras de bajos recursos con calidad cercana a modelos mucho mayores, y con un coste de despliegue minimo (60 MB en fp32, unos 15 MB en int8). Es un modelo base: no genera texto, sino que etiqueta o corrige, y esta pensado para afinarse con la libreria `yellowmist` o con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid` (GGAGGA): 4 capas bidireccionales Gated DeltaNet + 2 capas de atencion, SwiGLU denso, hidden 320 |
| Parametros totales | 14.977.488 (15,0M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona con texto mas largo |
| Tipos de cuantizacion | int8 (mencionada en la model card, archivo no exportado); fp32 por defecto |
| Idiomas soportados | amh (amharico), tir (tigrina), escritura etiopica |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); exportacion a ONNX via libreria yellowmist |

## Arquitectura y entrenamiento

El modelo sigue el preset `dew-1-enc-hybrid` del framework Dew: 6 capas con disposicion GGAGGA, es decir, cuatro capas de Gated DeltaNet y dos de atencion intercaladas, cada una con un bloque feed-forward SwiGLU denso y tamano oculto 320. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh (Gated Delta Networks: Improving Mamba2 with Delta Rule, 2024) y se entrena con los kernels de flash-linear-attention en GPU. El encoder es bidireccional, al estilo BERT, y produce un vector por caracter. La model card reporta un piloto de 3 semillas sobre datos de Africa Occidental en el que esta arquitectura supero a un transformer encoder del mismo tamano en todas las pruebas (caracteres enmascarados 65,89 frente a 64,43; restauracion de marcas 82,89 frente a 82,44; F1 de puntuacion 36,67 frente a 34,33; F1 de mayusculas 59,07 frente a 57,07).

El objetivo de entrenamiento es masked characters: se ocultan spans de 3 caracteres en el 15% de las posiciones y el modelo los rellena. Los datos provienen del corpus YellowMIST (texto web y de chat con filtrado de licencias), con 0,46B caracteres unicos en este grupo linguistico, y se entrenaron 4,0B caracteres en total (61.035 pasos de 128 x 512). Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. El primer token de cada secuencia es una etiqueta de idioma con formato `<|lang:xxx_Xxxx|>`.

## Capacidades

- Relleno de caracteres enmascarados (pipeline fill-mask) sobre escritura etiopica.
- Etiquetado por caracter y por palabra mediante cabezas ligeras sobre las representaciones ocultas.
- Restauracion de marcas tonales y diacriticos (aunque en esta escritura el probe de marcas no aplica).
- Restauracion de puntuacion y mayusculas (F1 de 54,8 en puntuacion en el conjunto de retencion).
- Deteccion de code-switching y segmentacion de palabras (tareas objetivo de la familia, requieren fine-tuning).
- Autocorreccion y pequeno NER (requieren fine-tuning).
- Soporte multilingue limitado a los dos idiomas de la escritura etiopica (amh, tir).
- No soporta tool calling, function calling, agentes ni generacion de texto: es un encoder, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Normalizacion de puntuacion en texto amharico y tigrina: se afina una cabeza de etiquetado por caracter sobre las representaciones del encoder para insertar signos de puntuacion en transcripciones o texto de chat sin puntuar; el modelo es adecuado por su ventana de 512 caracteres y su bajo coste.
- Restauracion de mayusculas en palabras latinas mezcladas en texto etiopico: el encoder bidireccional captura el contexto de la frase y una cabeza de clasificacion por caracter devuelve la capitalizacion correcta.
- Segmentacion de palabras en escritura Ge'ez: la escritura etiopica no separa palabras de forma consistente; una cabeza por caracter permite marcar limites de palabra, tarea para la que el modelo fue disenado.
- Deteccion de code-switching amharico-ingles: el encoder etiqueta cada caracter o palabra con su idioma, util para analitica de conversaciones y para enrutar texto a correctores especificos.
- Autocorreccion ortografica en teclados moviles: con 15 MB en int8 y sin tokenizer, el modelo cabe en un dispositivo movil y puede ejecutarse localmente para sugerir correcciones sin enviar texto a la nube.
- Preprocesado para pipelines de NLP en amharico o tigrina: el encoder genera embeddings por caracter que alimentan clasificadores de NER o de analisis de sentimiento en entornos con pocos recursos computacionales.
- Etiquetado de idioma por palabra en documentos multilingues etiopes: se afina una cabeza token-a-token para anotar cada palabra con su idioma de origen.

## Benchmarks y rendimiento

Resultados sobre documentos de retencion (nunca vistos en entrenamiento), segun la model card:

| Metrica | Global | amh_Ethi | tir_Ethi |
|---|---|---|---|
| Caracteres enmascarados rellenados correctamente (%) | 73,7 | 76,3 | 71,2 |
| Restauracion de marcas (%) | – | – | – |
| F1 de puntuacion | 54,8 | 55,9 | 53,7 |
| F1 de mayusculas | – | 81,9 | 59,4 |
| Caracteres unicos en el corpus | – | 300M | 155M |

El guion (–) indica que no se ejecuto el probe o que el idioma tiene menos de 1M de caracteres y su conjunto de prueba es demasiado pequeno para una puntuacion estable. La escritura etiopica no distingue mayusculas y minusculas, por lo que la columna de mayusculas solo refleja palabras latinas mezcladas en el texto. El piloto de arquitectura (3 semillas, datos de Africa Occidental, entrenamiento mas corto) no es comparable con estos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (60 MB de pesos mas activaciones); unos 15 MB en int8.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe en CPU y en GPUs integradas. Para fine-tuning, una RTX 3060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con el paquete `dew-lm[hf]` (registra la arquitectura Dew), exportacion a ONNX via la libreria `yellowmist`, y ejecucion on-device. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-ET | 15,0M | 512 caracteres | Encoder hibrido caracter-level (Gated DeltaNet + atencion) | apache-2.0 | Hugging Face |
| Transformer encoder 15M (pilot de la model card) | 15,0M | no disponible | Encoder transformer clasico | no disponible | no disponible |
| BERT-base multilingue | 110M | 512 tokens | Encoder transformer con tokenizer | apache-2.0 | Hugging Face |

La model card solo aporta comparacion directa con un transformer encoder del mismo tamano en el piloto de arquitectura, donde el hibrido Dew gano en todas las metricas. No se dispone de comparaciones publicadas con otros encoders caracter-level para escritura etiopica.

## Limitaciones y advertencias

- Es un modelo base, no una herramienta terminada: requiere fine-tuning para cualquier tarea practica.
- No genera texto; solo produce representaciones y etiquetas.
- Cobertura linguistica muy limitada: solo amharico y tigrina en escritura etiopica.
- Ventana de contexto de 512 caracteres en entrenamiento; el rendimiento en textos mas largos no esta validado.
- Riesgo de alucinacion en el sentido de rellenos incorrectos en masked characters (73,7% de acierto global, con margen de error relevante).
- Sesgos derivados del corpus YellowMIST (texto web y de chat con filtrado de licencias); no se documenta un analisis de sesgos.
- La cuantizacion int8 esta mencionada pero el archivo no se ha exportado todavia.
- Licencia apache-2.0 permite uso comercial, pero el modelo no incluye garantias ni soporte.
- El probe de restauracion de marcas no aplica a esta escritura; no debe asumirse esa capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ET
- Documentacion de yellowmist: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub de yellowmist: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Framework Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
