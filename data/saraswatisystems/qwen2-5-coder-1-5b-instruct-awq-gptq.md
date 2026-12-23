# saraswatisystems/Qwen2.5-Coder-1.5B-Instruct-AWQ-GPTQ

## Resumen

Qwen2.5-Coder-1.5B-Instruct-AWQ-GPTQ es una copia cuantizada a 4 bits del modelo Qwen/Qwen2.5-Coder-1.5B-Instruct, publicado por Saraswati Systems LLP. El modelo original es de Alibaba Cloud; Saraswati Systems se limita a convertir las capas lineales de los 28 bloques transformer a enteros de 4 bits mediante un cuantizador propio que combina escalado sensible a activaciones al estilo AWQ con redondeo GPTQ. No se ha reentrenado ni ajustado nada: arquitectura, tokenizador y entrenamiento son los del modelo base.

El resultado es un checkpoint de 1,61 GB en formato AWQ estándar (quant_method: awq, versión gemm, 4 bits, group size 128, con zero point), con nombres, tipos y formas de tensor idénticos a los de Qwen/Qwen2.5-Coder-1.5B-Instruct-AWQ, por lo que cualquier cargador compatible con ese repositorio debería leer este. Es una release de investigación con pruebas limitadas y un conjunto de benchmarks propio, no directamente comparable con los harness oficiales.

Su relevancia práctica es que permite ejecutar un modelo de código de 1.5B en hardware muy modesto (incluso CPU) con una huella de memoria reducida, manteniendo una distribución de salida cercana a la del modelo sin cuantizar (KL media de 0,0226 nats frente a 0,0388 del AWQ oficial, según las mediciones del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (28 bloques transformer), cuantizado a 4 bits en capas lineales |
| Parametros totales | 1,5B (heredados del modelo base Qwen2.5-Coder-1.5B-Instruct; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4 bits AWQ/GPTQ (quant_method: awq, version: gemm, group size 128, con zero point) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,61 GB), compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-Coder-1.5B-Instruct: un transformer denso de 28 bloques con tokenizador propio de Qwen. Saraswati Systems no ha modificado la arquitectura ni el entrenamiento; su aportación es exclusivamente la cuantización. Las capas lineales se convierten a enteros de 4 bits con un cuantizador propio que combina escalado sensible a activaciones (estilo AWQ) con redondeo GPTQ, usando group size 128 y zero point. El formato resultante es el AWQ estándar (versión gemm).

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. El autor indica que el proceso de cuantización se calibró con textos de validación de los mismos datasets usados para evaluar, sin solapamiento entre conjuntos, y que no se dispone de los datos de calibración del AWQ oficial.

## Capacidades

- Generación de texto y conversación en formato chat (pipeline text-generation, tag conversational).
- Generación de código en múltiples lenguajes: los benchmarks del autor cubren Python, C++ y Java.
- Razonamiento y resolución de problemas de programación (evaluado con MBPP y HumanEval-X).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repo.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Compatible con text-generation-inference y endpoints_compatible según los tags del repositorio.

## Casos de uso

- Autocompletado de código en entornos de desarrollo: el modelo puede integrarse en extensiones de editor para sugerir funciones y corregir código en Python, C++ y Java, aprovechando su tamaño reducido para ejecutarse en local con baja latencia.
- Generación de código en pipelines de integración: puede usarse para producir borradores de tests o parches en flujos automatizados donde no se requiere un modelo grande y se prioriza el coste de inferencia.
- Asistente de programación en CPU: al ser un checkpoint de 4 bits de 1,61 GB, es viable ejecutarlo en máquinas sin GPU para tareas de generación de código de complejidad media.
- Educación y aprendizaje de programación: puede explicar fragmentos de código y generar ejemplos en formato chat, útil en entornos docentes con recursos de hardware limitados.
- Prototipado rápido de aplicaciones de código: permite validar ideas de producto con un modelo ligero antes de escalar a modelos mayores, manteniendo una distribución de salida cercana al modelo base sin cuantizar.
- Evaluación de técnicas de cuantización: el repositorio incluye métricas de divergencia KL y comparativas frente al AWQ oficial, lo que lo convierte en un caso de estudio para investigadores que analizan el impacto de la cuantización en modelos de código.
- Despliegue en entornos con memoria restringida: su formato AWQ estándar permite servirlo con text-generation-inference o cargadores compatibles con AWQ en contenedores de poca memoria.

## Benchmarks y rendimiento

Resultados medidos por el autor el 2026-12-18 con su propio motor de inferencia en una GPU, con prompt de chat, temperatura 0, máximo 768 tokens nuevos y una muestra por problema (pass@1, problemas resueltos / problemas planteados):

| Benchmark | Lenguaje | Este modelo | AWQ oficial | Base sin cuantizar |
|---|---|---|---|---|
| MBPP, split de test sanitizado | Python | 168 / 257 | 162 / 257 | 164 / 257 |
| MultiPL-E mbpp-cpp | C++ | 207 / 397 | 176 / 397 | 216 / 397 |
| MultiPL-E mbpp-java | Java | 192 / 331 | 198 / 331 | 193 / 331 |
| HumanEval-X | Python | 116 / 164 | 108 / 164 | 117 / 164 |
| HumanEval-X | C++ | 71 / 164 | 76 / 164 | 74 / 164 |
| HumanEval-X | Java | 96 / 164 | 101 / 164 | 105 / 164 |

| Métrica de divergencia respecto al base | Este modelo | AWQ oficial |
|---|---|---|
| KL media (nats) | 0,0226 | 0,0388 |
| KL mediana | 0,0026 | 0,0052 |
| Mayor divergencia en una posición | 8,83 | 4,29 |
| Mismo token top-1 que el base | 96,0% | 94,9% |

Advertencias del propio autor sobre estas cifras: la mayoría de diferencias están dentro del ruido (en HumanEval-X dos builds del mismo modelo discrepan típicamente en 11 a 23 problemas por lenguaje en ambos sentidos); la ventaja en C++ de MBPP (207 frente a 176) se debe en gran parte a que 60 de las 397 respuestas del AWQ oficial alcanzaron el límite de 768 tokens con bucles de líneas `#include`; y los resultados no son comparables con puntuaciones publicadas porque usan prompts de chat y un ejecutor de tests propio, más estricto en algunos casos (no añade cabeceras C++ omitidas, faltaba Boost en dos problemas y se excluyeron 55 problemas de Java que requieren `javatuples`).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 1,61 GB en 4 bits; la VRAM total dependerá del contexto y del runtime, pero el modelo está diseñado para caber en GPUs de gama baja. El autor probó la carga en CPU con torch 2.16.0, transformers 5.27.1, accelerate 1.16.0 y gptqmodel 7.15.0.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del checkpoint, es razonable esperar que quepa en GPUs consumer de 4 GB o más, aunque el autor no lo confirma.
- Cabe en consumer GPU: sí, por tamaño de pesos (1,61 GB), aunque no hay confirmación explícita del autor sobre modelos concretos.
- Opciones de despliegue: transformers (con gptqmodel importado antes de from_pretrained en transformers 5.x), text-generation-inference (tag text-generation-inference) y cualquier cargador compatible con el formato AWQ de Qwen/Qwen2.5-Coder-1.5B-Instruct-AWQ.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Saraswati Systems) | 1,5B | No disponible | 4 bits AWQ/GPTQ propio | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-Coder-1.5B-Instruct-AWQ | 1,5B | No disponible | 4 bits AWQ oficial | Apache 2.0 | Hugging Face (organización Qwen) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible | BF16 sin cuantizar | Apache 2.0 | Hugging Face (organización Qwen) |

