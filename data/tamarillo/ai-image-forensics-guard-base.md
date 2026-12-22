# Tamarillo/ai-image-forensics-guard-base

## Resumen

`Tamarillo/ai-image-forensics-guard-base` (v3) es un clasificador de imágenes especializado en detección forense de imágenes generadas por IA y deepfakes. Lo desarrolla Tamarillo y se distribuye bajo licencia Apache-2.0. El modelo se construye sobre el backbone `google/siglip2-large-patch16-384` (316,3 M de parámetros) y expone una salida binaria de clasificación con etiquetas `0: artificial` y `1: human`, sin necesidad de `trust_remote_code`.

Su relevancia actual radica en que aborda la detección de imágenes sintéticas en un escenario de generalización fuera de distribución (OOD), es decir, frente a generadores no vistos durante el entrenamiento. El autor declara un EER medio del 18,19 % y un ROC-AUC de 0,890 en un conjunto externo de cuatro suites OOD, además de un EER del 11,65 % en un conjunto retenido con más de 86 generadores. El modelo se entrenó con la técnica Effort-SVD (ICML 2025) de descomposición ortogonal de subespacios, que se fusiona en capas `nn.Linear` estándar sin coste adicional en inferencia.

El repositorio ocupa 4,7 GB e incluye pesos en safetensors y ONNX (FP16 de 607,9 MB). Existen variantes hermanas más ligeras (`small` de 92,9 M y `tiny` de 21,8 M) para despliegues con presupuesto reducido de CPU o memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `SiglipForImageClassification` (SigLIP2, transformer de visión) |
| Parametros totales | 316.285.954 (316,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen; entrada 384×384 RGB) |
| Tipos de cuantizacion | FP32 y FP16 (ONNX FP16 de 607,9 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (tarea de clasificación de imagen, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura SigLIP2 en su variante Large con parches de 16 píxeles y resolución de entrada 384×384, adaptada como cabecera de clasificación de imagen (`SiglipForImageClassification`). La innovación técnica principal es el método Effort-SVD de descomposición ortogonal de subespacios: se congela el 85 % superior de los componentes singulares semánticos de cada proyección de atención del encoder (`keep_ratio=0.85`) y se entrena un subespacio residual ortogonal orientado a la detección de falsificaciones. Ese subespacio se fusiona de vuelta en capas `nn.Linear` estándar, de modo que la inferencia no requiere código personalizado ni sobrecoste computacional.

No se detallan en la información disponible el número exacto de tokens o imágenes de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en clasificación de imagen). Sí se indican dos conjuntos de datos abiertos asociados al autor: `Tamarillo/ai-image-forensics-bfree-2026` y `Tamarillo/dit-image-forensics-2026`. La evaluación se realizó sobre suites deduplicadas por SHA256 exacto, aunque el propio autor advierte que no puede descartarse por completo la presencia de near-duplicates perceptuales o recomprimidos procedentes de fotografías reales rastreadas de la web.

## Capacidades

- Clasificación binaria de imágenes: distingue entre imagen artificial (`0`) e imagen humana (`1`).
- Detección de imágenes generadas por IA y deepfakes en escenarios OOD (generadores no vistos en entrenamiento).
- Generalización declarada frente a recomprimido social (imágenes recompresas para redes sociales) y suites científicas como Synthbuster.
- Robustez declarada frente a más de 86 generadores en el conjunto retenido CommFor-Eval.
- Entrada de imagen RGB a 384×384 píxeles.
- Inferencia sin `trust_remote_code`, con paridad verificada FP32 y FP16 ONNX sobre 64 muestras.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de clasificación de imagen.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes potencialmente sintéticas antes de su publicación, usando la salida binaria como señal de revisión humana o de bloqueo automático en pipelines de contenido.
- Verificación de autenticidad en medios de comunicación: comprobar imágenes recibidas por agencias o redacciones para detectar material generado por IA antes de publicarlo, aprovechando su rendimiento en suites OOD y en imágenes recomprimidas.
- Detección de deepfakes en verificación de identidad: como capa adicional en flujos KYC o de onboarding, marcando imágenes de perfil o documentos sospechosos para revisión manual.
- Análisis forense pericial: apoyo a peritos que necesitan una primera criba sobre lotes de imágenes, con la salida del modelo como indicio preliminar que se contrasta con análisis adicionales.
- Monitorización de campañas de desinformación: procesar en lote imágenes difundidas en redes sociales y priorizar aquellas con alta probabilidad de ser sintéticas para su análisis posterior.
- Filtrado en conjuntos de datos de entrenamiento: detectar y excluir imágenes generadas por IA al construir datasets de visión por computador, evitando contaminación por contenido sintético.
- Integración en SDK de guardrails: el autor publica `duoi-bt/tamarillo-guardrails`, lo que facilita incorporar el detector como componente de un sistema de salvaguardas en aplicaciones propias.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; `verified: false` en el model-index):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] (OpenFake Core + OpenFake Reddit + Synthbuster + Social-Recompressed) | Mean EER (menor es mejor) | 0,18185 (18,19 %) |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,88991 |
| OOD OpenFake Core | EER | 0,22400 |
| OOD OpenFake Reddit | EER | 0,21562 |
| OOD Synthbuster | EER | 0,08050 |
| OOD Social-Recompressed | EER | 0,20729 |
| Held-Out CommFor-Eval (86+ generadores) | EER | 0,11650 |

