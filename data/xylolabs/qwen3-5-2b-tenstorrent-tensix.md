# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix es una cuantizacion de Qwen/Qwen3.5-2B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitecturas Tensix, en concreto Blackhole). El modelo base es un modelo multimodal de tipo image-text-to-text de 2.000 millones de parametros y ventana de contexto de 32.768 tokens, que aqui se redistribuye en formato de tiles Tensix con cuantizacion de bloque en coma flotante (`bfloat4_b`) para las capas DeltaNet, de atencion y MLP.

La relevancia de esta ficha es de nicho pero muy concreta: permite ejecutar un modelo de 2B en hardware Tenstorrent con un consumo medido de 59,3 W en un solo chip y velocidades de decodificacion sostenida de 183,68 tok/s, con una perdida de calidad medida de 0,0577 de KL medio frente a BF16. No es un modelo nuevo, sino un artefacto de despliegue: quien busque pesos para GPU convencional debe usar el modelo base; quien tenga un TT-QuietBox 2 o un Blackhole p300c encontrara aqui una via de ejecucion lista con `tensix-runner`.

El repositorio ocupa 2,6 GB y se publica bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.5 con capas DeltaNet, atencion y MLP; empaquetado en tiles Tensix con cuantizacion de bloque `bfloat4_b` |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card no declara contexto; el benchmark de decodificacion usa d=4096) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point) en DeltaNet, atencion y MLP; tensores restantes en BF16/FP32 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en tiles Tensix (`bfp4-packed/`), desplegable con `tensix-runner` v0.2.0 o superior |

Datos adicionales del repositorio: tamano 2.6 GB, pipeline `image-text-to-text`, 17 descargas, 0 likes, creado el 2026-11-17 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-2B emplea una arquitectura hibrida que combina capas DeltaNet (familia de atencion lineal) con capas de atencion y MLP. Esta ficha no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO): esa informacion no esta disponible en la model card proporcionada y debe consultarse en la ficha de Qwen/Qwen3.5-2B.

