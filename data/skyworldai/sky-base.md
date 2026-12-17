# SkyWorldAI/Sky-Base

## Resumen

Sky-Base es una familia de modelos de lenguaje de tipo base entrenados desde cero (inicialización aleatoria, sin pesos preentrenados) por SkyWorldAI. La versión más reciente, `sky_base_v2.pt`, cuenta con 354 millones de parámetros, 24 capas, dimensión de modelo 1024, 16 cabezas de atención, contexto de 512 tokens, embeddings atados y tokenizador GPT-2. Se entrenó durante 4000 pasos sobre texto abierto de TinyStories mezclado con ejemplos de código de estilo profesional, alcanzando una pérdida final aproximada de 2,1.

El modelo es relevante no por su rendimiento, sino como ejercicio transparente de entrenamiento desde cero en hardware gratuito (una GPU Colab T4). El autor declara explícitamente que no es un asistente de código útil y que es mucho más débil que Sky v1.2; existe como línea de pesos propios al 100 % de Sky, creciendo paso a paso. La versión anterior, `sky_base.pt`, tiene 124 millones de parámetros, 12 capas y dimensión 768, entrenada 1500 pasos solo con TinyStories.

La ficha documenta un modelo experimental de investigación con capacidades muy limitadas, publicado bajo licencia Apache 2.0 y con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (embeddings atados) |
| Parametros totales | 354M (v2); 124M (v1) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (v2) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado con TinyStories y ejemplos de código en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`sky_base_v2.pt`, `sky_base.pt`) |

## Arquitectura y entrenamiento

Sky-Base v2 es un transformer decoder-only denso con 24 capas, dimensión de modelo 1024, 16 cabezas de atención, embeddings atados y tokenizador GPT-2. Se entrenó desde inicialización aleatoria, sin pesos preentrenados, durante 4000 pasos en una GPU Colab T4 gratuita. El corpus combina texto abierto de TinyStories con ejemplos de código de estilo profesional (funciones limpias, clases, manejo de errores y corrección de errores). La pérdida final reportada es aproximadamente 2,1.

La versión v1 es un transformer de 124M parámetros, 12 capas y dimensión 768, entrenada 1500 pasos únicamente con TinyStories. No se documenta el número total de tokens procesados, la composición exacta del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés a nivel de fragmentos simples de historias (TinyStories).
- Generación de código muy limitada: el autor reporta una salida correcta exacta para invertir una cadena (`def reverse_string(text: str) -> str: return text[::-1]` con docstring).
- Otras tareas de código (comprobación de primos, fizzbuzz, corrección de errores) producen resultados mixtos o incorrectos según el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el entrenamiento documentado es en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: permite reproducir el pipeline completo (tokenizador GPT-2, inicialización aleatoria, entrenamiento en T4) para estudiar dinámicas de convergencia en modelos pequeños.
- Experimentos de ajuste fino (fine-tuning) en dominios muy acotados: con 354M parámetros y contexto de 512 tokens, cabe en GPUs de consumo y sirve como base para probar técnicas de adaptación (LoRA, full fine-tuning) en tareas sintéticas.
- Generación de historias cortas de TinyStories: el modelo produce fragmentos simples coherentes con el estilo del corpus de entrenamiento, útil para validar pipelines de generación condicionada.
- Pruebas de cuantización y despliegue en local: al ser un checkpoint PyTorch pequeño (repo de 1,1 GB), permite experimentar con conversión a GGUF y ejecución en llama.cpp u Ollama en CPU o GPU modesta.
- Estudio de formatos de código: el modelo ha comenzado a aprender la estructura de funciones y docstrings, por lo que puede emplearse en análisis de cómo emergen patrones de código en modelos pequeños entrenados con datos mixtos.
- Benchmark de referencia para modelos "from-scratch" en hardware gratuito: sirve como línea base documentada (pérdida ~2,1 tras 4000 pasos) frente a la que comparar otros experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una pérdida final aproximada de 2,1 tras 4000 pasos en v2 y una única salida de código correcta verificada manualmente (inversión de cadena).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para v2 (354M parámetros, ~0,7 GB de pesos); aproximadamente 0,25 GB para v1 (124M parámetros).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor lo entrenó en una T4 gratuita de Colab.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: el checkpoint está en formato PyTorch `.pt`, por lo que requiere conversión a GGUF para llama.cpp u Ollama; no se documenta soporte directo en vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sky-Base v2 | 354M | 512 | From-scratch, 4000 pasos, TinyStories + código | Apache 2.0 | Hugging Face (0 descargas) |
| Sky-Base v1 | 124M | No disponible | From-scratch, 1500 pasos, TinyStories | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1024 | Preentrenado en WebText (~40 GB) | MIT | Hugging Face / OpenAI |
| TinyStories-33M | 33M | 512 | Entrenado en TinyStories | MIT | Hugging Face |

La comparación con GPT-2 small y modelos de TinyStories es orientativa: Sky-Base v2 tiene más parámetros que GPT-2 small pero un contexto menor (512 frente a 1024) y un entrenamiento mucho más breve (4000 pasos en T4 frente a un preentrenamiento masivo). No se dispone de benchmarks comparativos publicados para Sky-Base.

## Limitaciones y advertencias

- El autor declara explícitamente que v2 "no es un asistente de código útil" y que es "mucho más débil que Sky v1.2".
- Riesgo alto de alucinación y de salidas incorrectas: la mayoría de las tareas de código distintas de la inversión de cadenas producen resultados mixtos o erróneos.
- Contexto muy limitado (512 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Entrenamiento breve (4000 pasos) y sobre un corpus reducido (TinyStories + ejemplos de código), lo que limita gravemente la generalización.
- Idiomas: no se documenta soporte multilingüe; el entrenamiento es en inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está alineado ni es apto para producción sin ajuste fino y evaluación adicional.
- No se documentan sesgos específicos, pero al entrenarse con TinyStories y ejemplos de código sintéticos, su distribución es muy estrecha y no representa lenguaje natural general.
- Formato de pesos `.pt`: requiere conversión para la mayoría de frameworks de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorldAI/Sky-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
