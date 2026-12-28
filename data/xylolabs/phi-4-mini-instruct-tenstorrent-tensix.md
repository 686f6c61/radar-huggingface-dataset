# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix es una cuantizacion de los pesos de microsoft/Phi-4-mini-instruct preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix). El modelo conserva el transformer decoder-only del original, pero reempaqueta sus tensores en el formato de bloques de coma flotante (BFP) que consumen las unidades Tensix via tt-metal y TTNN: las capas MLP se cuantizan a `bfloat4_b`, la atencion a `bfloat8_b` y el resto de tensores permanece en BF16, todo almacenado como tiles de Tensix.

La relevancia practica es que permite inferencia de un modelo de la familia Phi-4-mini (3.8B parametros) en hardware Tenstorrent Blackhole, con throughput medido de hasta 158.71 tok/s en decodificacion sostenida con 4 chips p300c y una degradacion media de 0.050273 en KL frente al BF16 de referencia sobre 16.312 posiciones. El repo pesa 4.7 GB y se distribuye bajo licencia MIT heredada del modelo base, aunque solo esta etiquetado para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-mini-instruct), pesos cuantizados a tiles Tensix BFP |
| Parametros totales | 3.8B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (herencia del modelo base) |
| Tipos de cuantizacion | MLP `bfloat4_b`, atencion `bfloat8_b`, resto BF16; empaquetado en `bfp4-packed/` |
| Idiomas soportados | Ingles (segun metadata); la evaluacion KL incluye posiciones en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | Safetensors con tiles Tensix empaquetados (desempaquetables a BF16 con `tensix_bfp.packed unpack`) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una cuantizacion post-entrenamiento (GPTQ) del transformer denso Phi-4-mini-instruct de Microsoft, con 3.8B parametros y orientado a generacion de texto y razonamiento. Xylolabs aplica cuantizacion en bloques de coma flotante (BFP, block-floating-point) adaptada a las unidades Tensix de Tenstorrent, que operan de forma nativa con `bfloat4_b` y `bfloat8_b`. Las matrices de las capas MLP quedan en 4 bits por bloque y las proyecciones de atencion en 8 bits por bloque, mientras que las normas y el resto de tensores se mantienen en BF16.

La carpeta `bfp4-packed/` ocupa 4.689 GB en formato empaquetado y alcanza una divergencia media de KL de 0.050273 respecto al modelo BF16 de referencia, evaluada sobre 16.312 posiciones en ingles y coreano. La fidelidad numerica se valida por capa: las capas 0, 16 y 31 alcanzan un PCC >= 0.999988 y la decodificacion greedy coincide con la implementacion de Transformers en 32 de 32 tokens. El runner soporta decodificacion trazada ("traced decode") y desactiva MTP.

## Capacidades

- Generacion de texto autoregresiva en ingles, con la calidad del modelo base Phi-4-mini-instruct.
- Razonamiento de multiples pasos y resolucion de problemas heredados del modelo base.
- Generacion de codigo y matematicas (capacidades del modelo base, no re-verificadas en esta cuantizacion).
- Soporte de prompts conversacionales del formato instruct original (capacidad del modelo base, no documentada en la model card de esta version).
- Ejecucion nativa en hardware Tenstorrent Blackhole p300c mediante `tensix-runner`.
- Desempaquetado a BF16 para inspeccion o reconversion con la herramienta `tensix_bfp.packed unpack`.
- No se documentan en esta ficha tool calling, agentes, vision ni modo de razonamiento explicito ("etiquetas think") diferentes de los del modelo base.

## Casos de uso

