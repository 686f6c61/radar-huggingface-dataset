# RikkaBotan/NexteraBERTv2-small-qqp-gguf

## Resumen
NexteraBERTv2-small-qqp-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-small-qqp, un modelo de clasificacion de secuencias afinado sobre un encoder con arquitectura NexteraBERTv2. Lo publica el investigador independiente RikkaBotan (usuario de Hugging Face) y esta pensado para tareas de clasificacion de texto en ingles, como par de frases (QQP, Quora Question Pairs) detectando equivalencia semantica.

El modelo tiene 62.002.200 parametros en pesos completos y se distribuye en seis variantes GGUF (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), con tamanos que van de 240,0 MiB a 44,2 MiB. No es un modelo generativo: es un encoder de clasificacion que devuelve logits y requiere el runtime C++ NexteraBERTv2.cpp, no llama.cpp.

Su relevancia practica radica en la eficiencia: los archivos son autocontenidos (pesos, hiperparametros, tokenizador y cabeza), funcionan en CPU sin PyTorch y el kernel int8 comun hace que todos los tipos cuantizados corran a la misma velocidad, variando solo el tamano en disco y la precision. La licencia MIT permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder, NexteraBERTv2), fine-tuned para clasificacion de secuencias |
| Parametros totales | 62.002.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor propio con tokenizador y cabeza incluidos) |

## Arquitectura y entrenamiento
El modelo base NexteraBERTv2-small-qqp es un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline text-classification) y orientado al portugués... no, al ingles, en el contexto de QQP. La variante publicada aqui conserva esa arquitectura y solo cuantiza los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y los tensores pequenos se mantienen en float32.

Las cuantizaciones K-type requieren filas multiplo de 256 pesos y, en caso contrario, se aplica la regla de llama.cpp de usar el tipo uniforme mas proximo. El runtime C++ de NexteraBERTv2.cpp cuantiza ademas las activaciones a 8 bits para los tipos cuantizados, de modo que Q8_0, Q6_K, Q5_K_M y Q4_K_M comparten el mismo kernel int8 y tienen latencia identica. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset, RLHF o DPO en la model card.

## Capacidades
- Clasificacion de secuencias en ingles (pipeline text-classification).
- Clasificacion de pares de frases QQP: el metodo `logits("primera frase", "segunda frase")` admite uno o dos textos.
- Inferencia en CPU sin dependencias de PyTorch mediante `nexterabertv2-cli` o el binding de Python.
- Ejecucion con cuantizacion int8 de activaciones y pesos en los tipos cuantizados.
- Boton de interop: no carga en `llama-server` ni `llama-embedding` de llama.cpp (arquitectura desconocida para esa herramienta).
- Sin soporte documentado de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso
- Detecte deteccion de duplicados en foros de preguntas y respuestas: se comparan pares de preguntas y se usa el logit de clasificacion para decidir si son equivalentes, aprovechando el afinado especifico en QQP.
- Clasificacion de tickets de soporte en ingles: el modelo asigna una etiqueta a cada secuencia incorporando el encoder afinado dentro de un microservicio que carga el GGUF con `nexterabertv2-cli`.
- Filtrado de contenido en pipelines de ingestión: con 44,2 MiB en Q4_K_M se puede desplegar en un contenedor sin GPU para clasificar pequenos lotes de texto en tiempo real.
- Deduplicacion de bases de conocimiento: comparar titulos o preguntas de un catalogo para reducir entradas redundantes antes de indexarlas.
- Moderacion de comentarios: clasificacion binaria o multiclase de cadenas cortas en servidores sin acelerador, con latencia reducida mediante el kernel int8 del runtime C++.
- Servicios edge o embebidos: el peso de Q4_K_M (44,2 MiB) cabe en dispositivos con memoria limitada y no exige instalar el stack de PyTorch.
- Prototipado rapido de clasificadores sin GPU: la variante F32 o F16 permite usar el modelo actual sin cuantizar en una maquina de escritorio.

