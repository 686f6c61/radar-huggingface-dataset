# Renesas/ResNet50V2-ONNX

## Resumen

ResNet50V2-ONNX es un modelo de clasificación de imágenes ResNet50 V2 exportado a formato ONNX y publicado por Renesas para su ejecución sobre la plataforma R-Car X5H con acelerador NPU NPX6. Se trata de una adaptación de despliegue del conocido `resnet50-v2-7` del ONNX Model Zoo, no de un modelo entrenado desde cero: los pesos corresponden a la variante pre-activation de ResNet50, con 25,6 millones de parámetros.

El interés del repositorio no reside en la arquitectura (una ResNet50 V2 convencional) sino en el flujo de despliegue que documenta: el ONNX en FP32 se convierte automáticamente a INT8 en tiempo de carga o compilación mediante el toolchain MWMX de Renesas, sin necesidad de un paso separado de cuantización. El repositorio incluye además mediciones reales de latencia sobre silicio (hardware-in-the-loop) y estimaciones software del PPA Estimator, algo poco habitual en esta familia de repositorios.

Es relevante para desarrolladores de sistemas embebidos y visión artificial que necesiten ejecutar clasificación de imágenes en el hardware automotriz de Renesas, y como referencia de latencias alcanzables (del orden de 4 ms en un solo núcleo NPU) en un modelo de clasificación estándar. No está pensado para inferencia en GPU de propósito general ni para uso fuera del ecosistema X5H.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet50 V2 (red residual con pre-activation, CNN) |
| Parámetros totales | 25,6 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | FP32 en origen; INT8 automática en el toolchain MWMX / PPA Estimator |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32, `fp32/resnet50_v2_sim.onnx`) |

## Arquitectura y entrenamiento

ResNet50 V2 es una red neuronal convolucional residual de 50 capas que introduce la variante pre-activation: las operaciones de normalización por lotes y activación ReLU se aplican antes de las convoluciones dentro de cada bloque residual, lo que facilita el entrenamiento de redes profundas. La variante V2 no modifica el número total de parámetros respecto a V1 (25,6 M). El modelo realiza clasificación de imágenes sobre ImageNet; la model card indica que la tarea es clasificación de imágenes ImageNet, aunque señala que el dataset no se declara explícitamente en los datos de origen.

No se documentan en la información disponible los detalles del entrenamiento original (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO u otras técnicas de ajuste). El modelo base es `onnxmodelzoo/resnet50-v2-7`, procedente del ONNX Model Zoo. La innovación destacable del repositorio es operativa: la conversión automática de FP32 a INT8 en el momento de la compilación por el toolchain MWMX, lo que elimina la necesidad de generar y distribuir un artefacto INT8 separado.

## Capacidades

- Clasificación de imágenes (ImageNet, inferido) sobre la NPU NPX6 del SoC R-Car X5H.
- Inferencia en precisión INT8 con conversión automática desde el ONNX FP32 de origen.
- Ejecución en un solo núcleo NPU o escalado a 12 núcleos del mismo NPU.
- Soporte de dos vías de evaluación: runtime MWMX (medición sobre hardware real) y PPA Estimator (estimación software).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multimodalidad más allá de la visión.
- No dispone de capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en sistemas de automoción embebidos: el modelo se ejecuta sobre la NPU del R-Car X5H con latencias de ~4,6 ms por inferencia en un núcleo, adecuado para tareas de percepción de bajo nivel en cabina o entorno vehicular.
- Preprocesado y filtrado en pipelines de visión: usar la clasificación como etapa previa (por ejemplo, descartar fotogramas sin objetos de interés) antes de modelos más costosos, aprovechando el bajo coste computacional de una ResNet50.
- Prototipado y validación de toolchains: sirve como modelo de referencia para verificar que el flujo MWMX (ONNX FP32 → INT8 → NPX6) funciona correctamente antes de desplegar modelos propios.
- Estimación de rendimiento en fase de diseño: el PPA Estimator permite anticipar latencias y ocupación de la NPU sin disponer de la placa física, útil para dimensionar presupuestos de cómputo.
- Clasificación de imágenes en dispositivos de borde con requisitos de eficiencia energética: al ejecutarse en NPU INT8 en lugar de CPU/GPU, reduce el consumo frente a alternativas de propósito general.
- Benchmarking comparativo de hardware: las mediciones HIL publicadas permiten comparar el rendimiento del X5H frente a otras plataformas en una carga de trabajo estándar y bien conocida como ResNet50.
- Integración en flujos de CI para hardware embebido: el repositorio y sus scripts de descarga (`hf download`) facilitan la incorporación del modelo en pipelines de validación automatizada del runtime.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre Renesas R-Car X5H (NPX6 NPU, batch 1; resolución de entrada no disponible):

