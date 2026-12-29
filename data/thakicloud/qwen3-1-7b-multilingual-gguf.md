# ThakiCloud/Qwen3-1.7B-Multilingual-GGUF

## Resumen

ThakiCloud/Qwen3-1.7B-Multilingual-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3-1.7B, publicada por ThakiCloud el 26 de diciembre de 2026. El modelo base, desarrollado por Alibaba Qwen, es un transformer denso de 1.720.574.976 parametros orientado a generacion de texto, razonamiento y conversacion multilingue. Esta version concreta esta pensada para su uso con llama.cpp y herramientas compatibles con GGUF.

El fichero publicado emplea la asignacion automatica por tamano objetivo de llama.cpp (`--target-scoring measured`) junto con una importancia matrix (imatrix) calculada sobre texto de calibracion multilingue. No es un metodo de cuantizacion nuevo, sino un empaquetado optimizado que busca un equilibrio entre tamano (957.011.744 bytes, 4,45 bits por peso) y calidad en generacion larga en coreano.

Su relevancia radica en que cubre un nicho poco atendido: cuantizaciones de modelos pequenos con calibracion especifica para coreano, japones y chino, con metricas comparativas publicadas frente a otras cuantizaciones de la comunidad (Unsloth y uniformes propias) y frente al modelo sin cuantizar en BF16. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF 4,45 bpw (fichero `Qwen3-1.7B-Multilingual-4.45bpw.gguf`); tamano de 957.011.744 bytes |
| Idiomas soportados | en, ko, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), un transformer denso de 1.720.574.976 parametros. Este repositorio no contiene entrenamiento nuevo: es una cuantizacion post-entrenamiento del modelo base generada con llama.cpp mediante asignacion automatica por tamano objetivo y una imatrix de importancia calculada sobre texto de calibracion multilingue.

