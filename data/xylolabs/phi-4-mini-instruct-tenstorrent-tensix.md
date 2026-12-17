# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix es una version cuantizada del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y optimizada para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix, en particular chips Blackhole). El modelo mantiene la arquitectura y capacidades del Phi-4-mini original, pero sus pesos se almacenan como tiles Tensix en formato de punto flotante por bloques (`bfloat4_b` para las capas MLP y `bfloat8_b` para la atencion), con el resto de tensores en BF16.

El objetivo es habilitar la inferencia del modelo directamente sobre hardware Tenstorrent mediante el stack `tt-metal`/`ttnn` y la herramienta `tensix-runner`, evitando la conversion a formatos propietarios de GPU. La cuantizacion reduce el peso del repositorio a 4,689 GB empaquetados, con una divergencia media de KL de 0,050273 frente a BF16 medida sobre 16.312 posiciones en ingles y coreano.

Es relevante para desarrolladores que trabajan con hardware alternativo a GPU (Tenstorrent Blackhole) y necesitan desplegar un modelo de ~4B parametros con buen rendimiento energetico: en un chip Blackhole p300c se miden 120,48 tok/s sostenidos con 75,6 W de consumo (0,629 J/token).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-4-mini-instruct) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: Phi-4-mini) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP) y `bfloat8_b` (atencion); resto de tensores en BF16 |
| Idiomas soportados | Ingles (tag declarado); la evaluacion KL cubre ingles y coreano |
| Licencia | MIT |
| Formato de pesos | Safetensors con tiles Tensix empaquetados (`bfp4-packed/`) |
| Tamano del repositorio | 4,7 GB (4,689 GB empaquetados en `bfp4-packed/`) |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct y no ha sido reentrenado: se trata de una cuantizacion post-entrenamiento (GPTQ por bloques, segun el repositorio `tensix-bfp-gptq`) que convierte los pesos a tiles Tensix en punto flotante por bloques. Las capas MLP usan `bfloat4_b` y las capas de atencion `bfloat8_b`, mientras que los tensores restantes permanecen en BF16. Los pesos se almacenan empaquetados en el directorio `bfp4-packed/` y pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack`.

La evaluacion de fidelidad se realizo comparando la salida cuantizada con BF16 sobre 16.312 posiciones en ingles y coreano, obteniendo una KL media de 0,050273. En Blackhole p300c, las capas 0, 16 y 31 alcanzan un PCC >= 0,999988 y la decodificacion greedy coincide con Transformers en 32 de 32 tokens. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF/DPO, ya que esos datos pertenecen a la model card de microsoft/Phi-4-mini-instruct y no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Razonamiento y comprension de instrucciones heredados del modelo base Phi-4-mini-instruct.
- Ejecucion nativa sobre Tenstorrent Tensix mediante `ttnn` y `tensix-runner`.
- Decodificacion greedy verificada contra Transformers (32/32 tokens coincidentes).
- Soporte de decodificacion trazada (traced decode) en Blackhole.
- Capacidades de tool calling, agentes, codigo o matematicas: no disponibles en la informacion proporcionada (dependen del modelo base, no documentadas aqui).
- Capacidades multilingues: el tag declara solo ingles; la evaluacion KL incluye coreano, pero no se documenta soporte multilingue como capacidad.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole: despliegue del modelo en chips p300c o TT-QuietBox 2 usando `tensix-runner`, aprovechando el bajo consumo (75,6 W por chip) y el rendimiento sostenido de 120,48 tok/s con un solo chip.
- Servicio de generacion de texto en entornos con restricciones energeticas: el modelo ofrece 0,629 J/token en configuracion de un chip, adecuado para despliegues donde el consumo electrico es un criterio de seleccion.
- Prototipado de aplicaciones de chat o asistentes en ingles: el modelo base Phi-4-mini-instruct esta orientado a instrucciones, por lo que puede usarse para respuestas conversacionales en ingles con la ventaja de correr sobre aceleradores Tensix.
- Evaluacion de pipelines de cuantizacion BFP: investigadores que comparan tecnicas de cuantizacion por bloques pueden usar este modelo como referencia con metricas KL publicadas (0,050273) y comparaciones PCC por capa.
- Integracion en flujos de CI/CD para validacion de inferencia: la coincidencia greedy 32/32 con Transformers permite usar el modelo como test de regresion al actualizar versiones de `ttnn` o `tensix-runner`.
- Despliegue escalado en multi-chip: con 4 chips se alcanzan 158,71 tok/s sostenidos y 9.339,22 tok/s en prefill (pp512), adecuado para cargas de mayor concurrencia o contextos largos (tg128 d=4096 a 132,57 tok/s).
- Experimentacion con hardware alternativo a GPU: equipos que quieren evaluar Tenstorrent frente a GPU pueden usar este modelo como carga de trabajo representativa de un transformer de ~4B.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Configuracion | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| `bfp4-packed/` | 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| `bfp4-packed/` | 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 (16.312 posiciones, ingles y coreano) | 0,050273 |
| PCC en capas 0, 16 y 31 | >= 0,999988 |
| Coincidencia greedy con Transformers | 32/32 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (chips Tensix). El modelo esta empaquetado para `tt-metal`/`ttnn` y no esta pensado para GPU convencional.
- Tamano de pesos: 4,689 GB empaquetados en `bfp4-packed/`, lo que reduce la huella frente a BF16.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole (TT-QuietBox 2 para 4 chips).
- Potencia: 75,6 W con 1 chip, 123,0 W con 2 chips, 202,8 W con 4 chips.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) con `ttnn 0.83.0`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Latencia y throughput: 120,48 tok/s sostenidos con 1 chip; 158,71 tok/s con 4 chips; prefill pp512 de 5.399,67 tok/s con 1 chip.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; los pesos estan en formato de tiles Tensix, no en safetensors estandar cargables por llama.cpp, vLLM u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix (este) | No disponible (base Phi-4-mini) | No disponible | Tenstorrent Blackhole (Tensix) | MIT | Hugging Face, 136 descargas |
| microsoft/Phi-4-mini-instruct | No disponible en esta informacion | No disponible | GPU/CPU estandar | MIT | Hugging Face (modelo base) |
| Otras cuantizaciones de Phi-4-mini (GGUF, AWQ, etc.) | No disponible | No disponible | GPU consumer / CPU | MIT (heredada) | No verificado en esta informacion |

La comparativa se limita al modelo base y a variantes de cuantizacion; no se dispone de datos de rendimiento de alternativas en el mismo hardware Tensix ni de benchmarks estandar para comparar calidad.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el coreano aparece en la evaluacion KL pero no como idioma soportado oficialmente.
- La cuantizacion introduce divergencia respecto a BF16 (KL media 0,050273); puede afectar a tareas sensibles a precision.
- Los pesos estan en formato de tiles Tensix empaquetados: no son directamente utilizables en vLLM, llama.cpp, Ollama o TGI sin desempaquetado y conversion.
- Requiere hardware Tenstorrent Blackhole y versiones especificas del stack (`ttnn 0.83.0`, `tensix-runner ce67aea` o posterior); cambios de version pueden romper la compatibilidad.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; dependen del modelo base Phi-4-mini-instruct.
- Licencia MIT declarada por el modelo base; se recomienda revisar `LICENSE`, `NOTICE` y `CODE_LICENSE` del repositorio antes de uso comercial.
- El modelo base no ha sido reentrenado; cualquier limitacion del Phi-4-mini-instruct original se hereda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo en Hugging Face
