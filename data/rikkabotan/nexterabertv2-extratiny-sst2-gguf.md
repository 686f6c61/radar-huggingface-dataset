# RikkaBotan/NexteraBERTv2-extratiny-sst2-gguf

## Resumen
NexteraBERTv2-extratiny-sst2-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-extratiny-sst2, afinado sobre SST-2 (analisis de sentimiento en ingles) y desarrollado por el investigador independiente RikkaBotan. El modelo parte de una arquitectura encoder denominada NexteraBERTv2, con 19.558.420 parametros totales, y se distribuye como archivos autocontenidos que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico contenedor GGUF.

La particularidad principal es que estos GGUF no se cargan en llama.cpp: la arquitectura NexteraBERTv2 no es reconocida por `llama-server` ni `llama-embedding`. En su lugar, se ejecutan en CPU mediante el runtime en C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), sin necesidad de PyTorch, con kernels int8 para los tipos cuantizados. El repositorio ocupa 0,2 GB y ofrece seis variantes de precision (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que reducen el tamano desde 78,0 MiB hasta 15,5 MiB con una degradacion de precision inferior a 1,3 puntos frente a fp32.

Su relevancia actual reside en la combinacion de un modelo encoder muy pequeno (19,5 M de parametros) con una cuantizacion de 4 a 8 bits y un runtime C++ sin dependencias de PyTorch, lo que permite clasificacion de texto en CPU con latencias bajas y huella de disco minima, adecuada para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NexteraBERTv2) con cabeza de clasificacion de secuencias |
| Parametros totales | 19.558.420 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (ggml); runtime propietario NexteraBERTv2.cpp |

## Arquitectura y entrenamiento
El modelo es un encoder de tipo Transformer bajo la arquitectura NexteraBERTv2, con 19.558.420 parametros, seguido de una cabeza de clasificacion de secuencias. El checkpoint base, RikkaBotan/NexteraBERTv2-extratiny-sst2, esta afinado para la tarea SST-2 (analisis de sentimiento binario en ingles). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO en el afinado.

La innovacion principal de este repositorio es el proceso de cuantizacion: solo los pesos bidimensionales de las capas lineales y la matriz de embeddings se cuantizan, mientras que las normas, kernels de convolucion, biases y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas multiplos de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. El runtime C++ cuantiza ademas las activaciones a 8 bits, por lo que Q8_0 se mantiene a 0,4 puntos de fp32 y Q4_K_M a 1,3 puntos. Todos los tipos cuantizados comparten el mismo kernel int8, de modo que la velocidad no varia entre ellos: solo cambian el tamano del archivo y la precision.

## Capacidades
- Clasificacion de secuencias en ingles (tarea SST-2 de analisis de sentimiento binario).
- Inferencia en CPU mediante el runtime C++ NexteraBERTv2.cpp, sin PyTorch ni GPU.
- Salida de logits mediante `model.logits("first sentence", "second sentence (or omit)")`, con modo de pares de frases opcional.
- Ejecucion de todos los tipos cuantizados sobre el mismo kernel int8, con rendimiento constante entre Q8_0 y Q4_K_M.
- Carga de archivos GGUF en un modelo PyTorch descomprimido mediante `python/nexterabert_v2_gguf.py` (util para verificar precision, no para rendimiento).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.
- Soporte multilingue limitado al ingles (en).

## Casos de uso
- Analisis de sentimiento en pipelines de evaluacion de resenas en ingles: el modelo clasifica cada texto en positivo o negativo con 92,20 % de precision en la validacion de 500 ejemplos, y el archivo Q4_K_M ocupa 15,5 MiB, lo que permite desplegarlo en contenedores pequenos.
- Clasificacion de comentarios en tiempo real en servicios de bajo trafico: con Q4_K_M ejecutado en CPU mediante `nexterabertv2-cli`, se evita GPU y se obtiene una latencia entre 2,3x y 5,0x menor que PyTorch fp32 en un Core Ultra 7 265K con 18 hilos.
- Deteccion de polaridad en moderacion de foros o correos: el modelo usa el modo de pares de frases (`model.logits("first sentence", "second sentence")`) para tareas de similitud o comparacion de textos, si el afinado SST-2 lo admite en produccion.
- Filtrado de calidad en conjuntos de datos en ingles: procesar en batch de 8 ofrece una aceleracion de 2,0x a 3,5x frente a PyTorch fp32, util para clasificar grandes volumenes sin depender de GPU.
- Despliegue en dispositivos sin Python ni PyTorch: al ejecutarse en el runtime C++ con `cmake -B build && cmake --build build --config Release -j`, se integra en sistemas embebidos o servidores con restricciones de dependencias.
- Ordenacion y enrutado de tickets de soporte en ingles: la precision de 91,80 % en Q4_K_M frente a 92,20 % en fp32 permite clasificar el sentimiento de mensajes entrantes con una perdida menor de 1,3 puntos.
- Evaluacion comparativa de cuantizacion: los seis formatos permiten medir en produccion el compromiso entre tamano (78,0 MiB en F32 frente a 15,5 MiB en Q4_K_M) y agreement con fp32 (100,00 % en F32 frente a 99,20 % en Q4_K_M).

