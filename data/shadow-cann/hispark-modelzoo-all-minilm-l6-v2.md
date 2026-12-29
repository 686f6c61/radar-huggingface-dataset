# shadow-cann/hispark-modelzoo-all-minilm-l6-v2

## Resumen

`shadow-cann/hispark-modelzoo-all-minilm-l6-v2` es un espejo en Hugging Face del modelo de embeddings de frases all-MiniLM-L6-v2 empaquetado para el ecosistema HiSpark de HiSilicon (NPU Hi3516CV610, OpenHarmony). Se trata de un encoder Transformer de 6 capas y 384 dimensiones que convierte frases o parrafos cortos en vectores densos utilizables para similitud semantica, recuperacion de informacion y clustering de texto.

El repositorio no contiene los pesos originales en formato PyTorch o safetensors, sino un modelo compilado (`.om`) cuantizado a A8W8 destinado a ejecucion en el acelerador Hi3516CV610. La model card indica que el modelo es solo para fines de aprendizaje ("仅供参考学习"), lo que limita su uso en produccion.

Es relevante ahora porque muestra el flujo de portabilidad de un sentence-transformer estandar desde el ecosistema Hugging Face hacia el runtime de HiSilicon/SVPNNN en placas OpenHarmony, un nicho con poca documentacion publica. El conteo de descargas del repo es 0 y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 6 capas |
| Parametros totales | 22,467 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrada 1x256 segun el fabricante) |
| Tipos de cuantizacion | A8W8 (activaciones y pesos en 8 bits) |
| Idiomas soportados | zh (etiqueta del repo; la model card describe el modelo original como ingles) |
| Licencia | no disponible (referencia upstream: sentence-transformers/all-MiniLM-L6-v2) |
| Formato de pesos | `.om` (modelo compilado para Hi3516CV610/SVPNNN) |
| Dimension del embedding | 384 |
| Coste computacional | 6.579 GFLOPs |
| Framework | PyTorch (upstream) |
| Sistema operativo soportado | Linux |
| Plataforma de ejecucion | Hi3516CV610 (Hisilicon) |

## Arquitectura y entrenamiento

El modelo original es all-MiniLM-L6-v2: un Transformer encoder de 6 capas con atencion completa, ~22,7 M de parametros y salida de 384 dimensiones, pensado para codificar frases completas y almacenar el vector resultante. El modelo se distribuye en este repositorio como un `.om` compilado con cuantizacion A8W8 para el SDK SVPNNN de HiSilicon, con una entrada fija de 1x256 tokens.

La model card no documenta detalles del entrenamiento del modelo original (corpus, tokens, uso de pares contrastivos o tecnicas como knowledge distillation de MiniLM). No hay informacion sobre RLHF, DPO ni decodificacion especulativa, al no tratarse de un modelo generativo. La unica innovacion tecnica reflejada en la ficha es la propia compilacion para NPU Hi3516CV610 con cuantizacion simetrica A8W8.

## Capacidades

- Generacion de embeddings de frases y parrafos cortos (vector de 384 dimensiones).
- Calculo de similitud semantica entre textos (coseno o producto escalar).
- Recuperacion semantica y reranking de resultados.
- Clustering de documentos cortos.
- Clasificacion de texto derivada de embeddings.
- Entrada con longitud fija de 256 tokens.
- Sin soporte documentado de tool calling, agentes, vision, audio, thinking mode ni decodificacion generativa.
- El modelo original esta entrenado principalmente en ingles; la etiqueta "zh" del repo se refiere a la ficha del portal HiSilicon, no a capacidad multilingue demostrada.

## Casos de uso

