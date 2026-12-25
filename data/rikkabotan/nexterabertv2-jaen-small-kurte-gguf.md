# RikkaBotan/NexteraBERTv2-JaEn-small-kurte-gguf

## Resumen

NexteraBERTv2-JaEn-small-kurte-gguf es la version cuantizada en formato GGUF del modelo de clasificación de secuencias RikkaBotan/NexteraBERTv2-JaEn-small-kurte, un encoder bilingüe japones-ingles basado en la arquitectura propietaria NexteraBERTv2. Lo publica RikkaBotan, investigador independiente japones, y esta orientado a tareas de clasificacion de texto (pipeline text-classification) mediante un encoder seguido de una cabeza de clasificacion.

El modelo resuelve el despliegue eficiente de un encoder de clasificacion sin depender de PyTorch: los archivos GGUF son autocontenidos (pesos, hiperparametros, tokenizador y cabeza) y se ejecutan en CPU con el runtime C++ NexteraBERTv2.cpp sobre un kernel int8. Destaca porque la cuantizacion reduce el peso de 333,4 MiB (F32) a 59,5 MiB (Q4_K_M) manteniendo alta fidelidad respecto al modelo fp32 (97,2 puntos de acuerdo y coseno 0,9812 en Q4_K_M).

Es relevante ahora por su eficiencia en inferencia: el runtime C++ con Q4_K_M es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 en una sola secuencia (2,0 a 3,5 veces con lote de 8), lo que lo hace util para clasificacion a pie de servidor o en entornos sin GPU. La longitud de contexto y el numero exacto de parametros no estan disponibles en la informacion proporcionada; el sufijo del nombre ("small") y el tamano de los pesos (333,4 MiB en F32) sugieren un encoder de decenas de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2 (transformer bidireccional) con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF autocontenido (pesos, hiperparametros, tokenizador y cabeza) |
| Tamano de pesos | 333,4 MiB (F32) a 59,5 MiB (Q4_K_M) |
| Pipeline | text-classification |
| Libreria | gguf / NexteraBERTv2.cpp |
| Modelo base | RikkaBotan/NexteraBERTv2-JaEn-small-kurte |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de la familia NexteraBERTv2, con una cabeza de clasificacion de secuencia integrada en cada archivo GGUF. Se trata de una cuantizacion del modelo base RikkaBotan/NexteraBERTv2-JaEn-small-kurte (relacion base_model_relation: quantized), por lo que el entrenamiento previo y el afinado corresponden al modelo original; no hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

La innovacion tecnica principal de esta version es el empaquetado GGUF orientado a un runtime C++ especifico (NexteraBERTv2.cpp) que no depende de llama.cpp ni de PyTorch. La cuantizacion solo afecta a las matrices bidimensionales de las capas lineales y a la matriz de embeddings; las normas, nucleos de convolucion, sesgos y demas tensores pequenos permanecen en float32. Los tipos K requieren filas con un numero de pesos multiplo de 256, y el resto de filas usan el tipo uniforme mas cercano segun la regla de llama.cpp. El runtime C++ ademas cuantiza las activaciones de los tipos cuantizados a 8 bits, lo que explica la pequena perdida de precision (Q8_0 a 0,4 puntos de fp32 y Q4_K_M hasta 1,3 puntos). Todos los tipos cuantizados corren a la misma velocidad al compartir kernel int8, y el tipo solo afecta al tamano y la precision.

## Capacidades

- Clasificacion de secuencias de texto (pipeline text-classification) mediante logits de una o dos frases.
- Soporte bilingüe japones-ingles en el mismo modelo.
- Ejecucion en CPU con el runtime C++ NexteraBERTv2.cpp (CLI `nexterabertv2-cli` y binding de Python), sin PyTorch.
- Inferencia sobre kernel int8 para los tipos cuantizados.
- Carga de archivos GGUF tanto en el runtime C++ (decuantizando activaciones a 8 bits) como en el modelo PyTorch original via `python/nexterabert_v2_gguf.py`.
- No soporta tool calling, agentes ni generacion de texto libre: es un encoder de clasificacion, no un modelo generativo.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de resenas y opinion en japones e ingles: el modelo emite logits para una sola secuencia o un par de secuencias, por lo que puede integrarse en colecciones de resenas para moderacion o analisis de sentimiento sin GPU.
- Filtrado de spam y deteccion de contenido no deseado: con pesos de 59,5 MiB en Q4_K_M y ejecucion en CPU sobre kernel int8, cabe en cualquier servidor pequeno y permite clasificar lotes en tiempo almost-instantaneo.
- Moderation de comentarios en foros bilingues: el soporte ja/en cubre comunidades mixtas y la cabeza de clasificacion puede adaptarse a etiquetas de toxicidad o calidad.
- Enrutado de tickets de soporte: dado que la clasificacion de secuencias es rapida en CPU, se puede usar como primer nivel para asignar categorias antes de pasar a un modelo generativo o a un agente.
- Clasificacion de pares de frases (parafraseo, entailment ligero, duplicados): la API `logits(first_sentence, second_sentence)` admite pares, util para deduplicar documentos o buscar duplicados en catalogo.
- Despliegue en entornos edge o sin GPU: al no requerir PyTorch, el binario C++ y el archivo GGUF permiten clasificar texto local en equipos modestos con CPU x86.
- Investigacion sobre cuantizacion: la model card reporta evaluacion de fidelidad de cada tipo GGUF frente a fp32, lo que permite estudiar el compromiso precision-tamano en encoders BERT.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo es un encoder de clasificacion. Si publica una tabla de exactitud frente al modelo fp32, medida en 500 ejemplos de validacion (posiciones enmascaradas para el encoder):

