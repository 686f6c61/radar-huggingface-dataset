# olaverse/YellowMIST-Encoder-15M-SEA

## Resumen

YellowMIST-Encoder-15M-SEA es un codificador (encoder) de caracteres de tamano muy reducido, desarrollado por Olaverse Labs, disenado especificamente para tareas de etiquetado y correccion de texto en lenguas del sudeste asiatico y el tibetano. Con 14.982.288 parametros (aproximadamente 15 millones), el modelo lee caracteres Unicode normalizados en NFC en lugar de tokens, lo que elimina la dependencia de un tokenizador y le permite manejar cualquier ortografia o marca tonal de su sistema de escritura sin fragmentaciones arbitrarias.

El modelo emplea una arquitectura hibrida denominada Dew, preset `dew-1-enc-hybrid`, que combina capas bidireccionales de Gated DeltaNet (un mecanismo de memoria de tamano fijo derivado de Mamba2 con regla delta) con capas de atencion convencional y bloques feed-forward SwiGLU densos. Esta disposicion busca capturar dependencias de largo alcance con menor coste computacional que un transformer encoder clasico, algo relevante para despliegue en dispositivo.

Su relevancia actual reside en dos factores: por un lado, cubre diez lenguas (thai, lao, khmer, birmano y tibetano, entre otras) que rara vez reciben atencion en modelos pequenos y eficientes; por otro, esta pensado como modelo base para fine-tuning ligero en tareas como deteccion de cambio de codigo, segmentacion de palabras, autocorreccion, restauracion de marcas tonales y puntuacion, con un peso de solo 60 MB en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: transformer hibrido con 4 capas bidireccionales Gated DeltaNet + 2 capas de atencion, feed-forward SwiGLU denso |
| Parametros totales | 14.982.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona con textos mas largos en inferencia |
| Tipos de cuantizacion | int8 mencionado (fichero no exportado aun); fp32 como referencia |
| Idiomas soportados | blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha (10 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportacion ONNX disponible via la libreria `yellowmist` |

## Arquitectura y entrenamiento

El modelo sigue el preset `dew-1-enc-hybrid` de la familia Dew: seis capas en total, con cuatro capas de Gated DeltaNet bidireccional (memoria de tamano fijo leida en ambas direcciones), dos capas de atencion y un bloque feed-forward SwiGLU denso por capa. La dimension oculta es 320. La capa Gated DeltaNet proviene del trabajo de Yang, Kautz y Hatamizadeh (2024) sobre Gated Delta Networks, y el entrenamiento utiliza los kernels de flash-linear-attention en GPU. El primer token de cada texto es una etiqueta de idioma con el formato `<|lang:xxx_Xxxx|>`.

El objetivo de entrenamiento es masked characters: se ocultan spans de 3 caracteres en el 15% de las posiciones y el modelo los rellena. Los datos provienen del corpus YellowMIST (texto web y de chat con filtrado de licencias), con 1.58B caracteres unicos en este grupo linguistico. El entrenamiento total fue de 8.0B caracteres en 122.070 pasos de 128 x 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles esta limitado a un cuarto del texto de entrenamiento. Un piloto de 3 semillas sobre datos de Africa Occidental mostro que esta arquitectura supera a un transformer encoder del mismo tamano en todas las pruebas, con margenes superiores a la variabilidad entre semillas (65.89 frente a 64.43 en caracteres enmascarados; 36.67 frente a 34.33 de F1 en puntuacion).

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, sin tokenizador.
- Deteccion de cambio de codigo (code-switching) entre lenguas del grupo.
- Segmentacion de palabras (word segmentation) para lenguas sin espacios entre palabras.
- Autocorreccion y restauracion de marcas tonales, diacriticos y puntuacion.
- Restauracion de mayusculas en palabras latinas incrustadas en el texto.
- Reconocimiento de entidades nombradas (NER) de alcance limitado.
- Representacion contextual bidireccional por caracter (BERT-like), util como base para cabezas de clasificacion.
- Soporte multilingue para las 10 lenguas del grupo, con etiqueta de idioma explicita al inicio del texto.
- No genera texto: es un encoder para etiquetar o corregir, no un modelo generativo.
- No dispone de tool calling, capacidades de agente ni vision/audio.

## Casos de uso

- Puntuacion automatica en produccion editorial: fine-tuning de una cabeza de clasificacion por caracter sobre `hidden` para insertar comas, puntos y signos de interrogacion en transcripciones de voz o chats en thai, lao o birmano, aprovechando el contexto de 512 caracteres.
- Segmentacion de palabras para buscadores y analitica: las lenguas del grupo no separan palabras con espacios, por lo que el encoder puede etiquetar limites de palabra antes de indexar o tokenizar para motores de busqueda.
- Restauracion de marcas tonales y diacriticos: util en pipelines de normalizacion de texto introducido por usuarios en dispositivos moviles, donde las marcas suelen omitirse; el modelo alcanza un 82,89% en el piloto de restauracion de marcas.
- Deteccion de cambio de codigo en redes sociales: clasificar por caracter si un fragmento esta en la lengua local o en ingles/latin, para enrutar contenido a moderacion o traduccion.
- Autocorreccion en teclados moviles on-device: con 60 MB en fp32 y aproximadamente 15 MB en int8, es viable embeberlo en aplicaciones Android/iOS para sugerencias y correccion sin conexion.
- NER ligero en dominios con recursos escasos: fine-tuning para extraer nombres de personas, lugares y organizaciones en birmano, khmer o tibetano, donde los modelos grandes no cubren bien estas escrituras.
- Preprocesado para pipelines de TTS/ASR: normalizar puntuacion, mayusculas y marcas antes de sintetizar voz o de alinear transcripciones.

## Benchmarks y rendimiento

Resultados en documentos held-out (nunca vistos en entrenamiento):

| Metrica global | Valor |
|---|---|
| Caracteres enmascarados acertados | 81,0% |
| F1 de puntuacion (probe corto) | 56,4 |

Desglose por lengua:

| Idioma | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| tha_Thai | 80,3 | – | 81,9 | 77,6 | 311M |
| mya_Mymr | 77,2 | – | 60,7 | 90,0 | 317M |
| khm_Khmr | 79,3 | – | 42,7 | 82,4 | 298M |
| lao_Laoo | 85,4 | – | 62,2 | 95,9 | 297M |
| bod_Tibt | 82,4 | – | 36,4 | 79,5 | 298M |
| dzo_Tibt | 85,4 | – | 28,6 | 89,8 | 30M |
| shn_Mymr | 76,6 | – | 82,4 | 64,7 | 20M |
| mnw_Mymr | – | – | – | – | 4M |
| ksw_Mymr | – | – | – | – | 2M |
| blk_Mymr | – | – | – | – | <1M |

Un guion indica ausencia de prueba o menos de 1M de caracteres de texto, con conjunto de test demasiado pequeno para una puntuacion estable. La columna de mayusculas solo refleja palabras latinas incrustadas, ya que estas escrituras no distinguen mayusculas y minusculas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (60 MB de pesos mas activaciones); aproximadamente 15 MB en int8 una vez exportado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo cabe en CPU y en GPUs integradas.
- Cabe en GPU consumer y en dispositivos moviles; el autor lo plantea explicitamente para despliegue on-device.
- Opciones de despliegue: `transformers` con el paquete `dew-lm[hf]`, la libreria `yellowmist` (con exportacion ONNX), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-SEA | 15M | 512 caracteres | Encoder caracter-level hibrido (DeltaNet + atencion) | Apache 2.0 | Hugging Face |
| Transformer encoder de 15M (baseline del piloto) | 15M | no disponible | Encoder transformer clasico | no disponible | no disponible |
| XLM-R base | 278M | 512 tokens | Encoder multilingue subword | MIT | Hugging Face |

La comparacion directa con XLM-R no es equitativa por diferencia de escala y de cobertura (XLM-R no cubre bien varias de estas escrituras). El baseline de transformer encoder del piloto es el referente mas cercano, y el modelo Dew lo supera en todas las pruebas con margen superior a la variabilidad entre semillas. No se dispone de comparaciones con otros modelos caracter-level especificos para el sudeste asiatico en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce representaciones o etiquetas por caracter; no puede usarse para chat ni generacion libre.
- Cobertura desigual: `mnw_Mymr`, `ksw_Mymr` y `blk_Mymr` tienen menos de 5M de caracteres unicos y no cuentan con resultados de probe, por lo que su calidad es incierta.
- Contexto de entrenamiento de solo 512 caracteres; aunque acepta textos mas largos, el rendimiento fuera de esa ventana no esta documentado.
- Riesgo de alucinacion en el sentido de insercion incorrecta de marcas, puntuacion o limites de palabra, especialmente en lenguas con pocos datos.
- Sesgos derivados del corpus YellowMIST (texto web y de chat): posible sobrerrepresentacion de registros informales y de determinadas variedades dialectales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre calidad en produccion ni sobre el cumplimiento de licencias de los datos de origen mas alla del filtrado declarado.
- Requiere normalizacion NFC del texto de entrada y el token de etiqueta de idioma al inicio; sin ellos, los resultados pueden degradarse.
- La cuantizacion int8 esta mencionada pero el fichero no se ha exportado todavia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-SEA
- Repositorio Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Documentacion de yellowmist: https://olaverse-labs.github.io/yellowmist/
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
