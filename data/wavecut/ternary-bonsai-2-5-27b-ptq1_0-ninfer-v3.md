# WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PTQ1_0 NInfer v3 es un artefacto de inferencia en formato propietario `.ninfer` (v3) que empaqueta el modelo de lenguaje y visión Ternary Bonsai 2.5 27B de PrismML, en su variante cuantizada ternaria PTQ1_0 (1,75 bits por peso), para el motor NInfer-all, un fork mantenido por WaveCut del proyecto NInfer. El modelo base es un Qwen3.8-27B adaptado a pesos ternarios, con torre de visión Qwen3.8-27B y cabeza MTP (multi-token prediction) para decodificación especulativa.

El artefacto resuelve un problema muy concreto: ejecutar un modelo multimodal de 27.000 millones de parámetros en GPUs de consumo (RTX 3090, 4090, 5090, RTX PRO 6000) con un único fichero de 6,17 GiB y una ventana de contexto de 262.144 tokens. Es relevante porque combina cuantización extrema (1,75 bits/peso con rotaciones Hadamard), decodificación especulativa sin drafter externo y soporte de imagen-texto en un formato optimizado para el motor NInfer-all.

El artefacto está restringido: solo funciona con NInfer-all (rama `master` de `iamwavecut/ninfer-all`), ya que el formato `gguf_ptq1_0` y el uso auxiliar `hadamard_signs` no existen en NInfer upstream. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas GDN (gated delta network) y atención; 64 capas en las proyecciones de texto; cabeza MTP de una capa; torre de visión Qwen3.8-27B |
| Parametros totales | 27B (modelo base Ternary Bonsai 2.5 27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bits/peso; bloques de 128 valores ternarios en 28 bytes, cinco dígitos en base 3 por byte y una escala binary16); MTP en Q4_0; torre de visión en Q4/Q5/Q6/Q8; controles GDN en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 6.625.487.872 bytes / 6,17 GiB); modelo base disponible en GGUF |
| Tamano del repositorio | 6,6 GB |
| Motor de inferencia | NInfer-all (rama master de iamwavecut/ninfer-all); NInfer upstream no lo soporta |
| Modalidades | image-text-to-text (texto y visión) |

## Arquitectura y entrenamiento

El modelo base es Ternary Bonsai 2.5 27B de PrismML, un modelo derivado de Qwen3.8-27B con pesos ternarios. La arquitectura combina 64 capas con proyecciones de texto ternarias y controles GDN (gated delta network) en BF16/FP32, lo que sugiere un diseño híbrido entre atención y mecanismos de estado recurrente. Las proyecciones ternarias están rotadas con transformadas de Hadamard, de modo que cada proyección lleva un vector de signos asociado a su anchura de entrada; el motor restaura cada fila de token con los signos de la anchura oculta.

