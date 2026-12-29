# Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-8B-Tenstorrent-Tensix-BFP4 es una exportacion cuantizada en bloque de punto flotante (block floating point, BFP) de Qwen/Qwen3-8B, publicada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent. El modelo no introduce cambios arquitectonicos respecto al original: es un Qwen3-8B denso de 8.200 millones de parametros (6.950 millones sin embeddings) con 36 capas, atencion GQA con 32 cabezas de consulta y 8 de clave-valor, y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

La diferencia clave respecto al checkpoint oficial esta en el formato de pesos. Xylolabs aplica cuantizacion BFP con layout de tiles Tensix: la carpeta `bfp4-packed` usa `bfloat4_b` para las capas MLP, `bfloat8_b` para la atencion y `bf16` para el resto, ocupando 7,164 GB; `bfp8-packed` usa `bfloat8_b` en atencion y MLP con el resto en `bf16`, ocupando 9,881 GB. Frente a los aproximadamente 16 GB del Qwen3-8B en bf16, la variante BFP4 rebaja la huella a menos de la mitad con una divergencia media de 0,0342 de KL frente al modelo de referencia.

Es relevante porque abre la inferencia de un modelo de 8B en hardware de aceleracion alternativo a GPU (Tenstorrent Blackhole) con mediciones publicadas de rendimiento y consumo: hasta 7.859 tok/s en prefill (pp512) con 4 chips en TP4 y 68,86 tok/s en decodificacion con un solo chip a 80,8 W, lo que supone 1,109 J/token. El proyecto corre bajo Apache 2.0, la misma licencia del modelo base, y es un proyecto comunitario independiente sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA (32 cabezas Q / 8 KV), 36 capas |
| Parametros totales | 8.200 millones (6.950 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativa; 131.072 con YaRN |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, resto `bf16`) y BFP8 (`bfloat8_b` en atencion y MLP, resto `bf16`); desempaquetable a `bf16` |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen3 declara soporte de mas de 100 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/` y `bfp8-packed/`), con opcion de desempaquetar a `bf16` para Transformers |

Datos adicionales de almacenamiento: el repositorio ocupa 14,5 GB en total, repartidos entre las dos carpetas de precision; `bfp4-packed/` ocupa 7,164 GB y `bfp8-packed/` 9,881 GB. El checkpoint requiere `tensix-runner` v0.4.0 o superior para ejecutarse en NPU.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer causal denso con normalizacion RMSNorm y atencion por grupos con 32 cabezas de consulta y 8 de clave-valor, distribuidas en 36 capas. El modelo base se entreno en dos fases: preentrenamiento continuado y postentrenamiento. La ficha cita soporte de cambio continuo entre modo de razonamiento (thinking) y modo sin razonamiento dentro del mismo modelo, lo que implica un postentrenamiento con datos de razonamiento y refuerzo, ademas de alineacion de instrucciones. No se detalla en la informacion disponible el numero de tokens de preentrenamiento ni la composicion exacta del dataset.

La innovacion tecnica de esta publicacion concreta es la cuantizacion en bloque de punto flotante (BFP) con empaquetado en tiles Tensix, derivada de GPTQ segun el nombre del repositorio de herramientas (`tensix-bfp-gptq`). Los formatos `bfloat4_b` y `bfloat8_b` comparten exponente por bloque y mantienen pocos bits de mantisa por elemento, lo que permite operar directamente sobre los bloques Tensix sin descompresion a `bf16` en tiempo de ejecucion. Los resultados publicados miden la perdida de fidelidad con divergencia KL media sobre 16.240 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano): 0,0342 para BFP4 y 0,0010 para BFP8. El proceso de cuantizacion es totalmente posterior al entrenamiento: no hay entrenamiento adicional del modelo de referencia.

## Capacidades

- Generacion de texto, razonamiento logico, matematicas y generacion de codigo, con modo thinking y modo sin razonamiento alternables en un mismo checkpoint (etiquetas think).
- Instrucciones y alineacion de preferencias, incluidos dialogo multi-turno y seguimiento de instrucciones.
- Capacidades de agente: integracion de herramientas externas y llamadas a funciones tanto en modo thinking como sin el.
- Razonamiento de un solo paso y de varios pasos con cadenas internas de pensamiento.
- Capacidades multilingues heredadas del modelo base (mas de 100 idiomas y dialectos segun la ficha de Qwen3), aunque la evaluacion de la ficha cuantizada solo cubre ingles y coreano.
- Procesamiento de texto largo: contexto nativo de 32.768 tokens, o 131.072 tokens con el metodo YaRN.
- No incluye modulo de vision ni de audio: la tarea declarada en el repositorio es `text-generation`.

## Casos de uso

- Inferencia de LLM en servidores con NPU Tenstorrent Blackhole: el checkpoint esta pensado para ejecutarse con `tensix-runner` y kernels empacados en `tensix-kernels`; en un TT-QuietBox 2 con 4 chips en TP4 ofrece hasta 7.859 tok/s de prefill y 93,51 tok/s de generacion a 207,8 W, lo que lo hace adecuado para despliegues que quieran evitar GPUs de NVIDIA en cadenas de procesamiento de texto.
- Atencion al cliente automatizada: con 32.768 tokens nativos de contexto y modo sin razonamiento para respuestas de baja latencia, el modelo puede mantener conversaciones multi-turno largas con historial extenso, cambiando a modo thinking solo en peticiones complejas.
- Generacion de codigo en pipelines: el soporte de llamadas a funciones y la alineacion de instrucciones permiten integrarlo en flujos de CI/CD para revisiones, generacion de parches o resumen de errores, con el modo thinking reservado a tareas de depuracion compleja.
- Agentes con herramientas en entornos de datos restringidos: el empaquetado BFP4 reduce la huella a 7,164 GB y permite ejecutar el modelo en un solo acelerador Tensix sin GPU, escenario habitual cuando los requisitos de seguridad impiden usar nubes publicas.
- Clasificacion y enrutado de documentos largos: el contexto de 131.072 tokens con YaRN permite analizar contratos, informes o registros de logs completos en una sola pasada.
- Servicio de traduccion y atencion multilingue interna: aunque la evaluacion de fidelidad solo se publico para ingles y coreano, el modelo base cubre mas de 100 idiomas, lo que permite un servicio de traduccion autoalojado con latencia controlada (48 a 60 tok/s en decodificacion con un chip en BFP4/BFP8).
- Experimentacion academica con hardware Tenstorrent: permite medir el impacto de la cuantizacion BFP4 frente a BFP8 y frente a bf16 con la misma infraestructura, comparando divergencia KL (0,0342 frente a 0,0010) y rendimiento energetico (1,109 frente a 1,503 J/token con un chip).

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion sin tecnicas especulativas, kernels trazados, ttnn 0.83.0, paridad greedy 32/32 en 1 chip, TP2 y BFP8 TP4):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Fidelidad frente al modelo base (divergencia KL media sobre 16.240 posiciones en ingles y coreano):

| Carpeta | Precision | Tamano (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 7,164 | 0,0342 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,881 | 0,0010 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. La ficha remite a `BENCHMARKS.md` del repositorio para las tablas completas.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole y, segun los tags, tambien Wormhole). No esta pensado para ejecutarse directo en GPU; la ejecucion en transformadores estandar requiere desempaquetar a `bf16` con `tensix_bfp.packed unpack`.
- Huella de pesos: 7,164 GB en `bfp4-packed`, 9,881 GB en `bfp8-packed`, aproximadamente 16 GB en `bf16` desempaquetado. La informacion disponible no detalla VRAM adicional para activaciones ni cache KV, por lo que no se puede dar una estimacion cerrada de memoria total.
- Configuraciones probadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en Blackhole p300c, con TT-QuietBox 2 de 180 W TDP.
- Consumo observado: entre 80,8 W (BFP4, 1 chip) y 239,1 W (BFP8, 4 chips).
- Latencia y throughput: ver tabla de benchmarks; el primer arranque compila los kernels y es mas lento.
- Despliegue: `tensix-runner` v0.4.0 o superior con el repositorio de kernels `tensix-kernels`; para Transformers, desempaquetado previo a `bf16` con `tensix-bfp-gptq`. No hay soporte documentado en la informacion disponible para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B Tensix BFP4 | 8,2B (denso) | 32.768 (131.072 con YaRN) | BFP4 empaquetado, 7,164 GB | Apache 2.0 | Hugging Face, requiere `tensix-runner` v0.4.0+ |
| Xylolabs Qwen3-8B Tensix BFP8 | 8,2B (denso) | 32.768 (131.072 con YaRN) | BFP8 empaquetado, 9,881 GB | Apache 2.0 | Hugging Face, requiere `tensix-runner` v0.4.0+ |
| Qwen/Qwen3-8B (original) | 8,2B (denso) | 32.768 (131.072 con YaRN) | `bf16`, aproximadamente 16 GB | Apache 2.0 | Hugging Face, `transformers` |
| Xylolabs Qwen3-8B-Tenstorrent-Tensix | 8,2B (denso) | Igual que el base | Variante del mismo proyecto referenciada en el quickstart | Apache 2.0 | Hugging Face; la ficha remite a ella como punto de partida del quickstart |

La comparativa se limita a variantes del mismo modelo porque la informacion disponible no incluye datos de otros modelos de otra familia. En rendimiento, la comparacion solo es posible dentro de las variantes Tensix publicadas: BFP4 reduce el tamano un 27,5 % y el consumo energetico por token un 26,2 % con un chip (1,109 frente a 1,503 J/token), a costa de subir la divergencia KL de 0,0010 a 0,0342.

## Limitaciones y advertencias

- La divergencia KL de 0,0342 en BFP4 es no nula: no es recomendable para tareas donde la equivalencia exacta con el modelo base sea critica; BFP8 (0,0010) es la opcion conservadora.
- La evaluacion de fidelidad solo cubre 16.240 posiciones en ingles y coreano; no hay medicion de degradacion en otros idiomas.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K) para el checkpoint cuantizado; el rendimiento en tareas concretas solo esta validado parcialmente con paridad greedy 32/32.
- Dependencia fuerte del ecosistema: requiere `tensix-runner` v0.4.0 o superior y compilacion de kernels en el primer arranque; en Transformers solo se puede usar desempaquetando a `bf16`, perdiendo la ventaja de tamano.
- El quickstart de la ficha referencia `Xylolabs/Qwen3-8B-Tenstorrent-Tensix` en el comando de descarga, un identificador distinto del repositorio `Qwen3-8B-Tenstorrent-Tensix-BFP4`; conviene verificar el identificador antes de automatizar despliegues.
- El proyecto es comunitario e independiente, no afiliado ni respaldado por Tenstorrent Inc.; no hay garantia de soporte ni de continuidad de las versiones de kernels.
- Licencia Apache 2.0 sin restricciones adicionales para uso comercial, pero conviene revisar `NOTICE` y la licencia del modelo base.
- La cifra de parametros del repositorio no esta verificada y no debe usarse para inferir el tamano de los pesos ni la memoria de ejecucion.
- Riesgo de alucinacion y sesgos inherentes al modelo base Qwen3-8B; no se documentan evaluaciones especificas de sesgo para la version cuantizada.
- La ventana de 131.072 tokens requiere la configuracion de YaRN y no es la ventana por defecto.
- No hay vision ni audio: cualquier aplicacion multimodal necesita un pipeline externo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Runner de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Kernels de Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramientas de cuantizacion y desempaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Codigo de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Charts de chat: https://chat.qwen.ai/
- Papers referenciados en los tags: arxiv:2309.00071 (GPTQ), arxiv:2505.09388 (Qwen3)