## Benchmarks y rendimiento
Se presentan datos de precision de la model card sobre 500 ejemplos de validacion; las puntuaciones multiplicadas por 100.

| Formato | Precision | Agreement con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 92,20 | - | - |
| F32 | 92,20 | 100,00 | 1,0000 |
| F16 | 92,20 | 100,00 | 1,0000 |
| Q8_0 | 92,00 | 99,80 | 0,9998 |
| Q6_K | 92,00 | 99,80 | 0,9993 |
| Q5_K_M | 92,00 | 99,80 | 0,9990 |
| Q4_K_M | 91,80 | 99,20 | 0,9883 |

Datos de velocidad documentados: en CPU (Core Ultra 7 265K, 18 hilos) con un encoder en ingles de tamano extratiny, Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 para una secuencia, y entre 2,0x y 3,5x para un batch de 8. No se publican cifras absolutas de latencia o throughput, ni resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: 0 MB; el modelo se ejecuta en CPU con el runtime C++ NexteraBERTv2.cpp.
- GPU recomendadas: no aplica (no se documenta soporte de GPU).
- Cabe en consumer GPU: no es el objetivo; el despliegue es en CPU. El archivo Q4_K_M de 15,5 MiB y el F32 de 78,0 MiB caben en cualquier almacenamiento convencional.
- Opciones de despliegue: `nexterabertv2-cli` y su binding de Python (build con `cmake -B build && cmake --build build --config Release -j`), y `python/nexterabert_v2_gguf.py` para cargar en PyTorch descomprimido. No es compatible con `llama-server`, `llama-embedding`, vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; se documenta una aceleracion de 2,3x a 5,0x (una secuencia) y de 2,0x a 3,5x (batch de 8) respecto a PyTorch fp32 en Core Ultra 7 265K con 18 hilos.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada (no hay puntuaciones de referencia de otros encoders de clasificacion de sentimiento con los que contrastar parametros, contexto, rendimiento y licencia). Las alternativas de referencia serian otros encoders pequenos afinados en SST-2, pero no se incluyen cifras verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-sst2-gguf | 19.558.420 | no disponible | 92,20 (fp32) / 91,80 (Q4_K_M) | MIT | Hugging Face (203 descargas) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: no se documentan analisis de sesgos; al estar entrenado solo en ingles y en SST-2, el modelo puede reflejar los sesgos del corpus de resenas.
- Riesgo de alucinacion: el modelo es un clasificador de secuencias, no un generador; no produce texto libre, pero puede asignar etiquetas erroneas en entradas fuera de dominio.
- Limitaciones de contexto e idioma: solo soporta ingles (en) y no se especifica la longitud maxima de contexto; no debe usarse con otros idiomas ni con entradas muy largas sin validacion.
- Restricciones de licencia: MIT, permisiva para uso comercial; la model card indica que cuantizar los pesos no cambia sus terminos.
- Compatibilidad: los archivos GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`) porque la arquitectura NexteraBERTv2 no es conocida; es obligatorio usar NexteraBERTv2.cpp.
- Dependencias de despliegue: requiere compilar el runtime C++ o instalar el binding de Python; no funciona con los ecosistemas habituales de llama.cpp, vLLM, Ollama o TGI.
- Precision: Q4_K_M pierde 0,4 puntos de precision y tiene un agreement del 99,20 % con fp32; para aplicaciones sensibles a la exactitud conviene usar Q8_0 o F16.
- Caveat para produccion: el modelo tiene solo 19,5 M de parametros y esta afinado especificamente en SST-2; su generalizacion a otras tareas de clasificacion no esta documentada.

## Enlaces
- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-sst2-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-sst2
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Otro modelo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en
- Logo: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
- X (Twitter) del autor: https://twitter.com/peony__snow
