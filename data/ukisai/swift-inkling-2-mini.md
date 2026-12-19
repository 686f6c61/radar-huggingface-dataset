# ukisai/Swift-Inkling-2-Mini

## Resumen

Swift-Inkling-2-Mini es un ajuste fino (finetune) de Inkling-2-Mini, el modelo multimodal MoE de razonamiento desarrollado por Thinking Machines, publicado por UkisAI bajo licencia Apache 2.0. Su objetivo es reducir el "sobrepensamiento" (overthinking) en modelos de razonamiento: según la model card, el modelo emite un 58,6 % menos de tokens de pensamiento que su base manteniendo una pérdida de rendimiento inferior al 1 %, lo que se traduce en una aceleración de hasta 2,4x en varias tareas.

El modelo mantiene la arquitectura MoE y la modalidad image-text-to-text del base, con soporte para razonamiento, uso agéntico y flujos conversacionales de múltiples turnos. El repositorio ocupa 20,2 GB e incluye pesos en safetensors con cuantización de 8 bits (modelopt), además de variantes GGUF y GSQ-RCO publicadas por separado.

Su relevancia actual radica en que aborda uno de los principales cuellos de botella de los modelos de razonamiento en producción: el coste en tokens y latencia de las trazas de pensamiento largas, sin sacrificar precisión de forma apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (modelopt); variantes GGUF y GSQ-RCO publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 20,2 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Inkling-2-Mini (Thinking Machines), un modelo multimodal de razonamiento que procesa imagen y texto. UkisAI no detalla el número de parámetros totales ni activos, ni la longitud de contexto, en la información disponible.

El entrenamiento de Swift-Inkling-2-Mini se centró en identificar qué tokens estaban asociados a "sobrepensamiento patológico" y penalizarlos, sin recompensar directamente la longitud de razonamiento. Con esa premisa se entrenó un modelo que después se usó como profesor para una destilación on-policy contextual, lo que produjo trazas de razonamiento comprimidas manteniendo la precisión. La model card indica además que se observan menos errores de sobrepensamiento, como bucles de razonamiento sin salida. La evaluación se realizó con protocolos guardados en el repositorio de configuración de benchmarks de UkisAI, promediando cinco semillas (0-4) por modelo.

## Capacidades

- Generación de texto y razonamiento con trazas de pensamiento más cortas que el modelo base (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento eficiente en tokens: reducción del 58,6 % de tokens de pensamiento con menos del 1 % de pérdida de rendimiento y hasta 2,4x de aceleración.
- Capacidades agénticas y de flujo conversacional multi-turno.
- Orientado a tareas de terminal y benchmarks agénticos (tag terminal-bench).
- Compatibilidad con endpoints estándar de Hugging Face (tag endpoints_compatible).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de terminal y automatización de tareas de sistema: el modelo está etiquetado para terminal-bench y razonamiento agéntico, por lo que puede encadenar comandos y acciones con menos pasos de razonamiento, reduciendo latencia y coste por tarea.
- Asistentes conversacionales de múltiples turnos: su soporte conversacional y de razonamiento comprimido permite atender diálogos largos con menor consumo de tokens por respuesta.
- Pipelines de razonamiento en producción con presupuesto de latencia ajustado: la aceleración de hasta 2,4x y la reducción de tokens de pensamiento lo hacen adecuado para servicios donde el tiempo de respuesta es crítico.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinándolos con razonamiento textual.
- Evaluación y depuración de modelos de razonamiento: su menor tendencia a bucles de razonamiento sin salida lo convierte en una opción para comparar trazas de pensamiento frente al base.
- Despliegue en infraestructura con cuantización de 8 bits: los pesos safetensors con modelopt 8-bit facilitan servir el modelo en GPUs con VRAM limitada.
- Integración vía GGUF en entornos locales: la variante GGUF publicada aparte permite ejecución en herramientas como llama.cpp u Ollama.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre Inkling 2 Mini (base) y Swift Inkling 2 Mini con columnas de score, tokens medios, reducción de tokens y tokens medianos, promediando cinco semillas. Sin embargo, en la información disponible la tabla aparece truncada y no se incluyen los valores numéricos de cada benchmark. Los datos confirmados en el texto son:

| Metrica | Valor |
|---|---|
| Reduccion de tokens de pensamiento | 58,6 % |
| Perdida de rendimiento | < 1 % |
| Aceleracion en varias tareas | hasta 2,4x |
| Protocolo de evaluacion | 5 semillas (0-4) por modelo, configuraciones en GitHub de UkisAI |

No se han publicado en la información disponible los scores concretos por benchmark (por ejemplo, LiveCodeBench v6, mencionado en la demo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de 20,2 GB en safetensors con cuantización de 8 bits sugiere un requisito de memoria en el orden de decenas de GB, pero no se confirma en la información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; existe variante GGUF que podría facilitar el despliegue en hardware más modesto, sin datos concretos.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles de Hugging Face, y variantes GGUF y GSQ-RCO para llama.cpp/Ollama u otros runners compatibles con GGUF.
- Latencia y throughput: la model card reporta hasta 2,4x de aceleración frente al base en varias tareas, sin cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini | no disponible (MoE) | no disponible | 58,6 % menos tokens de pensamiento, <1 % pérdida frente al base | Apache 2.0 | Hugging Face (safetensors, GGUF, GSQ-RCO) |
| Inkling-2-Mini (base) | no disponible (MoE) | no disponible | Referencia de comparación; más tokens de pensamiento | no disponible en esta ficha | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; la reducción de trazas de pensamiento podría afectar a la profundidad de verificación en tareas complejas, aunque la model card reporta menos del 1 % de pérdida.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; debe conservarse el aviso de licencia.
- Caveats para producción: los benchmarks completos no están disponibles en la información (tabla truncada); la evaluación se basa en protocolos propios de UkisAI, no en harness estándar externo; el modelo es un finetune de terceros y no cuenta con el respaldo del autor original de Inkling-2-Mini.
- El tamaño del repositorio (20,2 GB) y la cuantización de 8 bits implican requisitos de memoria considerables para inferencia local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Web de UkisAI: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
