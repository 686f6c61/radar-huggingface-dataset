# Uchiha80971/darklearn-150m

## Resumen

darklearn-150m es un transformer a nivel de caracter (char-level) de 170,4 millones de parametros entrenado desde cero por Gaurav Singh Bisht (usuario Uchiha80971) con un metodo propio denominado "layer-to-layer activation training". La arquitectura emplea d_model de 768, 24 capas, 12 cabezas de atencion, longitud de bloque de 256 y un vocabulario de 97 caracteres. El objetivo principal del proyecto no es competir en calidad de lenguaje, sino demostrar que es posible entrenar un modelo de este tamano en una GPU de gama baja (una T4 gratuita de Kaggle) con un pico de memoria de solo 2,294 GB.

El metodo mantiene en GPU unicamente la capa que se esta calculando: los pesos de cada bloque residen en disco en bf16, la pasada forward carga un bloque cada vez y guarda su activacion de entrada, y la backward recarga los bloques en orden inverso recomputando cada forward desde la activacion guardada. Los estados de Adam se almacenan en bf16 en CPU y las actualizaciones se escriben a disco con redondeo estocastico. El intercambio es velocidad por memoria: cada paso tarda unos 20,5 segundos, pero permite entrenar modelos que no cabrian en una tarjeta pequena con entrenamiento convencional.

