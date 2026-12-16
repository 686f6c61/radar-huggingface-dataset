# periclinelabs/Trickle-2.0-557M-220M-Core-Base

## Resumen

Trickle 2.0 Base (557M-220M-Core) es un modelo de lenguaje pequeno (SLM) de tipo *byte-level* y sin tokenizador, desarrollado por Pericline Labs. Es la segunda iteracion de la serie Trickle y sustituye el esquema de dos etapas de Trickle 1.0 (bytes y palabras) por uno de tres etapas que anade un nucleo de clausula (*clause core*) de 8 capas con atencion GQA sobre un backbone hibrido Mamba-2. El modelo procesa directamente bytes UTF-8 con un vocabulario de 256 simbolos, eliminando por completo el tokenizador.

La arquitectura combina dos etapas Mamba-2 de dimension 512 (byte y palabra) con un nucleo transformer de dimension 1536 y 8 capas (12 cabezas Q y 3 KV, RoPE con theta 500k, QK-Norm, V-Res, skips tipo U-Net y atencion con compuerta). Incluye un sistema de copia por coincidencia de prefijos con hash (*hashed prefix-matching copy*) que alimenta directamente al decodificador de bytes, lo que mejora el rendimiento en copia, recuperacion y *needle-in-a-haystack*.

Su relevancia es principalmente de investigacion: se entreno desde cero en una unica GPU de consumo, con entre 1e18 y 5e18 FLOPs (mas de 5 veces menos computo que Trickle 1.0 con resultados similares o mejores), y declara hasta 4 MB de contexto nativo. El propio autor advierte de que no es un modelo especialmente potente y que su uso previsto es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 (etapas byte y palabra) + transformer con GQA (nucleo de clausula) |
| Parametros totales | 557,1 M (557.083.226 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4 MB de contexto nativo (equivalente aproximado a 1 M tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Ingles, noruego y multilingue (dataset principalmente en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

Desglose adicional de parametros segun la model card: 219,8 M no-embedding (198,4 M del nucleo de clausula + 21,5 M de etapas byte/palabra, decodificadores, Copy-B, cabeza y auxiliares), 67,6 M en tablas Engram, 0,13 M de embedding de bytes y 269,5 M en tablas congeladas de 3-6-gramas.

## Arquitectura y entrenamiento

Trickle 2.0 opera en tres niveles. El nivel 0 (etapa byte) usa Mamba-2 con `d=512` y un codificador mas dos decodificadores; el nivel 1 (etapa palabra) usa Mamba-2 con `d=512` y un codificador mas un decodificador; el nivel 2 (nucleo de clausula) es un transformer de 8 capas con `d=1536`, GQA (12 cabezas Q / 3 KV), MLP de 4096, RoPE con theta 500k, QK-Norm, V-Res, skips tipo U-Net y atencion con compuerta. La entrada y salida son bytes UTF-8 con vocabulario de 256, sin tokenizador. El sistema de copia por coincidencia de prefijos con hash alimenta coincidencias directamente al decodificador de bytes.

El preentrenamiento se realizo desde cero en una unica GPU de consumo, sobre una mezcla curada de datasets de codigo abierto en varios idiomas (principalmente ingles), con enfasis en matematicas, fisica, codigo, razonamiento, uso de herramientas, texto web y busqueda, incluyendo datos sinteticos. El autor indica que el trabajo de conocimiento no fue prioritario por limitaciones de capacidad y computo, y que el modelo deberia usarse con herramientas, especialmente de busqueda. El computo de preentrenamiento se situa entre 1e18 y 5e18 FLOPs, y la extension de contexto anadio entre 1e17 y 3e17 FLOPs. No se menciona RLHF ni DPO; se trata de un modelo base.

## Capacidades

- Generacion de texto a nivel de byte, sin tokenizador, con vocabulario UTF-8 de 256 simbolos.
- Razonamiento y matematicas basicas (entrenado con enfasis en matematicas, fisica y razonamiento, aunque con rendimiento bajo en benchmarks).
- Generacion de codigo (incluido en la mezcla de preentrenamiento).
- Uso de herramientas (*tool use*) contemplado en los datos de entrenamiento; el autor recomienda combinarlo con herramientas de busqueda.
- Contexto largo nativo de hasta 4 MB, con buen rendimiento en tareas de recuperacion (*needle-in-a-haystack*).
- Capacidad de copia y recuperacion mejorada mediante el sistema de coincidencia de prefijos con hash.
- Multilingue, con ingles como idioma principal y noruego entre los declarados.
- Modelo base: no incluye modo instruct ni etiquetas think; existe una variante Instruct separada.

## Casos de uso

- Investigacion en arquitecturas sin tokenizador: el modelo sirve como banco de pruebas para estudiar el procesamiento a nivel de byte con etapas jerarquicas (byte, palabra, clausula) y comparar con modelos basados en BPE.
- Experimentos de contexto ultralargo: con hasta 4 MB de contexto nativo y resultados del 100% en *passkey* de 64 KB y en JSON KV de 4 MB, es util para probar tecnicas de recuperacion en documentos extensos.
- Prototipado de sistemas de copia y recuperacion: el mecanismo de coincidencia de prefijos con hash permite estudiar tareas de copia literal, resumen extractivo y recuperacion de pasajes sin tokenizador.
- Educacion e investigacion academica: al ser un modelo pequeno (557 M) entrenado en una GPU de consumo y con licencia Apache-2.0, es adecuado para cursos y experimentos de bajo presupuesto.
- Evaluacion de eficiencia computacional: permite reproducir el analisis de eficiencia (5 veces menos computo que Trickle 1.0) y estudiar el impacto del diseno hibrido Mamba-2 + transformer.
- Base para ajuste fino experimental: al ser un modelo base con licencia permisiva, puede servir como punto de partida para *fine-tuning* en tareas concretas de investigacion, aunque el autor no lo recomienda para trabajo serio.
- Pruebas de pipelines de generacion a nivel de byte: util para validar infraestructura de inferencia que opere directamente sobre bytes UTF-8 sin tokenizador.

## Benchmarks y rendimiento

Resultados 0-shot publicados en la model card, comparados con Trickle 1.0 Base:

| Benchmark (0-shot) | Trickle 1.0 Base | Trickle 2.0 Base |
|---|---:|---:|
| HellaSwag (`acc_norm`) | 28,5 | 29,54 |
| ARC-Easy (`acc` / `acc_norm`) | 35,4 | 34,89 / 35,52 |
| ARC-Challenge (`acc_norm`) | 21,5 | 20,22 |
| PIQA (`acc` / `acc_norm`) | 55,7 | 58,11 / 56,31 |
| Winogrande (`acc`) | 51,3 | 49,25 |
| LAMBADA OpenAI (`acc`) | 17,4 | 13,97 |
| MMLU (`acc`) | 25,1 | 22,99 |
| ArithMark-3.0 (`acc_norm`, 1.000 items) | 34,9 | 33,60 |
| GSM8K (`openai/gsm8k` test, `n=1.319`) | 1,1 | 1,52 |

Pruebas de contexto largo (*needle-in-a-haystack*):

| Prueba | Resultado |
|---|---|
| Passkey 32 KB | 100% |
| Passkey 64 KB | 100% |
| JSON KV 32 KB | 90% |
| JSON KV 4 MB (~1 M tokens equivalentes) | 100% (3/3) |

No se han publicado resultados de benchmarks frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 557 M de parametros en precision completa (fp32) serian aproximadamente 2,2 GB solo de pesos; en fp16/bf16 unos 1,1 GB; en cuantizacion de 8 bits unos 0,6 GB y en 4 bits unos 0,3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: no disponible. El modelo se entreno en una unica GPU de consumo, lo que sugiere que la inferencia cabe en GPUs de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, aunque el autor no lo confirma explicitamente.
- Opciones de despliegue: el quickstart oficial usa PyTorch, safetensors y huggingface_hub, con un modulo propio `trickle2` y un script `generate.py`. La primera ejecucion compila dos pequenos helpers en C desde `csrc/` a `~/.cache/trickle2/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Trickle 2.0 Base | 557 M (220 M nucleo) | Hasta 4 MB nativo | Byte-level sin tokenizador, hibrido Mamba-2 + transformer | Apache-2.0 |
| Trickle 1.0 Base | 291 M (22 M no-embedding) | No disponible | Byte-level sin tokenizador, dos etapas | No disponible en la informacion |
| Trickle 2.0 Instruct | 557 M (misma arquitectura) | Hasta 4 MB nativo | Variante instruct de Trickle 2.0 | No disponible en la informacion |

No se dispone de datos de benchmarks frente a modelos de terceros de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que Trickle 2.0 no es un modelo especialmente bueno ni impresionante y que no recomienda su uso para trabajo serio; esta pensado como proyecto de investigacion y banco de pruebas.
- Riesgo de alucinacion: el autor recuerda que es un modelo de IA y que cometera errores; no asume responsabilidad por las consecuencias de su uso.
- Rendimiento bajo en benchmarks estandar: MMLU 22,99, GSM8K 1,52, LAMBADA 13,97 y Winogrande 49,25 indican capacidades de conocimiento y razonamiento muy limitadas.
- Conocimiento limitado: el trabajo de conocimiento no fue prioritario durante el entrenamiento por restricciones de capacidad y computo; se recomienda usarlo con herramientas, especialmente de busqueda.
- Idiomas: aunque se declara multilingue, el entrenamiento se centro principalmente en ingles; el soporte real de otros idiomas, incluido el noruego declarado, es incierto.
- Modelo base: no esta ajustado para seguir instrucciones; para conversacion se requiere la variante Instruct.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja su uso en produccion.
- Dependencias tecnicas: la primera ejecucion requiere un compilador de C del sistema para compilar los helpers de `csrc/`.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de inferencia estandar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/periclinelabs/Trickle-2.0-557M-220M-Core-Base
- Variante Instruct: https://huggingface.co/periclinelabs/Trickle-2.0-557M-220M-Core-Instruct
- Articulo tecnico "Building Trickle 2": https://www.periclinelabs.com/blog/building-trickle-2/