- Servicio de generacion de texto en ingles sobre TT-QuietBox 2 (Blackhole p300c x4): el modelo ofrece 158.71 tok/s de decodificacion sostenida y 9.339 tok/s de prefill, suficiente para cargas de baja latencia en hardware Tenstorrent sin GPU.
- Implantacion local en entornos de laboratorio con aceleradores Tenstorrent: el modelo cabe en un solo chip p300c a 75.6 W y 0.629 J/token, lo que reduce el consumo frente a soluciones GPU equivalentes.
- Prototipos de investigacion sobre inferencia en BFP: sirve para medir el impacto de cuantizar MLP a `bfloat4_b` y atencion a `bfloat8_b` frente a BF16 en tareas reales.
- Chatbot interno en ingles para consultas de soporte: con 3.8B parametros y decodificacion a 114-158 tok/s segun numero de chips, cubre conversaciones de varios turnos en entornos controlados.
- Evaluacion comparativa de aceleradores: las cifras publicadas de pp512, tg128 y energia por token permiten comparar Blackhole p300c con GPU en tareas de inferencia LLM.
- Integracion en pipelines de CI para verificacion de cuantizaciones: el script de empaquetado y la metrica de KL frente a BF16 habilitan tests de regresion numerica.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, clocks de fabrica, batch 1, traced decode, MTP off, ttNN 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| `bfp4-packed/` | 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| `bfp4-packed/` | 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Fidelidad numerica: KL medio de 0.050273 frente a BF16 sobre 16.312 posiciones en ingles y coreano (no se detalla la distribucion exacta por idioma). No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: el repo empaquetado ocupa 4.689 GB; el modelo base en BF16 requiere alrededor de 7,6 GB para los parametros, aunque esta ficha solo cubre la ejecucion en Tensix.
- GPU: no aplica; los pesos estan empaquetados para Tensix. La ejecucion requiere chips Tenstorrent Blackhole p300c (TT-QuietBox 2 con 1, 2 o 4 chips).
- No cabe en GPU consumer en este formato: el formato de tiles es opcionalmente convertible a BF16 con `tensix_bfp.packed unpack`, tras lo cual podria cargarse en hardware estandar, pero no se documenta el proceso en la model card.
- Despliegue: `tensix-runner` v0.2.0 o superior; `ttnn` 0.83.0; `python -m tensix_bfp.packed unpack` para el desempaquetado.
- Latencia y throughput: 120,48 tok/s sostenidos en 1 chip, 154,63 en 2 chips y 158,71 en 4 chips; 0.629 J/token en configuracion de un chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Hardware | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix (esta ficha) | 3.8B | No disponible | Tiles Tensix BFP4/BFP8 en Blackhole | MIT | 158,71 tok/s sostenidos en 4 chips p300c |
| microsoft/Phi-4-mini-instruct (base) | 3.8B | No disponible en la ficha | BF16 safetensors, GPU | MIT | No disponible en la ficha |
| Otras cuantizaciones GGUF/BFP de Phi-4-mini (p. ej., Q4_K_M) | 3.8B | Herencia del base | llama.cpp, CPU/GPU | MIT | No disponible en la ficha |

El unico "modelo comparable" estrictamente medido en la informacion es el propio modelo base; no se aportan datos de rendimiento de otras cuantizaciones ni de otras librerias.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia media de KL de 0.050273 frente a BF16; no es una copia exacta.
- El etiquetado de idiomas solo declara ingles, pese a que la evaluacion KL incluye posiciones en coreano.
- Sin resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; no se puede inferir calidad absoluta.
- Dependencia estricta del hardware Tenstorrent Blackhole p300c y de versiones concretas de ttNN y tensix-runner; portabilidad limitada fuera de ese ecosistema.
- No hay informe de sesgos del modelo; se heredan los del base Phi-4-mini-instruct.
- Riesgo de alucinacion heredado del modelo base; no se ha re-evaluado en la cuantizacion.
- Licencia MIT con avisos en `NOTICE` y `CODE_LICENSE`; mantener ambos ficheros al redistribuir.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; posibles cambios de API en futuras versiones de tt-metal.
- Solo 25 descargas y 0 likes en Hugging Face a fecha de la ficha: soporte comunitario minimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
