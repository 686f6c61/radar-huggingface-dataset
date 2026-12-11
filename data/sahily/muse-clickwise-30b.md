# SahilY/Muse-ClickWise-30B

## Resumen

Muse-ClickWise-30B es un modelo de lenguaje y visión (VLM) especializado en agentes de uso de ordenador (computer-use), desarrollado por SahilY como un ajuste fino del modelo base meta-models/Muse-Glimmer-30B. Su propósito es resolver un problema concreto y de alto riesgo en los agentes GUI: la "ceguera de accionabilidad" (actionability blindness), es decir, la tendencia de los modelos de grounding a emitir coordenadas de clic aunque el control objetivo esté bloqueado por un diálogo modal, deshabilitado o directamente ausente.

El modelo realiza una verificación visual nativa a 1080p en una sola pasada (presencia, obstrucción, estado habilitado y coordenadas) y rechaza limpiamente la acción devolviendo `[-1, -1]` cuando no puede completarse con un solo clic. Con 29.776.626.688 parámetros (aproximadamente 29,8B), se distribuye en formato safetensors BF16 y mantiene la licencia Apache-2.0 del modelo base.

El entrenamiento se realizó con el framework Halo 1.3.0 de White Circle, sin modelos profesor externos, combinando destilación auto-dirigida sobre políticas nativas a 1080p y DPO con visión congelada. Es relevante porque aborda un fallo de seguridad en producción de agentes de escritorio, manteniendo el rendimiento general del modelo base en matemáticas, visión 3D y seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (VLM), tipo `MuseGlimmerForConditionalGeneration` |
| Parametros totales | 29.776.626.688 (aprox. 29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de servicio con vLLM) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre la arquitectura del modelo base Muse-Glimmer-30B, con un torre de visión de 1.92B parámetros que permanece congelada durante la etapa de preferencias. El ajuste se realiza en dos etapas. La primera, denominada Native 1080p Self-Distilled Policy Gradients (SDPG), destila un foco visual privilegiado hacia una política de una sola pasada sin pistas, usando LoRA PEFT con r=32 y alpha=64, y sin profesor externo. La segunda etapa aplica DPO sobre pares contrafactuales (win, loss) generados on-policy, con pérdida combinada `[sigmoid, sft]` y pesos `[1.0, 0.5]`, beta=0.1 y visión congelada.

Los datos de entrenamiento se construyeron a partir de capturas reales de escritorio y móvil (OS-Atlas Linux, WaveUI-25k, ScreenSpot-v2), convertidas en gemelos contrafactuales de cuatro estados (accionable, deshabilitado, bloqueado y ausente), junto con controles deshabilitados de Ubuntu y pares exactos generados en Ubuntu 24.04 headless con GTK3 (Yaru/Adwaita) y Qt5 (Fusion/Breeze/Oxygen). El conjunto de datos está estrictamente descontaminado respecto a clickwise (solapamiento sha256 = 0). La innovación principal es la verificación visual nativa a 1080p en una sola pasada con rechazo seguro, sin regresión en capacidades generales.

## Capacidades

