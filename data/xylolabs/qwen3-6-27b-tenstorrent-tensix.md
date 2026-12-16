# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix es una version cuantizada del modelo multimodal Qwen/Qwen3.6-27B, empaquetada por Xylolabs en formato de tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo base tiene 27.000 millones de parametros y una arquitectura hibrida que combina atencion con DeltaNet, y mantiene su naturaleza multimodal de tipo image-text-to-text. Esta ficha cubre exclusivamente la variante cuantizada para hardware Tensix.

La relevancia de este modelo reside en que permite ejecutar un modelo de 27B en NPUs de Tenstorrent con formatos de punto flotante en bloque (BFP4 y BFP8), reduciendo el peso empaquetado a 20,6 GB y 32,8 GB respectivamente, con una degradacion medida en KL muy baja frente a BF16 (0,03097 para BFP4 y 0,00081 para BFP8). El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con DeltaNet (segun el modelo base Qwen3.6-27B) |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion, DeltaNet y MLP; resto BF16), BFP8 (`bfloat8_b` en atencion, DeltaNet y MLP; resto BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.6-27B, que integra capas de atencion y DeltaNet junto con bloques MLP. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento con formato block-floating-point (BFP) orientada a las unidades Tensix, empaquetando los pesos en tiles nativos para las NPUs Wormhole y Blackhole. Las capas de atencion, DeltaNet y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, mientras que el resto de componentes permanecen en BF16.

La fidelidad de la cuantizacion se evalua con divergencia KL frente a BF16 sobre 16.240 posiciones procedentes de WikiText-2 test y Wikipedia en coreano, tanto en modo plano como con plantilla de chat. Los valores reportados son 0,03097 para BFP4 y 0,00081 para BFP8. El proyecto incluye herramientas para desempaquetar los pesos a BF16 mediante `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base Qwen3.6-27B).
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`); la ejecucion con imagen (`--image`) esta soportada en Blackhole con `tensix-runner` `75a66da` o superior.
- Inferencia en decodificacion autoregresiva con coincidencia greedy frente a transformers (31+1/32 en 1 chip y TP2, 32/32 en TP4; PCC por capa >= 0,999976).
- Soporte de precision mixta BFP4/BFP8 con un unico formato por carpeta.
- Soporte de paralelismo tensor (TP2 y TP4) en Blackhole.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia de un modelo de 27B en NPUs Tenstorrent: el paquete BFP4 (20,6 GB) permite ejecutar el modelo en un unico chip Blackhole p300c con 21,10 tok/s en decode tg128, util para despliegues en borde o laboratorio sin GPU.
- Despliegue escalado con paralelismo tensor: con TP4 en Blackhole se alcanzan 45,28 tok/s en decode tg128 y 49,86 tok/s sostenidos, adecuado para servir varios usuarios concurrentes en un TT-QuietBox 2.
- Evaluacion de eficiencia energetica: el modelo reporta 3,561 J/tok en 1 chip y 78 W de consumo, lo que permite estudios comparativos de coste por token frente a GPU.
- Procesamiento de imagenes y texto en Blackhole: la ejecucion con `--image` habilita tareas de descripcion de imagenes o VQA sobre hardware Tensix.
- Investigacion en cuantizacion BFP: las dos carpetas (BFP4 y BFP8) y las metricas KL publicadas sirven para validar tecnicas de cuantizacion en bloque frente a BF16.
- Integracion en pipelines de investigacion con `tensix-runner` y `tensix-kernels`: permite reproducir resultados de referencia (greedy-32, PCC por capa) en entornos controlados.
- Pruebas de portabilidad de pesos: el desempaquetado a BF16 mediante `tensix-bfp-gptq` facilita validar el modelo en otras plataformas antes de desplegarlo en NPU.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.005,91 | 21,10 | 20,71 | 21,91 | 78,0 | 3,561 |
| `bfp4-packed/` | 2 (TP2) | 1.166,74 | 31,32 | 30,68 | 33,15 | 143,0 | 4,314 |
| `bfp4-packed/` | 4 (TP4) | 1.221,09 | 45,28 | 43,72 | 49,86 | 262,1 | 5,257 |

Fidelidad de cuantizacion (KL frente a BF16 sobre 16.240 posiciones):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| BFP4 | Atencion, DeltaNet y MLP `bfloat4_b`; resto BF16 | 20,606 | 0,03097 |
| BFP8 | Atencion, DeltaNet y MLP `bfloat8_b`; resto BF16 | 32,770 | 0,00081 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); no esta pensado para GPU.
- Memoria: 20,606 GB empaquetados para BFP4 y 32,770 GB para BFP8; el repo completo ocupa 46,5 GB.
- Configuracion minima verificada: 1 chip Blackhole p300c (limite de placa 180 W).
- Escalado: TP2 y TP4 sobre TT-QuietBox 2; el rendimiento de decode escala de 21,10 a 45,28 tok/s (tg128).
- Software: `tensix-runner` (`ce67aea` para los datos de rendimiento; `75a66da` o superior para imagen), `tensix-kernels` (`02d7470`) y TT-NN 0.83.0.
- Consumo y energia: 78 W y 3,561 J/tok en 1 chip; 143 W y 4,314 J/tok en TP2; 262,1 W y 5,257 J/tok en TP4.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix (BFP4/BFP8) | 27B | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Hugging Face, 86 descargas |
| Qwen/Qwen3.6-27B (base, BF16) | 27B | no disponible | Apache 2.0 | GPU/CPU generico | Hugging Face |
| Otras cuantizaciones del mismo base | 27B | no disponible | Apache 2.0 | GPU/CPU | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la variante cuantizada; no se dispone de datos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta empaquetado exclusivamente para NPUs Tensix; no es ejecutable directamente en GPU sin desempaquetar a BF16.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03097 frente a BF16, mayor que la de BFP8 (0,00081); para tareas sensibles a precision conviene usar BFP8.
- La coincidencia greedy con transformers no es total en todos los casos: 31+1/32 en 1 chip y TP2, 32/32 en TP4.
- Los datos de rendimiento corresponden a batch 1 y decode trazado sin MTP; el throughput con lotes mayores no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el archivo `NOTICE`.
- Proyecto comunitario independiente: no cuenta con afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El soporte de imagen requiere versiones concretas de `tensix-runner` (`75a66da` o superior) y solo se documenta en Blackhole.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: ./BENCHMARKS.md (dentro del repositorio de Hugging Face)
