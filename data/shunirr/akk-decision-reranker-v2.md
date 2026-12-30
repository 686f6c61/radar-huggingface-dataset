# shunirr/akk-decision-reranker-v2

## Resumen
akk-decision-reranker-v2 es un modelo de reordenacion contextual de candidatos para interfaces de entrada en japones estilo SKK, desarrollado por el usuario de Hugging Face shunirr. No genera texto de forma autorregresiva: recibe un contexto izquierdo, una lectura en kana y una lista de candidatos de un diccionario SKK, y puntua hasta 256 candidatos en una unica pasada no autorregresiva.

El modelo es muy pequeno (10.388.997 parametros, 20,20 MiB en Core ML FP16) y esta optimizado para latencia predecible en escritorio: en CPU Apple M3 alcanza p95 de 4,61 ms y p99 de 7,31 ms sin ningun caso por encima de 20 ms, frente a los picos de 118 ms (p99) de un reordenador autorregresivo de caracteres como referencia. Resuelve la desambiguacion de homofonos en conversion kana-kanji.

Su relevancia practica es la combinacion de precision contextual (Top-1 de 0,7977 en Dev y 0,7831 en Test frente al 0,6900 y 0,6618 del orden de prioridad del diccionario) con una cola de latencia acotada, algo determinante en un IME donde la respuesta debe llegar por debajo de 20 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (`v2_hybrid`): codificador de caracteres y bytes, Context Transformer de 6 capas, Candidate Transformer de 2 capas, late interaction estilo ColBERT y cross-attention MLP |
| Parametros totales | 10.388.997 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 96 tokens maximo de contexto izquierdo; maximo 16 tokens por candidato |
| Tipos de cuantizacion | FP16 y FP32 (bundles Core ML); pesos safetensors en el repositorio |
| Idiomas soportados | japones (ja) |
| Licencia | GPL-3.0 |
| Formato de pesos | Core ML MLProgram (`model.mlpackage`) y safetensors |

Otros datos: vocabulario `akk-char-byte-v1` de 7.188 entradas con tokenizador de caracteres y respaldo por bytes UTF-8; dimensiones ocultas 256, 8 cabezas de atencion, FFN de 768; dimension de late interaction 64. Tamano total del repositorio: aproximadamente 0,1 GB.

## Arquitectura y entrenamiento
La arquitectura, denominada `v2_hybrid`, combina un tokenizador caracter y bytes UTF-8 con un Context Transformer compartido de 6 capas que procesa el contexto izquierdo y la lectura en kana, y un Candidate Transformer independiente de 2 capas que codifica cada candidato a partir de su superficie y su lectura. La puntuacion final agrega pooling anclado en el cursor (cursor-anchored pooling), una compatibilidad de siguiente caracter a 3 caracteres, late interaction tipo ColBERT con dimension 64, una MLP de cross-attention y una interaccion bilineal. El modelo no soporta contexto a la derecha (`supports_right_context = false`).

El calculo se ejecuta en una unica pasada en lote sobre todos los candidatos, sin generacion autorregresiva ni recorrido de tries, lo que explica la ausencia de picos de latencia cuando el numero de candidatos supera 120. El autor recomienda calibrar la salida combinando los logits contextuales con el log-prior del diccionario (priorWeight = 0,25 tras normalizacion z-score por caso) o usar los logits en crudo.

Los datasets declarados en la model card son six colecciones en japones: hotchpotch/fineweb-2-edu-japanese, shi3z/Japanese_wikipedia_conversation_100K, oshizo/japanese-wikipedia-paragraphs, izumi-lab/llm-japanese-dataset, globis-university/aozorabunko-clean y alfredplpl/meguru-30m-japanese-dialogues-long-10k. No se detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; no disponible.

## Capacidades
- Reordenacion contextual de candidatos de diccionario SKK y desambiguacion de homofonos en conversion kana-kanji.
- Puntuacion de hasta 256 candidatos en una sola pasada no autorregresiva.
- Uso de contexto izquierdo y de la lectura en kana para resolver ambiguedades.
- Codificacion conjunta de superficie y lectura de cada candidato.
- Interaccion de late interaction (ColBERT, dim 64) y compatibilidad de siguiente caracter a 3 posiciones.
- Inferencia en Core ML con cuantizacion FP16 y FP32.
- Sin generacion de texto libre, sin segmentacion propia, sin tool calling ni capacidad multimodal; no disponible en la documentacion.
- Solo japones.

