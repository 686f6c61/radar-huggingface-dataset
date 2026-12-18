# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo base Qwen/Qwen2.5-14B publicada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El repositorio distribuye los pesos en formato de tiles Tensix con precisiones de bloque (block floating point), organizados en dos carpetas: una variante BFP4 (13,764 GB empaquetados) y una variante BFP8 (17,161 GB empaquetados), ambas con el resto de tensores en bf16.

El modelo es un checkpoint de completado de texto (base pretrained, no instruct) derivado de Qwen2.5-14B, por lo que hereda la arquitectura transformer densa de 14B parametros del modelo original. Su relevancia radica en que permite ejecutar un modelo de 14B en hardware Tenstorrent con un consumo medido de 70-75 W y una tasa de decodificacion de 24-28 tok/s en un unico chip Blackhole p300c, con una fidelidad respecto a BF16 muy alta en la variante BFP8 (KL media de 0,00178 sobre 8.184 posiciones).

La ficha se centra en el artefacto cuantizado y su empaquetado para Tensix; los datos de arquitectura, entrenamiento y capacidades del modelo base Qwen2.5-14B se indican como heredados del modelo original y no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen2.5-14B); empaquetado en tiles Tensix |
| Parametros totales | 14B (modelo base Qwen2.5-14B); recuento sin verificar en este repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (MLP gate/up en bfloat4_b; attention y MLP down en bfloat8_b; resto bf16) y BFP8 (attention y MLP en bfloat8_b; resto bf16) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas bfp4-packed/ y bfp8-packed/) |

Datos adicionales del repo: tamano del repositorio 27,8 GB; libreria declarada transformers; pipeline text-generation; 101 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: cuantiza y reempaqueta los pesos de Qwen/Qwen2.5-14B para el stack de Tenstorrent (tt-metal, TT-NN, tt-forge). La cuantizacion emplea block floating point con formatos bfloat4_b y bfloat8_b, aplicados de forma selectiva por modulo: en BFP4 se cuantizan a 4 bits los pesos gate/up del MLP y a 8 bits la atencion y la proyeccion down del MLP, dejando el resto en bf16; en BFP8 se cuantizan a 8 bits atencion y MLP completos, con el resto en bf16.

La fidelidad de la cuantizacion se mide con la divergencia KL respecto a BF16 sobre 8.184 posiciones repartidas entre el test de WikiText-2 y Wikipedia en coreano: 0,08835 para BFP4 y 0,00178 para BFP8. El proceso de empaquetado y desempaquetado se realiza con la herramienta tensix-bfp-gptq del autor, que permite reconstruir los pesos en BF16. No se proporcionan datos sobre el dataset de entrenamiento del modelo base, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento; al tratarse de un checkpoint base de completado de texto, no se declara alineamiento instruct.

## Capacidades

- Generacion de texto y completado de secuencias (checkpoint base, no instruct).
- Razonamiento, codigo y matematicas: capacidades heredadas de Qwen2.5-14B, no verificadas en la informacion proporcionada para esta cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base y de que se use en modo instruct; este checkpoint es base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles (en), aunque la evaluacion KL incluye Wikipedia en coreano.
- Capacidades especiales: ejecucion nativa en NPU Tensix (Wormhole, Blackhole) mediante tensix-runner y tensix-kernels; decodificacion trazada simple (MTP desactivado); coincidencia greedy-32 con transformers (32/32) y PCC por capa >= 0,999977 en BFP8.
- Desempaquetado a BF16 para uso fuera de Tensix mediante tensix-bfp-gptq.

## Casos de uso

- Inferencia de completado de texto en NPU Tenstorrent: desplegar el modelo en un chip Blackhole p300c con tensix-runner para tareas de autocompletado y generacion de texto con un consumo medido de 70,5-75,4 W y 24-28 tok/s en decodificacion, adecuado para entornos con restricciones termicas o de potencia.
- Servidores de bajo consumo energetico: la variante BFP8 ofrece 2,913 J/tok y la BFP4 2,669 J/tok medidos en Blackhole, lo que permite estimar coste energetico por token en despliegues de borde o centros de datos con presupuesto de potencia ajustado.
- Evaluacion de cuantizacion en produccion: usar las dos variantes (BFP4 y BFP8) para comparar el compromiso entre tamano (13,764 GB frente a 17,161 GB empaquetados) y fidelidad (KL 0,08835 frente a 0,00178) antes de fijar una configuracion de despliegue.
- Prototipado de pipelines de generacion con contexto de prefill alto: con 2.144-2.151 tok/s en pp512, el modelo es adecuado para cargar prompts largos y generar respuestas cortas en aplicaciones interactivas.
- Investigacion sobre block floating point en hardware: el repositorio sirve como referencia reproducible para estudiar el impacto de bfloat4_b y bfloat8_b por modulo en un transformer de 14B, con metricas KL publicadas y scripts de empaquetado.
- Integracion en flujos de desarrollo con Hugging Face: descarga selectiva de una carpeta (bfp8-packed/ o bfp4-packed/) mediante hf download y ejecucion con tensix-runner, lo que facilita incorporar el modelo a entornos de pruebas automatizadas.
- Reconstruccion a BF16 para evaluacion comparativa: desempaquetar con tensix-bfp-gptq y ejecutar con transformers en GPU para validar que la salida greedy coincide con la ejecucion en Tensix (32/32 en la prueba publicada).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, chip p300c con limite de placa de 180 W, batch 1, decodificacion trazada simple con MTP desactivado):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 |
| bfp8-packed/ | 1 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 |

Fidelidad de cuantizacion (KL media respecto a BF16 sobre 8.184 posiciones en WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| bfp4-packed/ | MLP gate/up bfloat4_b; attention y MLP down bfloat8_b; resto bf16 | 13,764 | 0,08835 |
| bfp8-packed/ | Attention y MLP bfloat8_b; resto bf16 | 17,161 | 0,00178 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole. Las mediciones publicadas corresponden a un unico chip Blackhole p300c en TT-QuietBox 2 con limite de placa de 180 W.
- VRAM estimada: no aplica en el formato empaquetado (son tiles Tensix, no pesos para GPU). El tamano empaquetado es de 13,764 GB (BFP4) y 17,161 GB (BFP8); el tamano del repositorio completo es de 27,8 GB.
- GPU recomendadas: no disponible. El artefacto esta pensado para ejecutarse en Tensix mediante tensix-runner; para GPU seria necesario desempaquetar a BF16 con tensix-bfp-gptq y usar el modelo base Qwen2.5-14B en transformers.
- Cabe en GPU de consumo: no disponible para el formato empaquetado; para la reconstruccion BF16 de un modelo de 14B habria que consultar los requisitos del modelo base, no incluidos en la informacion proporcionada.
- Opciones de despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0 (stack Tenstorrent: tt-metal, ttnn, tt-forge); descarga con hf download; desempaquetado a BF16 con tensix-bfp-gptq para uso con transformers.
- Latencia y throughput medidos: prefill 2.151,12 tok/s (BFP4) y 2.144,01 tok/s (BFP8) en pp512; decodificacion 27,59 tok/s (BFP4) y 24,17 tok/s (BFP8) en tg128; 26,11 y 22,57 tok/s en d4096; sostenido 28,23 y 24,22 tok/s respectivamente.
- Consumo y energia: 75,4 W y 2,669 J/tok (BFP4); 70,5 W y 2,913 J/tok (BFP8) en Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8 | 14B (base Qwen2.5-14B) | no disponible | 24-28 tok/s en 1 chip Blackhole; KL 0,00178 a BF16 | apache-2.0 | Hugging Face, 101 descargas |
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP4 | 14B (base Qwen2.5-14B) | no disponible | 26-28 tok/s en 1 chip Blackhole; KL 0,08835 a BF16 | apache-2.0 | misma familia, carpeta bfp4-packed/ |
| Qwen/Qwen2.5-14B (base) | 14B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables en hardware Tensix ni de benchmarks estandar del modelo base, por lo que la comparativa se limita a parametros, licencia y metricas publicadas de esta familia.

## Limitaciones y advertencias

- Es un checkpoint base de completado de texto, no un modelo instruct: no sigue instrucciones ni tiene alineamiento declarado; para tareas conversacionales seria necesario usar el modelo base en su variante instruct o aplicar tecnicas de prompting adecuadas.
- La model card declara unicamente ingles como idioma soportado, aunque la evaluacion KL incluye Wikipedia en coreano; el rendimiento multilingue no esta verificado.
- La variante BFP4 presenta una KL media de 0,08835 frente a BF16, considerablemente mayor que la de BFP8 (0,00178), lo que implica una degradacion de calidad apreciable en generacion sensible a la precision.
- El formato empaquetado es especifico de Tensix (tt-metal, TT-NN, tt-forge) y no es directamente cargable en GPU; requiere desempaquetado previo con tensix-bfp-gptq.
- Las mediciones de rendimiento se han realizado en condiciones concretas (Blackhole p300c, batch 1, MTP desactivado, versiones fijas de tensix-runner, tensix-kernels y TT-NN 0.83.0); otros entornos pueden variar.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y las modificaciones se documentan en NOTICE.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar la calidad del modelo en tareas de razonamiento y codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Herramienta de empaquetado y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de ejecucion en Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels de Tensix: https://github.com/XylolabsInc/tensix-kernels
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo (ruta relativa ./BENCHMARKS.md)
