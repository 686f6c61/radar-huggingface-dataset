# Yeraldo/AIGC-Detector-mmBERT-v1

## Resumen

AIGC-Detector-mmBERT-v1 es un clasificador de texto bilingue (chino e ingles) disenado para detectar contenido generado por IA. Lo desarrolla el usuario Yeraldo y se construye mediante ajuste fino del modelo base jhu-clsp/mmBERT-base, un encoder tipo ModernBERT con 307,5 millones de parametros. El modelo resuelve un problema de tres clases: distinguir texto humano autentico, texto generado integramente por IA y texto humano revisado o pulido por IA.

Su relevancia radica en que aborda la deteccion de "AI-revised" (texto humano humanizado o parafraseado por modelos), un caso que la mayoria de detectores binarios no cubre, y lo hace con umbrales de calibracion explicitos orientados a controlar la tasa de falsos positivos. Incluye evaluacion extensa en conjuntos dentro de dominio, fuera de dominio, adversariales y de 2026, con comparacion frente a una linea base TF-IDF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (mmBERT) para clasificacion de secuencias |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh), ingles (en), multilingue |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder basado en ModernBERT adaptado a entornos multilingues, y se ajusta como cabeza de clasificacion de tres clases (human, ai_generated, ai_revised). El entrenamiento se realizo sobre el conjunto aigc-v0.1 (v3.1.1) mas datos de aumento procedentes de Hugging Face con auditoria de cero fuga, totalizando 78.635 muestras de entrenamiento con max_length de 512, una epoca, tasa de aprendizaje 5e-05 y label_smoothing de 0.03.

Los datos base (56.694 filas ternarias de entrenamiento) provienen de fuentes como WUJUNCHAO/DetectRL-X (MIT), anyangsong/MAGA y MAGA-cn (MIT, excluyendo wikiHow), WUJUNCHAO/DetectRL-X-Ternary (MIT), OpAI-Bench1/OpAI-Bench (Apache-2.0) y jialinyyzz/humanizer-data. El modelo incorpora calibracion de temperatura y umbrales explicitos (T = 0.6231 en validacion; T = 0.7224 en el conjunto combinado) para fijar tasas de falsos positivos del 1 % y del 0,1 %. La probabilidad de no-humano se calcula como P(non_human) = 1 - softmax(logits / T)[0].

## Capacidades

- Clasificacion ternaria de texto: human, ai_generated y ai_revised.
- Deteccion bilingue chino-ingles con soporte multilingue adicional.
- Calibracion de umbrales para control de falsos positivos (1 % y 0,1 % FPR).
- Robusta frente a ataques adversariales de superficie (homoglifos, espacios en blanco, caracteres de ancho cero, puntuacion zh/en) con recall@0.5 de 1.0 en esos casos.
- Deteccion de texto parafraseado o humanizado por IA (clase ai_revised).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento: es un clasificador puro.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el modelo clasifica articulos y comentarios en tres categorias para marcar contenido generado o revisado por IA antes de su publicacion, con umbrales ajustables segun la tolerancia a falsos positivos.
- Deteccion de fraude academico: en ensayos y trabajos en chino o ingles, permite distinguir entre texto integramente generado por IA y texto humano retocado por IA, gracias a la clase ai_revised y a su AUROC de 0.9956 en validacion de esa categoria.
- Verificacion de originalidad en medios: con 512 tokens de contexto por fragmento, se puede aplicar por parrafos para auditar piezas largas y senalar secciones sospechosas.
- Filtrado de datasets de entrenamiento: integrado en pipelines de curación de datos para eliminar muestras generadas por IA y reducir contaminacion en corpus de entrenamiento propios.
- Analisis forense de comunicaciones: clasificacion de correos, mensajes o informes para detectar asistencia de IA en entornos corporativos o legales.
- Monitorizacion de contenido en foros y redes: procesamiento por lotes de publicaciones en chino e ingles para cuantificar la proporcion de contenido asistido por IA a lo largo del tiempo.
- Evaluacion de herramientas humanizadoras: el modelo permite medir la eficacia de servicios de humanizacion de texto comparando el recall antes y despues del proceso.

## Benchmarks y rendimiento

