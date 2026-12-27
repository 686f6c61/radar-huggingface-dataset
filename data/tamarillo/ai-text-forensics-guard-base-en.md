# Tamarillo/ai-text-forensics-guard-base-en

## Resumen

Tamarillo/ai-text-forensics-guard-base-en es un modelo de clasificacion de texto en ingles especializado en la deteccion forense de texto generado por IA, incluyendo texto parafraseado y documentos largos con inyecciones al final del contexto. Lo desarrolla Tamarillo y se publica bajo licencia Apache 2.0. Deriva del backbone encoder answerdotai/ModernBERT-large, con 395.833.346 parametros, y se distribuye en formatos safetensors y ONNX para inferencia sin PyTorch.

El modelo resuelve el problema de distinguir texto sintetico de texto humano en escenarios de generalizacion fuera de distribucion (OOD), es decir, frente a modelos generadores, dominios y ataques de humanizacion no vistos durante el entrenamiento. Su ventana de entrenamiento es de 2.048 tokens, con 8.192 tokens nativos de RoPE en el backbone, lo que permite evaluar documentos largos y detectar manipulado en la cola del texto.

Es relevante porque los detectores habituales degradan su precision cuando el texto pasa por humanizadores o cuando el documento es largo. El autor declara un ROC-AUC medio de 0,97505 en una suite OOD de 6 conjuntos y una tasa de falsos positivos del 5,0 % sobre textos humanos escritos por hablantes no nativos (IELTS/ESL), un punto critico para no penalizar a autores humanos legitimos. El modelo tiene 223 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer, clasificacion de secuencia) |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 tokens nativos de RoPE |
| Tipos de cuantizacion | ONNX FP16 (755,6 MB) y ONNX FP32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de secuencia (humano frente a generado por IA) construido sobre el encoder ModernBERT-large. Usa RoPE (rotary position embeddings) en lugar de embeddings posicionales absolutos, lo que permite extender la longitud efectiva hasta 8.192 tokens aunque el entrenamiento se haya realizado con 2.048. El repositorio incluye un archivo de calibracion (`calibration.json`) con temperature scaling de T=1,0392, aplicado por el SDK `tamarillo-guardrails`; el pipeline de `transformers` y la ejecucion directa de ONNX Runtime emiten la softmax sin calibrar, aunque el ROC-AUC y el TPR@5 % FPR no cambian.

Los datos de entrenamiento provienen de los conjuntos declarados en la model card: Tamarillo/ai-text-forensics-2026, liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions. La evaluacion se realiza sobre una suite OOD llamada "OOD-6" compuesta por textos de Humanizer-2026, DeepSeek-R1-8B, subconjuntos de RAID con modelos, dominios y ataques no vistos, y dmitva. La model card menciona un enfoque denominado "effort-svd" en las etiquetas, aunque no se detalla en la informacion disponible en que consiste. No se declaran el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (procedimientos no aplicables a un clasificador discriminativo de este tipo).

## Capacidades

- Clasificacion binaria de texto en ingles: `human` o `ai_generated`, con probabilidades por clase.
- Deteccion de texto generado por LLM, texto parafraseado y documentos largos con manipulaciones en la cola del contexto.
- Evaluacion sobre dominios y generadores no vistos (generalizacion OOD) con ROC-AUC declarado de 0,97505 en la suite OOD-6.
- Manejo de documentos largos: hasta 2.048 tokens entrenados y 8.192 tokens nativos de RoPE.
- Salida calibrada mediante temperature scaling (T=1,0392) al usar el SDK `tamarillo-guardrails`.
- Inferencia sin PyTorch mediante ONNX Runtime (FP16 o FP32), incluida ejecucion en CPU.
- Integracion con `transformers` mediante `pipeline("text-classification")` para versiones >=4.48.0.
- Compatible con Text Embeddings Inference y endpoints del Hub.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modelo exclusivamente discriminativo.

## Casos de uso

