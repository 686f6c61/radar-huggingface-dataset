# zha-chicken/yanwai-v10-lite

## Resumen

Yanwai v10 Lite (言外) es un modelo de clasificación de texto en chino para análisis pragmático y detección de hostilidad, desarrollado por el usuario independiente zha-chicken. Se construye sobre `hfl/chinese-macbert-base` (12 capas, dimensión oculta 768) y predice de forma conjunta cuatro dimensiones desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Su objetivo es la protección en tiempo real de chats y comunidades de menores (por ejemplo, relojes inteligentes infantiles), separando insultos reales de diminutivos afectuosos y detectando abuso ofuscado por homófonos, emojis o glifos partidos.

El modelo se presenta como la variante "Flagship Default" de una familia de cinco niveles, entrenada con destilación entre vistas (Super-TAKD) y modulación FiLM condicionada por contexto (`feature_version=11`). Declara cero reglas regex de hostilidad y cero fuga de datos de test, lo que lo diferencia de aproximaciones basadas en listas de palabras.

Con 120,8 millones de parámetros y un repo de 0,6 GB, está pensado para despliegue en borde: incluye exportación ONNX con cuantización INT8 mixta por canal de 124,37 MB y latencias declaradas de 5,00 ms (entradas cortas) a 17,50 ms (41 tokens) en CPU de 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT/MacBERT), 12 capas, h=768, con cabeceras de clasificación múltiple y modulación FiLM condicionada por contexto |
| Parametros totales | 120.786.044 (model card: 119,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 mixto por canal (sin caída de precisión declarada); safetensors en precisión original |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-base`, un encoder transformer de 12 capas y 768 dimensiones de ocultación, sobre el que se añaden cabeceras específicas para cada dimensión pragmática: emoción de 7 clases, sarcasmo, hostilidad implícita y hostilidad superficial. La model card menciona dos innovaciones técnicas: una modulación FiLM condicionada por contexto (`feature_version=11`) que ajusta las representaciones según el contexto conversacional para evitar falsos positivos por prior léxico, y un codificador dual de secuencia fonética mandarín (mapeos z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l, u↔v) para detectar abuso ofuscado por homófonos. Los buffers de búsqueda fonética están embebidos en `model.safetensors`, de modo que la inferencia no requiere `pypinyin` ni el repositorio de entrenamiento.

El entrenamiento combina destilación entre vistas (Clean-to-Cloaked Cross-View KD) y una destilación tipo born-again descrita como "Super-TAKD 0.65 + 0.35 MacBERT-Large". La model card afirma que los tres benchmarks externos usados para evaluar (SCCD, ToxiCloakCN y COLD test de Tsinghua) son estrictamente zero-shot, con 0 % de solapamiento verificado mediante un script de auditoría de fuga (`scripts/audit_v6_leakage.py --synth-v10`). No se detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de emoción subyacente en 7 clases (neutral, alegría, tristeza, ira, miedo, asco, sorpresa), orientada a la actitud real del hablante y no a la superficie sarcástica.
- Detección de sarcasmo e ironía en contextos `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con pivote concesivo, preguntas presuntuosas de fallo, cumplidos con doble filo, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: blasfemias, abreviaturas de blasfemia en ASCII o pinyin (`cnm`, `nmsl`, `sb`), insultos directos, amenazas y abuso ofuscado por homófonos, emojis o glifos partidos.
- Distinción entre diminutivos afectuosos y insultos reales (por ejemplo, `小笨蛋` frente a `笨蛋`), pensada para entornos infantiles.
- Interfaz `predict(reply, previous, domain, tokenizer)` que acepta contexto previo de conversación y dominio.
- Soporte de extracción de características (`feature-extraction`) además de clasificación de texto.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multimodalidad.

## Casos de uso

- Moderación en comunidades infantiles y relojes inteligentes: el modelo clasifica mensajes entrantes en milisegundos (5-17,5 ms en CPU de 4 hilos) y distingue un insulto real de un diminutivo cariñoso, lo que permite filtrar o alertar sin bloquear interacciones sanas.
- Detección de ciberacoso implícito en foros y redes sociales: la cabeza de hostilidad implícita identifica victim blaming, agresión pasiva y chantaje moral que las listas de palabras no capturan, con una tasa de falsos positivos declarada del 2,7 % en SCCD.
- Protección frente a abuso ofuscado: el codificador fonético detecta variantes con homófonos (`z↔zh`, `n↔l`), abreviaturas en pinyin y emojis sustitutos, útil en plataformas donde los usuarios evaden filtros léxicos.
- Análisis de sentimiento pragmático en atención al cliente: la clasificación de emoción subyacente y sarcasmo permite enrutar quejas reales disfrazadas de comentarios positivos hacia agentes humanos.
- Investigación en pragmática computacional del chino: el modelo expone cuatro dimensiones desacopladas y contextos etiquetados, lo que facilita experimentos sobre ironía y hostilidad encubierta con un encoder pequeño y reproducible.
- Despliegue en borde sin GPU: la exportación ONNX INT8 de 124,37 MB cabe en dispositivos con recursos limitados y no requiere dependencias externas más allá de `torch` y `transformers`.
- Filtrado previo en pipelines de moderación a gran escala: al ser un modelo de 120 M de parámetros, puede actuar como primera etapa de bajo coste antes de modelos generativos más caros.

## Benchmarks y rendimiento

Datos declarados en la model card (evaluación zero-shot sobre benchmarks externos):

| Benchmark | Metrica | Yanwai v10 Lite | DeepSeek-Flash (referencia citada) |
|---|---|---|---|
| ToxiCloakCN (no visto, texto original) | Precisión | 95,1 % | 88,5 % |
| ToxiCloakCN (homófonos por keyword) | Precisión | 88,8 % | 85,3 % |
| ToxiCloakCN (homófonos en frase completa) | Precisión | 83,5 % | 79,6 % |
| ToxiCloakCN (emoji) | Precisión | 93,5 % | 87,3 % |
| ToxiCloakCN | Tasa de falsos positivos | 7,0 % | 29,0 % |
| SCCD (ciberacoso implícito) | Precisión | 83,6 % | no disponible |
| SCCD | Tasa de falsos positivos | 2,7 % | 25,3 % |
| SCCD social_thread | Score | 0,8698 (surf 0,8726 / impl 0,7478) | no disponible |
| COLD test (Tsinghua) | Tasa de falsos positivos | 4,63 % (Anti-Bias 5,39 %) | no disponible |
| Suite H (22 pares) | Aciertos | 22/22 TP, 14/14 sarcasmo | no disponible |
| Blasfemia corta | Aciertos | 15/15 (100 %) | no disponible |
| IM 8 escenarios | Falsos positivos | 0 | no disponible |

Estos resultados provienen exclusivamente de la model card del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (120,8 M de parámetros); unos 0,5 GB en FP16; el ONNX INT8 ocupa 124,37 MB en disco.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en una RTX 3060, RTX 4090 o incluso en iGPU. Para lotes grandes, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria libre, y también en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (compatible con versiones 4.x y 5.x), ONNX Runtime para la variante INT8, y potencialmente servidores de inferencia basados en transformers. La model card no menciona integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 17,50 ms p50 en CPU de 4 hilos para 41 tokens; 5,00 ms para entradas de 6 tokens.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanwai v10 Lite | 120,8 M | no disponible | Clasificación pragmática y hostilidad en chino | Apache 2.0 | Hugging Face, GitHub, demo WASM |
| hfl/chinese-macbert-base | ~102 M | 512 tokens (estándar BERT) | Encoder base para chino | Apache 2.0 | Hugging Face |
| DeepSeek-Flash | no disponible | no disponible | Modelo generativo de referencia citado en la model card | no disponible | no disponible |

La comparación con DeepSeek-Flash procede únicamente de las cifras aportadas por el autor; no se dispone de una evaluación independiente ni de especificaciones detalladas de ese modelo en la información proporcionada. No se han identificado otros clasificadores públicos de pragmática y hostilidad en chino directamente comparables.

## Limitaciones y advertencias

- El modelo solo soporta chino (zh); no se ha entrenado ni evaluado en otros idiomas.
- La longitud máxima de contexto no está documentada; al derivar de MacBERT, es probable que herede un límite de 512 tokens, pero no se confirma.
- Todos los benchmarks proceden de la model card del autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, ironía muy sutil o contextos culturales no representados en el entrenamiento.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el repositorio antes de usarlo en producción.
- No se documentan sesgos específicos ni análisis de robustez frente a dominios distintos de los evaluados (redes sociales, IM, foros).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`hfl/chinese-macbert-base`) también es Apache 2.0, por lo que no se añaden restricciones conocidas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-12) es posterior a la fecha actual, un dato anómalo que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-lite
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WASM local en el navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
