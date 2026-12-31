# prabanta-dev/K2-Horizon-7B-JNS

## Resumen

K2-Horizon-7B-JNS es la conversión al formato JNS del modelo K2-Horizon-7B (desarrollado por IFM), una variante cuantizada en Q4_K_M (5,59 GB) destinada a la inferencia local en CPU, GPU y NPU a través de Janas-LLM, el motor de inferencia en C del proyecto Janas. No se ha reentrenado ni podado el modelo: el fichero GGUF original de IFM se reescribe en el orden de lectura de Janas-LLM mediante la utilidad `gguf2jns`, conservando los metadatos. El modelo base tiene 7.000 millones de parámetros según la nomenclatura del repositorio.

La relevancia de esta publicación radica en que demuestra una implementación de inferencia en C compatible con hardware de consumo (Intel Core Ultra 9 185H, GPU Arc y NPU AI Boost), con verificación exhaustiva frente a llama.cpp sobre los mismos pesos cuantizados. Según la model card, en una conversación de 300 tokens el token más probable de Janas-LLM coincide con el de llama.cpp en 285 posiciones; el resto son empates con diferencias inferiores a 0,31 de logit. En bloques de 64 tokens la coincidencia es de 246 de 256 en CPU y GPU, y 239 de 256 con la NPU.

El formato JNS es leído exclusivamente por Janas-LLM. La model card advierte de que la arquitectura `k2-horizon` no es compatible con la release actual de Janas y Brebus (2026-12-28) ni con versiones anteriores, y requiere una build de la rama `develop`. No se han publicado mediciones de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k2-horizon (transformador del modelo base IFM/K2-Horizon-7B; detalles específicos no disponibles) |
| Parametros totales | 7B (según nomenclatura del repositorio) |
| Parametros activos | no disponible (no se especifica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única versión publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato nativo de Janas-LLM); no compatible con llama.cpp, vLLM u otros motores estándar |

## Arquitectura y entrenamiento

El modelo base es IFM/K2-Horizon-7B, desarrollado por IFM, con arquitectura identificada como `k2-horizon` en el formato JNS. La model card menciona que el modelo admite razonamiento en tres niveles (alto, medio, bajo) o desactivado, y llama a herramientas con una notación propia. No se proporcionan detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO.

En cuanto a la conversión, el fichero `k2-horizon-7b-q4km.jns` (5,59 GB, SHA-256 `bac8a712f0fe5561e6f62b6fce04ea5f3d1f23abeb47564017cf6bedbfef4f53`) deriva del GGUF `K2-Horizon-7B-Q4_K_M.gguf` de IFM (SHA-256 `eb89c15a0ae9712be2ee462bf43802de14200f20f93b73da6eb68c2ebdd28e4e`, revisión `e8af51bf`). No hay reentrenamiento ni poda; únicamente se reescribe el fichero en el orden de lectura de Janas-LLM con los metadatos transferidos. La model card reporta una validación de tokenizador de 595 de 595 coincidencias frente a llama.cpp en textos con nueve escrituras, emoji y espacios consecutivos, y en otro con marcas diacríticas, joiners y contracciones. La representación de plantillas de chat se verificó en 36 de 36 conversaciones.

## Capacidades

- Generación de texto autoregresiva en conversaciones multi-turno.
- Razonamiento configurable en tres niveles (alto, medio, bajo) o desactivado.
- Llamada a herramientas (tool calling) con la notación propia del modelo.
- Plantilla de chat compatible con la renderización Jinja2 que interpreta Janas-LLM.
- Ejecución local en CPU, GPU y NPU, con productos de la capa feed-forward en FP16 para la NPU.
- Tokenizador equivalente al de llama.cpp en las pruebas publicadas (595 de 595 casos).
- No se documentan capacidades de visión, audio ni multilingüismo.

## Casos de uso

- Inferencia local en portátiles sin GPU dedicada: con un fichero de 5,59 GB y soporte de CPU, el modelo puede ejecutarse en equipos con 8-16 GB de RAM mediante Janas-LLM, aprovechando la cuantización Q4_K_M.
- Aceleración con NPU Intel: la model card detalla la ejecución de los productos de la capa feed-forward en FP16 en la NPU AI Boost del Core Ultra 9 185H, lo que permite descargar trabajo del CPU en portátiles con este SoC.
- Integración en pipelines de agentes con tool calling: el modelo emite llamadas a herramientas en su notación propia, gestionadas por el intérprete de Janas-LLM, adecuado para asistentes con funcionalidades externas.
- Control de razonamiento por coste/latencia: los tres niveles de razonamiento permiten al operador elegir entre modo alto para tareas analíticas y modo bajo o desactivado para respuestas rápidas en producción.
- Validación cruzada de motores de inferencia: el formato JNS sirve como banco de pruebas para comparar logits frente a llama.cpp en el mismo GGUF, útil para equipos que desarrollan motores de inferencia propios.
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 facilita la integración comercial y la modificación del formato de pesos sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la información disponible. La model card únicamente reporta métricas de equivalencia de tokens y logits frente a llama.cpp:

