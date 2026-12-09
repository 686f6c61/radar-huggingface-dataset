# wolframko/Kordon-Teacher-BGE

## Resumen

Kordon-Teacher-BGE es un modelo de clasificación de tokens (token classification) especializado en detección de información personal identificable (PII) y secretos, desarrollado por Roman Khomutov en el contexto de la infraestructura de IA de producción de Winvestor. Se construye sobre el encoder multilingüe BAAI/bge-m3 (familia XLM-RoBERTa, 568 millones de parámetros, tokenización SentencePiece) al que se le añade una cabeza BIOES-CRF fusionada implementada en Triton con coste O(T·L), entrenada sobre el corpus bilingüe ruso/inglés Kordon-Corpus-159K.

El modelo cumple el rol de "teacher" ortogonal dentro del ensamblado Kordon-3Ens, con un peso de 0,30 en la combinación. Su función es aportar diversidad de tokenización y de atención completa frente a los backbones híbridos basados en Qwen3.5 del resto del ensamblado, lo que según la model card eleva la métrica RedMadRobot GOV_ID en +14,8 puntos porcentuales dentro del conjunto.

Es relevante porque demuestra que un encoder de 568M con una cabeza CRF bien diseñada puede alcanzar un 97,90% de Macro AnyF1 (93,35% StrictF1) en cuatro holdouts públicos no contaminados, compitiendo con aproximaciones de modelos generativos mucho mayores para la tarea concreta de etiquetado de entidades sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (BAAI/bge-m3) + cabeza BIOES-CRF fusionada en Triton |
| Parametros totales | 568 M (encoder base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 1,1 GB en pesos completos) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo Hugging Face de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte del encoder BAAI/bge-m3, un transformer tipo XLM-RoBERTa de 568 millones de parámetros con tokenización SentencePiece, y le superpone una cabeza de etiquetado BIOES con capa CRF fusionada e implementada en Triton. La CRF opera con complejidad O(T·L) sobre la longitud de secuencia T y el número de etiquetas L, lo que permite decodificación estructurada eficiente sobre las 73 etiquetas BIOES que cubren 18 clases de PII del corpus.

El entrenamiento se realiza sobre Kordon-Corpus-159K, un corpus bilingüe ruso/inglés de 167.230 documentos en formato Parquet, curado con intervención de LLM y con un protocolo estricto de cero fugas (0-leakage) entre particiones. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición fina del dataset ni si se aplicaron fases de RLHF o DPO; la model card sí menciona que otros miembros de la familia usan GRPO a nivel de documento, pero no lo atribuye explícitamente a este teacher.

## Capacidades

- Detección y etiquetado de PII en texto bilingüe ruso/inglés con 18 clases de entidades y 73 etiquetas BIOES.
- Detección de secretos (claves, tokens, credenciales) además de datos personales.
- Clasificación de tokens a nivel de documento con decodificación CRF que garantiza transiciones válidas entre etiquetas.
- Aporta diversidad de tokenización y atención completa dentro del ensamblado Kordon-3Ens (peso 0,30).
- Rendimiento destacado en identificadores gubernamentales (GOV_ID) del holdout RedMadRobot: 94,9% F1 en solitario y +14,8 pp al integrarse en el ensamblado.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo puramente discriminativo de etiquetado.

## Casos de uso

- Redacción y enmascaramiento de PII en pipelines de datos: el modelo etiqueta entidades sensibles token a token sobre documentos rusos e ingleses, permitiendo sustituirlas antes de almacenar o compartir datos.
- Cumplimiento normativo (GDPR y equivalentes): integrado como paso de auditoría sobre logs y bases de datos para localizar nombres, documentos de identidad, direcciones y datos de contacto.
- Detección de secretos en repositorios y configuraciones: la clase de secrets-detection permite marcar credenciales filtradas en código o ficheros de configuración antes de un commit o despliegue.
- Etiquetado de alta precisión como teacher en destilación: su 97,90% Macro AnyF1 lo hace adecuado para generar pseudoetiquetas que alimenten modelos más pequeños de la familia Kordon (Probe-12M, 0.6B-Full).
- Miembro de un ensamblado de producción: combinado con los teachers Qwen3.5 en Kordon-3Ens aporta diversidad arquitectónica que mejora métricas en subconjuntos difíciles como GOV_ID.
- Anonimización de corpus para investigación: permite preparar datasets clínicos, financieros o legales bilingües libres de PII antes de su publicación o uso en entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre cuatro holdouts públicos no contaminados:

| Holdout | F1 | Leak | FPR |
|---|---:|---:|---:|
| CastelStudio RU | 99,3% | 1,8% | no disponible |
| eGemma Secrets | 99,3% | 0,7% | 0,0% |
| Hivetrace | 98,1% | 2,7% | 2,4% |
| RedMadRobot | 94,9% | 5,1% | no disponible |
| **Macro AnyF1 (4 holdouts)** | **97,90%** | — | — |
| **StrictF1 (4 holdouts)** | **93,35%** | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que la tarea del modelo no es generativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,1 GB en pesos completos (FP32/FP16 según configuración); en FP16 cabría en aproximadamente 1,2 GB de VRAM más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100, H100 o RTX 4090 quedan sobredimensionadas para este modelo y se aprovecharían mejor con batching alto.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- Opciones de despliegue: Hugging Face Transformers con la cabeza CRF personalizada, o exportación a ONNX; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (son motores orientados a generación).
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo reporta latencias para otros miembros de la familia (Probe-12M y 0.6B-Full).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Macro AnyF1 | Licencia | Rol |
|---|---|---:|---:|---|---|
| Kordon-Teacher-BGE | XLM-R (bge-m3) + CRF | 568 M | 97,90% | Apache 2.0 | Teacher (w=0,30) |
| Kordon-Teacher-9B | pplx-9b híbrido + LoRA r=64 + CRF | 9 B (adaptador 307 MB) | 97,73% | no disponible | Teacher (w=0,45) |
| Kordon-0.6B-Full | Qwen3.5 híbrido + CRF | 239 M activos | 97,70% | no disponible | Producción GPU/CPU |
| Kordon-Probe-12M | pplx-0.6b congelado + BiGRU + CRF | 12,5 MB cabeza | 97,80% | no disponible | Producción CPU 0-VRAM |

El teacher BGE ofrece el mejor Macro AnyF1 de la familia con una huella de 1,1 GB y licencia Apache 2.0, frente al teacher de 9B que requiere un adaptador LoRA sobre un backbone mucho mayor. Para despliegue en producción con requisitos de latencia estricta, los modelos 0.6B-Full y Probe-12M son más adecuados.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; el rendimiento en otros idiomas no está documentado.
- El holdout RedMadRobot muestra un 5,1% de Leak (fugas) y un F1 de 94,9%, notablemente inferior al resto; conviene validar en dominios similares antes de producción.
- Hivetrace presenta un FPR del 2,4%, lo que implica falsos positivos en entidades no sensibles.
- Es un modelo discriminativo de etiquetado: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La cabeza CRF está implementada en Triton, lo que puede complicar el despliegue en entornos sin soporte GPU o con versiones antiguas de PyTorch/Triton.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede etiquetar incorrectamente entidades ambiguas o fuera de las 18 clases del corpus.
- Licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento (Kordon-Corpus-159K) y su procedencia deben revisarse por separado si se redistribuye.
- El modelo se publicó en diciembre de 2026 con 0 descargas y 0 likes: no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Dataset de entrenamiento: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Paper técnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Modelo Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Modelo 0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Modelo Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Modelo MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Modelo Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Winvestor: https://winvestor.ru/
