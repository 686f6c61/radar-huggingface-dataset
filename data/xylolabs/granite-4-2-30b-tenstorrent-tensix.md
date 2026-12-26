# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix

## Resumen
Granite-4.2-30b-Tenstorrent-Tensix es una version cuantizada del modelo base ibm-granite/granite-4.2-30b, publicada por Xylolabs y optimizada especificamente para NPUs de Tenstorrent (arquitectura Tensix, chips Wormhole y Blackhole). El checkpoint se distribuye en formato block-floating-point de 4 bits (`bfloat4_b`) para las capas de atencion y MLP, manteniendo el resto de parametros en BF16, con un tamano empaquetado de 17.658 GB.

El problema que resuelve es la ejecucion eficiente de un modelo de 30.000 millones de parametros sobre aceleradores Tensix, que no usan CUDA sino la pila software `tt-metal`/`ttnn` y el formato propio de bloque flotante. Se integra con el runner `tensix-runner` (v0.2.0+) y con `oTensix`, que lo sirve en Blackhole bajo el nombre `granite4.2:30b`. La cuantizacion reporta una divergencia media de KL de 0.09391 frente a BF16 sobre 16.216 posiciones de texto en ingles y coreano.

Es relevante porque abre una alternativa de hardware no-CUDA para inferencia de modelos de 30B en local, con potencia medida entre 65 W y 184 W segun el numero de chips, y con metricas de throughput publicadas por el propio autor. El modelo soporta 12 idiomas y se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del base ibm-granite/granite-4.2-30b; no se detalla en la informacion disponible) |
| Parametros totales | 30B (segun el identificador del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` (atencion y MLP) con resto en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, empaquetado en carpeta `bfp4-packed/` con formato propietario tensix-bfp; desempaquetable a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento (GPTQ de bloque flotante, segun el tag `tensix-bfp-gptq`) del base `ibm-granite/granite-4.2-30b`. No se ha entrenado desde cero: se parte de los pesos originales y se aplica cuantizacion a 4 bits en formato block-floating-point `bfloat4_b` para atencion y MLP, dejando el resto en BF16. El objetivo tecnico es encajar los pesos en la memoria y el formato nativo de los NPUs Tensix de Tenstorrent, que operan mediante la pila `tt-metal`/`ttnn` y no con kernels CUDA.

La cuantizacion se evalua por divergencia KL media respecto a BF16: 0.09391 sobre 16.216 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia coreano), tanto en modo plano como con plantilla de chat. El empaquetado se realiza con `pack_tensix.py` y se valida con `verify_grid.py`, herramientas del propio autor bajo Apache 2.0. No se documenta en la informacion disponible si el base recibio RLHF o DPO, ni la composicion de su dataset de entrenamiento.

## Capacidades
- Generacion de texto en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Inferencia trazada con `ttnn` sobre chips Tensix, con soporte de data parallelism en 1, 2 y 4 chips (TP2/TP4 en `tensix-runner`).
- Modo de decodificacion con MTP (multi-token prediction) desactivable; las metricas publicadas se miden con MTP off.
- Compatibilidad con `oTensix` para servir el modelo como `granite4.2:30b` en Blackhole.
- Desempaquetado a BF16 para inspeccion o conversion a otros formatos.
- Capacidades de razonamiento, codigo y tool calling del base: no verificadas de forma independiente en esta cuantizacion; no disponible en la informacion proporcionada.

## Casos de uso
- Servicio de chat en local sobre TT-QuietBox 2: el modelo se sirve con `oTensix` en cuatro chips Blackhole y responde a peticiones de texto generico con un throughput sostenido medido de 14,09 tok/s y 183,7 W, lo que lo hace viable para asistentes internos sin GPU.
- Inferencia privada en entornos sin CUDA: instalaciones con NPUs Tenstorrent existentes (Wormhole o Blackhole) pueden ejecutar un modelo de 30B sin depender de NVIDIA, usando el runner y el formato nativo de bloque flotante.
- Despliegue multilingue europeo: al cubrir espanol, frances, aleman, italiano, portugues y neerlandes, encaja en flujos de atencion al cliente o resumen documental en esos idiomas con una sola instancia.
- Evaluacion comparativa de cuantizacion: la metrica de divergencia KL frente a BF16 (0.09391) permite a investigadores medir el coste de calidad de la cuantizacion a 4 bits en place.
- Pruebas de rendimiento y energia: las cifras publicadas (pp512 de 1.338 a 1.925 tok/s, consumo de 65 a 184 W, energia de 6,4 a 13,0 J/tok) sirven para dimensionar despliegues y comparar eficiencia energetica en 1, 2 y 4 chips.
- Pipeline de conversion y empaquetado: desarrolladores que adapten modelos Granite a Tensix pueden reutilizar `pack_tensix.py` y `verify_grid.py` como referencia para empaquetar y validar grid de cuantizacion.

## Benchmarks y rendimiento
El autor publica mediciones de throughput y potencia en Blackhole `p300c`, batch 1, decodificacion trazada y MTP desactivado, con `ttnn 0.83.0`. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1.338,00 | 10,20 | 9,80 | 10,17 | 65,2 | 6,410 |
| 2 | 1.905,20 | 13,38 | 12,73 | 13,31 | 103,4 | 7,772 |
| 4 | 1.924,94 | 14,16 | 13,44 | 14,09 | 183,7 | 13,030 |

## Requisitos de hardware
- NPUs Tenstorrent Tensix: chips Wormhole y Blackhole (probado en Blackhole `p300c`, TT-QuietBox 2).
- Tamano empaquetado: 17.658 GB en `bfp4-packed/`; el repo completo ocupa 17,7 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole; en 1 chip se alcanzan 10,17 tok/s sostenidos con 65,2 W y 6,410 J/tok.
- Requiere `tensix-runner` v0.2.0 o superior; TP4 utiliza `FABRIC_1D_RING`.
- No es ejecutable en GPU convencional (CUDA) sin desempaquetar y reconvertir los pesos a un formato estandar.
- Opciones de despliegue documentadas: `tensix-runner` y `oTensix`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks arriba (prefill pp512 entre 1.338 y 1.925 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix | 30B (cuantizado 4-bit) | No disponible | KL 0.09391 vs BF16; 10-14 tok/s en 1-4 chips Blackhole | Apache 2.0 | Hugging Face, requiere NPU Tensix |
| ibm-granite/granite-4.2-30b | 30B (BF16) | No disponible | Referencia BF16 del anterior | Apache 2.0 | Hugging Face, hardware GPU/CPU estandar |
| Otros modelos de 30B para NPU Tensix | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo funciona en hardware Tenstorrent Tensix: los pesos en `bfloat4_b` empaquetado no son directamente cargables en GPU CUDA ni en runners estandar como vLLM o llama.cpp.
- La cuantizacion a 4 bits introduce una divergencia medible (KL 0.09391) frente a BF16; no se han publicado evaluaciones de tarea (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto.
- Las metricas de rendimiento fueron medidas con MTP desactivado y batch 1; throughput en batch mayor no esta documentado.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc., y las marcas Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- No se detalla la longitud de contexto efectiva ni el comportamiento en contextos largos.
- Cobertura de idiomas limitada a los 12 declarados; el resto de idiomas no esta validado en la cuantizacion.
- Riesgo de alucinacion heredado del modelo base: no disponible como cifra, pero aplicable a cualquier modelo generativo de 30B.
- Aunque la licencia es Apache 2.0, el uso comercial en produccion debe verificar la cadena de licencias del base y las dependencias de `tt-metal`/`ttnn`.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/granite-4.2-30b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- oTensix: https://github.com/XylolabsInc/oTensix
- Empaquetado GPTQ de bloque flotante: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: BENCHMARKS.md dentro del repositorio
- Aviso de marcas: NOTICE dentro del repositorio
