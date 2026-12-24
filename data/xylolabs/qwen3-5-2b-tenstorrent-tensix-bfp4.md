# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4

## Resumen
Qwen3.5-2B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen3.5-2B (base de Qwen) realizada por Xylolabs para el acelerador Tenstorrent Tensix. El reparto convierte las capas DeltaNet, de atencion y los MLP a bloques de coma flotante `bfloat4_b` empaquetados en tiles de Tensix (`bfp4-packed/`), manteniendo el resto de tensores en BF16/FP32. El problema que resuelve es habilitar la inferencia del modelo base sobre hardware de Tenstorrent (por ejemplo, la placa Blackhole `p300c` o TT-QuietBox 2) con un coste de memoria reducido y sin salir del ecosistema `tt-metal`/`ttnn`.

Con 2,6 GB empaquetados y una divergencia media KL frente a BF16 de 0,0577, la cuantizacion preserva una fidelidad alta: las capas 0, 12 y 23 alcanzan un PCC >= 0,999892 y la decodificacion greedy coincide con Transformers en 32/32 tokens sobre 1, 2 y 4 chips. Es relevante ahora porque es una de las pocas implementaciones publicadas que llevan un modelo vision-lenguaje de 2B al formato nativo de Tensix, con metricas de rendimiento y energia medidas en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen3.5-2B (DeltaNet + atencion + MLP), no disponible mas detalle |
| Parametros totales | No disponible (recuento de parametros sin verificar) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (4 bits) en DeltaNet, atencion y MLP; resto en BF16/FP32 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 (heredada del modelo base Qwen/Qwen3.5-2B) |
| Formato de pesos | Safetensors empaquetados como tiles de Tensix (`bfp4-packed/`); desembalables a BF16 |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen3.5-2B, un modelo multimodal de la familia Qwen3.5 con pipeline `image-text-to-text` y estructura compuesta por capas DeltaNet, atencion y MLP. No se dispone del numero exacto de parametros, tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO; todo ello figura como no disponible en la documentacion proporcionada.

La innovacion de esta ficha concreta es la cuantizacion a bloques de coma flotante `bfloat4_b` empaquetados en tiles de Tensix. El autor reporta una divergencia media KL de 0,0577 frente a BF16 para el directorio `bfp4-packed/` (2,600 GB empaquetados). La decodificacion greedy del modelo cuantizado coincide con Transformers en 32 de 32 tokens sobre configuraciones de 1, 2 y 4 chips, y tres capas muestreadas (0, 12 y 23) superan un PCC de 0,999892.

## Capacidades
- Generacion de texto y razonamiento en ingles y coreano.
- Pipeline multimodal `image-text-to-text`: procesamiento de imagenes combinado con texto (segun el `pipeline_tag` declarado).
- Inferencia optimizada para hardware Tenstorrent Tensix mediante `tt-metal` y `ttnn`.
- Empaquetado y desembalaje de tiles BFP4 a BF16 mediante la herramienta `tensix_bfp.packed unpack`.
- Soporte de decodificacion trazada (traced decode) en `tensix-runner`.
- No se documenta soporte de tool calling, agentes, thinking mode ni audio en la informacion disponible.

## Casos de uso
- Inferencia sobre aceleradores Tenstorrent: desplegar un modelo multimodal de 2B en Blackhole `p300c` o TT-QuietBox 2, con 158-276 tok/s de decodificacion segun numero de chips y 0,323-0,677 J/tok de energia.
- Servicios edge de bajo consumo: el perfil de 59,3 W y 1 chip con 183,68 tok/s de decodificacion sostenida lo hace idoneo para entornos con limites estrictos de potencia.
- Investigacion en cuantizacion de bloques: usar `BENCHMARKS.md` y el script de desembalaje para reproducir el estudio KL frente a BF16 en nuevas capas o configuraciones.
- Procesamiento de documentos con imagenes: al ser `image-text-to-text`, se puede emplear para describir capturas, diagramas o escaneos en ingles y coreano, siempre que la zona horaria de despliegue disponga de driver `tt-metal`.
- Evaluacion comparativa de backends: medir throughput y energia de `tensix-runner` frente a vLLM o llama.cpp en el mismo modelo base como ejercicio de seleccion de infraestructura.
- Prototipos academicos de cuantizacion de 4 bits: estudiar el impacto de `bfloat4_b` en tareas aritmeticas y de comprension, dado que las capas de atencion y MLP se cuantizan mientras las proyecciones criticas permanecen en BF16.
- Prediccion en tiempo real de baja latencia: con `pp512` de 5.417,97 tok/s en un chip, el prefill de prompts largos en preprocesado de texto o vision resulta viable en hardware de un unico die.

