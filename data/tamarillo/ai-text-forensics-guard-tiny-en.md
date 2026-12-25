# Tamarillo/ai-text-forensics-guard-tiny-en

## Resumen
Tamarillo/ai-text-forensics-guard-tiny-en es un clasificador de texto especializado en deteccion forense de texto generado por IA en ingles. Lo desarrolla Tamarillo sobre el codificador ModernBERT jhu-clsp/ettin-encoder-32m (32,0 millones de parametros) y se distribuye bajo licencia Apache-2.0. El modelo resuelve la tarea de distinguir texto humano de texto sintetico o parafraseado por LLM en entornos de produccion con recursos muy limitados.

Su relevancia actual reside en la combinacion de tamano minimo y robustez fuera de dominio (OOD): declara un ROC-AUC medio de 0,9756 en una bateria OOD de seis conjuntos y mantiene la tasa de falsos positivos en humanos no nativos (IELTS/ESL) en un 3,8 % con umbral 0,50. Se ofrece en formatos ONNX FP16 (61,3 MB) e INT8 (67,2 MB), con latencia de 8,65 ms en CPU para 64 tokens, lo que permite ejecutarlo integramente en navegador mediante Transformers.js y WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | FP16 ONNX (61,3 MB), INT8 ONNX (67,2 MB), safetensors en PyTorch |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento
El modelo parte del codificador Ettin de 32 millones de parametros (familia ModernBERT) y se ajusta como clasificador binario de dos clases (humano frente a generado por IA). Emplea ModernBERT con atencion rotatoria, lo que le permite extender el contexto nativo hasta 8.192 tokens aunque se entrene sobre ventanas de 2.048. El ajuste se realizo mediante destilacion sobre conjuntos propios y publicos: Tamarillo/ai-text-forensics-2026, liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions, orientados a cubrir generacion, parafraseo y ataques de humanizacion.

La evaluacion se hara sobre conjuntos estrictamente fuera de dominio (Humanizer-2026, DeepSeek-R1-8B, subconjuntos no vistos de RAID y dmitva) y sobre textos largo-tail y ensayos escritos por hablantes no nativos. El paquete Tamarillo incluye calibracion opcional por temperatura (T=1,1001 en calibration.json), que solo se aplica en el SDK; los pipelines estandar emiten softmax sin calibrar. No se documenta uso de RLHF/DPO, al tratarse de una tarea discriminativa.

## Capacidades
- Clasificacion binaria de texto en ingles: etiquetas human y ai_generated, con probabilidad.
- Deteccion de texto generado por LLM y de parafraseo/humanizacion.
- Generalizacion fuera de dominio a modelos, dominios y ataques no vistos.
- Robustez reducida frente a falsos positivos en texto de hablantes no nativos (ESL).
- Evaluacion funcional en secuencias largas (hasta 2.048 tokens de entrenamiento).
- Ejecucion local en CPU y en navegador (WASM) sin GPU.
- Integracion con Transformers, ONNX Runtime y Transformers.js.
- No soporta generacion de texto, tool calling, agentes ni vision: es un clasificador.

## Casos de uso
- Moderacion de contenido en plataformas: filtrar publicaciones o comentarios sospechosos de ser generados por IA a latencia de milisegundos en CPU, sin depender de servicios externos.
- Integridad academica: evaluar ensayos y trabajos comprobando su probabilidad de texto sintetico, con particular interes por su baja tasa de falsos positivos en texto de estudiantes no nativos (3,8 %).
- Revision editorial y periodismo: marcar articulos o resumenes sospechosos antes de su publicacion por un editor humano; util por la ejecucion 100 % local que evita enviar originales a terceros.
- Control de calidad de datasets en pipelines de entrenamiento: detectar muestras contaminadas con texto de LLM en corpus etiquetados como humanos antes de reentrenar modelos.
- Deteccion en el navegador: integrar via Transformers.js en una extension o formulario web que advierta al usuario de que el texto pegado puede ser sintetico, funcionando por completo del lado cliente.
- Auditoria de contenido toxico generado: identificar masivamente mensajes en foros o redes que han sido redactados o humanizados por modelos, analizando hasta 2.048 tokens por documento.
- Preprocesado para revision humana en flujos legales o administrativos: clasificar expedientes y priorizar la lectura manual solo de los textos con alta probabilidad de generacion automatica.

## Benchmarks y rendimiento
Resultados declarados por el autor en un suite OOD de seis conjuntos (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| OOD-6 Mean ROC-AUC | 0,9756 |
| OOD-6 Mean TPR@5% FPR | 0,89068 |
| OOD RAID Unseen Domains ROC-AUC | 0,8943 |
| OOD RAID Unseen Domains TPR@5% FPR | 0,5467 |
| OOD Long-Context Tail Stress ROC-AUC | 0,8662 |
| OOD IELTS ESL Human FPR@0.50 (menor es mejor) | 0,0383 |

No se han publicado comparativas contra baselines en la informacion disponible (el autor menciona una ventaja de 12,9x frente a desklib en FPR, sin detallarla en benchmarco verificado).

## Requisitos de hardware
- Inferencia en CPU: 8,65 ms por documento de 64 tokens (ONNX INT8, 67,2 MB).
- GPU no requerida: el modelo cabe en cualquier maquina con unos 200 MB de RAM operativa (incluye tokenizador y runtime).
- Tamaños de artefacto: 61,3 MB en ONNX FP16 y 67,2 MB en ONNX INT8; el repo completo ocupa 1,6 GB.
- Despliegue: Transformers (PyTorch), ONNX Runtime, Transformers.js/WASM en navegador, Tamarillo Guardrails SDK (pip install "tamarillo-guardrails[onnx]"), Hugging Face text-embeddings-inference y endpoints compatibles.
- No es necesario vLLM, TGI ni GPU de centro de datos; la latencia escala con la longitud del texto hasta 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC OOD (declarado) | Licencia | Comentario |
|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-tiny-en | 32,0M | 2.048 entrenados / 8.192 nativos | 0,9756 medio OOD-6 | Apache-2.0 | Enfocado en ingles, baja latencia CPU, WASM |
| desklib/ai-text-detector-v1.01 | no disponible en esta ficha | no disponible | no disponible | no disponible | El autor reporta 12,9x mas FPR en ESL |
| Baselines de deteccion tipo roberta-base | ~125M | 512 | no disponible | Apache-2.0/MIT segun variante | Mayor tamano y menor contexto tipico |

Los datos de comparativos son limitados en la informacion proporcionada; no hay resultados publicados de terceros para estos conjuntos.

## Limitaciones y advertencias
- Modelo solo para ingles: no cubre otros idiomas.
- Las metricas son auto-declaradas por el autor y no verificadas independientemente.
- El fallo es sensible al dominio: en RAID Unseen Domains baja a TPR 0,5467 a 5 % FPR, lo que limita su uso como unico criterio de decision.
- Falsos positivos no despreciables en escrito humano no estandar o largo (ROC-AUC de 0,8662 en el test long-context).
- Riesgo de evasion por ataques de humanizacion o parafraseo que no coincidan con los del conjunto de entrenamiento.
- Las salidas se comportan como una probabilidad de membresia, no como prueba forense concluyente; no debe usarse como unico criterio legal o academico.
- La calibracion de temperatura solo se aplica si se usa el SDK Tamarillo; en pipelines estandar la confianza es softmax sin calibrar.
- No apta para deteccion de texto generado en otros idiomas o alfabetos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
  - https://huggingface.co/datasets/liamdugan/raid
  - https://huggingface.co/datasets/yaful/MAGE
  - https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