## Casos de uso
- IME de escritorio para macOS: el modelo se empaqueta como bundle Core ML y se invoca al pulsar espacio en un IME estilo SKK para reordenar los candidatos del diccionario SKK-JISYO.L en menos de 12 ms en el peor caso medido en CPU M3, manteniendo la sensacion de teclado instantaneo.
- Correccion de homofonos en editors y chats: dado el contexto izquierdo, el modelo puntua las opciones de escritura kanji de una lectura kana y reduce selecciones erroneas del usuario; en la evaluacion pasa del 66,18 % al 78,31 % de Top-1 en Test respecto al orden del diccionario.
- Diseno de teclados y entradas en dispositivos con CPU sin GPU dedicada: el bundle FP16 ocupa 20,20 MiB y un RSS pico de 70,9 MiB, por lo que cabe en un proceso de IME ligero y es compatible con equipos Apple Silicon y x86 de bajos recursos.
- Reordenacion de diccionarios personalizados: el modelo no depende de un vocabulario fijo de palabras, sino del tokenizador caracter y bytes, asi que admite candidatos de diccionarios de usuario o terminologia propia, con la advertencia de aplicar la calibracion de prior log.
- Evaluacion offline de calidad de conversion: integrado en un banco tipo AJIMEE-SKK para comparar cambios de diccionario, prior o modelos usando metricas Top-1, Top-3 y MRR sobre los splits Dev y Test.
- Filtro de prefiltrado en pipelines de conversion japonesa mas complejos: al devolver score para cada candidato en una sola llamada, sirve como etapa de ranking barata delante de modelos mas lentos cuando el conjunto de candidatos es grande (120 o mas entradas).
- Anonimizacion o normalizacion de texto en procesos batch: puntuar variantes de escritura de terminos japoneses para elegir la forma mas probable segun contexto en documentos como Wikipedia o conversaciones, usando los corpora japoneses de referencia con los que se entreno.

## Benchmarks y rendimiento
Evaluacion sobre una adaptacion SKK de AJIMEE-Bench (AJIMEE-SKK), en CPU Apple M3 (`cpuOnly`, deadline de 20 ms, warmup 20, repeat 5 en Dev).

Precision:

| Metodo | Dev MR (N=1.226) Top-1 / Top-3 / MRR | Test MR (N=544) Top-1 / Top-3 / MRR | Test All (N=689) Top-1 / MRR |
|---|---:|---:|---:|
| Prioridad del diccionario | 0,6900 / 0,9192 / 0,8103 | 0,6618 / 0,9081 / 0,7913 | 0,7054 / 0,8076 |
| akk-decision-reranker-v2 (FP16) | 0,7977 / 0,9511 / 0,8765 | 0,7831 / 0,9467 / 0,8673 | 0,8012 / 0,8676 |
| akk-decision-reranker-v2 (FP32) | 0,7985 / 0,9511 / 0,8769 | no disponible | no disponible |
| Mitsume FP16 (CharLM, referencia) | 0,8752 / 0,9780 / 0,9254 | 0,8732 / 0,9761 / 0,9251 | 0,8723 / 0,9133 |

Latencia y memoria (`cpuOnly`, deadline de 20 ms):

| Modelo | Conjunto | p50 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Fallos >20 ms | Tamano / RSS pico |
|---|---|---:|---:|---:|---:|---:|---:|
| akk-decision-reranker-v2 (FP16) | Dev MR (N=1.226) | 1,499 | 4,612 | 7,306 | 12,403 | 0 / 6.130 | 20,20 MiB / 70,9 MiB |
| akk-decision-reranker-v2 (FP16) | Test MR (N=544) | 1,522 | 4,617 | 7,149 | 9,781 | 0 / 2.720 | 20,20 MiB / 71,1 MiB |
| akk-decision-reranker-v2 (FP32) | Dev MR (N=1.226) | 2,813 | 7,505 | 11,521 | 20,741 | 2 / 6.130 | 40,00 MiB / 112,1 MiB |
| Mitsume FP16 (CharLM, packed) | Dev MR (N=1.226) | 1,491 | 4,287 | 118,627 | 264,160 | 110 / 6.130 | 21,45 MiB / 76,0 MiB |
| Mitsume FP16 (CharLM, packed) | Test MR (N=544) | 1,500 | 4,231 | 113,256 | 172,096 | no disponible | 21,45 MiB / 76,0 MiB |

