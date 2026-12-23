# Peterfullem/neuratensor-pico

## Resumen

NeuraTensor pico es un modelo de lenguaje a nivel de byte de 414.436 parámetros que combina neuronas de integración y disparo con fugas (LIF, *leaky integrate-and-fire*) con una capa de espacio de estados selectiva de tipo Mamba. Las neuronas emiten picos binarios y esos picos son la única entrada que recibe la capa SSM, lo que lo convierte en un experimento de arquitectura híbrida entre redes neuronales de impulsos (SNN) y modelos de espacio de estados. Lo desarrolla Peter Fulle (repositorio Neuramorphic) y se publica bajo licencia Apache 2.0.

El modelo está entrenado sobre `karpathy/tiny_shakespeare` a nivel de byte, con 2.000 pasos, lotes de 32 secuencias de 128 bytes y AdamW con tasa de aprendizaje 0,01. No es un modelo de propósito general: es un banco de pruebas académico para medir el coste de usar picos binarios como entrada de una capa SSM selectiva, tal y como describe el paper asociado (arXiv:2612.36984). Su relevancia actual es metodológica, no práctica: sirve para comparar recetas de gradiente sustituto y decaimientos en arquitecturas neuromórficas a pequeña escala.

Los pesos publicados corresponden a una única ejecución (semilla 0) de la receta del paper con NeuraTensor 4.4.0, entrenada en CPU después del envío del artículo. No forman parte de las cinco ejecuciones promediadas en la tabla de resultados del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SNN + SSM selectiva: neuronas LIF con picos binarios como entrada de una capa de espacio de estados selectiva (estilo Mamba) |
| Parametros totales | 414.436 (metadatos de la model card); 415.204 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 128 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo a nivel de byte, sin idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | neuratensor |
| Tarea | text-generation |
| Dataset de entrenamiento | karpathy/tiny_shakespeare |
| Paper | arXiv:2612.36984 |

## Arquitectura y entrenamiento

La arquitectura encadena neuronas LIF que producen picos binarios con una capa de espacio de estados selectiva cuya única entrada son esos picos. El modelo opera a nivel de byte, sin tokenizador subword, y se entrenó sobre Tiny Shakespeare dividido por posición en 90 % entrenamiento, 5 % validación y 5 % test. El entrenamiento consistió en 2.000 pasos con lotes de 32 secuencias de 128 bytes, optimizador AdamW con tasa de aprendizaje 0,01, 100 pasos de calentamiento y decaimiento coseno.

La innovación técnica destacable es el uso de un gradiente sustituto rectangular de anchura 2,5 y decaimientos iniciales distribuidos entre 0,05 y 0,95 ("spread decays"). Según el paper, esta combinación reduce la pérdida de test respecto a los valores por defecto de la versión 4.3.0 y respecto a un sustituto rectangular sin decaimientos dispersos. El entrenamiento con estas opciones requiere NeuraTensor 4.4.0, aunque los pesos cargan también en 4.3.0. No se documenta uso de RLHF, DPO ni datos adicionales fuera de Tiny Shakespeare.

## Capacidades

- Generación de texto a nivel de byte sobre el dominio de Tiny Shakespeare (diálogos y texto con formato de obra teatral).
- Modelado de lenguaje autorregresivo con decodificación por temperatura y top-k (la API de ejemplo usa `temperature=0.8`, `top_k=50`, `seed=0`).
- Procesamiento de secuencias cortas (128 bytes en entrenamiento).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales.
- No hay soporte multilingüe declarado; al ser byte-level, puede emitir bytes arbitrarios, pero no está entrenado para ningún idioma concreto más allá del inglés de Shakespeare.

## Casos de uso

- Investigación en redes neuronales de impulsos: reproducir el experimento del paper y comparar recetas de gradiente sustituto (rectangular frente a valores por defecto) sobre un corpus pequeño y controlado.
- Validación de arquitecturas híbridas SNN+SSM: usar el checkpoint como línea base para medir pérdida en bits por byte antes de escalar a modelos mayores.
- Docencia y formación: ejemplo mínimo y ejecutable en CPU de un modelo de lenguaje con neuronas LIF y capa de espacio de estados, útil en asignaturas de aprendizaje profundo o computación neuromórfica.
- Pruebas de integración de la librería `neuratensor`: verificar la carga de pesos safetensors, la API `NeuraTensorModel.from_pretrained` y el `InferenceEngine` en pipelines propios.
- Experimentos de eficiencia de entrenamiento: comparar el coste por paso (aproximadamente diez veces más lento que las líneas base en CPU, según el autor) frente a alternativas sin picos.
- Generación de texto sintético con formato de obra teatral para pruebas de parsers o de pipelines de texto, dado que el modelo imita la estructura de Tiny Shakespeare.

