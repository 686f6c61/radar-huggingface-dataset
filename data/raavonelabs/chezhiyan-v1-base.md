# RaavOneLabs/chezhiyan-v1-base

## Resumen

Chezhiyan v1 Base es un modelo de lenguaje causal (causal LM) de 91,59 millones de parámetros únicos desarrollado por RaavOne Labs, especializado exclusivamente en tamil (`ta`). Forma parte de la familia Paandiya Tamil AI, junto con el tokenizador Vaagai v1 (1,84 M de parámetros). El modelo se publica bajo licencia Apache 2.0 y en formato de pesos PyTorch FP16 con un tamaño de repositorio de 0,2 GB.

Se trata de un transformer de 12 capas con dimensión oculta de 768, 12 cabezas de atención y una ventana de contexto de 512 tokens, lo que lo sitúa en la categoría de modelos pequeños orientados a inferencia rápida y despliegue en hardware modesto. Según la model card, alcanza unos 30,1 tokens por segundo en una RTX 4050 Laptop en FP16.

Su relevancia radica en ser una alternativa ligera y de licencia permisiva para tareas de generación de texto en tamil, un idioma con menos recursos que el inglés o el castellano en el ecosistema de modelos abiertos. No obstante, se trata de un modelo base sin ajuste de instrucciones ni datos publicados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal LM) con pesos atados (weight-tied) |
| Parametros totales | 91,59 M únicos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | tamil (`ta`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch FP16 (`.pt`, 186,45 MB) |

Datos adicionales de la model card: 12 capas, `d_model` de 768, 12 cabezas de atención con SDPA / Flash Attention, vocabulario de 8.000 tokens (tokenizador Vaagai v1, byte-level akshara-safe) y mejor pérdida de validación de 3,4959 en el paso 45.269.

## Arquitectura y entrenamiento

La model card describe un transformer causal estándar de 12 capas y 768 dimensiones ocultas, con 12 cabezas de atención que emplean SDPA / Flash Attention y pesos atados (weight-tied) entre la capa de entrada y la de salida. El vocabulario es reducido (8.000 tokens), gestionado por el tokenizador Vaagai v1, descrito como un tokenizador neuronal tamil byte-level akshara-safe de 1,84 M de parámetros.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se mencionan innovaciones técnicas adicionales más allá del uso de Flash Attention y el diseño del tokenizador. El dato de entrenamiento más concreto es la mejor pérdida de validación reportada (3,4959 en el paso 45.269).

## Capacidades

- Generación de texto en tamil mediante decodificación autorregresiva con parámetros configurables (temperatura, top-k, top-p, penalización por repetición).
- Modelo base: no está ajustado para instrucciones ni para diálogo, por lo que su uso directo como asistente no está garantizado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al tamil (`ta`); no se declaran otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking mode).
- Tokenizador byte-level akshara-safe orientado a la escritura tamil.

## Casos de uso

- Completado de texto en tamil: el modelo puede utilizarse como base para generar continuaciones de frases o párrafos en tamil con prompts cortos, aprovechando su naturaleza de causal LM y su ventana de 512 tokens.
- Ajuste fino para tareas específicas: al ser un modelo base de 91,59 M de parámetros, es adecuado como punto de partida para fine-tuning supervisado en tareas como clasificación de texto, resumen o generación de respuestas en tamil con presupuesto de cómputo reducido.
- Prototipado en hardware de consumo: su tamaño (186,45 MB en FP16) permite experimentar con generación de texto en tamil en portátiles con GPU modesta, como la RTX 4050 Laptop donde se reportan ~30,1 tok/s.
- Investigación sobre tokenización tamil: al incluir el tokenizador Vaagai v1, sirve para estudiar el impacto de un vocabulario de 8.000 tokens byte-level akshara-safe en la calidad de la generación.
- Generación de texto en entornos con restricciones de memoria: su huella reducida lo hace viable en dispositivos con poca VRAM o incluso en CPU para pruebas no interactivas.
- Base para modelos derivados en la familia Paandiya: puede emplearse como componente inicial para modelos más grandes o ajustados dentro del mismo ecosistema tamil de RaavOne Labs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la mejor pérdida de validación (3,4959 en el paso 45.269) y una velocidad de inferencia de aproximadamente 30,1 tokens por segundo en una RTX 4050 Laptop en FP16.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,2 GB para los pesos, más overhead de activaciones y KV cache (contexto máximo de 512 tokens), por lo que cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; la model card reporta ~30,1 tok/s en una RTX 4050 Laptop.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer (RTX 3050, RTX 4050, RTX 4090, etc.) e incluso en CPU para pruebas.
- Opciones de despliegue: los pesos se publican como `.pt` de PyTorch con un script `model.py` propio (`ChezhiyanLM`), por lo que el despliegue estándar es mediante PyTorch. No se documenta conversión a GGUF, vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: ~30,1 tok/s en RTX 4050 Laptop en FP16 (dato de la model card).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de LLM pequeños (<100 M de parámetros) especializados en un idioma de bajos recursos, pero no se han encontrado en la información disponible modelos comparables concretos con los que contrastar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chezhiyan v1 Base | 91,59 M | 512 tokens | Apache 2.0 | Hugging Face (RaavOneLabs) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no debe esperarse un comportamiento de asistente ni seguimiento fiable de instrucciones complejas.
- Ventana de contexto muy reducida (512 tokens), lo que limita tareas que requieran contexto largo.
- Monolingüe en tamil: no se declara soporte para castellano, inglés u otros idiomas.
- Vocabulario pequeño (8.000 tokens), lo que puede penalizar la cobertura léxica en dominios especializados.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados que permitan estimar su fiabilidad factual.
- Sesgos conocidos: no se documentan en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia; conviene revisar las obligaciones de la licencia en producción.
- El código de inferencia depende de un módulo `model.py` propio del autor, no de una integración estándar de `transformers`, lo que añade fricción de integración.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de soporte y comunidad muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/RaavOneLabs/chezhiyan-v1-base
- Organización RaavOne: https://huggingface.co/RaavOne
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
