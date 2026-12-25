# RikkaBotan/NexteraBERTv2-small-qnli-gguf

## Resumen

NexteraBERTv2-small-qnli-gguf es el paquete de cuantizaciones GGUF de NexteraBERTv2-small-qnli, un encoder de clasificacion de secuencias afinado para la tarea QNLI (inferencia de lenguaje natural sobre pares de frases, del conjunto GLUE). Lo publica el investigador independiente RikkaBotan y esta pensado para ejecutarse en CPU mediante el runtime C++ NexteraBERTv2.cpp, sin necesidad de PyTorch.

El modelo base tiene 62.002.200 parametros y procesa texto en ingles. El paquete ofrece seis niveles de precision (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), desde 240,0 MiB hasta 44,2 MiB, con lo que la inferencia cabe en cualquier maquina, incluso sin GPU. Es relevante porque demuestra una via de despliegue de encoders clasificadores en entornos de recursos limitados con perdida de accuracy inferior a 0,4 puntos frente a fp32 en Q8_0 y de hasta 1,3 puntos en Q4_K_M.

Cada fichero GGUF es autocontenido (pesos, hiperparametros, tokenizador y cabeza de clasificacion), pero no es compatible con llama.cpp: requiere `nexterabertv2-cli` o su binding de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (familia NexteraBERTv2, variante small) |
| Parametros totales | 62.002.200 |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor GGUF y formatos de cuantizacion de ggml) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de la familia NexteraBERTv2, en concreto la variante small, afinado como modelo de clasificacion de secuencias (pipeline `text-classification`) sobre la tarea QNLI del benchmark GLUE. El modelo base es `RikkaBotan/NexteraBERTv2-small-qnli`, que corresponde al checkpoint afinado; la version GGUF es una cuantizacion de ese mismo checkpoint, realizada con el proyecto NexteraBERTv2.cpp.

En la cuantizacion solo se comprimen los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, bias y demas tensores pequenos permanecen en float de 32 bits. Los formatos K requieren filas multiplos de 256 pesos; para otras filas se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. No se han publicado detalles sobre datos de entrenamiento, numero de tokens, composicion del corpus ni uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Clasificacion de secuencias en ingles, concretamente inferencia de lenguaje natural sobre pares de frases (tarea QNLI).
- Evaluacion de relaciones de implicacion, neutro o contradiccion entre dos oraciones.
- Inferencia en CPU sin dependencias de PyTorch mediante el runtime C++ NexteraBERTv2.cpp.
- Ejecucion con kernel int8 para los tipos cuantizados; todos los tipos cuantizados comparten velocidad porque usan el mismo kernel.
- Integracion en Python mediante binding (`nexterabertv2_cpp`) o carga de GGUF dequantizado en el modelo PyTorch original.
- No dispone de tool calling, generacion de texto, capacidades multimodales ni modo de razonamiento.

## Casos de uso

- Filtrado de pares pregunta-respuesta: el modelo permite determinar si un par de texto tiene relacion de implicacion, utiles en sistemas de busqueda y recuperacion donde se necesita puntuar candidatos.
- Validacion de aserciones en pipelines de informacion: clasificar si una afirmacion se confirma o refuta con una premisa dados en ingles.
- Clasificacion de texto en entornos sin GPU: los ficheros Q4_K_M (44,2 MiB) y Q8_0 (67,1 MiB) caben en cualquier portatil o servidor de bajo consumo y se ejecutan con el runtime C++.
- Preprocesamiento en lotes dentro de pipelines batch: la latencia en CPU con Q4_K_M es entre 2,3 y 5,0 veces menor que el modelo PyTorch fp32 para una secuencia individual, y entre 2,0 y 3,5 veces menor para un lote de 8 (segun datos del proyecto en Core Ultra 7 265K).
- Sistemas empotrados o perimetrales: el modelo de 44,2 MiB puede embeberse en aplicaciones de escritorio o dispositivos de borde para tareas de clasificacion de textos cortos en ingles.
- Prototipado rapido sin infraestructura de GPU: sirve para evaluar aproximaciones de clasificacion QNLI en CPU antes de migrar a un despliegue mayor con el modelo base de mayor tamaño.
- Deduplicacion y comparacion semantica de documentos: utilizar el logit de clasificacion para detectar frases redundantes o implicitas en colecciones de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos proporcionados son de fidelidad de la cuantizacion respecto al modelo fp32, medidos sobre 500 ejemplos de validacion:

