# RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-kurte-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder fine-tuneado para tareas de clasificacion de texto en japones e ingles, derivado de la arquitectura NexteraBERTv2, y distribuido en seis niveles de cuantizacion que van desde F32 sin cuantizar hasta Q4_K_M de 4 bits.

El paquete es relevante porque demuestra un flujo de cuantizacion GGUF fuera del ecosistema llama.cpp: los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura no es reconocida por llama.cpp, por lo que se cargan mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch. Cada fichero es autocontenido e incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion.

El modelo base es de tamano "extratiny" y el repositorio completo ocupa 0,3 GB, lo que lo hace adecuado para entornos con recursos muy limitados. La licencia es MIT y el pipeline declarado es `text-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder de tipo transformer, segun la nomenclatura del autor) |
| Parametros totales | no disponible (etiquetado como "extratiny"; el fichero F32 pesa 126,0 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml; carga via NexteraBERTv2.cpp) |

## Arquitectura y entrenamiento

El modelo es un encoder de tipo transformer orientado a clasificacion de secuencias, segun la etiqueta `nexterabert_v2` y el `pipeline_tag: text-classification`. El autor indica que se trata de un modelo fine-tuneado de clasificacion de secuencias, pero no se publican en la informacion disponible el numero exacto de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto soportada.

No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada es el propio proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Las cuantizaciones de tipo K requieren filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

## Capacidades

- Clasificacion de texto (sequence classification) en japones e ingles, con soporte para pares de frases o frase unica en el tokenizador.
- Inferencia sobre posiciones enmascaradas propia de un encoder.
- Cuantizacion en seis niveles con fidelidad medida frente al modelo fp32: F32 y F16 con acuerdo del 100,00 %, Q8_0 con 99,20 %, Q6_K con 98,80 %, Q5_K_M con 96,40 % y Q4_K_M con 97,00 %.
- Carga autocontenida de pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico fichero GGUF.
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Clasificacion de resenas o comentarios en japones e ingles: el modelo recibe un texto y devuelve logits de clasificacion; su tamano "extratiny" permite ejecutarlo en CPU o en GPU de gama baja para filtrar grandes volumenes de texto en tiempo casi real.
- Moderacion de contenido en foros bilingues ja/en: al soportar ambos idiomas con un unico modelo, se evita mantener dos clasificadores separados y se simplifica el despliegue.
- Enrutamiento de tickets de soporte: el encoder puede etiquetar cada ticket con una categoria y dirigirlo al equipo correspondiente, con un coste de inferencia minimo gracias a los ficheros Q4_K_M de 24,4 MiB.
- Deteccion de pares de frases relacionadas (parafrasis, duplicados, similitud): el tokenizador acepta dos frases como entrada, lo que permite tareas de comparacion de pares en un pipeline de deduplicacion.
- Clasificacion en entornos embebidos o edge: el fichero Q4_K_M de 24,4 MiB y el Q5_K_M de 27,8 MiB caben en dispositivos con poca memoria y se cargan mediante el script de Python de NexteraBERTv2.cpp.
- Investigacion y prototipado rapido: al ser un modelo MIT de bajo coste, sirve como linea base para experimentos de clasificacion ja/en antes de escalar a modelos mayores.
- Evaluacion de cuantizacion: los datos de acuerdo y coseno frente a fp32 permiten usar el repositorio como referencia para medir el impacto de cada nivel de cuantizacion en tareas de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla de rendimiento proporcionada por el autor mide la fidelidad de cada cuantizacion frente al modelo fp32 sobre 500 ejemplos de validacion:

| Tipo de fichero | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,20 | 0,9998 |
| Q6_K | 98,80 | 0,9988 |
| Q5_K_M | 96,40 | 0,9958 |
| Q4_K_M | 97,00 | 0,9915 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 24,4 MiB (Q4_K_M) y 126,0 MiB (F32) solo para los pesos; hay que sumar la memoria de activaciones, que no se documenta.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamano; el modelo cabe en tarjetas de gama baja e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU actual, dado que el fichero mas grande pesa 126,0 MiB.
- Opciones de despliegue: no funciona en `llama-server` ni `llama-embedding` de llama.cpp porque llama.cpp no reconoce esta arquitectura; la carga se realiza con `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el propio autor mantiene otros modelos de la familia NexteraBERT (por ejemplo, NexteraBERT-Mezzoforte-220M-en), pero no se han incluido sus especificaciones en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-kurte-gguf | no disponible ("extratiny") | no disponible | MIT | GGUF |
| NexteraBERT-Mezzoforte-220M-en | 220M (segun el nombre) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es compatible con llama.cpp: los ficheros GGUF no cargan en `llama-server` ni en `llama-embedding`; es obligatorio usar el script de carga de NexteraBERTv2.cpp.
- Solo cubre japones e ingles; no hay soporte documentado para otros idiomas.
- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones de robustez.
- Al ser un modelo de clasificacion, no genera texto ni soporta tool calling, agentes ni razonamiento multi-paso.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de entradas largas.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales del modelo base ni del proceso de fine-tuning.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
