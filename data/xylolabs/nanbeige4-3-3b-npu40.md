# Xylolabs/Nanbeige4.3-3B-NPU40

## Resumen

Nanbeige4.3-3B-NPU40 es una versión cuantizada y compilada del decodificador de texto de Nanbeige/Nanbeige4.3-3B (revisión `2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12`), empaquetada por Xylolabs Inc. en formato propietario `n40pack` para tarjetas NPU conectadas por PCIe. No es un modelo entrenado desde cero: es un artefacto de despliegue que contiene únicamente el decodificador de texto del modelo original, transformado mediante el compilador `xylo-npu-compiler`.

El paquete se distribuye como un único fichero de 4,74 GB con pesos de 8 bits y activaciones de 16 bits (`w8a16o16`, agrupación de cuantización global 8), y requiere `xylo-npu-runtime` v0.16.0 o superior para cargarse. El modelo base es un transformer de 3.000 millones de parámetros con capacidades declaradas para inglés y chino y etiqueta de pipeline `text-generation`.

Su relevancia es acotada pero específica: permite ejecutar un modelo de 3B en hardware NPU de Xylolabs sin pasar por el proceso habitual de conversión, a costa de quedar ligado a un runtime propietario y a una licencia propia (Xylolabs Proprietary License 1.0) que se superpone a la Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; solo decodificador de texto) |
| Parametros totales | 3B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8a16o16 (pesos 8 bits, activaciones 16 bits, cuantización global 8) |
| Idiomas soportados | en, zh |
| Licencia | Xylolabs Proprietary License 1.0 para los ficheros compilados; Apache 2.0 para el modelo original |
| Formato de pesos | n40pack (paquete compilado para NPU; no safetensors ni GGUF) |

Datos adicionales del repositorio: tamaño del repo 4,7 GB, fichero único `nanbeige43_3b_w8a16o16_global8.n40pack` de 4,74 GB, etiquetas `npu40`, `n40pack`, `npu`, `quantized`, `nanbeige`, `text-generation`. Fecha de creación: 2026-12-29; última actualización: 2027-01-01.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: se limita a referenciar Nanbeige/Nanbeige4.3-3B en la revisión indicada y a especificar que estos ficheros contienen el decodificador de texto compilado para una tarjeta NPU PCIe mediante `xylo-npu-compiler`. No se documentan número de capas, dimensión oculta, mecanismo de atención, ni si existen componentes adicionales (codificador visual, cabezales de audio, etc.) presentes en el modelo original.

Tampoco se proporciona información sobre el entrenamiento del modelo base: ni volumen de tokens, ni composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. La única información operativa sobre el proceso de empaquetado es la cuantización aplicada (`w8a16o16` con agrupación global 8) y el requisito de runtime `xylo-npu-runtime` v0.16.0 o superior.

## Capacidades

- Generación de texto en inglés y chino (idiomas declarados en la model card).
- Decodificación de texto como único componente incluido: el paquete contiene el decodificador, no se confirma la presencia de codificador visual ni otras modalidades.
- Razonamiento, generación de código, matemáticas y capacidad de instrucciones: no confirmado en la información disponible; dependen del modelo base y no se detallan.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües adicionales: no disponible (solo en y zh declarados).
- Modo de razonamiento o etiquetas think: no disponible.
- Ejecución en tarjetas NPU PCIe mediante `xylo-npu-runtime` v0.16.0 o superior.

## Casos de uso

