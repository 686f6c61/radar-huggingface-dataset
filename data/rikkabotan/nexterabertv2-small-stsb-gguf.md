# RikkaBotan/NexteraBERTv2-small-stsb-gguf

## Resumen

NexteraBERTv2-small-stsb-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-small-stsb, un modelo encoder de clasificacion de secuencias afinado sobre la tarea STS-B (Semantic Textual Similarity Benchmark) en ingles. Lo publica RikkaBotan, investigador independiente japones especializado en NLP, y deriva del modelo base RikkaBotan/NexteraBERTv2-small-stsb, que a su vez pertenece a la familia de encoders NexteraBERTv2.

El modelo resuelve el problema de puntuar la similitud semantica entre dos frases mediante una cabeza de clasificacion/regresion de una sola salida. Su relevancia practica reside en que permite ejecutar inferencia en CPU sin PyTorch ni GPU gracias a un runtime C++ propio (NexteraBERTv2.cpp) que implementa un kernel int8, manteniendo la precision del modelo fp32 (Spearman de 94,75 frente a 94,75 en fp32 con 500 ejemplos de validacion).

Con 62.001.687 parametros de pesos completos, el modelo es de tamano pequeno y el repositorio ocupa 0,6 GB al incluir todas las variantes de cuantizacion. Los ficheros GGUF son autocontenidos (pesos, hiperparametros, tokenizador y cabeza), pero usan una arquitectura que llama.cpp no reconoce, por lo que no cargan en `llama-server` ni en `llama-embedding`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), transformer bidireccional con cabeza de secuencia |
| Parametros totales | 62.001.687 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; runtime propio NexteraBERTv2.cpp, no compatible con llama.cpp) |

Detalle de ficheros:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---:|---:|
| NexteraBERTv2-small-stsb-F32.gguf | F32 | sin cuantizar | 240,0 MiB |
| NexteraBERTv2-small-stsb-F16.gguf | F16 | media precision | 122,3 MiB |
| NexteraBERTv2-small-stsb-Q8_0.gguf | Q8_0 | 8 bits | 67,1 MiB |
| NexteraBERTv2-small-stsb-Q6_K.gguf | Q6_K | 6 bits | 55,3 MiB |
| NexteraBERTv2-small-stsb-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 49,6 MiB |
| NexteraBERTv2-small-stsb-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 44,2 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de tipo BERT (familia NexteraBERTv2) con una cabeza de clasificacion de secuencias afinada sobre STS-B. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las capas de normalizacion, kernels de convolucion, sesgos y demas tensores pequenos permanecen en coma flotante de 32 bits. Las cuantizaciones K exigen filas multiplos de 256 pesos, y el resto de filas reciben el tipo uniforme mas cercano (regla de llama.cpp).

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El proceso de cuantizacion se realizo con NexteraBERTv2.cpp y cada fichero GGUF es autocontenido. El runtime C++ cuantiza tambien las activaciones de los tipos cuantizados a 8 bits, y todos los tipos cuantizados se ejecutan con el mismo kernel int8, por lo que la velocidad no depende del tipo elegido.

## Capacidades

- Clasificacion de secuencias y puntuacion de similitud semantica entre dos frases (salida de logits).
- Inferencia en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python).
- Carga alternativa via `python/nexterabert_v2_gguf.py` para de-cuantizar en el modelo PyTorch (menor en disco, no mas rapido).
- Ejecucion con kernel int8 para todos los tipos cuantizados.
- Ficheros autononos: pesos, hiperparametros, tokenizador y cabeza en un solo GGUF.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Deduplicacion de corpus y preguntas frecuentes: el modelo puntua pares de frases con salida numerica de similitud; combinado con un umbral permite agrupar duplicados en bases de conocimiento sin GPU.
- Busqueda semantica ligera: pueden precomputarse representaciones o puntuaciones de pares de consulta-documento en servidores CPU con Q4_K_M (44,2 MiB) y despliegue en entornos sin acelerador.
- Moderation basica por pares: comparar mensajes entrantes con frases de referencia para detectar repeticiones, spam o parafrasis sospechosas de patrones conocidos.
- Clasificacion en pipelines de datos: al ser un encoder de 62M de parametros, se integra en procesos batch de etiquetado de texto en ingles donde el coste por ejemplo y la latencia importan.
- Sistemas empotrados y edge: el fichero Q4_K_M cabe en menos de 50 MiB, por lo que puede ejecutarse en dispositivos con memoria limitada o en contenedores minimos sin dependencias de PyTorch.
- Prototipado de evaluacion de calidad de traducciones o parafrasis: comparar traducciones candidatas con la referencia mediante la puntuacion STS-B (intrinsecamente en ingles).
- Validacion de conformidad en entornos regulados: al no requerir PyTorch ni GPU y usar licencia MIT, facilita auditorias del binario y del runtime C++ en despliegues sensibles.