| Tipo de archivo | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 0,9998 |
| Q6_K | 99,20 | 0,9984 |
| Q5_K_M | 98,00 | 0,9952 |
| Q4_K_M | 97,60 | 0,9812 |

Ademas, las pruebas de latencia en CPU (Core Ultra 7 265K, 18 hilos, encoders small en ingles) indican que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 para una secuencia, y entre 2,0 y 3,5 veces para un lote de 8. El runtime C++ cuantiza las activaciones de los tipos cuantizados a 8 bits, lo que implica que Q8_0 queda a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el runtime documentado corre en CPU; el tamano de pesos va de 333,4 MiB en F32 a 59,5 MiB en Q4_K_M).
- GPU recomendadas: no aplica segun la informacion disponible; el autor documenta inferencia en CPU.
- Cabida en GPU consumer: no disponible; los archivos de menor tamano (59,5 MiB Q4_K_M) son lo bastante pequenos como para cargarse con holgura en cualquier GPU, pero no se documenta ese soporte.
- Opciones de despliegue: `nexterabertv2-cli` o binding de Python del runtime C++ NexteraBERTv2.cpp. No funciona con `llama-server` ni `llama-embedding` de llama.cpp porque esa arquitectura no esta soportada alli. Tambien se puede cargar en el modelo PyTorch original mediante `python/nexterabert_v2_gguf.py` (decuantiza; menos espacio en disco pero no mas rapido).
- Latencia y throughput estimados: se reportan mejoras de 2,3x-5,0x (una secuencia) y 2,0x-3,5x (lote de 8) frente a PyTorch fp32 con Q4_K_M en Core Ultra 7 265K con 18 hilos; valores absolutos de latencia no estan disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-kurte-gguf | Encoder NexteraBERTv2 cuantizado | no disponible | 97,6-99,8 de acuerdo con fp32 segun cuantizacion | MIT | GGUF (runtime C++ propio) |
| RikkaBotan/NexteraBERTv2-JaEn-small-kurte | Encoder NexteraBERTv2 original | no disponible | referencia fp32 | MIT | PyTorch |
| Encoders BERT japones-ingles comparables (p. ej. familias multilingual) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos alternativos de la misma categoria; la unica comparativa documentada es con el modelo base sin cuantizar (RikkaBotan/NexteraBERTv2-JaEn-small-kurte), del que esta version deriva.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica en el sentido generativo, pero si en clasificacion pueden producirse etiquetas erroneas y una confianza mal calibrada; la cuantizacion introduce perdida de precision frente a fp32 (hasta 2,8 puntos de acuerdo en Q4_K_M).
- No es un modelo generativo: no genera texto, no soporta tool calling ni agentes; solo emite logits de clasificacion.
- Idiomas limitados a japones e ingles; el rendimiento fuera de esos idiomas no esta documentado.
- La longitud de contexto no esta indicada en la informacion disponible, lo que impide conocer el maximo de tokens por secuencia.
- Compatibilidad: los archivos GGUF solo se cargan en el runtime C++ NexteraBERTv2.cpp (o via el script de decuantizacion a PyTorch); no funcionan en `llama-server` ni `llama-embedding` de llama.cpp.
- La licencia MIT permite uso comercial, pero conviene revisar la model card del modelo base RikkaBotan/NexteraBERTv2-JaEn-small-kurte para confirmar los terminos exactos.
- Los numeros de fidelidad y rendimiento proceden de pruebas del autor con 500 ejemplos de validacion y una CPU concreta (Core Ultra 7 265K, 18 hilos); no hay validacion independiente publicada en la informacion proporcionada.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-kurte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-kurte
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Imagen de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