En los benchmarks del autor, este modelo y el AWQ oficial obtienen resultados estadísticamente indistinguibles en HumanEval-X y MBPP (Python y Java); la única diferencia notable es la de C++ en MBPP, atribuida a un modo de fallo concreto del AWQ oficial en ese formato de prompt. Frente al base sin cuantizar, este modelo resuelve 9 problemas menos en C++ de MBPP y 9 menos en Java de HumanEval-X, con el resto de celdas dentro de 4 problemas. En divergencia KL respecto al base, este modelo obtiene una media menor que el AWQ oficial (0,0226 frente a 0,0388), aunque con una mayor divergencia máxima en una sola posición (8,83 frente a 4,29).

## Limitaciones y advertencias

- Release de investigación con poca validación: el propio autor lo describe como una release de hobby con un conjunto pequeño de pruebas y recomienda leer las advertencias antes de confiar en él.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información proporcionada; como modelo de código de 1,5B, es esperable que genere APIs o funciones inexistentes.
- Idiomas: solo inglés según la etiqueta del repositorio; no hay soporte declarado de castellano.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificarla en el modelo base antes de usarlo en conversaciones largas.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el modelo base es de Alibaba Cloud y la cuantización es de Saraswati Systems; conviene revisar el archivo LICENSE del repositorio.
- Los benchmarks no son comparables con puntuaciones publicadas: prompts de chat, ejecutor de tests propio y exclusiones de problemas (Boost no instalado, 55 problemas de Java excluidos).
- La ventaja en C++ de MBPP frente al AWQ oficial está ligada a un modo de fallo específico (límite de 768 tokens con bucles de `#include`) y no debe interpretarse como una ventaja general.
- La divergencia máxima en una posición frente al base es mayor que la del AWQ oficial (8,83 frente a 4,29), lo que indica que en algunos puntos la cuantización propia se aleja más del modelo original.
- En transformers 5.x, la ruta de carga AWQ usa gptqmodel, que debe importarse antes de from_pretrained.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saraswatisystems/Qwen2.5-Coder-1.5B-Instruct-AWQ-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- AWQ oficial de referencia: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-AWQ
- Licencia: https://huggingface.co/saraswatisystems/Qwen2.5-Coder-1.5B-Instruct-AWQ-GPTQ/blob/main/LICENSE
- Paper referenciado (arXiv:2409.12186): https://arxiv.org/abs/2409.12186