El proceso de empaquetado probo cuatro clases de tamano (3,5, 4, 4,25 y 4,45 bpw). Solo la clase de 4,45 bpw supero la regla de producto definida por el autor, que exige que la tasa de repeticion en coreano no supere en mas de 10 puntos porcentuales a la del modelo sin cuantizar; las tres clases menores se descartaron y no se publicaron. Todas las mediciones se realizaron en modo sin razonamiento (non-thinking mode). No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni metodos de alineacion del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational` en el Hub).
- Razonamiento y resolucion de problemas de matematicas; el fichero incluye evaluacion en GSM8K con resultados equivalentes al modelo sin cuantizar dentro de los intervalos de confianza.
- Multilingue: ingles, coreano, japones y chino.
- Modo de razonamiento activable; las metricas publicadas corresponden a modo sin razonamiento, y la model card menciona que el modelo base soporta un modo de pensamiento con etiquetas think (los resultados del fichero se midieron en modo non-thinking).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub) y con llama.cpp.

## Casos de uso

- Asistentes conversacionales multilingues en coreano y chino: el fichero tiene como objetivo reducir la repeticion en respuestas largas en coreano (13,2% frente a 19,8% y 18,1% de cuantizaciones IQ4_XS comparadas), por lo que es adecuado para bots de chat que generan turnos extensos en esos idiomas.
- Despliegue en hardware de consumo: con menos de 1 GB de pesos, cabe en GPUs integradas o de gama baja y en CPU via llama.cpp, lo que permite prototipos locales de generacion de texto sin infraestructura dedicada.
- Tareas de opcion multiple y evaluacion academica en ingles, japones y chino: el fichero mantiene una precision media equivalente al BF16 dentro de los intervalos de confianza, aunque en chino y coreano queda por detras de alternativas IQ4_XS segun la propia model card.
- Resolucion de problemas matematicos de nivel escolar (GSM8K): el fichero muestra una diferencia de +0,7 pp frente a BF16 con intervalo de confianza [-1,3, +2,7], adecuado para aplicaciones educativas ligeras.
- Aplicaciones embebidas o edge: el tamano de 957 MB y el formato GGUF permiten integrar el modelo en dispositivos con memoria limitada usando llama.cpp como runtime.
- Generacion de codigo y texto tecnico en chino e ingles: el modelo base Qwen3-1.7B esta orientado a generacion de codigo, aunque la model card no publica benchmarks especificos de codigo para este fichero.
- Uso como modelo base para fine-tuning ligero o destilacion: al estar bajo licencia Apache 2.0 y con solo 1,7B de parametros, es un punto de partida economico para ajuste en tareas especificas.

## Benchmarks y rendimiento

Metricas publicadas en la model card (diferencia de este fichero menos el fichero comparado; intervalos de confianza bootstrap al 90%; todas las evaluaciones en modo sin razonamiento):

| Comparacion | Tamano | Opcion multiple | GSM8K | Repeticion en coreano |
|---|---|---|---|---|
| vs BF16 (unquantized) | 0,957 GB vs 3,447 GB | +0,5 pp [-0,7, +1,7] | +0,7 pp [-1,3, +2,7] | +5,4 pp [+2,8, +8,0] |
| vs Unsloth IQ4_XS | 0,957 GB vs 1,010 GB | -1,4 pp [-2,9, +0,0] | -0,4 pp [-2,4, +1,6] | -4,9 pp [-8,2, -1,7] |
| vs Unsloth Q3_K_M | 0,957 GB vs 0,940 GB | +14,3 pp [+12,4, +16,2] | +4,4 pp [+2,2, +6,7] | -13,2 pp [-16,7, -9,7] |
| vs Unsloth UD-Q3_K_XL | 0,957 GB vs 0,969 GB | +6,8 pp [+5,2, +8,5] | +1,3 pp [-0,9, +3,5] | -6,1 pp [-9,2, -2,9] |
| vs pipeline uniforme propio (no publicado) | 0,957 GB vs 0,920 GB | -1,3 pp [-2,5, -0,1] | -0,2 pp [-2,0, +1,7] | -6,6 pp [-9,7, -3,5] |

Desglose de precision en opcion multiple en coreano:

| Fichero | H (probabilidades de letra) | Respuesta generada |
|---|---|---|
| Este fichero | 38,8% | 53,8% |
| Pipeline uniforme propio | 43,7% | 58,1% |
| Unsloth Q3_K_M | 26,6% | 28,7% |
| Unsloth UD-Q3_K_XL | 33,0% | 44,4% |
| Unsloth IQ4_XS | 50,5% | 58,4% |
| BF16 | 38,6% | 54,1% |

Velocidad de generacion: tg128 de 0,94x la de las dos cuantizaciones IQ4_XS comparadas. No se proporcionan cifras absolutas en tokens por segundo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para el fichero de pesos; con overhead de contexto y runtime, alrededor de 1,5-2 GB en inferencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU solo.
- Cabe en GPU de consumo: si, en cualquier GPU actual (RTX 4090, RTX 3060, incluso GPUs de portatil de gama baja). El limite practico es el tamano del contexto, no los pesos.
- Opciones de despliegue: llama.cpp (runtime nativo del formato), y cualquier herramienta compatible con GGUF (Ollama, LM Studio); los tags del Hub indican `endpoints_compatible`.
- Latencia y throughput: no disponibles en cifras absolutas; solo se publica un indicador relativo tg128 de 0,94x frente a cuantizaciones IQ4_XS comparadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento relativo (segun model card) |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3-1.7B-Multilingual-GGUF (este) | 1,72B | no disponible | GGUF 4,45 bpw (957 MB) | Apache 2.0 | Mejor repeticion en coreano que IQ4_XS; peor opcion multiple en coreano y chino |
| unsloth/Qwen3-1.7B-GGUF (IQ4_XS) | 1,72B | no disponible | GGUF IQ4_XS (1.010 GB) | Apache 2.0 | +1,4 pp opcion multiple y -4,9 pp repeticion frente a este fichero |
| unsloth/Qwen3-1.7B-GGUF (UD-Q3_K_XL) | 1,72B | no disponible | GGUF (0,969 GB) | Apache 2.0 | -6,8 pp opcion multiple y +6,1 pp repeticion frente a este fichero |
| Qwen/Qwen3-1.7B (BF16) | 1,72B | no disponible | BF16 (3,447 GB) | Apache 2.0 | Precision media equivalente; menor repeticion en coreano (-5,4 pp frente a este fichero) |

## Limitaciones y advertencias

- La opcion multiple en coreano medida a partir de probabilidades de letra (H) no mide bien la capacidad del modelo: el modelo sin cuantizar obtiene 38,6% en H frente a 54,1% leyendo la letra escrita, una brecha superior al limite de 10 pp fijado por el autor; por eso la model card muestra ambas metricas.
- En coreano y chino el fichero queda por detras de las cuantizaciones IQ4_XS comparadas: -5,0 pp y -11,7 pp en opcion multiple coreana (H), -4,3 pp y -4,6 pp en respuesta generada, y -15,8 pp y -14,5 pp en precision de respuesta generada en chino.
- Genera mas respuestas en chino sin letra de respuesta (237 frente a 127 y 119 de las IQ4_XS, y 279 en BF16).
- La repeticion en coreano es mayor que en BF16 (+5,4 pp) aunque menor que en las IQ4_XS; sigue siendo un riesgo en generaciones largas.
- Tres clases de tamano (3,5, 4 y 4,25 bpw) no se publicaron por superar el limite de repeticion en coreano; si la eficiencia de memoria es critica, este fichero no es la opcion mas pequena.
- La velocidad de generacion (tg128) es 0,94x la de las IQ4_XS comparadas.
- No se han publicado resultados de benchmarks de codigo, contexto largo ni japones para este fichero; la longitud de contexto no figura en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia; se recomienda revisar la licencia del modelo base Qwen/Qwen3-1.7B para confirmar condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-1.7B-Multilingual-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Cuantizaciones Unsloth comparadas: https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