## Benchmarks y rendimiento

Resultados del paper en pérdida de test en bits por byte (menor es mejor), media de cinco semillas:

| Modelo | Tiny Shakespeare | enwik8 slice |
|---|---|---|
| 4.3.0 defaults | 2,650 ± 0,034 | 2,807 ± 0,021 |
| Rectangular surrogate | 2,446 ± 0,012 | 2,557 ± 0,011 |
| Rectangular surrogate + spread decays | 2,393 ± 0,012 | 2,482 ± 0,006 |
| Mismo bloque sin picos (SiLU) | 2,358 ± 0,013 | 2,420 ± 0,017 |
| Transformer del mismo tamaño | 2,474 ± 0,064 | 2,618 ± 0,028 |

Rendimiento del checkpoint publicado (una ejecución, semilla 0):

| | Validación | Test |
|---|---|---|
| Este checkpoint | 2,178 | 2,372 |
| Paper, media de cinco semillas | 2,182 ± 0,008 | 2,393 ± 0,012 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para 414.436 parámetros (aproximadamente 1,7 MB de pesos); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor entrenó el checkpoint en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer y en CPU sin problemas.
- Opciones de despliegue: la librería `neuratensor` con `InferenceEngine`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que un paso de entrenamiento es aproximadamente diez veces más lento que las líneas base en CPU.
- Nota de privacidad: `InferenceEngine` envía estadísticas de uso anónimas; se desactivan con `NEURATENSOR_TELEMETRY=0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeuraTensor pico | 414.436 | 128 bytes (entrenamiento) | Apache 2.0 | Hugging Face (`Peterfullem/neuratensor-pico`) | SNN + SSM selectiva, byte-level |
| Mismo bloque sin picos (SiLU) | mismo tamaño | 128 bytes | no disponible | solo en el paper | Mejor pérdida (2,358 / 2,420 frente a 2,393 / 2,482) |
| Transformer del mismo tamaño | mismo tamaño | 128 bytes | no disponible | solo en el paper | Peor pérdida que la variante con picos (2,474 / 2,618) |

No se dispone de comparativas con modelos de lenguaje de propósito general de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación pequeño; no es un modelo de lenguaje de propósito general y no debe usarse en producción para tareas abiertas.
- El mismo bloque sin picos (con activación SiLU) obtiene mejor pérdida en ambos corpus, según el propio paper.
- El entrenamiento es aproximadamente diez veces más lento que las líneas base en CPU.
- El paper no hace afirmaciones sobre modelos grandes, consumo energético ni hardware neuromórfico.
- El checkpoint publicado es una única ejecución (semilla 0) posterior al envío del paper; no forma parte de la media de cinco semillas.
- Contexto limitado a 128 bytes en entrenamiento; no se documenta extensión de contexto.
- Sin datos de sesgos, alucinación o comportamiento fuera de dominio; al estar entrenado solo con Tiny Shakespeare, la generación fuera de ese dominio será incoherente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo carece de utilidad práctica fuera de investigación y docencia.
- `InferenceEngine` envía telemetría anónima por defecto; hay que desactivarla explícitamente con `NEURATENSOR_TELEMETRY=0`.

## Enlaces

- Hugging Face: https://huggingface.co/Peterfullem/neuratensor-pico
- Paper: https://arxiv.org/abs/2612.36984
- Código: https://github.com/Neuramorphic/neuratensor
- Diagrama de arquitectura: https://raw.githubusercontent.com/Neuramorphic/neuratensor/main/assets/architecture.svg
- Gráfica de resultados: https://raw.githubusercontent.com/Neuramorphic/neuratensor/main/assets/spiking-results.svg
- Dataset: https://huggingface.co/datasets/karpathy/tiny_shakespeare
