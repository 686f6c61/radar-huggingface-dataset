# Tamarillo/ai-text-forensics-guard-tiny-en

## Resumen

Tamarillo/ai-text-forensics-guard-tiny-en (v2.1) es un clasificador binario de texto disenado para detectar si un texto en ingles ha sido generado por un modelo de lenguaje o escrito por un humano. Lo desarrolla Tamarillo y se construye sobre jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32 millones de parametros. La salida es binaria: `0 = human`, `1 = ai_generated`. Su proposito es servir como guardrail de bajo coste en pipelines de observabilidad, seguridad y moderacion de contenido, donde hace falta clasificar grandes volumenes de texto con latencia minima.

La relevancia de esta version radica en su eficiencia: con solo 32 millones de parametros alcanza un ROC-AUC medio de 0,9676 en un compuesto estrictamente fuera de distribucion de seis suites, superando a su version anterior (0,9468) y acercandose a variantes 4,7 y 12,4 veces mas grandes de la misma familia. Ademas, esta disenado especificamente para resistir tecnicas de "humanizacion" adversarial y para reducir falsos positivos sobre textos escritos por hablantes no nativos de ingles (ESL), un problema endemicamente comun en los detectores de IA.

El modelo esta entrenado para contextos de 2.048 tokens, con una ventana nativa RoPE de 8.192, se distribuye en safetensors y ONNX, y funciona en CPU en torno a 9 ms por inferencia (FP32) o 8,6 ms (INT8). Su licencia Apache-2.0 y su compatibilidad con Transformers.js lo hacen apto tanto para despliegues servidor como para ejecucion en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), `ModernBertForSequenceClassification` |
| Parametros totales | 32.031.746 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos via RoPE |
| Tipos de cuantizacion | FP32, FP16, INT8 (ONNX); safetensors en precision completa |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye ONNX FP16 para navegador) |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Tarea | Clasificacion de texto binaria (humano / IA) |
| Etiquetas de salida | `0 = human`, `1 = ai_generated` |
| Tamano del repo | 1,2 GB |
| Requiere `trust_remote_code` | No |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parametros afinado para clasificacion de secuencias. Emplea atencion bidireccional estandar con RoPE, lo que le permite extender la ventana de contexto hasta 8.192 tokens aunque el entrenamiento se realizo con 2.048. La cabeza de clasificacion produce logits binarios sin calibracion posterior (las metricas publicadas usan softmax crudo con `T = 1.0`).

El entrenamiento de la version v2.1 introduce destilacion de conocimiento desde el modelo mayor de la familia (`base-en`, 396M de parametros) mediante tres mecanismos combinados: destilacion de caracteristicas en la penultima capa (1024 dimensiones), destilacion de logits suavizados y una funcion de perdida BCE balanceada orientada a bajos FPR (`fp_weight=1.40`). A esto se anade una perdida KL emparejada sobre pares humano/IA humanizado. Los datos de entrenamiento provienen de los datasets Tamarillo/ai-text-forensics-2026, liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset.

## Capacidades

- Deteccion binaria de procedencia textual: clasifica un fragmento como escrito por humano o generado por IA.
- Robustez frente a "humanizadores": entrenado contra texto de IA pasado por herramientas de humanizacion adversarial (evaluado con Phi-4-mini humanizado).
- Baja tasa de falsos positivos sobre hablantes no nativos de ingles (ESL): FPR del 4,8 % sobre ensayos IELTS reales, sin fuga de entrenamiento de ese corpus.
- Generalizacion a generadores no vistos: evaluado sobre familias como DeepSeek-R1-Distill-Llama-8B no presentes en entrenamiento.
- Manejo de contextos largos: hasta 2.048 tokens entrenados, 8.192 nativos.
- Ejecucion en navegador: exportacion ONNX FP16 (61,3 MB) compatible con Transformers.js.
- Inferencia en CPU de baja latencia: aproximadamente 9,1 ms FP32 y 8,6 ms INT8.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido generado por usuarios: clasificar envios en foros, comentarios o formularios para marcar posible contenido generado por IA antes de revision humana, gracias a su latencia de milisegundos en CPU.
- Guardrail en pipelines de observabilidad: integrar el clasificador como paso previo en sistemas que monitorizan trafico de texto (por ejemplo, logs de aplicaciones LLM) para detectar salidas sinteticas o abusos.
- Verificacion academica asistida: prefiltrar ensayos y trabajos para senalar casos sospechosos, con la cautela de que la decision final debe ser humana y de que el modelo solo cubre ingles.
- Deteccion de granjas de contenido: procesar lotes masivos de articulos o resenas para identificar produccion automatizada a escala, aprovechando el bajo coste por inferencia del modelo de 32M.
- Proteccion contra fraude en resenas y marketplace: detectar resenas de producto o testimonios generados por IA, con la ventaja de su baja tasa de falsos positivos sobre hablantes no nativos, que de otro modo serian penalizados injustamente.
- Analisis forense de documentos: como primera pasada en flujos de peritaje digital para priorizar documentos sospechosos antes de un analisis mas profundo.
- Filtrado en navegador o extension: desplegar el ONNX FP16 via Transformers.js para clasificar texto en el cliente sin enviar datos a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Softmax crudo sin calibrar, `T = 1.0`.

