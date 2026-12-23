# RikkaBotan/NexteraBERTv2-JaEn-extratiny

## Resumen

NexteraBERTv2-JaEn-extratiny es un codificador bidireccional (encoder) bilingüe japones-inglés de 31,5 millones de parámetros, desarrollado por RikkaBotan y publicado en Hugging Face bajo licencia MIT. Forma parte de la familia NexteraBERT v2, que incluye variantes tiny (52,1M), small (85,8M) y base (164,5M), y está pensado para tareas de comprensión del lenguaje con contexto largo y coste computacional reducido.

El modelo se preentrenó con modelado de lenguaje enmascarado (MLM) sobre 145,5B tokens procedentes de corpus educativos y de alta calidad en japonés e inglés, como FineWeb2-Edu Japanese, FineWeb2-HQ, FineWiki, LLM-JP-Kaken, Ultra-FineWeb-L1, DCLM-Edu y UltraData-Code. Su principal innovación es una arquitectura híbrida de 13 bloques que combina mezcladores lineales en longitud de entrada (MultiheadLily y BGM2S) con atención de ventana deslizante y atención global con SSSMax, lo que permite procesar secuencias largas con un coste muy inferior al de un transformer estándar.

Es relevante ahora porque los codificadores compactos con contexto largo están ganando peso frente a los modelos generativos en tareas de clasificación, extracción y recuperación de información, donde la latencia y el coste por token son críticos. Este modelo ofrece un punto de partida muy ligero (0,3 GB de repositorio) para pipelines de NLP en japonés e inglés, con versiones afinadas publicadas para JGLUE y búsqueda semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder híbrido de 13 bloques: MultiheadLily (6), sliding-window attention 256 tokens (4), full attention con SSSMax (2), BGM2S (1); GQA 4 query / 2 KV heads; 4 skip connections MUDD |
| Parametros totales | 31.469.070 (31,5M, embeddings incluidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo está etiquetado como long-context; la ventana de atención deslizante es de 256 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PyTorch, transformers con custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de codificador híbrida de 13 bloques con anchura 256. Cada bloque contiene un mezclador de tokens seguido de un MLP con activación ReLU al cuadrado. Los mezcladores son de cuatro tipos: seis bloques MultiheadLily (mezclador líquido con gating dependiente de la entrada, derivado de redes de tiempo constante líquido, coste lineal en la longitud de entrada), cuatro bloques de atención de ventana deslizante de 256 tokens, dos bloques de atención global con SSSMax (Stable Scalable-Softmax, que escala los logits de atención con el número de claves para mantener la selectividad en entradas largas) y un bloque BGM2S (mezclador de espacio de estados bidireccional con grouped-query, coste lineal). Todos los bloques de atención y BGM2S usan GQA con 4 cabezas de consulta y 2 de clave/valor, y cuatro conexiones residuales MUDD conectan bloques tempranos con bloques posteriores.

El preentrenamiento se realizó con MLM sobre 145,5B tokens combinando datasets educativos y de alta calidad: hotchpotch/fineweb-2-edu-japanese, epfml/FineWeb2-HQ, HuggingFaceFW/finewiki, hpprc/llmjp-kaken, openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code. No se indica en la información disponible si hubo etapas de RLHF, DPO o ajuste adicional durante el preentrenamiento. La model card publica versiones afinadas para 11 tareas JGLUE, toxicidad y un modelo de embeddings de frases entrenado sobre MS MARCO traducido al japonés.

## Capacidades

- Relleno de máscaras (fill-mask) y modelado de lenguaje enmascarado bidireccional en japonés e inglés.
- Representaciones contextuales de secuencia completa, adecuadas para clasificación, NER, extracción de respuestas y similitud semántica.
- Manejo de contexto largo mediante mezcladores de coste lineal y atención global con SSSMax.
- Bilingüismo japonés-inglés: entrenado explícitamente sobre corpus en ambos idiomas.
- Base para ajuste fino supervisado en tareas JGLUE (JComQA, JCoLA, JNLI, JSICK, JSNLI, KU RTE, JSTS, Livedoor, Toxicity, MARC-ja, WRIME).
- Capacidad de generar embeddings de frases tras ajuste específico (versión msmarco-ja publicada).
- No dispone de tool calling, modo de razonamiento, visión ni audio: es un encoder puro, no un modelo generativo.

## Casos de uso

- Clasificación de textos en japonés e inglés: ajustando una cabeza de clasificación sobre las representaciones del encoder se pueden construir clasificadores de noticias, reseñas o tickets con un coste de inferencia muy bajo (31,5M de parámetros).
- Análisis de sentimiento y detección de toxicidad: la versión afinada toxicity y la métrica WRIME (90,01) muestran que el modelo es adecuado para moderación de contenido en japonés con latencia mínima.
- Búsqueda semántica y recuperación de información: la variante msmarco-ja permite generar embeddings de consultas y documentos para motores de búsqueda neuronal en japonés, con un tamaño de modelo que cabe en cualquier GPU consumer.
- Extracción de respuestas y QA extractivo: la versión jcomqa (75,07 de precisión) sirve como base para sistemas de pregunta-respuesta sobre documentación técnica bilingüe.
- Procesamiento de documentos largos: gracias a los mezcladores lineales y a la atención global con SSSMax, el modelo puede procesar contratos, informes o artículos extensos sin el coste cuadrático de un transformer clásico.
- Clasificación de intenciones en asistentes conversacionales: con 31,5M de parámetros y un repositorio de 0,3 GB, se puede desplegar en CPU o en GPUs de gama baja para enrutar consultas en tiempo real.
- Etiquetado de corpus y preanotación: como encoder rápido, puede generar etiquetas preliminares en pipelines de anotación humana para acelerar la creación de datasets en japonés.

## Benchmarks y rendimiento

Resultados publicados en la model card para JGLUE (conjuntos de test, media de 5 modelos por validación cruzada de 5 folds o 5 semillas; ± es el intervalo de confianza del 95 %):

| Tarea | Métrica | Puntuación |
|---|---|---:|
| JComQA | accuracy | 75,07 ± 0,50 |
| JCoLA | accuracy | 79,57 ± 0,84 |
| JNLI | accuracy | 87,16 ± 0,50 |
| JSICK | accuracy | 88,73 ± 0,36 |
| JSNLI | accuracy | 91,53 ± 0,24 |
| KU RTE | accuracy | 60,24 ± 2,39 |
| JSTS | Spearman | 84,06 ± 0,45 |
| Livedoor | accuracy | 97,77 ± 0,50 |
| Toxicity | accuracy | 86,97 ± 2,33 |
| MARC-ja | accuracy | 95,54 ± 0,20 |
| WRIME | accuracy | 90,01 ± 0,52 |
| **Media (11 tareas)** | | **85,15 ± 0,33** |

Comparación con codificadores de tamaño similar (parámetros con embeddings incluidos):

| Modelo | Params | Media JGLUE |
|---|---:|---:|
| NexteraBERTv2-JaEn-extratiny (este modelo) | 31M | 85,15 ± 0,33 |
| ModernBERT-Ja-30M | 37M | 85,98 |
| NexteraBERTv2-JaEn-tiny | 52M | 85,98 ± 0,26 |
| LINE DistilBERT | 68M | datos parciales en la información disponible |

La model card incluye además gráficas de JGLUE y JMTEB(v2) frente al cómputo estimado de preentrenamiento, pero no se han proporcionado los valores numéricos de JMTEB en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 126 MB solo para pesos (31,5M × 4 bytes), más activaciones; en fp16/bf16, unos 63 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria; también es viable en CPU.
- GPU recomendadas para entrenamiento o ajuste fino: RTX 3090/4090, A100 o H100 si se trabaja con lotes grandes y contexto largo; para inferencia no se requiere GPU dedicada.
- Opciones de despliegue: transformers (con custom_code, ya que la arquitectura no es estándar), y previsiblemente exportación a ONNX o TorchScript; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y los mezcladores lineales, se espera una latencia muy baja en comparación con encoders de 100M+ parámetros.

## Comparativa con modelos similares

| Modelo | Params | Contexto | JGLUE medio | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-JaEn-extratiny | 31M | No disponible (long-context) | 85,15 ± 0,33 | MIT | Hugging Face |
| ModernBERT-Ja-30M | 37M | No disponible | 85,98 | No disponible en la información | Hugging Face |
| NexteraBERTv2-JaEn-tiny | 52M | No disponible (long-context) | 85,98 ± 0,26 | MIT | Hugging Face |
| LINE DistilBERT | 68M | No disponible | Datos parciales | No disponible en la información | Hugging Face |

El modelo se sitúa en la misma franja de rendimiento que ModernBERT-Ja-30M pese a tener menos parámetros, y ofrece una licencia MIT permisiva que facilita el uso comercial. La familia NexteraBERT v2 permite escalar a variantes tiny, small y base manteniendo la misma arquitectura.

## Limitaciones y advertencias

- Es un encoder de relleno de máscaras, no un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Solo soporta japonés e inglés; el rendimiento en otros idiomas no está documentado.
- El contexto máximo efectivo no está especificado en la información disponible; la atención deslizante cubre ventanas de 256 tokens y la atención global con SSSMax está pensada para entradas largas, pero no se publica un límite numérico.
- Los benchmarks JGLUE proceden de ajuste fino supervisado; el rendimiento en dominios fuera de distribución puede degradarse.
- Riesgo de sesgos y alucinaciones en tareas de clasificación: como cualquier modelo entrenado con corpus web, puede heredar sesgos de los datasets de preentrenamiento (FineWeb2, FineWiki, DCLM-Edu, etc.).
- La licencia MIT permite uso comercial sin restricciones, pero el usuario debe verificar las licencias de los datasets de preentrenamiento si redistribuye datos derivados.
- Requiere cargar código personalizado (`custom_code`) en transformers, lo que implica confiar en el repositorio del autor y revisar el código antes de desplegarlo en producción.
- El intervalo de confianza de KU RTE (±2,39) es amplio, lo que indica alta variabilidad en esa tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Variante tiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Variante small: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Variante base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Modelo de embeddings MS MARCO japonés: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-msmarco-ja
- Versiones afinadas JGLUE (jcomqa, jcola, jnli, jsick, jsnli, kurte, jsts, livedoor, toxicity, marc_ja, wrime): disponibles bajo el prefijo https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-
- Referencia de protocolo de evaluación: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Datasets de preentrenamiento: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese, https://huggingface.co/datasets/epfml/FineWeb2-HQ, https://huggingface.co/datasets/HuggingFaceFW/finewiki, https://huggingface.co/datasets/hpprc/llmjp-kaken, https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L1, https://huggingface.co/datasets/HuggingFaceTB/dclm-edu, https://huggingface.co/datasets/openbmb/UltraData-Code