Lo que si documenta el autor es el procedimiento de cuantizacion: los pesos se cuantizan a tiles `bfloat4_b` de Tenstorrent Tensix y se empaquetan en `bfp4-packed/`. La perdida de calidad se reporta como KL medio de 0,0577 frente a BF16. El proceso de cuantizacion se implementa en el repositorio `tensix-bfp-gptq`, que permite desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack`. Para validar la fidelidad numerica se reporta PCC de al menos 0,999892 en las capas 0, 12 y 23, y coincidencia exacta de la decodificacion greedy con Transformers en 32 de 32 tokens tanto en 1 chip como en 2 y 4 chips.

## Capacidades

- Generacion de texto multimodal (pipeline `image-text-to-text`): el modelo base acepta imagenes y texto como entrada.
- Razonamiento y generacion de texto en ingles y coreano.
- Ejecucion en hardware Tenstorrent mediante `tensix-runner` (v0.2.0 o superior) o mediante `tensix-bfp-gptq` para desempaquetado a BF16.
- Escalado multi-chip: soporte probado en configuraciones de 1, 2 y 4 chips.
- Decodificacion greedy verificada como equivalente a Transformers en los tests del autor.
- Soporte de tool calling, function calling, modo agente o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Tenstorrent Blackhole: desplegar el modelo en un p300c o un TT-QuietBox 2 para atencion conversacional o generacion de texto, con 183,68 tok/s de decodificacion sostenida en un chip y 59,3 W de consumo, lo que se traduce en 0,323 J/token.
- Servidores de bajo consumo energetico: con 4 chips se alcanzan 276,49 tok/s sostenidos a 187,2 W, util en despliegues donde el limite es termico o de consumo y no de latencia.
- Prototipado y evaluacion de la pila Tenstorrent: la coincidencia exacta de la decodificacion greedy con Transformers en 32/32 tokens convierte al modelo en una referencia para validar kernels `tt-metal` y `ttnn`.
- Investigacion sobre cuantizacion de bloque: la combinacion de `bfloat4_b` con KL medio de 0,0577 frente a BF16 permite estudiar el impacto de la cuantizacion a 4 bits en modelos hibridos DeltaNet.
- Aplicaciones multilingues en ingles y coreano: enrutamiento de peticiones por idioma con el modelo servido en tensix-runner, apropiado porque la model card declara explicitamente ambos idiomas.
- Pipelines de agente o automatizacion encadenada: el autor documenta un flujo para delegar la ejecucion a un agente de programacion con un prompt fijo y las instrucciones de `Slowstart for humans`, util para reproducir entornos de forma programatica.
- Desempaquetado a BF16 para depuracion: con `python -m tensix_bfp.packed unpack` se obtienen pesos BF16 y se puede comparar numerica y funcionalmente la version cuantizada con la original.

## Benchmarks y rendimiento

Mediciones del autor en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0, tensix-runner source 2026-12-15 a 2026-12-18, `--kernels` source 2026-12-14 a 2026-12-17):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 5.417,97 | 158,64 | 159,07 | 183,68 | 59,3 | 0,323 |
| 2 | 7.868,39 | 186,36 | 182,89 | 208,11 | 105,1 | 0,505 |
| 4 | 6.923,02 | 243,90 | 235,61 | 276,49 | 187,2 | 0,677 |

Calidad respecto a BF16: KL medio de 0,0577 para `bfp4-packed/`. PCC de al menos 0,999892 en las capas 0, 12 y 23, y coincidencia greedy con Transformers en 32/32 tokens.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con nucleos Tensix, validado en Blackhole p300c y en TT-QuietBox 2 (configuraciones de 1, 2 y 4 chips).
- VRAM: no aplica en el sentido convencional; el repo empaquetado ocupa 2,6 GB y se carga en memoria del dispositivo Tenstorrent. No se documenta el consumo de memoria por chip.
- GPU: las cuantizaciones `bfloat4_b` en tiles Tensix no son ejecutables en GPU convencionales (A100, H100, RTX 4090) sin desempaquetar a BF16 con `tensix-bfp-gptq` y cargar entonces el modelo base Qwen3.5-2B con un runtime estandar. No se proporcionan cifras de VRAM para ese caso.
- Despliegue: `tensix-runner` v0.2.0 o superior (comando `tensix-runner run <ruta>/bfp4-packed "<prompt>"`), con descarga via `hf download --include "bfp4-packed/*"`. vLLM, llama.cpp, Ollama y TGI no se mencionan como compatibles en la informacion disponible.
- Latencia y throughput: los valores de la tabla anterior (por ejemplo, 183,68 tok/s sostenidos y 0,323 J/token con 1 chip; 276,49 tok/s y 0,677 J/token con 4 chips).
- Software: ttnn 0.83.0 y las versiones de `tensix-runner` y kernels indicadas por el autor como fechas de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | 2B | no disponible | Tenstorrent Tensix (Blackhole) | Apache 2.0 | Hugging Face, 17 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | GPU y CPU convencionales | Apache 2.0 | Hugging Face (referencia del autor) |
| Otras cuantizaciones de 2B para GPU (GGUF, AWQ, GPTQ) | ~2B | no disponible | GPU consumer y servidor | depende del autor | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: KL medio de 0,0577 frente a BF16; la cuantizacion `bfloat4_b` afecta a DeltaNet, atencion y MLP, no a todos los tensores.
- Dependencia de hardware: los tiles Tensix no son portables a GPU o CPU sin desempaquetar a BF16; el rendimiento medido es exclusivo de Tenstorrent Blackhole.
- Idiomas limitados: solo ingles y coreano declarados; no hay soporte documentado de castellano.
- Multimodalidad declarada pero no verificada en la model card: el pipeline es `image-text-to-text`, pero la documentacion no describe pruebas con imagenes.
- Contexto y datos de entrenamiento no documentados en esta ficha; deben consultarse en la ficha del modelo base Qwen/Qwen3.5-2B.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de sesgos para esta cuantizacion; aplican los riesgos generales de un modelo de 2B.
- Licencia: Apache 2.0 permite uso comercial, pero debe citarse Qwen/Qwen3.5-2B y revisar el fichero `NOTICE` con los cambios respecto al modelo base.
- Advertencia de marcas: proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Madurez: 17 descargas y 0 likes; las cifras de rendimiento corresponden a compilaciones concretas de `tensix-runner` y kernels fechadas en diciembre de 2026, por lo que pueden variar con otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-tenstorrent-tensix/
- Benchmark detallado: BENCHMARKS.md en la raiz del repositorio de Hugging Face
