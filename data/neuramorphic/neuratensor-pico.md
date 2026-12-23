# Neuramorphic/neuratensor-pico

## Resumen

NeuraTensor pico es un modelo de lenguaje a nivel de byte de 414.436 parámetros desarrollado por Neuramorphic. Su particularidad es que combina neuronas leaky integrate-and-fire (LIF) con una capa state-space selectiva tipo Mamba: los spikes binarios producidas por las neuronas LIF son la única entrada de la capa SSM. El modelo se ha entrenado sobre el corpus Tiny Shakespeare (karpathy/tiny_shakespeare), tokenizado byte a byte, y viene acompañado de un artículo en arXiv (2612.36984) que estudia el coste de usar un gradiente surrogate estrecho en este tipo de arquitecturas.

Es relevante ahora porque explora una línea de investigación poco habitual —redes neuronales de impulsos (SNN) acopladas a state-space models— y publica resultados comparativos frente a un transformer del mismo tamaño y frente a la misma arquitectura sin spikes. No obstante, se trata de un modelo de investigación muy pequeño, no de un modelo de propósito general: el propio autor lo declara explícitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: neuronas leaky integrate-and-fire (LIF) + capa state-space selectiva (tipo Mamba) alimentada por spikes binarios |
| Parametros totales | 414.436 (metadatos del Hub: 415.204) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado a nivel de byte sobre texto en inglés de Tiny Shakespeare) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `neuratensor`) |

## Arquitectura y entrenamiento

La arquitectura encadena neuronas leaky integrate-and-fire que emiten spikes binarios y una capa state-space selectiva que recibe exclusivamente esos spikes como entrada. El artículo asociado analiza el efecto de un gradiente surrogate rectangular de anchura 2,5 y de decaimientos iniciales distribuidos entre 0,05 y 0,95. El checkpoint publicado corresponde a una única ejecución (seed 0) de la receta del paper con NeuraTensor 4.4.0, entrenada en CPU después del envío del artículo; no es una de las cinco ejecuciones que sustentan la tabla de resultados del paper.

Los datos de entrenamiento son Tiny Shakespeare, dividido por posición en 90 % entrenamiento, 5 % validación y 5 % test, modelado byte a byte. El entrenamiento consta de 2.000 pasos, con lotes de 32 secuencias de 128 bytes, optimizador AdamW con tasa de aprendizaje 0,01, 100 pasos de warm-up y decaimiento coseno. El entrenamiento con estas opciones requiere NeuraTensor 4.4.0, aunque los pesos también cargan en 4.3.0.

## Capacidades

- Generación de texto a nivel de byte (no usa tokenizador BPE ni similar).
- Modelado de lenguaje autorregresivo sobre secuencias de bytes.
- Capacidad de generar texto con estilo shakespeariano si se le da un prefijo adecuado, dado el corpus de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; el entrenamiento es monolingüe en inglés a nivel de byte.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en redes neuronales de impulsos: el modelo sirve como banco de pruebas reproducible para estudiar el efecto de gradientes surrogate, decaimientos y estrategias de codificación de spikes en arquitecturas SSM.
- Experimentos de eficiencia neuromórfica: permite medir el coste computacional de sustituir activaciones continuas (SiLU) por spikes binarios en una capa state-space, comparando directamente con la variante sin spikes publicada en el paper.
- Reproducción de resultados académicos: al estar el código, los pesos y el artículo disponibles, se puede replicar la curva de pérdida y las métricas de bits por byte sobre Tiny Shakespeare y sobre un fragmento de enwik8.
- Docencia y divulgación: ejemplo compacto (menos de medio millón de parámetros) para explicar cómo se entrena una SNN con gradiente surrogate y cómo se acopla a un SSM.
- Prototipado de modelos byte-level: útil para validar pipelines de inferencia con la librería `neuratensor` antes de escalar a configuraciones mayores.
- Estudio de la brecha spikes vs. activaciones continuas: el propio paper reporta que el bloque sin spikes (SiLU) obtiene mejor pérdida, por lo que el checkpoint sirve para cuantificar esa diferencia en un entorno controlado.

## Benchmarks y rendimiento

Resultados del paper (pérdida de test en bits por byte, media de cinco semillas, menor es mejor):