| Suite (estrictamente OOD) | ROC-AUC | TPR@5%FPR |
|---|---:|---:|
| Humanizer-2026 (Phi-4-mini humanizado, n=1.200) | 0,998 | 0,99 |
| DeepSeek-R1-Distill-Llama-8B (n=1.554) | 0,997 | 0,99 |
| RAID Unseen Models (n=970) | 0,991 | 0,96 |
| RAID Unseen Domains (recipes + poetry, n=1.200) | 0,868 | 0,41 |
| RAID Unseen Attacks (n=796) | 0,989 | 0,95 |
| dmitva (n=1.600) | 0,962 | 0,84 |
| **OOD-6 media (macro sin ponderar)** | **0,9676** | **0,8583** |

Metricas adicionales declaradas:

| Evaluacion | Metrica | Valor |
|---|---|---:|
| Humanized AI vs. IELTS ESL (OOD, n=1.500) | ROC-AUC | 0,9916 |
| Humanized AI vs. IELTS ESL (OOD, n=1.500) | TPR@5%FPR | 0,9833 |
| Humanized AI vs. IELTS ESL (OOD, n=1.500) | Macro-F1 | 0,9372 |
| ESL human FPR audit (n=1.200) | FPR@0,50 (logits crudos) | 0,0475 |
| DeepSeek-R1-Distill-Llama-8B (OOD, n=1.554) | ROC-AUC | 0,997 |
| DeepSeek-R1-Distill-Llama-8B (OOD, n=1.554) | TPR@5%FPR | 0,994 |

Comparativa interna de la familia segun la model card: `small-en` v2 (149,6M) obtiene OOD-6 medio 0,9659 / 0,857; `base-en` v2 (395,8M) obtiene 0,971 / no disponible en el fragmento. El modelo tiny v2.1 supera al small en AUC medio y se acerca al base con 12,4 veces menos parametros.

## Requisitos de hardware

- VRAM estimada: aproximadamente 130 MB en FP32 (32M parametros x 4 bytes), unos 65 MB en FP16 y unos 33 MB en INT8. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) acelera el procesamiento por lotes, pero no es necesaria.
- Cabe en GPU consumer: si, en todas, incluida la gama integrada.
- Opciones de despliegue: transformers (pipeline), ONNX Runtime, Transformers.js (navegador), text-embeddings-inference segun tags; compatible con endpoints. No se menciona soporte explicito de vLLM o llama.cpp (no aplica a un encoder de clasificacion).
- Latencia y throughput: aproximadamente 9,1 ms por inferencia en CPU FP32 y 8,6 ms en INT8, segun el autor. El throughput por lotes no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-6 AUC / TPR@5% | Licencia | Notas |
|---|---:|---:|---|---|---|
| Tamarillo tiny-en v2.1 (este) | 32,0M | 2.048 (8K) | 0,9676 / 0,858 | Apache-2.0 | Version mas ligera de la familia |
| Tamarillo small-en v2 | 149,6M | 2.048 (8K) | 0,9659 / 0,857 | Apache-2.0 | 4,7x mas grande |
| Tamarillo base-en v2 | 395,8M | 2.048 (8K) | 0,971 / no disponible | Apache-2.0 | 12,4x mas grande; profesor de la destilacion |
| desklib/ai-text-detector-v1.01 | no disponible | no disponible | no disponible | no disponible | FPR ESL del 49,5 % segun la model card |
| fakespot (detector) | no disponible | no disponible | no disponible | no disponible | FPR ESL del 24,8 % segun la model card |

Los datos de comparacion de desklib y fakespot provienen de la model card del autor; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas; su uso en castellano u otras lenguas no esta respaldado.
- Riesgo de falsos positivos sobre hablantes no nativos: aunque el FPR es bajo (4,8 %), sigue existiendo y puede penalizar a autores legitimos; no debe usarse como prueba definitiva.
- Riesgo de falsos negativos frente a humanizadores sofisticados: el rendimiento cae en dominios dificiles como RAID Unseen Domains (AUC 0,868, TPR@5% 0,41).
- Sesgos de dominio: el entrenamiento se apoya en ensayos, articulos y textos de RAID/MAGE; puede degradarse en generos muy distintos (codigo, conversacion informal, textos tecnicos muy especializados).
- Alucinacion no aplica como tal (no genera texto), pero la salida es una probabilidad que puede estar mal calibrada; las metricas usan softmax crudo sin calibracion.
- Resultados no verificados de forma independiente: todas las cifras proceden del model-index del autor.
- Uso comercial permitido por Apache-2.0, pero la responsabilidad etica y legal del uso (por ejemplo, sanciones academicas o laborales) recae en el desplegador.
- No apto para decisiones automatizadas de alto impacto sin supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Variante small-en v2: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Variante base-en v2: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Corpus ESL IELTS: https://huggingface.co/datasets/chillies/ielts-writing-task2-essays
