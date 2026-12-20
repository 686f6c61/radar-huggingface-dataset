# Tamarillo/ai-text-forensics-guard-base-en

## Resumen

`Tamarillo/ai-text-forensics-guard-base-en` (v3) es un clasificador de texto en inglés especializado en detección forense de texto generado por IA. Lo desarrolla Tamarillo y se construye sobre el backbone `answerdotai/ModernBERT-large` (395,8 M de parámetros), con una ventana de contexto nativa de 8.192 tokens (entrenado hasta 2.048). La tarea es de clasificación binaria: `0` para texto humano y `1` para texto generado por IA.

Su relevancia actual radica en que aborda dos problemas habituales de los detectores de IA: la generalización fuera de dominio (modelos generadores, dominios y ataques de evasión no vistos durante el entrenamiento) y los falsos positivos sobre escritores no nativos de inglés. El modelo se entrena con una descomposición de subespacios ortogonales *Effort*-SVD (ICML 2025), pérdida contrastiva supervisada entre dominios y *jitter* simétrico de formato, y se publica bajo licencia Apache-2.0 con pesos en safetensors y exportación ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ModernBertForSequenceClassification` (transformer encoder, RoPE nativo, `classifier_pooling="mean"`, sin `trust_remote_code`) |
| Parametros totales | 395.833.346 (395,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; entrenado hasta 2.048 tokens |
| Tipos de cuantizacion | FP16/BF16 (safetensors); ONNX (la exportación Gather-INT8 se descarta por el autor por no superar su umbral de paridad, `Δmax=0.057`) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT-large adaptado a clasificación de secuencias con pooling por media y dos clases (`human`, `ai_generated`). Sobre las 56 proyecciones de atención (`attn.Wqkv` y `attn.Wo`) se aplica la técnica *Effort*-SVD con `keep_ratio=0.80`, una descomposición en subespacios ortogonales que se fusiona de vuelta en el módulo estándar sin sobrecoste de inferencia. El resultado mantiene exactamente la huella de 395,8 M parámetros del backbone original.

El entrenamiento combina pérdida contrastiva supervisada entre dominios (peso 0,20), *jitter* simétrico de formato (0,15) y una pérdida KL emparejada frente a humanizadores (0,30). Los datos proceden de `Tamarillo/ai-text-forensics-2026`, `liamdugan/raid` y `yaful/MAGE`. La evaluación se realiza sobre conjuntos estrictamente fuera de dominio, deduplicados por MD5 y prefijo de 12 palabras, usando softmax sin calibrar (`T = 1.0`).

## Capacidades

- Clasificación binaria de texto en inglés: humano frente a generado por IA.
- Detección fuera de dominio: modelos generadores no vistos (Phi-4-mini, DeepSeek-R1-8B, GPT-4, Mistral-chat), dominios no vistos (recetas, poesía) y ataques de evasión (ofuscación numérica, errores ortográficos por perplejidad).
- Manejo de contexto largo: evaluación específica de texto IA añadido tras texto humano extenso por encima de 512/768 tokens.
- Robustez frente a humanizadores de segunda pasada (pipeline LLM-humanizado).
- Baja tasa de falsos positivos sobre escritores no nativos (ESL): 5,0 % de FPR en 1.200 ensayos IELTS no vistos.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderación de plataformas de contenido: filtrar en ingesta artículos, reseñas o comentarios sospechosos de generación automática, usando la salida de probabilidad como señal de triaje previo a revisión humana.
- Verificación editorial y periodística: comprobar la autoría de manuscritos o comunicados recibidos, aprovechando la ventana de 8.192 tokens para documentos completos.
- Detección de fraude académico: evaluar ensayos y trabajos en inglés con un FPR del 5,0 % sobre escritores no nativos, lo que reduce el riesgo de acusaciones falsas a estudiantes ESL.
- Seguridad de pipelines de datos: marcar corpus sintéticos antes de incorporarlos a entrenamientos o bases de conocimiento, evitando contaminación por datos generados.
- Análisis forense de ataques de evasión: detectar texto humanizado o con ofuscación numérica y errores ortográficos inducidos, gracias al entrenamiento con *jitter* de formato y ataques RAID.
- Monitorización de reseñas y mercados: identificar opiniones generadas por LLM en catálogos de productos, con procesamiento por lotes en CPU mediante ONNX o en GPU mediante Transformers.
- Auditoría de contenido en documentos largos: analizar informes o transcripciones donde el fragmento sintético aparece al final de un texto humano extenso, escenario cubierto por la evaluación de *Long-Context Tail Stress*.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| OOD-6 Mean ROC-AUC | 0,97505 |
| OOD-6 Mean TPR@5% FPR | 0,88403 |
| RAID Unseen Domains ROC-AUC | 0,8924 |
| RAID Unseen Domains TPR@5% FPR | 0,4967 |
| OOD Long-Context Tail Stress ROC-AUC | 0,9241 |
| OOD IELTS ESL Human FPR@0.50 (menor es mejor) | 0,05 |

Según la model card, el modelo supera a su versión anterior (v2) en +0,39 pp de ROC-AUC medio OOD-6 y +4,4 pp de TPR@5 % FPR, con mejoras de +30,5 pp en TPR@5 % sobre dominios RAID no vistos y +9,5 pp en el estrés de contexto largo. El autor reconoce que sigue por detrás de `desklib` (0,980 / 0,93) y `fakespot` (0,993 / 0,95) en dominios RAID no vistos, y que cede -0,18 pp en `Humanizer-2026` y -0,58 pp en `dmitva` respecto a la v2.

## Requisitos de hardware

- VRAM estimada: unos 0,8 GB en FP16 para los 395,8 M parámetros, más overhead de activaciones; el repositorio completo ocupa 13,3 GB por incluir múltiples formatos y artefactos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; A100, H100, L4 o RTX 4090 para procesamiento por lotes de alta concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4070, RTX 4090 y similares; también en CPU con ONNX.
- Opciones de despliegue: Transformers, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles del Hub, ONNX Runtime; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un encoder de clasificación).
- Latencia y throughput: no disponible para este modelo concreto; la model card cita 9,1 ms en CPU para el hermano `tiny` (32 M) y 52 ms para `small` (149,6 M), sin cifra para `base`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-6 Mean (AUC / TPR@5%) | RAID Unseen Domains (AUC / TPR@5%) | FPR en IELTS ESL | Licencia |
|---|---:|---:|---:|---:|---:|---|
| `Tamarillo/ai-text-forensics-guard-base-en` v3 | 395,8 M | 8.192 | 0,975 / 0,884 | 0,892 / 0,497 | 5,0 % | Apache-2.0 |
| `desklib` (detector de IA) | no disponible | no disponible | no disponible | 0,980 / 0,93 | 49,5 % | no disponible |
| `fakespot` (detector de IA) | no disponible | no disponible | no disponible | 0,993 / 0,95 | 24,8 % | no disponible |
| `Tamarillo/ai-text-forensics-guard-small-en` v2 | 149,6 M | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |
| `Tamarillo/ai-text-forensics-guard-tiny-en` v2.1 | 32,0 M | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |

El modelo se posiciona como una alternativa con menor rendimiento bruto en dominios RAID no vistos que `desklib` y `fakespot`, pero con una tasa de falsos positivos sobre escritores ESL diez veces menor que `desklib` y cinco veces menor que `fakespot`.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación no aplica como tal, pero sí de clasificación errónea en dominios muy alejados de los datos de entrenamiento; el propio autor reporta TPR@5 % de 0,497 en dominios RAID no vistos, lo que implica que aproximadamente la mitad de los textos IA en esos dominios se escapan al umbral del 5 % de FPR.
- Sesgo potencial en textos muy cortos o con formato atípico; el entrenamiento con *jitter* de formato mitiga pero no elimina este riesgo.
- La evaluación de contexto largo se limita a 2.048 tokens de entrenamiento, aunque el backbone soporte 8.192; el rendimiento más allá de 2.048 tokens no está validado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se declaran cláusulas adicionales.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- La exportación ONNX cuantizada en INT8 no se publica por no alcanzar el umbral de paridad del autor, por lo que el despliegue en CPU debe usar FP16 o FP32.
- Uso en producción: un detector de IA no debe emplearse como prueba definitiva de autoría; se recomienda como señal de triaje combinada con revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Backbone: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset forense: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano tiny: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Modelo hermano small: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