## Benchmarks y rendimiento
El autor publica mediciones en Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, trazado de decodificacion, MTP desactivado, `ttnn 0.83.0`):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 5.417,97 | 158,64 | 159,07 | 183,68 | 59,3 | 0,323 |
| 2 | 7.868,39 | 186,36 | 182,89 | 208,11 | 105,1 | 0,505 |
| 4 | 6.923,02 | 243,90 | 235,61 | 276,49 | 187,2 | 0,677 |

Metricas de fidelidad:

- Divergencia media KL frente a BF16: 0,0577.
- PCC capas 0, 12 y 23: >= 0,999892.
- Coincidencia greedy frente a Transformers: 32/32 tokens en 1, 2 y 4 chips.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria del acelerador: 2,6 GB empaquetados para `bfp4-packed/`; el desembalaje a BF16 requiere aproximadamente el doble de huella segun la documentacion de la herramienta `tensix_bfp.packed unpack`.
- GPU o aceleradores recomendados: Tenstorrent Blackhole `p300c` y TT-QuietBox 2 (probados por el autor). No se indica validacion en GPU convencionales.
- Compatibilidad consumer: no hay datos de prueba en GPUs de consumo (RTX 4090, etc.) en la informacion proporcionada.
- Opciones de despliegue: `tensix-runner` v0.2.0 o posterior; empaquetado/desempaquetado con `tensix-bfp-gptq`. No se documenta despliegue en vLLM, llama.cpp u Ollama.
- Throughput y latencia estimados: 5.417,97 tok/s de prefill y 158,64-276,49 tok/s de decode segun numero de chips; 0,323-0,677 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4 | No disponible (base 2B) | No disponible | 183,68 tok/s sostenido en 1 chip; 0,323 J/tok | Apache 2.0 | Hugging Face, 18 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | No reportado en la informacion disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones BFP4 en Tenstorrent Tensix | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han localizado en la informacion proporcionada alternativas directas comparables de cuantizacion `bfloat4_b` para Tensix u otros modelos 2B de la misma serie evaluados en el mismo hardware.

## Limitaciones y advertencias
- La cuantizacion a 4 bits introduce una divergencia frente a BF16 con KL media 0,0577; no se han publicado evaluaciones exhaustivas de calidad por tarea.
- Solo se han validado tres capas (0, 12 y 23) y 32 tokens greedy; las demas capas y secuencias largas no se han publicado como verificadas.
- La model card original no documenta soporte de tool calling, agentes, thinking mode ni vision en detalle; el campo `pipeline_tag` indica `image-text-to-text`, pero no se aportan ejemplos.
- Idiomas oficialmente soportados: ingles y coreano. No hay garantia para castellano.
- Dependencia fuerte del hardware y del stack de Tenstorrent: el formato de tiles no es portable directamente a GPU, y el desembalaje a BF16 anula el ahorro de memoria.
- La licencia Apache 2.0 del modelo base cubre este reparto, pero el autor declara no estar afiliado a Tenstorrent Inc. y recomienda citar a Qwen; revisar `NOTICE` para atribuciones adicionales.
- El proyecto se declara independiente y no auspiciado por Tenstorrent; las versiones de `ttnn` y `tensix-runner` probadas son fruto de fechas concretas (diciembre de 2026), lo que puede afectar a la reproducibilidad futura.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); cualquier comparacion de calidad debe validarse en el caso de uso.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-2b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
