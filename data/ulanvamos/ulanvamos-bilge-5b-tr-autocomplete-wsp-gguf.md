# ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf

## Resumen

Ulanvamos-Bilge-5B-TR-Autocomplete-WSP es un modelo derivado del modelo base turco BILGEM-AI/Bilge-9B-base, desarrollado por el usuario de la comunidad `ulanvamos` para su aplicación de autocompletado de escritorio TR Flow (`tr-autocomplete`). No es una versión oficial de TÜBİTAK BİLGEM, sino una compresión y optimización independiente orientada a la predicción de la siguiente palabra en turco.

El modelo parte de los 9.030 millones de parámetros del Bilge-9B-base y los reduce a 5.206 millones (un 42,3 % menos) mediante poda estructural en dos dimensiones: eliminación secuencial de 12 capas (de 36 a 24) y absorción de 4.096 neuronas SwiGLU en las matrices `down_proj` retenidas. Posteriormente se destila del modelo profesor de 36 capas, se aplica una edición de subespacio SVD-WSP para afinar el estilo de autocompletado conciso en turco y se cuantiza con `imatrix` turco en formato GGUF para `llama.cpp`.

Su relevancia radica en ofrecer un modelo de autocompletado turco que cabe en GPU de consumo (2,38 a 3,01 GB según cuantización) manteniendo un vocabulario turco de 144.000 tokens y un rendimiento de predicción de palabra completa muy superior al de alternativas más pequeñas como Kumru-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM), derivado de Bilge-9B-base |
| Parametros totales | 5.206.386.688 (5,21B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, IQ3_M (con imatrix turco) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Vocabulario | 144.000 tokens (turco-first) |
| Tamano del repo | 8,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer causal de Bilge-9B-base (36 capas, dimensión de MLP 14.336) y la comprime en dos ejes. Primero, una poda secuencial iterativa elimina las 12 capas de menor contribución causal medidas por `ΔLoss` (índices 2, 6, 9, 13, 14, 15, 16, 26, 28, 30, 31 y 33), pasando de 36 a 24 capas. Segundo, se absorbe algebraicamente el subespacio lineal de 4.096 neuronas SwiGLU podadas en las matrices `down_proj` retenidas mediante una formulación cerrada de Woodbury con ridge, reduciendo el error de reconstrucción del MLP de 0,2145 a 0,0363 (6× menor) y bajando la dimensión de MLP de 14.336 a 10.240.

Tras la poda, se realiza una destilación profesor-alumno de 3 épocas sobre 12.053 frases reales de turco (FineWeb-2 TR y OPUS-100, 231.933 posiciones de siguiente token) con LoRA de rango 64 fusionado y RMSNorms descongelados, optimizando una combinación de 0,70 Forward-KL y 0,30 entropía cruzada. Finalmente se aplica una edición de subespacio de deriva WSP mediante proyección SVD ortogonal de rango 1 (α=0,06, capas ≥8) y amortiguación de 192 neuronas de deriva negativa (factor 0,80x), calibrada con 1.600 pares contrastivos reales de autocompletado turco. El resultado baja la perplejidad general en turco de 244,69 a 229,19 (-15,5 PPL) y afina las predicciones de siguiente palabra en correo formal, tecnología y texto general. La exportación usa el pre-tokenizador nativo `bilge` de `llama.cpp` (`tokenizer.ggml.pre = "bilge"`), preservando el vocabulario turco de 144.000 tokens con palabras completas y sufijos con apóstrofo en un solo token.

## Capacidades

- Generación de texto y autocompletado de siguiente palabra en turco, con énfasis en continuaciones concisas frente a derivas conversacionales o al inglés.
- Predicción de palabra completa en un solo token gracias al vocabulario turco de 144.000 tokens (palabras completas y sufijos como `Ankara'da` o `Docker'ı`).
- Soporte bilingüe turco-inglés, con dominio principal del turco.
- Autocompletado en dominios específicos: chat, correo formal, texto técnico TR+EN y texto general en turco.
- Inferencia local en `llama.cpp` con cuantizaciones `imatrix` optimizadas para turco.
- Integración con la aplicación de escritorio TR Flow (`tr-autocomplete`) mediante `llama-server`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Autocompletado de escritorio en turco: el modelo se integra en TR Flow (`tr-autocomplete`) como motor de predicción de siguiente palabra en tiempo real, con una latencia de 20,3 ms por palabra en `llama-server` con IQ4_XS sobre A100.
- Redacción de correo formal en turco: el ajuste WSP y la destilación priorizan continuaciones concisas y formales; en el benchmark de correo formal obtiene un 31,0 % de Top-1 y un 28,0 % de palabra completa Top-1, más del doble que Kumru-2B.
- Asistencia técnica bilingüe TR+EN: el modelo mantiene un 17,0 % de Top-1 y un MRR de 0,271 en prompts técnicos mixtos turco-inglés, útil para autocompletar documentación y comandos.
- Edición de texto general en turco: con un 26,0 % de Top-1 y un 24,0 % de palabra completa Top-1 en texto general, sirve para acelerar la escritura de párrafos y respuestas.
- Despliegue en equipos con GPU de consumo: la cuantización IQ3_M (2,38 GB) permite ejecutar el modelo en GPUs de 4-6 GB de VRAM, y la IQ4_XS (2,76 GB) en GPUs de 6 GB como la RTX 4050.
- Stack local de IA turca: se combina con `ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf` para construir un pipeline local de autocompletado y recuperación aumentada (RAG) enteramente con modelos Bilge.
- Evaluación y ajuste de modelos turcos: el modelo sirve como referencia de compresión estructural (poda de capas y absorción MLP) para investigadores que estudien destilación y cuantización en lenguas de recursos medios.

## Benchmarks y rendimiento

Evaluación sobre 400 prompts estrictamente no vistos (100 de chat, 100 de correo formal, 100 de tecnología TR+EN y 100 de texto general), sin solapamiento entre entrenamiento y prueba:

| Modelo | Capas / Parámetros | Top-1 | Top-3 | Top-5 | Palabra completa 1-token Top-1 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| vngrs/Kumru-2B-Base (vocab 50K) | 18L / 2,38B | 21,25 % | 35,50 % | 42,00 % | 12,00 % | 0,2996 |
| BILGEM-AI/Bilge-9B-base (profesor, vocab 144K) | 36L / 9,03B | 28,75 % | 42,00 % | 49,00 % | 26,50 % | 0,3713 |
| Ulanvamos-Bilge-5B-TR-Autocomplete-WSP (144K) | 24L / 5,21B (-42 %) | 23,75 % | 37,25 % | 42,25 % | 21,75 % | 0,3220 |

Desglose por dominio del modelo de 5B:

| Dominio | Top-1 | Palabra completa Top-1 | MRR |
|---|---:|---:|---:|
| Chat | 21,0 % | 20,0 % | no disponible |
| Correo formal | 31,0 % | 28,0 % | no disponible |
| Tecnología TR+EN | 17,0 % | 15,0 % | 0,271 |
| Texto general TR | 26,0 % | 24,0 % | no disponible |

Otros datos reportados:

- Fluidez en 150 frases reales de turco no tocadas: PPL 229,19 (BPC 1,4794), con una mejora de -15,5 PPL tras la edición SVD-WSP.
- Latencia en `llama-server` con IQ4_XS sobre A100: 20,3 ms por palabra.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,38 GB con IQ3_M, 2,76 GB con IQ4_XS y 3,01 GB con Q4_K_M, sin contar el contexto y los buffers de `llama.cpp`.
- GPU recomendadas: A100 para evaluación y baja latencia (20,3 ms por palabra con IQ4_XS); RTX 4050 (6 GB) para IQ4_XS junto a otro modelo RAG; GPUs de 4-6 GB para IQ3_M; GPUs de 8 GB o más para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB en adelante según la cuantización elegida.
- Opciones de despliegue: `llama.cpp` y `llama-server` (formato GGUF nativo con pre-tokenizador `bilge`), integración en TR Flow (`daemon.exe --llm-preset bilge-mini`). No se documentan despliegues con vLLM, TGI u Ollama.
- Latencia y throughput: 20,3 ms por palabra con IQ4_XS en A100; el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Vocabulario | Top-1 (400 prompts) | Palabra completa Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Ulanvamos-Bilge-5B-TR-Autocomplete-WSP | 5,21B | 24 | 144K | 23,75 % | 21,75 % | bilge-community-1.0 | GGUF en Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9,03B | 36 | 144K | 28,75 % | 26,50 % | bilge-community-1.0 | Modelo base en Hugging Face |
| vngrs/Kumru-2B-Base | 2,38B | 18 | 50K | 21,25 % | 12,00 % | no disponible | Modelo base en Hugging Face |

El modelo de 5B pierde 5 puntos de Top-1 frente al profesor de 9B pero reduce parámetros un 42,3 % y supera a Kumru-2B en palabra completa Top-1 (21,75 % frente a 12,00 %, 1,81×) con solo 2,2 veces más parámetros.

## Limitaciones y advertencias

- Es un modelo derivado no oficial: no está respaldado, certificado ni validado por TÜBİTAK BİLGEM, y no debe presentarse como una versión oficial de Bilge.
- Licencia `bilge-community-1.0`: es una licencia "other" con condiciones específicas de la comunidad Bilge; debe revisarse el enlace de licencia antes de cualquier uso comercial o redistribución.
- Riesgo de alucinación: al ser un modelo de autocompletado de siguiente palabra, no está orientado a generación factual ni a razonamiento; las continuaciones pueden ser plausibles pero incorrectas.
- Sesgo de dominio: el ajuste WSP está calibrado para continuaciones concisas en turco y puede penalizar estilos conversacionales largos o derivas al inglés.
- Cobertura lingüística limitada a turco e inglés; no se documenta soporte de otros idiomas.
- Longitud de contexto no disponible; no debe asumirse una ventana larga para tareas de contexto extenso.
- La evaluación se limita a 400 prompts de autocompletado; no hay benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar capacidades generales.
- El modelo no está pensado para tool calling, agentes ni razonamiento multi-paso; no se documentan esas capacidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Aplicación TR Flow (`tr-autocomplete`): https://github.com/ulanvamos/tr-autocomplete
- Modelo complementario RAG: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
- Licencia Bilge Community: https://www.bilge.gov.tr/license/