La cuantización PTQ1_0 almacena 128 valores ternarios en 28 bytes (cinco dígitos en base 3 por byte más una escala binary16), lo que da 1,75 bits por peso. La cabeza MTP es la bloque 64 del GGUF `-mtp` de PrismML, con matrices en Q4_0 copiadas byte a byte y afinada por PrismML a partir de la cabeza de Bonsai 2. La cabeza de propuesta reutiliza las filas de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, con la rotación de la cabeza; MTP redacta a través de ella salvo que se pase `--full-draft-head`. La torre de visión es la de Qwen3.8-27B en formatos Q4/Q5/Q6/Q8. La plantilla de chat es la `qwen3_8.jinja` fijada por NInfer.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multilingüe (idiomas concretos no disponibles).
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante la torre de visión Qwen3.8-27B.
- Decodificación especulativa mediante cabeza MTP integrada, sin drafter externo.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Ejecución en GPUs de consumo gracias a la cuantización ternaria PTQ1_0.
- Decodificación con propuesta de tokens restringida a los 131.072 tokens más frecuentes (o cabeza completa con `--full-draft-head`).
- Plantilla de chat compatible con el formato de Qwen3.8-27B.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Asistente multimodal en estación de trabajo local: el modelo procesa imágenes y texto con una ventana de 262.144 tokens y cabe en 6,17 GiB de peso, por lo que puede desplegarse en una RTX 4090 o RTX 5090 para tareas de análisis de documentos con figuras, capturas o diagramas sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o extraer información de contratos, informes o expedientes completos en una sola pasada, algo crítico en entornos legales o de auditoría donde no se pueden fragmentar los documentos.
- Generación de descripciones y etiquetado de imágenes a escala: la torre de visión integrada permite clasificar, describir o anotar lotes de imágenes en pipelines internos, con el coste de un modelo local en lugar de una API externa.
- Investigación sobre cuantización extrema: el artefacto sirve como banco de pruebas para estudiar el impacto de PTQ1_0 con rotaciones Hadamard y decodificación MTP en calidad y latencia, comparándolo con la variante PQ2_0 del mismo modelo.
- Despliegue en entornos con restricciones de memoria: en GPUs con 24 GB (RTX 3090, 4090) o 32 GB (RTX 5090), el peso de 6,17 GiB deja margen amplio para la caché KV de ventanas largas, lo que permite servir contexto extendido donde un modelo de 27B en BF16 no cabría.
- Evaluación de motores de inferencia: el artefacto está pensado para comparar NInfer-all frente a otras rutas (llama.cpp, vLLM) en términos de latencia con y sin MTP, y para validar el formato `gguf_ptq1_0` y el uso `hadamard_signs`.
- Inferencia multimodal en Docker: el autor proporciona la imagen `ghcr.io/iamwavecut/ninfer-all`, lo que facilita reproducir el entorno (driver NVIDIA CUDA 13, 580 o superior, NVIDIA Container Toolkit) en clústeres o máquinas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que PTQ1_0 decodifica una petición más rápido sin drafter en todas las tarjetas medidas y deja más espacio para ventanas largas, mientras que PQ2_0 es más rápido con MTP, con varias peticiones simultáneas y en prompts, pero no se aportan cifras concretas de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 6,17 GiB; el consumo total depende de la caché KV para 262.144 tokens y de la torre de visión, no disponible en la información proporcionada.
- GPUs objetivo declaradas en las etiquetas del repositorio: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000.
- Cabe en GPU de consumo: sí, según las etiquetas del autor (RTX 3090, 4090, 5090).
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), disponible en releases de GitHub y como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream rechaza el fichero. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de entorno: driver NVIDIA de la rama CUDA 13, versión 580 o superior, y NVIDIA Container Toolkit para la imagen Docker.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PTQ1_0 NInfer v3 (este) | 27B | 262.144 | PTQ1_0 (1,75 bits/peso) | Apache 2.0 | NInfer-all |
| Ternary Bonsai 2.5 27B PQ2_0 NInfer-all | 27B | 262.144 | PQ2_0 | Apache 2.0 | NInfer-all |
| Ternary Bonsai 2.5 27B GGUF (PrismML) | 27B | no disponible | GGUF (incluye PTQ1_0, PQ2_0, MTP) | Apache 2.0 | llama.cpp y compatibles |
| Qwen3.8-27B | 27B | no disponible | BF16 y cuantizaciones estándar | no disponible | múltiples |

La comparativa se limita a las variantes del mismo modelo base y a Qwen3.8-27B, del que procede la arquitectura y la torre de visión; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el formato `gguf_ptq1_0` y el uso `hadamard_signs` solo existen en la rama `master` de `iamwavecut/ninfer-all`; NInfer upstream rechaza el fichero. Esto limita la portabilidad y ata el despliegue al mantenimiento de un fork.
- Requisitos de entorno estrictos: driver NVIDIA de la rama CUDA 13, versión 580 o superior, y NVIDIA Container Toolkit para la imagen Docker.
- Licencia Apache 2.0 declarada, pero el modelo base es de PrismML y procede de Qwen3.8-27B; conviene verificar las condiciones de uso comercial de toda la cadena de modelos antes de producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; no hay benchmarks publicados que permitan estimar la degradación de calidad frente al modelo en BF16.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe más allá de lo que herede de Qwen3.8-27B.
- La cabeza de propuesta por defecto solo cubre los 131.072 tokens más frecuentes; para vocabulario completo hay que activar `--full-draft-head`.
- Bonsai 2.5 no tiene adaptador DFlash2, según la model card.
- La cuantización PTQ1_0 a 1,75 bits/peso implica una pérdida de precisión no documentada; el autor recomienda PQ2_0 para cargas con MTP, varias peticiones simultáneas o prompts largos.
- El mantenimiento del fork depende de financiación externa: el autor declara en la model card que busca patrocinadores a largo plazo para costear las GPUs de desarrollo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3
- Variante PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor para patrocinio: https://selit.ski/#contact
