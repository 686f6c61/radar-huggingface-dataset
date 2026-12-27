# Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP

## Resumen

clef-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada de Cloudflare/clef, un modelo de decision y clasificacion de texto, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc. El modelo base pertenece a Cloudflare y esta etiquetado para clasificacion de texto con soporte de ingles y coreano.

La ficha se centra en la variante BFP4, que aplica block floating point de 4 bits a las capas MLP y de 8 bits a atencion y DeltaNet, manteniendo el resto en bf16. El repositorio ocupa 23,4 GB en formato empaquetado y se distribuye como tiles Tensix listos para ejecutarse con el runtime tensix-runner.

Su relevancia inmediata es baja en terminos de adopcion (28 descargas, 0 likes a 25 de diciembre de 2026), pero resulta ilustrativa como caso practico de cuantizacion de precision mixta orientada a aceleradores no-GPU, con metricas de degradacion (KL medio de 0,00939 respecto a BF16) y mediciones de rendimiento y consumo energetico sobre Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulos MLP, atencion y DeltaNet segun la model card; no se detalla mas |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; las pruebas de KL cubren hasta 16.384 tokens |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion y DeltaNet en bfloat8_b; resto en bf16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; se pueden desempaquetar a BF16 |
| Modelo base | Cloudflare/clef |
| Pipeline | text-classification |
| Requiere codigo propio | Si (custom-code) |

## Arquitectura y entrenamiento

La model card indica que el modelo base Cloudflare/clef combina capas MLP con atencion y DeltaNet, un mecanismo de atencion lineal, aunque no aporta detalles sobre el numero de capas, dimensiones o funcion de salida. Se trata de un modelo de decision y clasificacion de texto, no de un modelo generativo generalista.

El proceso de cuantizacion lo realiza Xylolabs con su herramienta tensix-bfp-gptq, que aplica block floating point: bfloat4_b en las capas MLP, bfloat8_b en atencion y DeltaNet y bf16 en el resto. Los pesos se empaquetan como tiles nativos de Tensix para ejecutarse via tt-metal y TT-NN. no disponible informacion sobre datos de entrenamiento, composicion del dataset o uso de RLHF/DPO; el modelo no se entrena aqui, solo se cuantiza y empaqueta.

## Capacidades

- Clasificacion de texto y toma de decisiones sobre opciones multiples, segun el pipeline text-classification y la referencia a "decision-model".
- Evaluacion de opciones permitidas con distribuciones comparables al modelo BF16 (KL medio de 0,00939 en 152 a 16.384 tokens).
- Procesamiento en idiomas ingles y coreano.
- Inferencia en NPU Tenstorrent Tensix (Wormhole y Blackhole) con el runtime tensix-runner.
- Soporte de prefill y decodificacion trazada (decode plano, sin MTP).
- Compatibilidad con multi-chip (1, 2 y 4 chips) para escalar throughput.
- No disponible informacion sobre tool calling, agentes, vision, audio o thinking mode.

## Casos de uso

- Clasificacion de documentos en pipelines de atencion al cliente: el modelo puede asignar categorias a tickets o correos en ingles y coreano, aprovechando la ventana de hasta 16.384 tokens observada en las pruebas de cuantizacion para clasificar hilos largos.
- Enrutado de consultas en arquitecturas RAG: usar el modelo como decision-model para seleccionar que recuperador o rama de un sistema RAG debe atender una consulta, ya que su salida es una distribucion sobre opciones permitidas.
- Moderacion de contenido basica en despliegues en el borde: la variante BFP4 cabe en una NPU Blackhole con 77,6 W de consumo a 18,39 tok/s, lo que permite clasificar flujos de texto en dispositivos con restriccion energetica.
- Evaluacion offline en hardware no-GPU: equipos que operan clusters Tenstorrent pueden ejecutar este modelo para validar su cadena de cuantizacion y despliegue sin depender de CUDA.
- Clasificacion de resenas o feedback en coreano: el soporte dual en ingles y coreano permite analizar comentarios de usuarios en mercados de ambos idiomas con el mismo modelo.
- Investigacion en cuantizacion: el repositorio incluye scripts de desempaquetado a BF16 y metricas KL, por lo que sirve como referencia reproducible para estudiar precision mixta con block floating point.
- Prototipado de inferencia multi-chip: con 4 Blackhole se alcanzan 45,60 tok/s de decodificacion, util para demostrar escalado casi lineal en demostraciones de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card aporta una metrica de fidelidad de cuantizacion y metricas de sistema:

| Metrica | Valor |
|---|---|
| Similitud media KL a BF16 | 0,00939 |
| Cobertura de la prueba KL | 44 registros, 55 preguntas, 152 a 16.384 tokens |
| Concordancia greedy-32 con transformers | 32/32 |
| PCC por capa | >= 0,999992 |

Rendimiento en Tenstorrent Blackhole (p300c, limite de placa 180 W, batch 1, decode trazado sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

## Requisitos de hardware

- VRAM: no aplica directamente porque el modelo se ejecuta en NPU Tensix, no en GPU; no se dispone de estimacion de memoria en VRAM.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole. Las mediciones se hicieron en Blackhole p300c con limite de 180 W por placa y en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- No cabe en GPU de consumo de forma nativa: los pesos estan empaquetados como tiles Tensix y requieren el runtime tensix-runner y los kernels tensix-kernels (TT-NN 0.83.0). Existe una ruta de desempaquetado a BF16 con tensix-bfp-gptq, pero no se documentan requisitos de GPU para esa ruta.
- Despliegue: tensix-runner con kernels tensix-kernels; descarga via `hf download Xylolabs/clef-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Latencia y throughput: ver tabla de Blackhole; la decodificacion se mantiene estable entre d128 y d4096 (18,39 frente a 18,03 tok/s en un chip).
- Consumo: entre 4,116 y 5,602 J/tok segun numero de chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP | No disponible | No disponible (probado a 16.384 tokens) | safetensors empaquetados para Tensix | Tenstorrent Wormhole/Blackhole | Apache 2.0 | Cuantizacion BFP4/BFP8 mixta |
| Cloudflare/clef | No disponible | No disponible | no disponible | GPU/CPU generico | Apache 2.0 | Modelo base en BF16, referencia de calidad |
| Xylolabs/clef-Tenstorrent-Tensix | No disponible | No disponible | safetensors para Tensix | Tenstorrent | Apache 2.0 | Referenciado en la model card sin folder BFP4 detallado |

No se dispone de datos suficientes para comparar con modelos comparables de terceros en la misma categoria o tamano.

## Limitaciones y advertencias

- Modelo de clasificacion y decision, no un asistente generativo; la salida esperada es una distribucion sobre opciones, no texto libre.
- Solo cubre ingles y coreano; no se documenta soporte de castellano.
- No se especifican parametros totales ni longitud de contexto oficial; las pruebas de KL llegan a 16.384 tokens, pero eso no garantiza que la ventana soportada sea esa.
- La cuantizacion BFP4 introduce una degradacion medible: KL medio de 0,00939 frente a BF16 en la muestra evaluada, no en todos los dominios posibles.
- Requiere codigo propio (custom-code) y kernels externos (tensix-kernels); no funciona directamente con transformers aunque se declare la libreria.
- Las mediciones de rendimiento dependen de versiones concretas de tensix-runner (snapshots de 15 y 17 de diciembre de 2026) y de TT-NN 0.83.0; la reproducibilidad en otras versiones no esta garantizada.
- El proyecto es comunitario y no esta respaldado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- Adopcion muy baja (28 descargas), por lo que el soporte y la madurez en produccion son limitados.
- Licencia Apache 2.0 heredada del modelo base; las modificaciones se documentan en NOTICE y los scripts auxiliares en CODE_LICENSE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Variante referenciada en la guia: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix
