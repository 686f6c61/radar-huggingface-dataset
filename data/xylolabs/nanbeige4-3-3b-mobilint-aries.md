# Xylolabs/Nanbeige4.3-3B-Mobilint-ARIES

## Resumen

Nanbeige4.3-3B-Mobilint-ARIES es una cuantizacion en formato `.mxqpack` del modelo Nanbeige4.3-3B, preparada por Xylolabs Inc. para el acelerador NPU Mobilint ARIES (MLA100). El modelo base lo desarrolla Nanbeige, tiene 3.000 millones de parametros y esta orientado a generacion de texto en ingles y chino. Esta build concreta no se ejecuta sobre GPU convencional: usa el runtime propietario `mblt-open-runtime` y el driver `aries-open-driver` para correr el modelo directamente sobre el NPU MLA100.

La relevancia de esta publicacion esta en que demuestra la viabilidad de desplegar un LLM de 3B con pesos de 8 bits y activaciones de 16 bits sobre un NPU de bajo consumo, con una fidelidad muy alta respecto al modelo original en FP32 (KL de 0.0111 en WikiText-2 y 0.0051 en datos de chat, top-1 de 95.3% y 98.0%). El pack ocupa 4.74 GB y reserva 3.44 GiB de DRAM en el NPU.

Es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint Inc. Se distribuye bajo licencia Apache 2.0. La fecha de creacion del repositorio es el 29 de diciembre de 2026 y no registra descargas ni likes en el momento de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 3.000 millones (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de 8 bits y activaciones de 16 bits (w8a16o16, escala global de 8) en formato `.mxqpack` |
| Idiomas soportados | ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario de pack de modelo para runtime Mobilint) |
| Tamano del pack | 4.74 GB |
| Biblioteca | mobilint |
| Modelo base | Nanbeige/Nanbeige4.3-3B (revision 2840e39d4a) |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-3B, un transformer de 3.000 millones de parametros publicado por Nanbeige. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica si emplea atencion estandar, atencion lineal u otras variantes.

Lo que si documenta esta publicacion es el proceso de cuantizacion y empaquetado: Xylolabs genera un `.mxqpack` con pesos de 8 bits y activaciones de 16 bits y escala global de 8, pensado para el NPU Mobilint ARIES (MLA100). El modelo conserva el modo de razonamiento del base: "piensa antes de responder", y se puede desactivar con el flag `--thought-stub true` del runtime para obtener respuestas directas. La fidelidad frente al original en FP32 se mide con divergencia KL sobre 256 tokens, obteniendo 0.0111 en WikiText-2 y 0.0051 en datos de chat.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo de razonamiento con paso de "pensamiento" previo a la respuesta, desactivable mediante `--thought-stub true`.
- Ese modo de pensamiento implica una etiqueta `think` en la plantilla de chat; el runtime maneja su formato.
- Generacion de codigo y matematicas: no se reportan capacidades especificas ni benchmarks, por lo que no se puede confirmar.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como funcion documentada; el propio quickstart plantea un uso asistido por un agente de codigo para instalar y lanzar el modelo.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Inferencia local en edge con NPU: el modelo esta pensado para ejecutarse en un dispositivo con acelerador Mobilint ARIES (MLA100), con un consumo de 22.8 W durante la decodificacion. Es adecuado cuando se requiere un LLM de 3B sin GPU dedicada.
- Asistentes de chat en ingles o chino en equipos de sobremesa o estaciones con USB4: el pack se lanza con `aries-rt pack-llm ... --chat` y un prompt; el equipo debe incluir el NPU y el dock USB4.
- Prototipado de razonamiento en chino: el modo de pensamiento permite usar el modelo para tareas que se benefician de un paso previo de razonamiento, con la opcion de desactivarlo para respuestas rapidas.
- Despliegue en entornos con restricciones de licencia: al ser Apache 2.0 y tener un modelo base abierto, se puede usar en productos comerciales siempre que se cumplan las obligaciones de atribucion y aviso.
- Validacion de cuantizacion y fidelidad: el pack incluye metricas KL, top-1, tamano y rendimiento en BENCHMARKS.md, lo que lo hace util para evaluar la calidad de la cuantizacion w8a16o16 respecto al original.
- Educacion e investigacion: sirve como ejemplo de pipeline de cuantizacion y empaquetado para NPU, con instrucciones reproducibles de instalacion y ejecucion en Linux x86-64.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fichero | `nanbeige43_3b_w8a16o16_global8.mxqpack` |
| Tamano | 4.74 GB |
| DRAM del NPU | 3.44 GiB |
| KL vs FP32 (WikiText-2) | 0.0111 |
| KL vs FP32 (chat) | 0.0051 |
| Top-1 (WikiText-2) | 95.3% |
| Top-1 (chat) | 98.0% |
| Velocidad de decodificacion | 7.86 tok/s |
| Primer token | 937 ms |
| Consumo (solo decodificacion) | 22.8 W |

