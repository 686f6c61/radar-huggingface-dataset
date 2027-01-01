# Xylolabs/clef-Tensix-BFP4-MLP

## Resumen

clef-Tensix-BFP4-MLP es una version cuantizada del modelo Cloudflare/clef, empaquetada en formato de tiles Tensix y orientada a la ejecucion en aceleradores NPU de Tenstorrent (familias Wormhole y Blackhole). El desarrollo corre a cargo de Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se publica como modelo de clasificacion de texto (decision-model) con pesos pre-empaquetados en el directorio `bfp4-packed/`.

El modelo aplica cuantizacion en bloque (block-floating-point): las capas MLP usan `bfloat4_b`, las capas de atencion y DeltaNet usan `bfloat8_b`, y el resto de pesos permanece en `bf16`. El resultado ocupa 23,37 GB en formato empaquetado y mantiene una divergencia media de 0,00939 KL frente a la referencia en BF16, evaluada sobre 44 registros y 55 preguntas con longitudes de entre 152 y 16.384 tokens.

Su relevancia actual radica en que demuestra un pipeline completo de cuantizacion y despliegue para hardware Tensix: kernels propios, runner y utilidades de desempaquetado a BF16, con metricas de rendimiento y consumo energetico publicadas sobre Blackhole p300c. El modelo base se identifica internamente con el alias `clef:27b` en el ecosistema oTensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (según la model card: MLP, attention y DeltaNet) |
| Parametros totales | No disponible de forma verificada; el alias interno de oTensix es `clef:27b` |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como especificacion; se han evaluado secuencias de hasta 16.384 tokens |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (MLP), `bfloat8_b` (attention y DeltaNet), `bf16` (resto); desempernado a BF16 con `tensix-bfp-gptq` |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); safetensors como formato de repositorio; desempaquetado a BF16 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es del tipo transformer con atencion estandar combinada con capas DeltaNet, un mecanismo de attention lineal recurrente. La cuantizacion se aplica de forma selectiva por bloques: las proyecciones MLP se reducen a `bfloat4_b`, mientras que las capas mas sensibles —atencion y DeltaNet— se mantienen en `bfloat8_b`, con el resto de pesos en `bf16`. Esta asignacion por tipo de capa es consistente con el objetivo de preservar la fidelidad numerica de las rutas de atencion y de memoria recurrente a coste de mayor tasa de compresion en la MLP.

Los datos de entrenamiento, el volumen de tokens, la composicion del dataset y si hubo fases de RLHF o DPO no se detallan en la informacion disponible. La model card informa de una verificacion de calidad frente a BF16: la divergencia KL media entre distribuciones de opciones permitidas sobre 44 registros y 55 preguntas es de 0,00939, y la decodificacion greedy de 32 pasos coincide con la implementacion en transformers (32/32) con un PCC por capa igual o superior a 0,999992 en configuraciones de uno, dos y cuatro chips.

## Capacidades

- Clasificacion de texto y modelos de decision: el pipeline declarado es `text-classification`, con seleccion entre opciones permitidas.
- Generacion autoregresiva: la propia model card demuestra decodificacion greedy de 32 tokens y prefill de secuencias largas.
- Procesamiento de contexto largo: se han evaluado entradas de hasta 16.384 tokens.
- Multilingue limitado: ingles y coreano.
- Ejecucion nativa en Tenstorrent Tensix mediante los kernels de `tensix-kernels` y el runner `tensix-runner`.
- Trazado y depuracion: el runner admite la opcion `--trace` para inspeccion de la ejecucion.
- Desempaquetado a BF16 para inspeccion o ejecucion en otros entornos con `tensix_bfp.packed unpack`.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Clasificacion de texto en servidores con NPU Tenstorrent: el modelo se distribuye listo para ejecutarse en Wormhole y Blackhole con pesos pre-empaquetados en tiles Tensix, sin necesidad de recompilar la cuantizacion; adecuado para tareas donde no se quiere hardware NVIDIA.
- Filtrado de decisiones sobre opciones permitidas: el formato de evaluacion (distribuciones sobre opciones permitidas, con divergencia KL media de 0,00939 frente a BF16) encaja en tareas de seleccion como enrutamiento, moderacion o extraccion de etiquetas.
- Despliegue de bajo consumo energetico: en Blackhole p300c con un chip a 180 W de limite de placa se miden 4,116 J/token en decodificacion, lo que permite estimar coste energetico para workloads por lotes pequenos.
- Servicio multiusuario con escalado horizontal: con cuatro Blackhole se alcanzan 2.094,75 tok/s en prefill pp512 y 45,60 tok/s en decodificacion tg128, util para atencion por lotes con baja latencia agregada.
- Evaluacion de precisión numerica: el modelo sirve como caso de referencia para validar pipelines de cuantizacion block-floating-point y comparar su fidelidad frente a BF16 mediante KL y PCC por capa.
- Integracion en prototipos de investigación sobre hardware Tensix: `tensix-runner` con soporte de trazado y kernels abiertos permite medir y depurar el comportamiento del modelo en el propio sustrato de ejecucion.
- Empaquetado y portabilidad: el flujo de desempaquetado a BF16 permite inspeccionar los pesos y comparar la ejecucion Tensix con transformers antes de fijar una version en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas publicadas son de fidelidad numerica y de rendimiento de inferencia en hardware Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

