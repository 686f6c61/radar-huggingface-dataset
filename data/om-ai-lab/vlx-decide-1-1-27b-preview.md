# om-ai-lab/VLX-Decide-1.1-27B-Preview

## Resumen

VLX-Decide-1.1-27B-Preview es un modelo de decisión de tipo "System One" desarrollado por OmAI Lab, publicado como avance preliminar de la versión 1.1 de la familia VLX-Decide. Dado un contexto (texto libre o JSON estructurado), una instrucción y un conjunto finito de candidatos, el modelo devuelve una distribución de probabilidad calibrada sobre esos candidatos en una sola pasada hacia delante, sin generación autorregresiva de texto. Ligado a un identificador estable, cada candidato conserva la puntuación asociada a su opción original.

Con 26.085.330.160 parámetros totales (unos 26,09 B), el modelo emplea un backbone híbrido en precisión BF16 que combina atención completa no causal y Gated DeltaNet, y una cabeza de lectura en FP32 denominada Mixture of Readouts (MoR). Es relevante ahora porque propone un patrón distinto al del LLM generativo clásico para la toma de decisiones en agentes: puntuar y clasificar hasta 255 candidatos por pregunta mediante selección (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`). Todo ello sin coste de análisis libre del texto generado y con probabilidades calibradas.

Se distribuye bajo licencia `omai-1.0` (de tipo "other"), con el repositorio alojado en Hugging Face y una etiqueta de pipeline `zero-shot-classification`. La model card advierte explícitamente de que se trata de una instantánea previa y no de la versión oficial final: los pesos, los valores por defecto de servicio y la documentación pueden cambiar antes del lanzamiento definitivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrido no generativo: atención completa no causal + Gated DeltaNet, con lectura Mixture of Readouts (MoR) |
| Parámetros totales | 26.085.330.160 (~26,09 B) |
| Parámetros activos | No aplica (no es MoE; no disponible como dato separado) |
| Longitud de contexto | Modo `default`: sin truncado. Modo `jevbench`: hasta 32.768 tokens sin pérdida con FA2 (24.576 con SDPA), con fallback BM25 por encima del límite |
| Tipos de cuantización | No disponible (solo se documenta backbone BF16 y readout FP32; no se enumeran formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | `omai-1.0` (categoría "other") |
| Formato de pesos | Safetensors (incluye `pointer.safetensors`); carga con `transformers` y runtime propio `vlx_decide` |

## Arquitectura y entrenamiento

El backbone es un transformador híbrido en BF16 que combina atención completa no causal con capas Gated DeltaNet, una familia de modelos de estado recurrente con decaimiento controlado. Sobre la representación final se aplica un mecanismo de *pointer pooling* del último token y una lectura Mixture of Readouts en FP32 compuesta por dos ramas: una cabeza de códigos de respuesta de 255 vías y una lectura de candidatos con compuerta que compara el estado de la consulta directamente con la representación del último token de cada candidato (`m = 256`). Esta combinación produce decisiones tipadas en una única pasada hacia delante.

El modelo no genera texto libre: su salida es una distribución de probabilidad calibrada sobre los candidatos suministrados. La model card no detalla el volumen de tokens de entrenamiento, la composición del corpus ni si se emplearon técnicas de RLHF, DPO u otras fases de alineación, por lo que esos datos deben considerarse **no disponibles**. Sí se menciona el uso de FlashAttention-2 como backend por defecto (con alternativa PyTorch SDPA vía `VLX_ATTN_IMPL=sdpa`), junto con `flash-linear-attention 0.5.2`, `causal-conv1d 1.7.0` y Triton 3.8.0 como dependencias de ejecución.

## Capacidades

- Decisión puntuada en una sola pasada: devuelve distribuciones calibradas sobre candidatos en lugar de texto generado.
- Tres tipos de decisión tipada: selección (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`).
- Hasta 255 candidatos por pregunta, manejados dentro del mismo mecanismo de readout.
- Acepta contexto en texto o en JSON estructurado como estado de entrada.
- Soporte de múltiples preguntas independientes en una sola llamada (`choice`, `noul` y `score` simultáneamente).
- Identificadores estables por candidato para trazar cada puntuación hasta su opción origen.
- Métrica de confianza asociada a cada decisión (campo `confidence`).
- Orientado a agentes: la aplicación de referencia que la propia documentación incluye es el enrutado de tickets de soporte.
- Modo `jevbench` con calibración específica, calentamiento de kernels, compresión BM25 consciente de la consulta y escape de tokens de control.
- No disponible: capacidades de generación de texto, visión, audio ni soporte declarado de tool calling o razonamiento multi-paso.

## Casos de uso

- Enrutado de soporte al cliente: clasificar cada ticket entre un conjunto finito de colas con la cabecera `choice` y obtener las probabilidades por cola en una sola pasada; el id estable permite traducir la decisión directamente al identificador de cola en el sistema de ticketing.
- Priorización y triaje de incidentes: combinar una pregunta `noul` de escalado urgente con una pregunta `score` ordinal sobre severidad, como muestra el ejemplo oficial de la model card, para alimentar colas de operaciones con umbrales calibrados.
- Verificación binaria de contenido: usar preguntas `noul` para cribar si un texto cumple una política antes de pasarlo a otro sistema más costoso; la confianza permite retirar por debajo de un umbral antes de decidir manualmente.
- Clasificación masiva sin generación de texto: procesar lotes de documentos con `zero-shot-classification` sobre listas de etiquetas sin invocar un LLM generativo, evitando la latencia y el coste de decodificarse token a token.
- Agentes de decisión en bucle: integrar el decider como componente que propone la siguiente opción en un conjunto acotado de acciones, con la calibración como señal para activar escalado o decodificación especulativa en un modelo generativo auxiliar.
- Clasificación de consultas sobre catálogos grandes: aprovechar el límite de 255 candidatos por pregunta para construir taxonomías jerárquicas y resolver la primera capa con una sola llamada por documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona JevBench como conjunto de referencia para calibrar el modo `jevbench`, pero sin cifras comparecidas.