| Runtime | Precisión | Dispositivo | Latencia (ms) | Tipo |
|---|---|---|---|---|
| MWMX Runtime | INT8 (auto) | X5H · 1 NPU · 1 núcleo · 850 MHz | 4,605038 | Medida |
| MWMX Runtime | INT8 (auto) | X5H · 1 NPU · 12 núcleos · 850 MHz | 4,140341 | Medida |
| PPA Estimator | INT8 | X5H · 1 NPU · 1 núcleo · 1066 MHz | 2,041042 | Estimada (ratio APM vs. HW = 44,32 %) |
| PPA Estimator | INT8 | X5H · 1 NPU · 12 núcleos · 1066 MHz | 0,559915 | Estimada (ratio APM vs. HW = 13,52 %) |

No se han publicado resultados de precisión (accuracy) para este repositorio: la model card indica "TBD". Tampoco hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de visión.

## Requisitos de hardware

- Hardware de destino: placa Renesas R-Car X5H con NPU NPX6-48K; no se ejecuta en GPU de propósito general ni en CPU convencional como destino principal.
- Runtime necesario: Renesas MWMX Runtime (ejecución real) o Renesas PPA Estimator (estimación software).
- VRAM estimada: no aplica; el modelo se ejecuta en la NPU del SoC, no en memoria de GPU discreta.
- GPU recomendadas: no aplica para el flujo documentado.
- ¿Cabe en GPU de consumo? No es el caso de uso; el artefacto es un ONNX para NPU embebida.
- Opciones de despliegue: MWMX Runtime, PPA Estimator y descarga vía Hugging Face CLI (`hf download Renesas/ResNet50V2-ONNX --repo-type=model --include "fp32/*"`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo.
- Latencia y throughput: ~4,6 ms por inferencia en 1 núcleo y ~4,14 ms en 12 núcleos (medido, 850 MHz); estimaciones de 2,04 ms y 0,56 ms respectivamente a 1066 MHz. El throughput no se publica explícitamente, pero a partir de la latencia medida se sitúa en torno a 217 imágenes/s en 1 núcleo y 242 imágenes/s en 12 núcleos (cálculo derivado, no publicado).

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/ResNet50V2-ONNX | 25,6 M | Clasificación de imágenes | no aplica | Apache 2.0 | ONNX para NPU X5H |
| onnxmodelzoo/resnet50-v2-7 | 25,6 M | Clasificación de imágenes | no aplica | no disponible en la información | ONNX Model Zoo (modelo base) |
| ResNet50 V1 (referencia) | 25,6 M | Clasificación de imágenes | no aplica | no disponible en la información | Amplia disponibilidad en distintos formatos |

No se dispone de datos de rendimiento comparables de otros modelos sobre el mismo hardware en la información proporcionada, por lo que la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Modelo de visión sin capacidades de lenguaje, razonamiento ni generación de texto; no debe evaluarse con benchmarks de LLM.
- La precisión (accuracy) sobre ImageNet no está publicada ("TBD"), por lo que no se puede verificar la calidad de la conversión INT8 frente al FP32 original.
- La resolución de entrada empleada en los benchmarks no está disponible, lo que dificulta reproducir las mediciones.
- Dependencia total del ecosistema Renesas: requiere placa R-Car X5H, NPU NPX6 y el runtime MWMX o el PPA Estimator; no es portable a GPU convencionales sin reexportación.
- Las cifras del PPA Estimator son estimaciones software a 1066 MHz, no medidas reales; los ratios APM vs. HW publicados (44,32 % y 13,52 %) indican divergencias notables entre estimación y medición.
- El modelo base es un artefacto del ONNX Model Zoo; los sesgos y limitaciones del entrenamiento original (ImageNet) se heredan y no se documentan aquí.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias del toolchain de Renesas, que pueden tener licencias propias.
- Riesgo de alucinación no aplica; el riesgo relevante es de clasificación errónea en dominios alejados de ImageNet.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/ResNet50V2-ONNX
- Modelo base: https://huggingface.co/onnxmodelzoo/resnet50-v2-7
- ONNX Model Zoo: https://github.com/onnx/models
- Renesas (sitio corporativo): https://www.renesas.com/en
- Renesas, productos: https://www.renesas.com/en/products
- Renesas, acerca de: https://www.renesas.com/en/about
- Wikipedia (EN): https://en.wikipedia.org/wiki/Renesas_Electronics
- Wikipedia (FR): https://fr.wikipedia.org/wiki/Renesas_Electronics