Mitsume obtiene mejor precision (0,8752 frente a 0,7977 de Top-1 en Dev MR), mientras que akk-decision-reranker-v2 es aproximadamente 16 veces mas rapido en p99 y elimina los picos superiores a 20 ms cuando el conjunto de candidatos llega a 120 o mas.

## Requisitos de hardware
- Huella muy reducida: bundle Core ML FP16 de 20,20 MiB y RSS pico de 70,9 MiB; la variante FP32 ocupa 40,00 MiB y alcanza 112,1 MiB de RSS.
- Inferencia en CPU: los datos publicados corresponden a CPU Apple M3 (`cpuOnly`); no se reportan resultados en GPU.
- Cabe en CPU de portatil y escritorio sin GPU dedicada; para entornos CUDA no hay bundle publicado, aunque el modelo se puede ejecutar en PyTorch con pesos safetensors.
- Opciones de despliegue: Core ML MLProgram (principal, con verificacion incluida en `verification.json`), PyTorch para reevaluacion o conversion; no se documenta vLLM, llama.cpp ni Ollama (modelo de ranking, no generativo).
- Latencia medida en CPU M3: p50 de 1,50 ms, p95 de 4,61 ms y p99 de 7,31 ms (FP16), con maximo de 12,40 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Top-1 Dev MR | p99 (ms) | Licencia | Despliegue |
|---|---|---:|---:|---:|---:|---|---|
| akk-decision-reranker-v2 | Reranker de candidatos SKK | 10,39 M | 96 tokens de contexto, 16 por candidato | 0,7977 | 7,306 | GPL-3.0 | Core ML, PyTorch |
| Mitsume FP16 (`sizumita/mitsume-v1-nano` CharLM) | Reranker autorregresivo de caracteres | no disponible | no disponible | 0,8752 | 118,627 | no disponible | Core ML empaquetado |
| Prioridad del diccionario SKK | Heuristica | no aplica | no aplica | 0,6900 | no disponible (deberia ser despreciable) | no disponible | cualquier IME SKK |

Mitsume gana en precision pero su cola de latencia se dispara con mas de 120 candidatos; el orden de prioridad del diccionario es la linea base que el modelo supera en 10,8 a 12,1 puntos porcentuales de Top-1.

## Limitaciones y advertencias
- Solo soporta japones; no hay evaluacion en otros idiomas.
- No usa contexto a la derecha (`supports_right_context = false`), por lo que la desambiguacion depende exclusivamente del texto previo al cursor.
- El contexto esta limitado a 96 tokens y cada candidato a 16 tokens, lo que limita el contexto de frases largas.
- No realiza segmentacion ni conversion de oraciones completas sin segmentar: solo reordena candidatos ya presentes en un diccionario SKK; la evaluacion mide el ranking sobre candidatos conocidos, no la conversion completa.
- Precisión inferior a Mitsume en la misma evaluacion (0,7977 frente a 0,8752 de Top-1 en Dev), por lo que si rige la precision y no la latencia conviene revisar Mitsume.
- Licencia GPL-3.0: el uso comercial en un producto propietario requiere revisar las obligaciones de distribucion; no se ofrece una licencia permisiva alternativa.
- Riesgo de calibracion: el autor recomienda combinar los logits con el prior log del diccionario con priorWeight = 0,25; sin esta calibracion el orden puede degradarse respecto al diccionario.
- Los datos de latencia y precision provienen de una unica plataforma (Apple M3, CPU) y de un banco especifico adaptado a SKK; no hay resultados en GPU ni en cargas de produccion reales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y se creo el 30 de diciembre de 2026; no hay evidencia externa de uso en produccion.
- No se documentan sesgos, ni evaluacion de alucinacion (al ser un reranker sobre candidatos cerrados, el riesgo es de ranking erroneo).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shunirr/akk-decision-reranker-v2
- AJIMEE-Bench: https://github.com/nyanko3141592/AJIMEE-Bench
- AJIMEE-SKK: https://github.com/code-onigiri/AJIMEE-SKK
- Datasets citados: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese, https://huggingface.co/datasets/shi3z/Japanese_wikipedia_conversation_100K, https://huggingface.co/datasets/oshizo/japanese-wikipedia-paragraphs, https://huggingface.co/datasets/izumi-lab/llm-japanese-dataset, https://huggingface.co/datasets/globis-university/aozorabunko-clean, https://huggingface.co/datasets/alfredplpl/meguru-30m-japanese-dialogues-long-10k