El checkpoint publicado corresponde al paso 877 de los 3.000 planificados, con una perplejidad de validacion de 3,07. Es un modelo experimental de investigacion, no un asistente listo para produccion: no esta ajustado por instrucciones, no tiene tuning de seguridad y su conocimiento factual es practicamente nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de caracter (d_model 768, 24 capas, 12 cabezas, bloque 256) |
| Parametros totales | 170,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres (longitud de bloque) |
| Tipos de cuantizacion | bf16 (pesos originales); artefacto "smallbite" propietario de 1 bit agrupado + SVD de bajo rango (2,6328 bits/peso) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | binarios bf16 por capa (`block_0.bin` ... `block_23.bin`, `tok_emb.bin`, `pos_emb.bin`, `ln_f.bin`, `lm_head.bin`) con `manifest.json`; artefacto `model.smallbite` + `sidecar.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estandar a nivel de caracter, con embedding de tokens de tamano 97, embedding posicional, 24 bloques y una cabeza de lenguaje final. El entrenamiento se realizo desde cero con el metodo layer-to-layer, disenado por Gaurav Singh Bisht, documentado en el repositorio de GitHub del autor. En este esquema, los pesos de cada bloque viven en disco en bf16; la pasada forward carga un bloque cada vez, guarda su activacion de entrada y lo descarta de la memoria de la GPU; la backward recarga los bloques en orden inverso y recomputa cada forward desde la activacion guardada, de modo que los gradientes son exactos (el autor reporta perplejidad identica a entrenamiento normal en una prueba controlada: 11,75 frente a 11,75). Los estados de Adam se mantienen en bf16 en CPU y las actualizaciones se escriben a disco con redondeo estocastico para no perder actualizaciones pequenas.

Los datos de entrenamiento son una mezcla 50/50 a nivel de caracter de 64 millones de caracteres cada fuente (128 millones en total): TinyStories (CDLA-Sharing-1.0) y Simple Wikipedia (CC BY-SA, contribuyentes de Wikimedia). No se menciona uso de RLHF, DPO ni ninguna fase de ajuste por instrucciones. El checkpoint publicado corresponde al paso 877 de 3.000, con una guarda de sesion de 5 horas, y se describe explicitamente como un checkpoint temprano de prueba de concepto. El artefacto comprimido smallbite (SVD de bajo rango mas residual de 1 bit agrupado) reduce los pesos de 340,94 MB a 56,1 MB (6,08x), con perplejidad de validacion que pasa de 3,07 a 4,54 tras comprimir y a 3,30 tras un ajuste fino de escalas.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, orientada a la reproduccion de estilo narrativo de cuentos infantiles.
- Capacidad limitada de continuacion de frases cortas en estilo enciclopedico, heredada de la porcion de Simple Wikipedia del dataset.
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- Soporte multilingue: solo ingles.
- No tiene modo de razonamiento, vision, audio ni capacidades multimodales.
- No esta ajustado por instrucciones: no responde a preguntas ni sigue ordenes, solo continua texto.
- Entrenamiento con pico de memoria de 2,294 GB en GPU y 0,795 GB en evaluacion, lo que constituye en si mismo una capacidad tecnica destacable del metodo.

## Casos de uso

- Investigacion sobre entrenamiento con memoria reducida: el modelo sirve como referencia reproducible para validar que el metodo layer-to-layer produce gradientes exactos y perplejidad equivalente al entrenamiento convencional. El repositorio incluye `results.json` con las metricas completas.
- Pruebas de concepto de modelos char-level en docencia: permite ilustrar de forma tangible como un transformer aprende estilo narrativo sin tokenizador BPE ni vocabulario subword, con un vocabulario de solo 97 simbolos.
- Experimentos de compresion de pesos: el artefacto smallbite (2,6328 bits/peso, 56,1 MB) es un caso de estudio concreto de SVD de bajo rango combinado con cuantizacion de 1 bit y ajuste fino de escalas, con perplejidad verificada antes y despues.
- Generacion de texto de relleno para pruebas de infraestructura: al ser un modelo pequeno y con un runner propio (`talk_smallbite.py`), resulta util para validar pipelines de inferencia, carga de artefactos y verificacion de hashes SHA-256 sin consumir recursos significativos.
- Benchmark de metodos de entrenamiento por capas: comparar el coste en tiempo por paso (unos 20,5 s, con un 57 % en backward, 27 % en forward y 15 % en optimizador) frente a esquemas de offloading convencionales en tarjetas de 16 GB.
- Reproduccion de experimentos de mezcla de datasets: la combinacion 50/50 de TinyStories y Simple Wikipedia con 128 millones de caracteres permite estudiar como se reparte el aprendizaje entre estilo narrativo y texto enciclopedico en un modelo char-level.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pasos entrenados | 877 de 3.000 planificados (guarda de sesion de 5 h) |
| Loss de entrenamiento | 4,6405 a 1,0363 (cola de 20: 1,0568) |
| Perplejidad de validacion | 3,07 |
| Pico de GPU en entrenamiento | 2,294 GB (Kaggle T4) |
| Pico de GPU en evaluacion | 0,795 GB |
| Tiempo por paso | ~20,5 s (backward 57 %, forward 27 %, optimizador 15 %) |
| Perplejidad tras compresion smallbite | 4,54; 3,30 tras ajuste fino de escalas |
| Tamano comprimido | 56,1 MB (2,6328 bits/peso, 6,08x menor que 340,94 MB en bf16) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,795 GB de pico medido en evaluacion con pesos bf16; el artefacto smallbite de 56,1 MB reduce aun mas el requisito.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el entrenamiento se realizo en una Tesla T4 de Kaggle con 2,294 GB de pico.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores, e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El unico runner publicado es `talk_smallbite.py`, especifico para el artefacto smallbite.
- Latencia y throughput: no disponibles. El unico dato de tiempo es el de entrenamiento (~20,5 s por paso), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nivel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darklearn-150m | 170,4 M | 256 caracteres | Caracter | CC BY-SA 4.0 | Hugging Face, pesos por capa en bf16 y artefacto smallbite |
| karpathy/tinyllamas (Stories-110M) | ~110 M | 2048 tokens | Subword (BPE) | MIT | Hugging Face, pesos estandar |
| roneneldan/TinyStories-33M | ~33 M | 2048 tokens | Subword (BPE) | CDLA-Sharing-1.0 | Hugging Face |

La comparativa se limita a modelos de la misma escala y orientacion a texto narrativo simple. No hay datos de benchmarks comparativos publicados para darklearn-150m en la informacion disponible, por lo que no es posible establecer una comparacion cuantitativa de calidad. Las diferencias estructurales son claras: darklearn-150m opera a nivel de caracter con contexto de 256 caracteres, frente a los modelos TinyStories que usan tokenizacion BPE y contexto de 2048 tokens.

## Limitaciones y advertencias

- Checkpoint temprano: solo 877 de 3.000 pasos planificados; el propio autor lo describe como prueba de concepto de que el metodo entrena un modelo que "habla".
- Los prompts narrativos producen ingles legible, pero los prompts de conocimiento entran en bucles de repeticion (por ejemplo, "the state of the state of the state...").
- Aprendio estilo de cuento, no hechos: el conocimiento factual es practicamente inexistente.
- No esta ajustado por instrucciones, no es un chatbot y no tiene tuning de seguridad; puede generar contenido inapropiado sin filtros.
- Contexto muy corto (256 caracteres), lo que impide mantener coherencia en textos largos.
- Solo ingles; no hay soporte multilingue.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- El artefacto smallbite emplea un formato propietario sin soporte en frameworks estandar; requiere el runner del autor.
- El metodo layer-to-layer es aproximadamente 20,5 s por paso, muy lento frente a entrenamiento convencional; no es adecuado para iteracion rapida.
- Riesgo de alucinacion alto en cualquier tarea que requiera conocimiento del mundo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Uchiha80971/darklearn-150m
- Repositorio del metodo (GitHub): https://github.com/UchihaTheGOD/darklearn
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Simple Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