## Benchmarks y rendimiento
La model card publica metricas de accuracy frente al modelo fp32 de referencia sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100:

| Formato | Accuracy | Coincidencia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 91,20 | - | - |
| F32 | 91,20 | 100,00 | 1,0000 |
| F16 | 91,20 | 100,00 | 1,0000 |
| Q8_0 | 91,60 | 99,60 | 1,0000 |
| Q6_K | 91,20 | 100,00 | 0,9998 |
| Q5_K_M | 91,20 | 99,60 | 0,9989 |
| Q4_K_M | 91,60 | 99,20 | 0,9976 |

Segun el autor, Q8_0 se mantiene a 0,4 puntos del fp32 y Q4_K_M a 1,3 puntos en los modelos comprobados. En latencia, Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 con una sola secuencia (Core Ultra 7 265K, 18 hilos), y entre 2,0 y 3,5 veces mas rapido con un lote de 8. No se publican resultados de MMLU, GLUE, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware
- VRAM: no aplica; la ejecucion documentada es sobre CPU con el runtime C++.
- Tamanos en disco de los archivos: 240,0 MiB (F32), 122,3 MiB (F16), 67,1 MiB (Q8_0), 55,3 MiB (Q6_K), 49,6 MiB (Q5_K_M) y 44,2 MiB (Q4_K_M).
- RAM estimada: proporcional al tamano del archivo mas las activaciones cuantizadas a 8 bits, no se detalla en la model card.
- GPU recomendadas: no disponible, el runtime documentado es de CPU.
- Cabe en cualquier equipo: incluso en entornos de CPU-only y dispositivos con poca memoria.
- Despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o el binding de Python `nexterabertv2_cpp`); el script `python/nexterabert_v2_gguf.py` del repositorio carga el archivo en el modelo PyTorch (descuantizado, mas pequeno en disco pero no mas rapido).
- Latencia: los tipos cuantizados corren a la misma velocidad entre si porque comparten kernel int8; la model card cita una mejora de 2,3x a 5,0x sobre PyTorch fp32 en Core Ultra 7 265K a 18 hilos.
- No usable con vLLM, TGI, llama.cpp, Ollama ni otras herramientas estandar: la arquitectura no esta integrada en esos runtimes.

## Comparativa con modelos similares

| Parametro | NexteraBERTv2-small-qqp-gguf | NexteraBERTv2-small-qqp (base) | Modelos BERT-small de clasificacion en GGUF |
|---|---|---|---|
| Parametros | 62,0 M | 62,0 M | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | accuracy 91,20-91,60 en validacion | fp32 de referencia, 91,20 | no disponible |
| Licencia | MIT | MIT | no disponible |
| Disponibilidad | GGUF en HF, runtime C++ propio | pesos base en HF | no disponible |

No se identifican en la informacion proporcionada otras alternativas directamente comparables con mediciones publicadas; la comparativa se limita al modelo base y a la variante cuantizada.

## Limitaciones y advertencias
- Solo ingles; no se documenta soporte multilingue.
- El uso de `llama-server` y `llama-embedding` de llama.cpp no funciona con estos archivos, pese a usar el contenedor GGUF; hay que integrar el runtime C++ de NexteraBERTv2.cpp.
- No es un modelo generativo: no produce texto, razonamiento ni codigo; solo logits/clases de clasificacion.
- Riesgo de alucinacion no aplica como tal, pero si puede haber errores de clasificacion propios de un modelo afinado en QQP, especialmente en dominios distintos al entrenamiento.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones mas alla de la validacion de 500 ejemplos.
- La cosa de la licencia es MIT, pero el autor remarca que se aplica la del modelo base; conviene revisar la model card del modelo base para cualquier matiz.
- Si se usa el script de descuantizacion a PyTorch, el autor advierte de que no es mas rapido; solo es mas pequeno en disco.

## Enlaces
- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qqp-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qqp
- Repositorio NexusBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