- Moderacion de contenido sospechoso en plataformas editoriales: clasificar articulos recibidos para marcar posibles envios generados por IA antes de revision humana, usando el umbral de decision ajustado al 5 % de FPR declarado.
- Deteccion de fraude academico en ensayos largos: evaluar trabajos de hasta 8.192 tokens, explotando la especializacion del modelo en la cola del documento, donde otros detectores pierden sensibilidad.
- Revision de submissions en repositorios de codigo, documentacion o papers: analizar readmes, documentacion tecnica y abstracts en ingles en busca de prosa generada por modelos.
- Triaje en editoriales y medios de comunicacion: puntuar de forma automatizada los textos recibidos por tamano y origen, y encolar las pruebas para revision manual cuando `synthetic_prob` supere un umbral configurable.
- Integracion en pipelines de compliance educativo: servir el modelo via ONNX Runtime en CPU como sidecar independiente del stack de PyTorch, con una latencia declarada de 159,3 ms para 64 tokens en FP32.
- Auditoria de conjuntos de datos de entrenamiento: filtrar automaticamente corpus de texto en ingles que contengan muestras generadas por IA antes de utilizarlos para entrenar otros modelos, reduciendo contaminacion.
- Analisis forense de documentos (periodismo de investigacion, peritajes): aportar una probabilidad calibrada junto con el ROC-AUC de la suite OOD-6 como referencia de fiabilidad.
- Deteccion en tiempo real en backends de bajo coste: desplegar la version ONNX FP16 (755,6 MB) en un servidor CPU o en un contenedor sin GPU para clasificar entradas de usuario.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| OOD-6 Mean ROC-AUC | 0,97505 |
| OOD-6 Mean TPR@5 % FPR | 0,88403 |
| OOD RAID Unseen Domains ROC-AUC | 0,8924 |
| OOD RAID Unseen Domains TPR@5 % FPR | 0,4967 |
| OOD Long-Context Tail Stress ROC-AUC | 0,9241 |
| OOD IELTS ESL Human FPR@0,50 (menor es mejor) | 0,05 |

La suite OOD-6 combina Humanizer-2026, DeepSeek-R1-8B, subconjuntos de RAID con modelos, dominios y ataques no vistos, y dmitva. El autor afirma que la tasa de falsos positivos del 5,0 % sobre textos humanos de hablantes no nativos es "10 veces mas justa" que la del detector `desklib`, pero no se han publicado en la informacion disponible los resultados detallados del modelo `desklib` ni de otros comparadores.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5-2 GB en FP16 con batch pequeno (395,8 M de parametros), sin contar el contexto activado hasta 8.192 tokens.
- GPU recomendadas: H100, A100 o L4 para produccion; cualquier GPU con >=4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU de consumo: si, en cualquier GPU con >=4 GB de VRAM; tambien cabe en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), `transformers` (PyTorch), Text Embeddings Inference (TEI), endpoints del Hub. No es compatible con llama.cpp ni Ollama, al no ser un modelo de generacion con pesos GGUF.
- Latencia y throughput declarados: 159,3 ms en CPU para 64 tokens en FP32; el modelo ONNX FP16 ocupa 755,6 MB y el repositorio completo 13,3 GB.
- El SDK `tamarillo-guardrails` con extra `[onnx]` permite ejecutar el modelo sin instalar PyTorch, reduciendo el tamano de la imagen de contenedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-base-en | 395,8 M | 2.048 (entreno) / 8.192 (RoPE) | ModernBERT-large + forensia OOD y long-context | Apache 2.0 | Hugging Face, ONNX, PyPI |
| Tamarillo/ai-text-forensics-guard-tiny-en (v3) | 32,0 M | no disponible en la informacion proporcionada | ModernBERT pequeno, mismo autor | no especificada en la informacion proporcionada | Hugging Face |
| desklib | no disponible | no disponible | Detector citado por el autor como comparador (FPR ESL 10x mayor) | no disponible | no disponible |
| Detectores genericos de texto IA (familia no especificada) | no disponible | no disponible | Modelos RoBERTa/DeBERTa ajustados en datasets como RAID | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; las metricas y el entrenamiento se declaran exclusivamente para `en`, y no hay rendimiento documentado en castellano ni en otros idiomas.
- Riesgo de falsos positivos en texto humano escrito por hablantes no nativos: el autor reporta un FPR del 5,0 % en IELTS/ESL a umbral 0,50, por lo que el uso encontextos de evaluacion academica exige valicion humana y umbral adaptado.
- El rendimiento declarado en la suite OOD-6 es del autor y no esta verificado por terceros (`verified: false` en el model-index); conviene reproducir la evaluacion en los datos propios antes de desplegarlo.
- TPR@5 % FPR en dominios no vistos de RAID cae al 49,67 %: la sensibilidad de deteccion se reduce a la mitad en dominios alejados de la distribucion de entrenamiento.
- Los clasificadores de texto generado por IA son vulnerables por diseno a ataques adversariales y humanizadores nuevos; el propio autor lo incluye como eje de evaluacion, lo que indica que el problema persiste.
- La model card no documenta sesgos demograficos, geograficos ni de estilo (p. ej. variacion en autores no nativos) mas alla del dato ESL ya mencionado.
- El temperature scaling solo se aplica con el SDK `tamarillo-guardrails`; las probabilidades brutas de `transformers` y ONNX Runtime no estan calibradas y no deben usarse como probabilidades absolutas.
- El repositorio de 13,3 GB incluye numerosos artefactos; descargar solo el archivo ONNX o los pesos safetensors necesarios para evitar descargas completas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no exime de la obligacion de validar el modelo en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Paquete PyPI `tamarillo-guardrails`: https://pypi.org/project/tamarillo-guardrails/
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset propio: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo hermano (tiny-en): https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