## Requisitos de hardware

- **GPU mínima**: una GPU NVIDIA con al menos 80 GB de memoria, según la model card.
- **Referencia de evaluación**: 8 × NVIDIA H100 80 GB, una réplica por GPU, con tamaño de lote 1.
- **Encaje en GPU de consumo**: no disponible; con 26,09 B de parámetros en BF16 más readout en FP32 no cabe en GPUs de consumo sin cuantizar, y la guía oficial solo documenta ejecución en una GPU de 80 GB o más.
- **Precisión de inferencia**: backbone en BF16; readout Mixture of Readouts en FP32.
- **Backends de atención**: FlashAttention-2 por defecto; PyTorch SDPA como alternativa mediante `VLX_ATTN_IMPL=sdpa`.
- **Software requerido**: Python 3.12, PyTorch 2.10.0+cu126, `torchvision 0.25.0`, `transformers 5.17.0`, `flash-linear-attention 0.5.2`, `causal-conv1d 1.7.0`, Triton 3.8.0.
- **Opciones de despliegue**: runtime Python incluido (`vlx_decide_runtime.VLXDecide`) y servidor HTTP local (`vlx_decide_server.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el modelo no está en formato GGUF.
- **Latencia y throughput**: no disponibles. El modo `jevbench` activa un calentamiento explícito de kernels al arrancar, lo que sugiere que la latencia depende del modo de servicio; no se publican valores concretos.
- **Verificación de pesos**: la carga admite `verify="full"` (hash SHA-256 de todos los shards) o `verify="size"`; en este último caso, `pointer.safetensors` se verifica igualmente con SHA-256.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLX-Decide-1.1-27B-Preview | 26,09 B | Sin truncado (`default`); 32.768 tokens (FA2) en `jevbench` | Decisión tipada en una pasada, hasta 255 candidatos | `omai-1.0` | Hugging Face, preview |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible modelos equivalentes (same-size, same-task) que permitan una comparación cuantitativa realista. VLX-Decide se posiciona en la categoría de modelos deciders de tipo System One, frente a los LLM generativos usados como clasificadores zero-shot, pero no se aportan cifras que permitan contrastarlo con alternativas concretas.

## Limitaciones y advertencias

- **Versión preliminar**: es una instantánea de preview; los pesos, los valores por defecto de servicio y la documentación pueden cambiar antes de la versión oficial.
- **Licencia no estándar**: `omai-1.0` es una licencia propia categorizada como "other"; las restricciones de uso comercial deben consultarse en el fichero LICENSE antes de adoptarla en producción.
- **Ausencia de datos de entrenamiento**: no se publica volumen de tokens, composición del corpus ni proceso de alineación (RLHF/DPO), lo que impide auditar sesgos y orígenes de datos.
- **Idiomas no declarados**: la ficha del Hub no lista idiomas soportados; la calidad multilingüe no está verificada.
- **Alcance funcional acotado**: no es un modelo generativo; no sirve para producir texto libre, y la documentación no describe soporte de tool calling ni de razonamiento multi-paso autónomo.
- **Límite de candidatos**: máximo de 255 opciones por pregunta; las taxonomías más amplias requieren jerarquías o particiones.
- **Límites de contexto dependientes del modo**: el modo `jevbench` sin pérdida llega hasta 32.768 tokens con FA2 y 24.576 con SDPA; por encima aplica compresión BM25 con caída a heurística, lo que puede degradar la precisión en contextos muy largos.
- **Riesgo de calibración fuera de dominio**: la documentación describe el modo `default` con probabilidades sin suelo frente al modo `jevbench` con calibración JevBench; utilizar la calibración fuera del dominio o del modo previsto puede sobreestimar la confianza.
- **Requisitos de hardware elevados**: no cabe en GPU de consumo y exige al menos 80 GB de memoria en una única GPU.
- **Sin benchmarks públicos**: no hay números publicados de MMLU, HumanEval, GSM8K ni de la propia JevBench, por lo que el rendimiento real no puede contrastarse.
- **Dependencias específicas**: requiere versiones muy concretas de PyTorch, Transformers y extensiones CUDA (FA2), y la integración con ecosistemas estándar de servicio (vLLM, TGI, Ollama) no está documentada.

## Enlaces

- [Hugging Face: om-ai-lab/VLX-Decide-1.1-27B-Preview](https://huggingface.co/om-ai-lab/VLX-Decide-1.1-27B-Preview)
- [Paper (arXiv:2612.11416)](https://arxiv.org/abs/2612.11416)
- [Página del proyecto en GitHub](https://github.com/om-ai-lab/VLX-Decide)
- [Plataforma VLX](https://platform.om-ai.com)
- [Organización OmAI Lab en Hugging Face](https://huggingface.co/om-ai-lab)
- [Fichero de licencia](https://huggingface.co/om-ai-lab/VLX-Decide-1.1-27B-Preview/blob/main/LICENSE)
- [requirements.txt del paquete](https://huggingface.co/om-ai-lab/VLX-Decide-1.1-27B-Preview/blob/main/requirements.txt)