El autor compara estos resultados con otros modelos en la model card: declara superar a `base` v2 (19,34 % 4Z EER), `haywoodsloan-195m` (20,06 %), `Ateeqq` (23,23 %), `Organika` y `umm-maybe`. También declara ventajas en `Synthbuster` (8,05 %, el mejor de la comparativa), `CommFor-Eval` (11,65 %) y `Shuttle-3 2026` (0,00 %). En cambio, reconoce quedar por detrás de `haywoodsloan` (13,15 %) y `Ateeqq` (17,05 %) en `OpenFake Core` limpio, y un rendimiento bajo en `flux.2-klein-9b` (0,570).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP16 para los pesos (607,9 MB en ONNX FP16) más el overhead de activaciones a 384×384; en FP32, alrededor de 2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para la carga.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` (carga directa de `SiglipForImageClassification`), ONNX Runtime (pesos FP16 de 607,9 MB con paridad verificada), y despliegue vía endpoints compatibles del Hub. No se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI, que no son el marco habitual para clasificación de imagen SigLIP.
- Latencia y throughput: el autor indica 1151 ms en CPU para la variante base v3. No se proporcionan cifras de latencia en GPU. Para escenarios de CPU o navegador recomienda las variantes `small` (97,3 ms en CPU) o `tiny` (43,9 MB FP16 para WASM en navegador).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-base (v3) | 316,3 M | 384×384 RGB | 18,19 % 4Z EER; 11,65 % CommFor-Eval EER | Apache-2.0 | Hugging Face |
| Tamarillo/ai-image-forensics-guard-small (v3) | 92,9 M | 224×224 | 18,69 % 4Z EER; 97,3 ms CPU | No disponible en la información | Hugging Face |
| Tamarillo/ai-image-forensics-guard-tiny (v2.1) | 21,8 M | No disponible | No disponible | No disponible en la información | Hugging Face |
| haywoodsloan-195m | 195 M (según nombre) | No disponible | 20,06 % 4Z EER; 13,15 % OpenFake Core EER | No disponible | No disponible |
| Ateeqq (detector) | No disponible | No disponible | 23,23 % 4Z EER; 17,05 % OpenFake Core EER | No disponible | No disponible |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card del autor; no se han verificado de forma independiente.

## Limitaciones y advertencias

- El rendimiento en `OpenFake Core` limpio (22,40 % EER) es peor que el de `haywoodsloan` (13,15 %) y `Ateeqq` (17,05 %), según reconoce el propio autor.
- Rendimiento bajo declarado frente a `flux.2-klein-9b` (0,570), lo que indica que no generaliza igual de bien a todos los generadores recientes.
- La deduplicación por SHA256 exacto no descarta la presencia de near-duplicates perceptuales o recomprimidos entre los conjuntos de evaluación y las fotografías reales de origen web, según advierte el autor.
- Los resultados de benchmarks están marcados como `verified: false` en el model-index; son cifras declaradas por el autor y no verificadas de forma independiente.
- Al ser un clasificador binario, la salida no es calibrada per se: en producción conviene aplicar umbrales ajustados al coste de falsos positivos y falsos negativos del caso de uso.
- El modelo no detecta contenido generado por texto ni audio; su alcance se limita a imágenes.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta garantías sobre robustez frente a ataques adversariales o ediciones deliberadas de la imagen.
- El tamaño de 316,3 M parámetros y 1151 ms en CPU lo hacen poco adecuado para despliegues en navegador o dispositivos con recursos muy limitados; para esos casos el autor recomienda las variantes `small` o `tiny`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Backbone base: https://huggingface.co/google/siglip2-large-patch16-384
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal de forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Variante small: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Variante tiny: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