| Split | n | Baseline AUROC | Model AUROC | Baseline TPR@1%FPR | Model TPR@1%FPR | Bin Macro-F1@0.5 | Ternary Macro-F1 |
|---|---|---|---|---|---|---|---|
| ID Val (0/1) | 5592 | 0.9891 | 0.9995 | 0.8802 | 0.9964 | 0.9952 | 0.6639 |
| ID Test (0/1) | 5578 | 0.9885 | 0.9991 | 0.8688 | 0.9932 | 0.9916 | 0.6613 |
| OOD Unseen Generators (0/1) | 6400 | 0.9773 | 0.9971 | 0.7622 | 0.9794 | 0.9842 | 0.6544 |
| OOD Unseen Domains (0/1) | 6840 | 0.9680 | 0.9952 | 0.5921 | 0.9462 | 0.9748 | 0.6287 |
| Adversarial (0/1) | 2292 | 0.9703 | 0.9711 | 0.7522 | 0.9023 | 0.9445 | 0.6073 |
| 2026 Frontier OOD (0/1) | 987 | 0.8152 | 0.9388 | 0.3948 | 0.7110 | 0.7642 | 0.3739 |
| 2026 ZH Short Dialogue (0/1) | 442 | 0.5645 | 0.4221 | 0.0136 | 0.0000 | 0.3816 | 0.3816 |
| 2026 Commercial Humanizer (0/1) | 633 | 0.6950 | 0.6525 | 0.1805 | 0.1639 | 0.4312 | 0.2516 |
| 2026 ESL Control (0/1) | 700 | 0.9054 | 0.9884 | 0.3750 | 0.8929 | 0.6855 | 0.4710 |
| 2026 ESL Length-Matched 1:1 (0/1) | 112 | 0.9251 | 0.9853 | 0.5000 | 0.8750 | 0.8916 | 0.4790 |
| AI-Revised Val (0/2) | 1848 | 0.9342 | 0.9956 | 0.5087 | 0.9470 | 0.9588 | 0.6384 |
| AI-Revised Test (0/2) | 2128 | 0.9484 | 0.9947 | 0.6100 | 0.9088 | 0.9577 | 0.6383 |
| AI-Revised OOD DeepSeek-V3 (0/2) | 1440 | 0.8922 | 0.9977 | 0.3236 | 0.9597 | 0.9722 | 0.6445 |
| AI-Revised OOD Acad/Novel (0/2) | 1500 | 0.8153 | 0.9527 | 0.1747 | 0.3293 | 0.8893 | 0.5895 |
| AI-Revised OOD Reports (0/2) | 386 | 0.9129 | 0.9586 | 0.3886 | 0.6269 | 0.8661 | 0.8661 |
| AI-Revised OOD GPT-5.6-Luna (0/2) | 1200 | 0.9593 | 0.9980 | 0.5933 | 0.9850 | 0.9833 | 0.9833 |
| AI-Revised OOD Qwen3-8B (0/2) | 94 | 0.9212 | 0.9823 | 0.4681 | 0.8936 | 0.9361 | 0.6235 |

Diagnosticos adicionales publicados:

- Tasa de falsos positivos en ensayos academicos de hablantes no nativos (ESL): FPR@0.5 = 0.0710 y FPR@umbral 1 % de validacion = 0.1148; en el conjunto 1:1 de longitud emparejada, FPR@0.5 = 0.1111 y FPR@umbral = 0.1667.
- Recall adversarial@0.5: backtranslation 0.74, decoder_paraphrasing 0.9725, homoglyph 1.0, punctuation_zh_en 1.0, whitespace 1.0, zero_width 1.0.
- Recall@0.5 frente a humanizadores comerciales: cleverhumanizer 0.2125, rephrasy 0.2833, stealthgpt 0.22, undetectableai 0.0 (n=1), undetectedgpt 0.05, walterwrites 0.2667, writehuman 0.1.
- Tamarillo 2026 (texto IA limpio frente a humanizado): Qwen3-8B clean recall 0.9994 y humanized 0.9962; Phi-4-mini-instruct clean 1.0 y humanized 0.9966.
- Texto largo en chino 2026 (recall@0.5 en texto limpio): Claude Sonnet 0.6765, GLM-5.3 0.6765, GPT-5.6 Luna 0.9429. En pares humanizados, caida de 0.8571 a 0.6571 (drop de 0.2).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,23 GB de pesos mas overhead de activaciones; en fp16/bf16, unos 0,62 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16, como RTX 3050, RTX 4060 o superiores; para procesamiento por lotes de alto rendimiento, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) dado su tamano de 0,6 GB en el repositorio.
- Opciones de despliegue: al ser un modelo safetensors de clasificacion, es compatible con Transformers, TGI, vLLM (para clasificacion), ONNX Runtime y FastAPI con PyTorch. No se menciona soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores de AIGC en la informacion proporcionada. La unica comparacion publicada es frente a una linea base TF-IDF propia del autor (v3.1.1), cuyos resultados se recogen en la tabla de benchmarks. No se han identificado modelos comparables con especificaciones verificables en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento muy bajo en dialogos cortos en chino de 2026: AUROC de 0.4221 y TPR@1%FPR de 0.0, lo que indica una practicamente nula capacidad de deteccion en ese escenario.
- Bajo recall frente a humanizadores comerciales (entre 0.05 y 0.28 segun el servicio), por lo que no es fiable para detectar texto procesado por herramientas de humanizacion.
- Tasa de falsos positivos elevada en textos academicos de hablantes no nativos de ingles (11,48 % al umbral de 1 % FPR), con riesgo de penalizar injustamente a autores no nativos.
- Caida notable de recall en texto largo en chino (0.6765 en Claude Sonnet y GLM-5.3) y en pares humanizados (drop de 0.2).
- Contexto limitado a 512 tokens: textos mas largos deben fragmentarse, lo que puede degradar la precision por perdida de coherencia global.
- La clase ai_revised presenta Macro-F1 ternario bajo en la mayoria de splits (entre 0.25 y 0.66), lo que limita su uso como clasificador ternario fiable.
- Licencia "other": las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse antes de desplegar en produccion.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si existe riesgo de clasificaciones erroneas con confianza alta en dominios no vistos.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin evidencia de adopcion ni validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Yeraldo/AIGC-Detector-mmBERT-v1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Datasets referenciados en la model card (sin URL directa en la informacion disponible): WUJUNCHAO/DetectRL-X, anyangsong/MAGA, WUJUNCHAO/DetectRL-X-Ternary, OpAI-Bench1/OpAI-Bench, jialinyyzz/humanizer-data.