- Busqueda semantica en dispositivos OpenHarmony: el modelo generaria embeddings de consultas y documentos cortos en la propia placa Hi3516CV610, sin depender de la nube, aprovechando la ventana de 256 tokens.
- Reranking local de resultados de busqueda: recibe pares consulta-pasaje de longitud corta y ordena por similitud coseno, con un coste de 6,579 GFLOPs por inferencia, adecuado para dispositivos de borde.
- Deduplicacion de mensajes o titulos en aplicaciones IoT: agrupar por similitud semantica textos cortos recibidos por el dispositivo.
- Clasificacion de intenciones en asistentes de voz locales: los embeddings de la transcripcion se compararian contra prototipos de intencion almacenados en la NPU.
- Filtrado de contenido en tiempo real en un gateway de borde: detectar mensajes similares a una lista de referencia usando vectores precalculados.
- Prototipado de pipelines de embeddings en entornos HiSilicon: util para validar el flujo SVPNNN y la cuantizacion A8W8 antes de portar otros modelos mas grandes.
- Evaluacion academica de mecanismos de despliegue en NPU: siendo su uso declarado "solo para aprendizaje", encaja en trabajos de investigacion sobre cuantizacion e inferencia en Hi3516CV610.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye datos de MMLU, MTEB, HumanEval, GSM8K ni metricas de similitud semantica para la version compilada.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en el SoC HiSilicon Hi3516CV610.
- VRAM / memoria: no disponible en la informacion publicada; el modelo pesa 0,1 GB en disco (probablemente incluye ficheros auxiliares) y esta cuantizado A8W8.
- No hay datos de compatibilidad con GPU NVIDIA ni con GPUs de consumo (RTX 4090, etc.); el `.om` requiere el runtime SVPNNN de HiSilicon.
- Opciones de despliegue documentadas: runtime de HiSilicon para `.om` (SDK SVPNNN). No se contempla vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entrada fija 1x256; la conversacion o batch dinamicos no estan documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| all-MiniLM-L6-v2 (upstream, sentence-transformers) | ~22,7 M | 256 tokens | 384 | Apache 2.0 (upstream) | Hugging Face, safetensors/PyTorch |
| shadow-cann/hispark-modelzoo-all-minilm-l6-v2 (este) | ~22,47 M | 256 tokens | 384 | no disponible (uso declarado: solo aprendizaje) | `.om` para Hi3516CV610 |
| all-MiniLM-L12-v2 | ~33,4 M | 256 tokens | 384 | Apache 2.0 (upstream) | Hugging Face |
| paraphrase-MiniLM-L3-v2 | ~17,6 M | 128 tokens | 384 | Apache 2.0 (upstream) | Hugging Face |

Las cifras de los modelos comparables provienen de sus fichas publicas; el rendimiento MTEB de este port no esta verificado.

## Limitaciones y advertencias

- La model card declara "该模型仅供学习" (uso exclusivo para aprendizaje), lo que impide asumir uso comercial libre aunque el modelo upstream sea Apache 2.0.
- La licencia del repositorio no esta declarada explicitamente; hay que remitirse a la del modelo upstream (sentence-transformers/all-MiniLM-L6-v2, Apache 2.0) y, en todo caso, a la restriccion de uso del portal HiSilicon.
- Sesgos: no documentados en la ficha; los modelos de embedding heredan sesgos del corpus de entrenamiento (en general datos web en ingles).
- Riesgo de alucinacion: bajo, al no ser un modelo generativo; el riesgo principal es dar por similar un texto cuando los embeddings no son fiables fuera del dominio.
- Idioma: el uso principal es ingles en el modelo original; la etiqueta "zh" no garantiza buen rendimiento en chino.
- Longitud de entrada limitada a 256 tokens: frases más largas se truncan o requieren segmentacion.
- Dependencia del runtime propietario SVPNNN y de la NPU Hi3516CV610; el `.om` no es portable a otras plataformas sin recompilacion.
- Verificar la fidelidad numerica tras la cuantizacion A8W8: la ficha no reporta perdida de precision.
- El repositorio es un espejo generado el 2026-03-27 desde el portal HiSilicon, no mantenido por los autores originales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-all-minilm-l6-v2
- Upstream en sentence-transformers: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Portal HiSilicon (mirror): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=loa1pvkp2000
- Repositorio HiSpark modelzoo: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/nlp/all-MiniLM-L6-v2