- Despliegue de un modelo de texto de 3B en tarjetas NPU de Xylolabs: el paquete está precompilado y cuantizado a 8 bits de pesos con activaciones de 16 bits, por lo que se carga directamente con `xylo-npu-runtime` v0.16.0+ sin conversión adicional.
- Generación de texto en inglés y chino en entornos con hardware NPU: el repo declara `en` y `zh` como idiomas soportados, lo que cubre aplicaciones bilingües de redacción, resumen o reescritura dentro de ese par de idiomas.
- Inferencia de bajo requisito de VRAM en escenarios con memoria limitada: con pesos de 8 bits y un fichero de 4,74 GB, el modelo requiere significativamente menos memoria que una versión en 16 bits del mismo tamaño.
- Prototipado y evaluación interna sobre hardware NPU: la disponibilidad de un paquete listo para ejecutar permite medir latencia y throughput reales del 3B en la NPU antes de comprometerse a un despliegue mayor.
- Integración en pipelines de generación de texto con runtime dedicado: el artefacto es autocontenido y versionado contra una revisión concreta del modelo base (`2840e39d...`), lo que facilita la reproducibilidad del binario desplegado.
- Uso como componente de texto dentro de un sistema mayor: al contener únicamente el decodificador, puede combinarse con módulos adicionales (por ejemplo, un codificador de entrada o un orquestador) siempre que el integrador respete los términos de la licencia propietaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU PCIe de Xylolabs (etiqueta `npu40`); no se indica compatibilidad con GPU NVIDIA, AMD o CPU.
- Runtime requerido: `xylo-npu-runtime` v0.16.0 o superior; los ficheros no se cargan con vLLM, llama.cpp, Ollama, TGI ni otros backends estándar, que no aparecen mencionados en la documentación.
- Huella de memoria: fichero de pesos de 4,74 GB en precisión `w8a16o16`; la memoria total necesaria (incluido el almacenamiento intermedio de activaciones y contexto) no está indicada.
- VRAM estimada: no disponible.
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible; el artefacto está compilado exclusivamente para NPU de Xylolabs.
- Ejecución en GPU de consumo: no disponible; el formato `n40pack` no es un formato de propósito general.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-NPU40 | 3B (según modelo base) | no disponible | n40pack | Propietaria 1.0 (artefacto) / Apache 2.0 (base) | NPU PCIe de Xylolabs |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | no disponible | Apache 2.0 | GPU/CPU estándar (no confirmado) |
| Otros modelos de ~3B con cuantización 8 bits (p. ej. versiones GGUF de 3B) | 3B aprox. | no disponible | GGUF / safetensors | según modelo | GPU, CPU, Apple Silicon |

La comparación cuantitativa no es posible con la información disponible: la model card no publica resultados de benchmarks ni especificaciones detalladas del modelo base. La diferencia principal frente a alternativas es el formato: `n40pack` es propietario y solo se carga con el runtime de Xylolabs, mientras que una version cuantizada a GGUF o safetensors del mismo modelo base sería portable a backends estándar. La disponibilidad del paquete también es marginal: 0 descargas y 1 like en el momento de la ficha.

## Limitaciones y advertencias

- Licencia: los ficheros compilados y el texto asociado están bajo Xylolabs Proprietary License 1.0, que puede imponer restricciones adicionales al uso comercial más allá de la Apache 2.0 del modelo original; es necesario revisar el fichero `LICENSE` antes de usarlo en producción.
- Dependencia de hardware y runtime: el modelo solo se carga con `xylo-npu-runtime` v0.16.0 o superior en una NPU PCIe de Xylolabs; no hay soporte declarado para GPU, CPU ni backends estándar (vLLM, llama.cpp, Ollama, TGI).
- Contenido parcial: el paquete contiene únicamente el decodificador de texto; si el modelo base incorpora otras modalidades o componentes, no están incluidos.
- Idiomas: solo se declaran inglés y chino; no está confirmado el rendimiento en castellano u otros idiomas.
- Sesgos y alucinaciones: no se documenta ningún análisis de sesgos, evaluación de seguridad ni tasas de alucinación.
- Contexto: la longitud máxima de contexto no se especifica, lo que impide planificar despliegues con ventanas largas.
- Trazabilidad: el artefacto está anclado a una revisión concreta (`2840e39d...`) del modelo base; las actualizaciones del modelo original no se propagarán automáticamente.
- Madurez: repositorio con 0 descargas y 1 like en el momento de la ficha; no hay evidencia pública de uso en producción.
- Cualquier afirmación sobre rendimiento, calidad o capacidades adicionales (código, matemáticas, agentes, tool calling) no está respaldada por la documentación disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NPU40
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B (revisión `2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12`)
- Compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de referencia del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia del artefacto: fichero `LICENSE` en el repositorio de Hugging Face
- Licencia del modelo base: fichero `LICENSE-ORIGINAL` en el repositorio de Hugging Face
- Aviso de atribución: fichero `NOTICE` en el repositorio de Hugging Face