| Modelo | Tiny Shakespeare | enwik8 slice |
|---|---|---|
| 4.3.0 defaults | 2,650 ± 0,034 | 2,807 ± 0,021 |
| Rectangular surrogate | 2,446 ± 0,012 | 2,557 ± 0,011 |
| Rectangular surrogate + spread decays | 2,393 ± 0,012 | 2,482 ± 0,006 |
| Same block without spikes (SiLU) | 2,358 ± 0,013 | 2,420 ± 0,017 |
| Transformer of the same size | 2,474 ± 0,064 | 2,618 ± 0,028 |

Rendimiento del checkpoint publicado (una sola ejecución, seed 0):

| | Validación | Test |
|---|---|---|
| Este checkpoint | 2,178 | 2,372 |
| Paper, media de cinco semillas | 2,182 ± 0,008 | 2,393 ± 0,012 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 para los pesos (414.436 parámetros), más el estado de la capa SSM y el búfer de secuencia; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren GPU; el propio autor indica que el entrenamiento se realizó en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU.
- Opciones de despliegue: la librería oficial `neuratensor` (instalable con `pip install "neuratensor[hub]"`), con `NeuraTensorModel.from_pretrained` e `InferenceEngine`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El paper señala que un paso de entrenamiento es aproximadamente diez veces más lento que las líneas base en CPU.
- Nota de privacidad: `InferenceEngine` envía estadísticas de uso anónimas; se desactivan con `NEURATENSOR_TELEMETRY=0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pérdida test (Tiny Shakespeare, bpb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuraTensor pico (este) | 414.436 | No disponible | 2,372 (checkpoint); 2,393 ± 0,012 (paper) | Apache 2.0 | Hugging Face + código en GitHub |
| Mismo bloque sin spikes (SiLU) | Tamaño comparable | No disponible | 2,358 ± 0,013 | No disponible | Solo en el paper |
| Transformer del mismo tamaño | Tamaño comparable | No disponible | 2,474 ± 0,064 | No disponible | Solo en el paper |
| NeuraTensor 4.3.0 defaults | Tamaño comparable | No disponible | 2,650 ± 0,034 | No disponible | Solo en el paper |

La comparativa se limita a las líneas base del propio paper, ya que no se dispone de información sobre otros modelos de la misma categoría (SNN + SSM a nivel de byte).

## Limitaciones y advertencias

- Es un modelo de investigación pequeño, no un modelo de lenguaje de propósito general; el autor lo advierte explícitamente.
- El mismo bloque sin spikes (SiLU) obtiene mejor pérdida en ambos corpus, por lo que los spikes no aportan ventaja de calidad en esta configuración.
- El entrenamiento es aproximadamente diez veces más lento por paso que las líneas base en CPU.
- El paper no hace ninguna afirmación sobre modelos grandes, consumo energético ni hardware neuromórfico.
- El checkpoint publicado es una única ejecución (seed 0) y no forma parte de las cinco ejecuciones del paper; sus métricas pueden variar respecto a la media publicada.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el corpus Tiny Shakespeare es muy limitado y contiene sesgos propios del texto dramático isabelino.
- Cobertura lingüística: entrenado únicamente sobre texto en inglés a nivel de byte; no hay garantía de comportamiento correcto en otros idiomas.
- Longitud de contexto: no documentada; el entrenamiento usa secuencias de 128 bytes, por lo que contextos mucho mayores probablemente degraden la calidad.
- La inferencia con `InferenceEngine` envía telemetría anónima por defecto; hay que desactivarla explícitamente con `NEURATENSOR_TELEMETRY=0` si se requiere privacidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción por su tamaño y dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Neuramorphic/neuratensor-pico
- Paper (arXiv): https://arxiv.org/abs/2612.36984
- Código: https://github.com/Neuramorphic/neuratensor
- Diagrama de arquitectura: https://raw.githubusercontent.com/Neuramorphic/neuratensor/main/assets/architecture.svg
- Gráfica de resultados: https://raw.githubusercontent.com/Neuramorphic/neuratensor/main/assets/spiking-results.svg
- Dataset: https://huggingface.co/datasets/karpathy/tiny_shakespeare