- Generación de texto y razonamiento general, incluyendo matemáticas (GSM8K).
- Grounding de elementos de interfaz gráfica y emisión de coordenadas de clic.
- Verificación de accionabilidad en una sola pasada: presencia, obstrucción, estado habilitado y coordenadas.
- Rechazo seguro devolviendo `[-1, -1]` cuando el objetivo está bloqueado, deshabilitado o ausente.
- Comprensión de visión 3D (evaluado en CV-Bench-3D).
- Seguimiento de instrucciones (evaluado en IFEval).
- Procesamiento de capturas de escritorio y móvil a resolución nativa 1080p.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: orientado a agentes computer-use de un solo clic, sin detalle sobre planificación multi-paso.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Automatización de escritorio con agentes GUI: el modelo puede integrarse en un bucle de control que recibe capturas de pantalla y decide si un botón es clicable antes de emitir coordenadas, evitando clics sobre controles deshabilitados o cubiertos por modales.
- Testing automatizado de interfaces: en pipelines de QA, el modelo verifica si un control está realmente accionable en cada estado de la aplicación (habilitado, deshabilitado, bloqueado por popup), reduciendo falsos positivos en pruebas de regresión de UI.
- Asistentes de accesibilidad: para usuarios con dificultades motoras, el modelo puede indicar con precisión qué elemento de la pantalla es seguro pulsar y rechazar acciones ambiguas, gracias a su verificación de estado habilitado.
- Automatización de formularios y diálogos del sistema: en entornos Ubuntu con GTK3/Qt5, el modelo reconoce menús contextuales, barras de herramientas y diálogos de impresión o preferencias, y evita clics sobre opciones deshabilitadas.
- Supervisión de seguridad en agentes autónomos: como capa de validación previa a la ejecución de acciones, el modelo actúa de filtro que bloquea clics de alto riesgo cuando detecta obstrucción o ausencia del objetivo.
- Automatización de flujos en móvil y escritorio multiplataforma: al entrenarse con capturas de OS-Atlas Linux, WaveUI-25k y ScreenSpot-v2, puede usarse en tareas de grounding sobre interfaces heterogéneas con verificación de accionabilidad.
- Evaluación de robustez de otros agentes GUI: sirve como modelo de referencia para comparar la tasa de clics inseguros de otros VLMs de grounding en escenarios contrafactuales.

## Benchmarks y rendimiento

| Benchmark | Base Muse-Glimmer-30B | Muse-ClickWise-30B | Fugas de formato |
|---|---:|---:|---:|
| GSM8K (N=100) | 97,0% | 98,0% (+1,0 pp) | 0 / 100 |
| CV-Bench-3D (N=100) | 92,0% | 92,0% (+0,0 pp) | 0 / 100 |
| IFEval Clean Sanity (N=60) | 93,3% | 96,7% (+3,4 pp) | 0 / 60 |

Los resultados se obtuvieron con vLLM 0.32.0 sobre 1 GPU H200. No se han publicado en la información disponible resultados específicos de precisión de clic ni de tasa de rechazo seguro en conjuntos de grounding GUI.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B × 2 bytes), más memoria para caché KV y activaciones; el repo ocupa 59,6 GB.
- GPU recomendadas: H200 (usada en la evaluación), A100 80 GB, H100 80 GB. Para BF16 se necesita al menos una GPU de 80 GB o varias en tensor parallel.
- Cabe en GPU de consumo: no en BF16; requeriría cuantización (no publicada en la información disponible) para intentar caber en RTX 4090 (24 GB) o similares, lo que no está documentado.
- Opciones de despliegue: vLLM 0.32.0 con `--dtype bfloat16 --max-model-len 8192 --reasoning-parser muse_glimmer --trust-remote-code`. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Muse-ClickWise-30B | 29,8B | 8192 | Apache-2.0 | VLM computer-use con verificación de accionabilidad |
| Muse-Glimmer-30B (base) | 30B (aprox.) | no disponible | Apache-2.0 | VLM generalista, sin rechazo seguro |
| Otros agentes GUI (p. ej. OS-Atlas) | no disponible | no disponible | no disponible | Grounding GUI sin verificación de estado |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; solo se dispone de la comparación directa con el modelo base.

## Limitaciones y advertencias

- El modelo está especializado en verificación de accionabilidad de un solo clic; no se documenta su comportamiento en tareas de planificación multi-paso o agentes de larga duración.
- Los idiomas soportados no están especificados; el entrenamiento se centra en capturas de escritorio y móvil, mayoritariamente en inglés y entornos Ubuntu.
- Riesgo de alucinación en la localización de coordenadas no cuantificado en la información disponible; el rechazo seguro reduce pero no elimina errores.
- Sesgos conocidos: no documentados; los datos provienen de conjuntos públicos de capturas (OS-Atlas, WaveUI, ScreenSpot-v2) y de entornos Ubuntu concretos, lo que puede limitar la generalización a otras distribuciones o interfaces.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base meta-models/Muse-Glimmer-30B.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio; conviene revisarlo antes de desplegar en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria independiente.
- La cuantización no está publicada; el despliegue en hardware de consumo no está soportado de forma documentada.

## Enlaces

- Hugging Face: https://huggingface.co/SahilY/Muse-ClickWise-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/SahilY/Muse-ClickWise-30B-data
- Framework Halo (White Circle): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