Las metricas KL se calculan frente al modelo original en FP32 sobre 256 tokens (menor es mejor). La velocidad corresponde a 512 tokens generados tras un prompt de 128 tokens, con la tarjeta en un dock USB4. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100), con 3.44 GiB de DRAM reservados por el pack.
- Runtime `mblt-open-runtime` `v0.7.1` o superior y driver `aries-open-driver` `v0.2.0` o superior.
- Sistema operativo Linux x86-64 para la instalacion del runtime prebuido.
- No es compatible con GPU NVIDIA/AMD ni con la mayoria de soluciones de despliegue convencionales (vLLM, llama.cpp, Ollama, TGI). El unico runtime documentado es `aries-rt`.
- Consumo de 22.8 W en decodificacion, con el dispositivo conectado mediante dock USB4.
- Rendimiento medido: 7.86 tok/s de decodificacion y 937 ms hasta el primer token.
- Latencia y throughput no se han publicado en otros escenarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-Mobilint-ARIES (esta ficha) | 3B | no disponible | `.mxqpack` | Apache 2.0 | NPU Mobilint ARIES via `aries-rt` | 7.86 tok/s; KL 0.0111/0.0051; top-1 95.3%/98.0% |
| Nanbeige4.3-3B (modelo base) | 3B | no disponible | pesos originales del repo | Apache 2.0 (segun esta ficha) | GPU/CPU con runtimes estandar | No disponible en la informacion proporcionada |
| Otros LLM de 3B cuantizados en GGUF (por ejemplo familias tipo Qwen o Llama de 3B) | ~3B | no disponible | GGUF | variable | llama.cpp, Ollama, vLLM | No disponible en la informacion proporcionada |

La comparativa se limita a lo que se puede confirmar: el modelo base Nanbeige4.3-3B y otros LLM de 3B abiertos. La diferencia clave de esta build es el formato `.mxqpack` y su dependencia exclusiva del NPU ARIES; no se puede comparar directamente el rendimiento con alternativas sin datos de benchmarks.

## Limitaciones y advertencias

- Solo funciona en hardware Mobilint ARIES (MLA100) con el runtime y driver indicados; no hay soporte documentado para GPU, CPU ni otros NPU.
- Requiere Linux x86-64 y una instalacion especifica; la guia de inicio rapido instala el runtime con un script `curl | bash`.
- Idiomas limitados a ingles y chino; no se soporta castellano ni otros idiomas de forma documentada.
- No hay informacion sobre sesgos, toxicidad, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- No hay datos de longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones largas.
- El modo de razonamiento genera tokens de pensamiento y aumenta la latencia y el consumo de tokens; debe desactivarse con `--thought-stub true` cuando no se necesite.
- La licencia Apache 2.0 permite uso comercial, pero se deben cumplir las obligaciones de aviso y atribucion sobre el modelo base y el pack.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Mobilint, Inc., y usa marcas de Mobilint.