| Fichero | Precision | Accuracy | Acuerdo con fp32 | Coseno con fp32 | Tamano |
|---|---|---:|---:|---:|---:|
| PyTorch fp32 | F32 | 91,20 | - | - | - |
| F32 | F32 | 91,20 | 100,00 | 1,0000 | 240,0 MiB |
| F16 | F16 | 91,20 | 100,00 | 1,0000 | 122,3 MiB |
| Q8_0 | 8 bits | 91,20 | 100,00 | 1,0000 | 67,1 MiB |
| Q6_K | 6 bits | 91,40 | 99,80 | 0,9998 | 55,3 MiB |
| Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 91,20 | 99,60 | 0,9996 | 49,6 MiB |
| Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 90,80 | 99,20 | 0,9982 | 44,2 MiB |

La evaluacion de accuracy en el runtime C++ adicionalmente cuantiza las activaciones de los tipos cuantizados a 8 bits; segun el autor, Q8_0 se mantiene dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3 puntos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo cabe en RAM desde 44,2 MiB (Q4_K_M) hasta 240,0 MiB (F32).
- GPU recomendadas: ninguna obligatoria. Cualquier CPU sirve.
- GPU de consumo: el modelo puede ejecutarse en cualquier CPU moderna; en GPU no esta soportado por llama.cpp y el autor no documenta ejecucion en GPU.
- Despliegue: runtime C++ `nexterabertv2-cli` o binding Python `nexterabertv2_cpp` de NexteraBERTv2.cpp. No funciona con `llama-server` ni `llama-embedding`, porque llama.cpp no conoce esta arquitectura. Tambien puede cargarse en PyTorch dequantizado con `python/nexterabert_v2_gguf.py`.
- Latencia y rendimiento: en Core Ultra 7 265K (18 hilos), Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 para una secuencia, y entre 2,0 y 3,5 veces para un lote de 8. Todos los tipos cuantizados rinden a la misma velocidad (comparten kernel int8); solo cambian tamano y precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| NexteraBERTv2-small-qnli-gguf | 62 M | No disponible | Clasificacion QNLI (ingles) | CC-BY-SA-4.0 | GGUF (runtime propio) |
| RikkaBotan/NexteraBERTv2-small-qnli | 62 M | No disponible | Clasificacion QNLI (ingles) | CC-BY-SA-4.0 | PyTorch (base del anterior) |
| Otros portes de BERT/encoder clasificador a GGUF | No disponible | No disponible | Clasificacion de texto | Variable | GGUF (compatibles con llama.cpp en algunos casos) |

No dispongo en la informacion proporcionada de datos numericos de modelos comparables concretos. Puede compararse con el modelo base NexteraBERTv2-small-qnli: misma accuracy (91,20 en fp32) con 44,2 MiB en Q4_K_M frente a un checkpoint PyTorch completo, y mayor velocidad en CPU.

## Limitaciones y advertencias

- Idioma: solo soporta ingles; el uso en castellano u otros idiomas puede producir resultados de baja calidad.
- Tarea especifica: esta afinado para QNLI; no sirve como modelo generativo ni de chat, y no puede usarse como asistente general.
- Contexto: la longitud maxima de contexto no esta documentada; no asumir ventanas largas.
- Compatibilidad: los ficheros no cargan en llama.cpp (`llama-server` o `llama-embedding`) pese a estar en formato GGUF; el usuario debe compilar y usar NexteraBERTv2.cpp.
- Licencia: CC-BY-SA-4.0 impone atribucion y compartir bajo la misma licencia si se crean obras derivadas; revisar las obligaciones antes de integrarlo en productos comerciales.
- Sesgos y alucinacion: al ser un encoder clasificador no genera texto, pero puede fallar en pares de frases fuera de la distribucion de QNLI o con vocabulario especializado; los sesgos del corpus de entrenamiento no se han documentado.
- Cuantizacion de activaciones: el runtime C++ cuantiza activaciones a 8 bits en los tipos cuantizados, lo que introduce una pequena perdida adicional de precision (hasta 0,4 puntos en Q8_0 y 1,3 en Q4_K_M segun el autor).
- No se han publicado datos sobre sobreajuste, calidad de calibracion ni comportamiento fuera del dominio QNLI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qnli
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de rendimiento: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