| Dispositivo (Intel Core Ultra 9 185H) | Token más probable igual que llama.cpp |
|---|---|
| CPU, token a token | 285 de 300 |
| CPU, bloques de 64 | 246 de 256 |
| GPU (productos), bloques de 64 | 246 de 256 |
| GPU, pasada completa | logits idénticos byte a byte a los de CPU |
| NPU (feed-forward en FP16), bloques de 64 | 239 de 256 |
| GPU y NPU conjuntamente, bloques de 64 | 239 de 256 |

No se midieron cifras de velocidad (tokens/s ni latencia) para este modelo.

## Requisitos de hardware

- VRAM/RAM: el fichero JNS ocupa 5,59 GB; requiere al menos ese espacio más overhead del motor. No se publican cifras exactas de consumo mínimo.
- GPU recomendadas: no disponible; la única configuración validada es Intel Core Ultra 9 185H con GPU Arc y NPU AI Boost.
- En GPU de consumo: el modelo cuantizado Q4_K_M cabe en tarjetas con 8 GB o más de VRAM si el motor soporta la carga por capas; no se ha verificado en NVIDIA/AMD por el autor.
- Motor de despliegue: exclusivamente Janas-LLM (proyecto Janas, escrito en C). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato JNS solo lo lee Janas-LLM.
- Compatibilidad de versión: se necesita una build de la rama `develop` de Janas/Brebus; las releases hasta 2026-12-28 no leen la arquitectura `k2-horizon`.
- Latencia y throughput: no disponibles (no se midieron).

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Motor | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| K2-Horizon-7B-JNS | 7B | JNS (Q4_K_M) | Janas-LLM exclusivamente | Apache 2.0 | no disponible | Hugging Face, 0 descargas |
| IFM/K2-Horizon-7B-GGUF | 7B | GGUF (Q4_K_M) | llama.cpp y compatibles | Apache 2.0 | no disponible | Hugging Face, repo de IFM |
| IFM/K2-Horizon-7B | 7B | safetensors y otros | múltiples | Apache 2.0 | no disponible | Hugging Face, repo de IFM |

Los tres comparten pesos (la conversión JNS se deriva del GGUF cuantizado). No se dispone de comparativas de rendimiento frente a modelos de 7B de otros autores porque no se han publicado benchmarks. Alternativas de la misma categoría como Llama, Qwen o Mistral de 7B no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de motor: el fichero JNS solo lo lee Janas-LLM; no funcionará en llama.cpp, Ollama, vLLM u otras herramientas estándar.
- Inestabilidad de versión: la arquitectura `k2-horizon` no está soportada por la release actual de Janas/Brebus (2026-12-28) ni por anteriores; exige compilar la rama `develop`, con el riesgo de cambios que ello implica.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado la conversión aparte del autor.
- Sin velocidad medida: no hay cifras de latencia ni throughput, por lo que el rendimiento real no está caracterizado.
- Ties en logits: la model card señala 80 de 300 posiciones con los dos tokens más probables a menos de 0,6 de logit; en esas posiciones la coincidencia con llama.cpp no es discriminante.
- Idiomas: no se especifican los idiomas soportados; la plantilla y notación de herramientas son propias del modelo.
- Alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasa de alucinación; el modelo base tiene 7B parámetros, con las limitaciones habituales de esa escala para razonamiento complejo y conocimiento factual.
- Licencia del motor: Janas es GPL-3.0-or-later, aunque el autor aclara que esa licencia no se aplica a los ficheros de pesos.
- Contexto: no se informa de la longitud máxima de contexto, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabanta-dev/K2-Horizon-7B-JNS
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- GGUF de origen: https://huggingface.co/IFM/K2-Horizon-7B-GGUF
- Repositorio Janas: https://github.com/prabanta-dev/janas
- Rama develop de Janas: https://github.com/prabanta-dev/janas/tree/develop