Metricas de fidelidad frente a BF16: divergencia KL media de 0,00939 sobre 44 registros (55 preguntas, de 152 a 16.384 tokens); coincidencia greedy 32/32 con transformers; PCC por capa igual o superior a 0,999992 en configuraciones de uno, dos y cuatro chips. La versión de referencia es TT-NN 0.83.0 con `tensix-runner` de 2026-12-15 (1 chip) y 2026-12-17 (2 y 4 chips) y `tensix-kernels` de 2026-12-14.

## Requisitos de hardware

- VRAM o memoria de dispositivo estimada: el paquete cuantizado ocupa 23,37 GB en disco en formato `bfp4-packed/`. No se conoce el requisito de memoria en dispositivo mas alla de los datos de ejecucion en Blackhole publicados.
- Hardware objetivo: NPU Tenstorrent de las familias Wormhole y Blackhole; las pruebas publicadas usan Blackhole p300c en configuraciones de uno, dos y cuatro chips (TT-QuietBox 2).
- Compatibilidad con GPU consumer: no disponible; el modelo esta empaquetado para Tensix y no se han publicado resultados en GPU.
- Opciones de despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`) con kernels `XylolabsInc/tensix-kernels` (etiqueta v0.4.0); el modelo tambien se distribuye en segun la libreria declarada `transformers`, materializado como `text-classification`. Para ejecucion fuera de Tensix hay que desempaquetar a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: ver la tabla de benchmarks; a titulo de referencia, con un solo chip se obtienen 18,39 tok/s en decodificacion tg128 y 972,41 tok/s en prefill pp512, con una escalada favorable de prefill al aumentar chips (2.094,75 tok/s con cuatro).
- Primer arranque: la primera ejecucion compila los kernels y es sensiblemente mas lenta.
- Consumo: 77,6 W con un chip y 271,3 W con cuatro chips bajo el limite de placa de 180 W indicado.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. La unica referencia interna es el modelo base sin cuantizar:

| Modelo | Formato | Tamano en disco | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-Tensix-BFP4-MLP (`bfp4-packed/`) | Tiles Tensix, `bfloat4_b`/`bfloat8_b`/`bf16` | 23,37 GB | KL media 0,00939 | Apache 2.0 | Hugging Face (19 descargas) |
| Cloudflare/clef (base) | No disponible | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de clef para Tensix | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan evaluaciones de sesgo ni de toxicidad en la informacion disponible.
- Riesgo de alucinacion: el modelo se presenta como clasificador / decision-model; no hay datos publicados sobre tasas de error en producción.
- Idiomas: solo se declaran ingles y coreano, por lo que el rendimiento en castellano u otros idiomas no esta respaldado.
- Longitud de contexto: no se especifica un maximo oficial; la evaluacion publicada llega a 16.384 tokens, por lo que conviene asumir ese rango como limite practico verificado.
- Dependencia de hardware especifico: los pesos estan empaquetados en tiles Tensix y requieren `tensix-runner` y `tensix-kernels`; fuera de ese entorno es necesario desempaquetar a BF16, con el consiguiente aumento de tamano.
- Licencia: Apache 2.0 permite uso comercial, siempre que se conserven los avisos de licencia; las modificaciones estan registradas en el archivo `NOTICE` y los scripts auxiliares bajo `CODE_LICENSE`.
- Advertencia de marca: proyecto comunitario independiente, sin afiliacion, patrocinio ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Puerta de arranque: la primera ejecucion compila kernels y puede tardar mucho mas que las posteriores; ademas, las metricas de rendimiento publicadas corresponden a versiones concretas de software (TT-NN 0.83.0, runner y kernels de diciembre de 2026) y pueden variar con otras versiones.
- El contexto de hardware de las cifras de rendimiento es restrictivo: batch 1, decodificacion sin MTP y limite de placa de 180 W; extrapolar a otros regímenes de carga no esta respaldado por datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de empaquetado y desempaquetado BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Integracion oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados: https://huggingface.co/Xylolabs/clef-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
