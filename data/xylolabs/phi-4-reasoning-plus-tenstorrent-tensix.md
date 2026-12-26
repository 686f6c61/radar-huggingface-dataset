# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix es una conversión cuantizada de microsoft/Phi-4-reasoning-plus preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal/ttnn. No es un modelo nuevo, sino una redistribución de los pesos del modelo de razonamiento de Microsoft empaquetados como tiles Tensix con cuantización en bloque de coma flotante (block-floating-point), con MLP en `bfloat4_b`, atención en `bfloat8_b` y el resto en `bf16`.

El interés práctico radica en que permite ejecutar un modelo de razonamiento de aproximadamente 14.000 millones de parámetros sobre NPUs Tenstorrent, una alternativa no-GPU, con un tamaño empaquetado de 11,042 GB y una divergencia media de KL frente a BF16 de 0,02118 medida sobre 14.528 posiciones. Se distribuye con el runtime tensix-runner y kernels tensix-kernels, ambos del mismo autor.

El repositorio es de carácter comunitario, con tan solo 31 descargas y 0 likes en el momento de la consulta, y no está afiliado ni respaldado por Tenstorrent Inc. La licencia MIT del modelo original se mantiene.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning-plus); pesos empaquetados en tiles Tensix |
| Parametros totales | No disponible en la información proporcionada (modelo base de ~14B según familia Phi-4, no confirmado en la card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4-packed: MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16`; conversión a BF16 con tensix-bfp-gptq |
| Idiomas soportados | Inglés (`en`) según la card; la evaluación KL menciona texto de referencia en inglés y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, 11,042 GB); desembalaje a `bfp4-bf16` |
| Modelo base | microsoft/Phi-4-reasoning-plus |
| Relación con el base | quantized |
| Hardware objetivo | Tenstorrent Tensix: Wormhole, Blackhole (TT-QuietBox 2, Blackhole p300c) |
| Stack de ejecución | tt-metal / tt-nn 0.83.0, tensix-runner, tensix-kernels |
| Tamaño del repositorio | 11,0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4-reasoning-plus de Microsoft, un transformer denso orientado a razonamiento que genera trazas de pensamiento antes de la respuesta final (etiquetas think) y que, en su variante «plus», incorpora entrenamiento adicional con refuerzo para alargar y mejorar la cadena de razonamiento. La información proporcionada no detalla la composición del dataset, el número de tokens de entrenamiento ni los métodos concretos de alineamiento del modelo base.

La contribución de Xylolabs es únicamente de cuantización y empaquetado: aplica cuantización en bloque de coma flotante (BFP) con GPTQ a los pesos y los organiza en tiles compatibles con Tensix. El esquema asigna 4 bits de bloque (`bfloat4_b`) a las capas MLP y 8 bits (`bfloat8_b`) a la atención, manteniendo el resto en `bf16`. La fidelidad numérica se documenta con una divergencia media de KL de 0,02118 frente a BF16 sobre 14.528 posiciones de texto de referencia en inglés y coreano, y la decodificación greedy coincide con transformers en 32 de 32 tokens, con un coeficiente de correlación de Pearson por capa >= 0,999993.

## Capacidades

- Generación de texto en inglés con modo de razonamiento explícito (etiquetas think) heredado de Phi-4-reasoning-plus.
- Razonamiento multi-paso y resolución de problemas, objetivo central para el que fue entrenado el modelo base.
- Generación de código y matemáticas (capacidades típicas de la familia Phi-4-reasoning; no se aportan benchmarks en la información disponible).
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Soporte multichip con paralelismo de tensor (TP2 y TP4) en Blackhole.
- Cuantización agnóstica al hardware con conversión a BF16 mediante tensix-bfp-gptq para inspección o reempaquetado.
- No se documenta soporte de tool calling, agentes ni visión en la información proporcionada.

## Casos de uso

- Inferencia de razonamiento sobre NPUs Tenstorrent: desplegar un modelo de razonamiento de gran tamaño en un TT-QuietBox 2 con 1, 2 o 4 chips Blackhole, obteniendo hasta 84,38 tok/s sostenidos con 4 chips y 43,80 tok/s con 1 chip, sin depender de GPUs NVIDIA.
- Sustitución de GPU en entornos de bajo consumo: el modelo consume 85,5 W con un chip y 1,951 J/tok, lo que lo hace adecuado para despliegues con restricciones térmicas o de consumo eléctrico (por ejemplo, edge servers o laboratorios con límite de potencia).
- Investigación en cuantización BFP: el repositorio sirve como referencia reproducible para evaluar cuantización de bloques de 4 y 8 bits con GPTQ sobre un modelo de razonamiento, con métricas públicas de KL y coincidencia greedy.
- Prototipado de agentes de razonamiento locales mediante el flujo de quickstart con agentes de código: el prompt incluido permite a un agente descargar y ejecutar el modelo con tensix-runner en pocos pasos.
- Evaluación de portabilidad de modelos: desembalar a BF16 con `tensix_bfp.packed unpack` permite comparar el comportamiento del modelo cuantizado frente al original de Microsoft en transformers.
- Benchmarks de rendimiento de tt-metal: el modelo se usa como carga de trabajo de referencia con métricas documentadas de prefill pp512, decode tg128 y decode d4096, útil para medir regresiones del stack TT-NN.
- Demostraciones educativas de hardware alternativo: permite ilustrar en un blog o curso la ejecución de un modelo de razonamiento en hardware no-GPU con cifras verificables.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP):

| Configuración | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| `bfp4-packed/` | 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| `bfp4-packed/` | 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Fidelidad frente a BF16:

| Métrica | Valor |
|---|---|
| Divergencia media KL (14.528 posiciones, EN+KO) | 0,02118 |
| Coincidencia greedy a 32 tokens | 32/32 |
| PCC mínimo por capa | >= 0,999993 |
| Tamaño empaquetado | 11,042 GB |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros) para esta conversión ni para comparar con rivales en el stack Tenstorrent.

## Requisitos de hardware

- Hardware objetivo exclusivo: Tenstorrent Tensix (Wormhole, Blackhole). No es ejecutable en GPU NVIDIA/AMD ni en CPU sin reempaquetar a BF16 y usar otro runtime.
- VRAM equivalente en NPU: 11,042 GB de pesos empaquetados en `bfp4-packed/`, distribuibles en 1, 2 o 4 chips Blackhole con TP2/TP4.
- GPU recomendadas: no aplica; la información proporcionada no incluye requisitos para GPUs.
- Cabe en GPU de consumo: no, porque los kernels de ejecución son específicos de Tensix.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre tt-metal/tt-nn 0.83.0 (fuente del 15 y 16 de diciembre de 2026 para los resultados mostrados). Para inspección o conversión: `tensix-bfp-gptq`.
- Latencia y throughput: con 1 chip Blackhole, 41,10 tok/s en tg128 y 38,03 tok/s en d4096; con 4 chips, 79,44 tok/s en tg128 y 84,38 tok/s sostenidos. El prefill escala de 2.360,40 a 4.210,72 tok/s entre 1 y 4 chips.
- Consumo: 85,5 W con 1 chip, 167,2 W con 2 chips y 263,4 W con 4 chips, con eficiencia de 1,951 a 3,122 J/tok.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad | Soporte hardware |
|---|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix | Esta ficha | No disponible en la card | No disponible | MIT | HF, 31 descargas | Tenstorrent Wormhole/Blackhole |
| microsoft/Phi-4-reasoning-plus | Base original | No disponible en la información | No disponible | MIT | HF (Microsoft) | GPUs, transformers |
| Cuantizaciones BFP/GPTQ de Xylolabs sobre otros modelos | Visto en el ecosistema (`XylolabsInc/tensix-bfp-gptq`) | No disponible | No disponible | MIT (según repo) | Repositorios Xylolabs | Tenstorrent Tensix |

La información disponible no incluye comparativas numéricas con rivales en el stack Tenstorrent; la card menciona un fichero BENCHMARKS.md con «rivals» pero su contenido no se ha proporcionado.

## Limitaciones y advertencias

- Es una conversión cuantizada: la divergencia media de KL de 0,02118 implica cambios numéricos frente a BF16, con riesgo de degradación en tareas de razonamiento largo o generación de código sensible a precisión.
- Solo se ejecuta en Tenstorrent Wormhole/Blackhole con el stack tt-metal/tt-nn; cualquier otro hardware requiere desembalar a BF16 y usar un runtime distinto, con impacto en rendimiento y tamaño.
- El idioma declarado es inglés; la evaluación KL incluye coreano como referencia, pero no se documenta calidad multilingüe.
- No se detalla la longitud de contexto soportada por esta conversión; conviene validar el comportamiento en secuencias largas antes de producción.
- La identificación de etiquetas think depende del prompt o del runtime de tensix-runner; no se detallan mecanismos de control en la card.
- Proyecto comunitario con bajo impacto (31 descargas, 0 likes): poca validación externa y mantenimiento dependiente de kernels del mismo autor.
- Licencia MIT heredada del modelo base; los cambios se anotan en NOTICE. Se recomienda conservar la atribución a Microsoft y a Xylolabs.
- Los cálculos de rendimiento están ligados a versiones concretas de kernel y TT-NN (fuente de diciembre de 2026), por lo que pueden variar; los resultados son con batch 1 y sin MTP, no extensibles a otros contextos.
- No es un producto de Tenstorrent Inc.; las cifras mostradas son responsabilidad del autor del repositorio.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix)
- [Modelo base microsoft/Phi-4-reasoning-plus](https://huggingface.co/microsoft/Phi-4-reasoning-plus)
- [Guía de ejecución en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/)
- [Repositorio tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Repositorio tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Fichero BENCHMARKS.md](https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