## Benchmarks y rendimiento

Precision respecto al modelo fp32: cada fichero se de-cuantiza y se ejecuta en el mismo modelo PyTorch que los pesos originales; la unica diferencia es la cuantizacion. La tabla usa 500 ejemplos de validacion (posiciones enmascaradas para un encoder); los valores distintos del coseno estan multiplicados por 100. El runtime C++ cuantiza ademas las activaciones a 8 bits; en los modelos comprobados, Q8_0 se mantuvo a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3.

| Tipo de fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 94,75 | - |
| F32 | 94,75 | 1,0000 |
| F16 | 94,75 | 1,0000 |
| Q8_0 | 94,74 | 1,0000 |
| Q6_K | 94,76 | 1,0000 |
| Q5_K_M | 94,70 | 0,9999 |
| Q4_K_M | 94,76 | 0,9996 |

Rendimiento en CPU (Core Ultra 7 265K, 18 hilos) medido sobre encoders en ingles extratiny/small/base: Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 (entre 2,0 y 3,5 veces para un lote de 8). Todos los tipos cuantizados corren a la misma velocidad, ya que comparten kernel int8.

No se han publicado resultados de benchmarks comparativos con MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con el runtime C++ NexteraBERTv2.cpp.
- Memoria en disco y en RAM: desde 44,2 MiB (Q4_K_M) hasta 240,0 MiB (F32); al ser un modelo de 62M de parametros cabe en practicamente cualquier equipo.
- GPUs recomendadas: ninguna especifica; el modelo esta orientado a CPU. No se documenta soporte de CUDA en el runtime.
- Cabe en GPU consumer: si se desea ejecutar via PyTorch de-cuantizado (F16/F32) cabe ampliamente en GPUs como RTX 4090, A100 o H100, aunque no se aportan cifras de throughput en GPU.
- Despliegue: `nexterabertv2-cli` o binding de Python de NexteraBERTv2.cpp; carga en PyTorch con `python/nexterabert_v2_gguf.py`. No es compatible con llama.cpp (`llama-server`, `llama-embedding`), vLLM ni otros motores que no conozcan la arquitectura NexteraBERTv2.
- Latencia y throughput: en CPU con Core Ultra 7 265K y 18 hilos, Q4_K_M es 2,3 a 5,0 veces mas rapido que PyTorch fp32 con secuencia individual (2,0 a 3,5 veces con lote de 8); no se publican valores absolutos de latencia en la ficha.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables para una tabla cuantitativa. La comparacion cualitativa disponible se limita a los tipos cuantizados del propio modelo:

| Modelo | Parametros | Contexto | Rendimiento (Spearman STS-B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-small-stsb-gguf (Q4_K_M) | 62,0M | no disponible | 94,76 (frente a fp32: 94,75) | MIT | Hugging Face, runtime NexteraBERTv2.cpp |
| NexteraBERTv2-small-stsb (base, PyTorch) | 62,0M | no disponible | referencia fp32 (94,75 en la tabla) | MIT | Hugging Face |
| Modelos alternativos de la misma categoria (BERT small afinados en STS-B) | no disponible | no disponible | no disponible | no disponible | no disponible |

Para los modelos de terceros de la misma categoria no hay datos en la busqueda disponible; se recomienda consultar sus fichas si se requiere una comparacion numerica.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta rendimiento en otros idiomas.
- La longitud de contexto no esta documentada en la ficha; no asumir ventanas largas.
- Los ficheros GGUF usan una arquitectura desconocida para llama.cpp: no cargan en `llama-server` ni `llama-embedding`. Cualquier despliegue debe usar NexteraBERTv2.cpp o la ruta de PyTorch.
- El runtime C++ cuantiza las activaciones a 8 bits; aunque la precision medida se mantiene (menos de 0,4 puntos para Q8_0 y menos de 1,3 para Q4_K_M), puede haber pequenos desvios en dominios fuera de la validacion.
- El modelo es una cabeza de clasificacion sobre STS-B, no un modelo generativo; no debe usarse para generacion de texto, razonamiento ni agentes.
- Licencia MIT: uso comercial permitido con atribucion; la cuantizacion no cambia los terminos del modelo base.
- No se documentan sesgos especificos, pero al ser un encoder entrenado sobre STS-B en ingles hereda los sesgos del corpus de referencia.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero la puntuacion de similitud puede ser erronea en pares fuera de distribucion.
- Los datos de rendimiento se midieron en un CPU concreto (Core Ultra 7 265K, 18 hilos); el rendimiento en otras plataformas puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-stsb-gguf
- Modelo base (PyTorch): https://huggingface.co/RikkaBotan/NexteraBERTv2-small-stsb
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
