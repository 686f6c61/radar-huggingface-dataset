# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Qwen3-4B-SafeRL, publicada por Xylolabs, especificamente empaquetada para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base, desarrollado por el equipo de Qwen (Alibaba), es una variante alineada en seguridad del conocido Qwen3-4B, entrenada mediante aprendizaje por refuerzo (RL) con una senal de recompensa proporcionada por Qwen3Guard-Gen para mejorar su robustez frente a peticiones daninas. Esta version concreta aplica cuantizacion en bloque de coma flotante (block floating point, BFP4 y BFP8) sobre las capas del decodificador, manteniendo el resto de pesos en bf16.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo en cuanto a capacidades, sino de un artefacto de despliegue optimizado para hardware de inferencia especializado. Con 4.411.424.256 parametros totales (aproximadamente 4,4 mil millones), el modelo conserva la arquitectura transformer densa de Qwen3-4B, pero redistribuye el coste computacional y de memoria para que pueda ejecutarse en las tarjetas Tensix de Tenstorrent, una alternativa a las GPU tradicionales en entornos de inferencia de bajo consumo.

El repositorio incluye cuatro carpetas: BFP4, BFP4 empaquetado en tiles Tensix, BFP8 y BFP8 empaquetado. La cuantizacion BFP4 reduce el peso empaquetado a 2,822 GB (3,612 GB en formato tile), mientras que BFP8 ocupa 4,639 GB (5,428 GB empaquetado). La divergencia respecto al modelo BF16 se mide mediante KL divergence sobre 16.240 posiciones puntuadas en textos en ingles y coreano, con valores de 0,0672 para BFP4 y 0,00115 para BFP8, lo que permite calibrar el compromiso entre compresion y fidelidad de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B), decodificador con cuantizacion block floating point en Tensix |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en decodificador, resto bf16; BFP8 (bfloat8_b) en decodificador, resto bf16; versiones empaquetadas en tiles Tensix |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-SafeRL, es un transformer denso de aproximadamente 4,4 mil millones de parametros. La innovacion principal de esta publicacion no reside en la arquitectura del modelo base, sino en el proceso de cuantizacion para hardware Tensix. Xylolabs aplica block floating point (BFP) sobre las matrices del decodificador: cada bloque de valores comparte un exponente comun, lo que reduce el numero de bits necesarios para representar los pesos manteniendo un rango dinamico razonable. El resto de componentes (embeddings, capas de normalizacion, cabezas de atencion no cuantizadas) permanecen en bf16.

El entrenamiento del modelo base Qwen3-4B-SafeRL se realizo mediante aprendizaje por refuerzo con una senal de recompensa derivada de Qwen3Guard-Gen, un modelo guardrail de la propia familia Qwen. Este proceso busca mejorar la robustez frente a intentos de jailbreak y peticiones daninas, sin sacrificar excesivamente las capacidades generales del modelo original. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles del algoritmo de RL (PPO, DPO u otro). La model card del autor de la cuantizacion no detalla innovaciones adicionales como decodificacion especulativa o atencion lineal; se limita a describir el proceso de empaquetado y verificacion de pesos.

## Capacidades

- Generacion de texto conversacional y completado de texto en ingles y coreano, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento de un solo turno y multi-turno, con la posibilidad de desactivar el modo de pensamiento mediante `enable_thinking=False` en la plantilla de chat.
- Alineacion de seguridad reforzada mediante RL con Qwen3Guard-Gen, orientada a reducir respuestas daninas o no seguras.
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn, con conversion directa de tensores a formatos bfloat4_b y bfloat8_b.
- Verificacion de integridad de pesos empaquetados mediante scripts incluidos (`pack_tensix.py`, `verify_grid.py`).
- Compatibilidad con Transformers 5.23.0 y PyTorch para inferencia en CPU/GPU antes del despliegue en NPU.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling para esta variante cuantizada.

## Casos de uso

- Despliegue de inferencia en NPU Tenstorrent: el modelo esta disenado para ejecutarse en tarjetas Tensix mediante ttnn, lo que permite aprovechar aceleradores de bajo consumo en lugar de GPU convencionales. Se usaria cargando la carpeta bfp4-packed/ o bfp8-packed/ con tensix-runner y sirviendo peticiones de generacion de texto.
- Moderacion y generacion segura de contenido: al estar alineado con Qwen3Guard-Gen, el modelo es adecuado para entornos donde se requiere filtrar respuestas potencialmente daninas, como asistentes virtuales en aplicaciones infantiles o plataformas educativas, con la ventaja de que la cuantizacion BFP4 reduce el espacio en memoria del acelerador.
- Prototipado en hardware especializado: equipos que evaluan la viabilidad de Tenstorrent frente a GPU pueden usar este modelo como banco de pruebas para medir latencia y throughput en tareas de generacion de texto en ingles y coreano, comparando BFP4 y BFP8 con la referencia BF16.
- Asistentes conversacionales en coreano: dado que el modelo declara soporte para coreano, se puede integrar en chatbots de atencion al cliente para ese idioma, ejecutandose en infraestructura Tensix on-premise donde la privacidad de datos es critica.
- Investigacion en cuantizacion de modelos: el repositorio incluye metricas de KL divergence y scripts de verificacion, lo que lo convierte en un recurso util para estudiar el impacto de BFP4/BFP8 en la fidelidad de salida de un transformer de 4B, comparando las cuatro carpetas disponibles.
- Generacion de texto en entornos con restricciones de memoria: la version BFP4 empaquetada ocupa 3,612 GB, lo que permite cargar el modelo en aceleradores con DRAM limitada, habilitando casos de uso embebidos o de borde donde un modelo de 4B en bf16 no cabria.
- Evaluacion de seguridad de modelos: investigadores que estudian la robustez de modelos alineados pueden usar esta variante cuantizada para comprobar si la cuantizacion BFP4 degrada o preserva las propiedades de seguridad adquiridas mediante RL, comparando respuestas con el modelo base.

## Benchmarks y rendimiento

La informacion proporcionada incluye unicamente metricas de divergencia respecto al modelo BF16, no resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Mean KL to BF16 | 0,067215654 | 0,001148298 |
| Posiciones evaluadas | 16.240 | 16.240 |
| Corpus de evaluacion | Textos en ingles y coreano (raw y chat, cuatro chunks de cada) | Textos en ingles y coreano (raw y chat, cuatro chunks de cada) |
| Tamano empaquetado (GB) | 2,822 (grid) / 3,612 (tile) | 4,639 (grid) / 5,428 (tile) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia: la version BFP4 empaquetada ocupa 3,612 GB en disco y debe caber en la DRAM del acelerador Tensix; la version BFP8 empaquetada ocupa 5,428 GB. Para inferencia en GPU con Transformers, se necesita ademas memoria para activaciones y cache KV, por lo que se recomienda al menos 8-10 GB de VRAM en bf16 para la carpeta bfp4/ sin empaquetar.
- GPU recomendadas para pruebas previas: cualquier GPU con soporte de bfloat16 y al menos 10 GB de VRAM, como RTX 4080/4090, A100 o H100, para cargar la carpeta bfp4/ o bfp8/ con Transformers antes de empaquetar para Tensix.
- Hardware objetivo: NPU Tenstorrent Tensix con soporte de ttnn y formatos bfloat4_b/bfloat8_b; se requiere tensix-runner 1cd8d64 o posterior para las carpetas empaquetadas.
- Cabe en GPU consumer: si, la version BFP4 sin empaquetar (2,822 GB de pesos) cabe en GPUs consumer con 8 GB o mas de VRAM, aunque el rendimiento dependera del ancho de banda de memoria.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch para carga y verificacion; ttnn para ejecucion en Tensix; tensix-runner para las carpetas empaquetadas; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 (este) | 4,41B | No disponible | BFP4/BFP8 en decodificador | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3-4B-SafeRL (base) | 4,41B | No disponible | bf16 | Apache 2.0 | GPU/CPU genericos |
| Qwen/Qwen3-4B | 4,41B | No disponible | bf16 | Apache 2.0 | GPU/CPU genericos |

La comparativa se limita a las variantes de la misma familia porque la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de otros fabricantes. La diferencia clave frente al modelo base es el formato de pesos y el hardware objetivo: este artefacto no pretende superar al original en capacidad, sino hacerlo desplegable en NPU Tensix con un coste de memoria reducido.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL de 0,0672) respecto a BF16, lo que puede degradar la calidad de generacion en tareas sensibles; BFP8 es mucho mas fiel (KL de 0,00115) pero ocupa mas memoria.
- El modelo solo declara soporte para ingles y coreano; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Al ser una variante alineada en seguridad, puede rechazar peticiones legitimas por un exceso de conservadurismo, un riesgo conocido en modelos entrenados con RL de seguridad.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse que las hereda del Qwen3-4B original sin verificacion.
- El uso esta limitado al hardware Tenstorrent Tensix para el que fue empaquetado; las carpetas empaquetadas requieren tensix-runner 1cd8d64 o posterior y no cargan en GPU convencionales sin desempaquetar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base Qwen3-4B-SafeRL para cumplir con las atribuciones.
- Riesgo de alucinacion inherente a los modelos de 4B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual especializado.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre evaluaciones de robustez mas alla de la alineacion declarada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Modelo original Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia (arxiv:2510.14276): https://arxiv.org/abs/2510.14276
