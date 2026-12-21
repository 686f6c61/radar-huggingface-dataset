# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix es una distribucion cuantizada de los pesos de meta-llama/Llama-3.1-8B, publicada por Xylolabs, empaquetada en formato de tiles Tensix para su ejecucion directa sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). A diferencia de las cuantizaciones GGUF o AWQ orientadas a GPU, estos pesos se almacenan como tiles Tensix empaquetados con una precision por carpeta, pensados para ejecutarse con el runtime tt-metal/ttnn y el runner tensix-runner.

El modelo conserva la arquitectura y el entrenamiento originales de Llama 3.1 8B (transformer denso de 8.030 millones de parametros, contexto de 128.000 tokens, licencia Llama 3.1 Community) y aplica una cuantizacion GPTQ en block floating point (BFP) con dos variantes: BFP4 (bfloat4_b en atencion y gate/up del MLP, bfloat8_b en down, bf16 en el resto) y BFP8 (bfloat8_b en atencion y MLP, bf16 en el resto). La variante BFP4 reduce el peso empaquetado a 6,985 GB con una KL media de 0,03860 frente al modelo original, mientras que BFP8 ocupa 9,535 GB con una KL media de 0,00095.

Su relevancia es practica: permite desplegar un modelo de 8B en hardware de Tenstorrent sin depender de GPUs NVIDIA, con metricas de rendimiento publicadas sobre Blackhole p300c en configuraciones de 1, 2 y 4 chips, y con verificacion de coincidencia greedy-32 frente a transformers en varias de esas configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B), pesos cuantizados en block floating point empaquetados como tiles Tensix |
| Parametros totales | 8.030 millones (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b + bfloat8_b + bf16) y BFP8 (bfloat8_b + bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | Tiles Tensix empaquetados (carpetas bfp4-packed/ y bfp8-packed/); conversiones a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por grupos (GQA), RoPE y capas MLP con activacion SwiGLU. El entrenamiento, la composicion del dataset y el proceso de alineacion (RLHF/DPO) no se detallan en la informacion proporcionada; corresponden al modelo base de Meta.

La innovacion tecnica de esta publicacion es la cuantizacion: se aplica GPTQ sobre representaciones en block floating point (BFP) especificas de Tensix, donde cada bloque comparte un exponente y los mantienen en bfloat4_b o bfloat8_b. Los pesos se almacenan como tiles Tensix ya empaquetados, con una precision distinta por carpeta. La variante BFP4 asigna bfloat4_b a atencion y a las proyecciones gate/up del MLP, bfloat8_b a la proyeccion down y bf16 al resto; BFP8 usa bfloat8_b en atencion y MLP y bf16 en el resto. La fidelidad se mide con KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,03860 para BFP4 y 0,00095 para BFP8. Ademas, la decodificacion greedy-32 coincide con transformers en las configuraciones de 1 chip, 2 chips y BFP4 a 4 chips (32/32, PCC minimo por capa >= 0,999978).

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento general y respuesta a instrucciones, heredados del modelo base Llama 3.1 8B.
- Generacion de codigo y tareas de matematicas basicas, segun las capacidades del modelo base.
- Soporte de contexto largo de hasta 128.000 tokens, util para documentos extensos y conversaciones multi-turno.
- Compatibilidad con tool calling y function calling, segun el modelo base (no se documenta en la model card de esta cuantizacion).
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante tt-metal/ttnn y tensix-runner.
- Desempaquetado a BF16 para inspeccion o ejecucion alternativa con tensix-bfp-gptq.

## Casos de uso

- Inferencia en servidores con aceleradores Tenstorrent: desplegar un 8B con contexto de 128.000 tokens sobre Blackhole p300c sin GPUs NVIDIA, usando tensix-runner y los tiles empaquetados directamente.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana de 128.000 tokens, con la variante BFP8 para minimizar deriva respecto al modelo original.
- Asistentes de codigo en entornos on-premise: integracion en herramientas de desarrollo locales sobre hardware Tenstorrent, con tool calling para ejecutar acciones.
- Procesamiento de documentos en varios idiomas: resumen y extraccion sobre textos en espanol, aleman, frances, italiano, portugues, hindi y tailandes.
- Evaluacion de hardware NPU: uso de las metricas publicadas (pp512, tg128, d4096, steady, J/tok) para comparar configuraciones de 1, 2 y 4 chips en tareas de I+D.
- Prototipado de pipelines de generacion con requisitos de eficiencia energetica: la variante BFP4 reporta 1,101 J/tok a 1 chip y 1,894 J/tok a 4 chips, lo que facilita estimar costes energeticos antes de produccion.
- Fine-tuning o distillation: desempatar los pesos a BF16 con tensix-bfp-gptq para reutilizarlos en flujos de entrenamiento posteriores.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| bfp8-packed/ | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| bfp4-packed/ | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| bfp8-packed/ | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| bfp4-packed/ | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| bfp8-packed/ | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Fidelidad respecto al modelo original (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| bfp4-packed/ | 6,985 | 0,03860 |
| bfp8-packed/ | 9,535 | 0,00095 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Aceleradores soportados: NPU Tenstorrent Wormhole y Blackhole; los benchmarks se han medido en Blackhole p300c con limite de placa de 180 W.
- Tamano de pesos empaquetados: 6,985 GB (BFP4) y 9,535 GB (BFP8); el repositorio completo ocupa 14,4 GB.
- Configuraciones probadas: 1, 2 y 4 chips Blackhole (TT-QuietBox 2).
- No es un modelo ejecutable directamente en GPU consumer: los pesos estan en formato de tiles Tensix, no en GGUF ni safetensors estandar para llama.cpp.
- Despliegue: tensix-runner con kernels tensix-kernels; conversion a BF16 con tensix-bfp-gptq para otros runtimes.
- Throughput observado: hasta 118,14 tok/s (tg128) con BFP4 a 4 chips; 57,48 tok/s con BFP4 a 1 chip; el prefill pp512 alcanza 8.649,45 con BFP4 a 4 chips.
- Eficiencia energetica: entre 1,101 y 2,147 J/tok segun configuracion y precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix (BFP4) | 8,03B | 128k | Tiles Tensix, NPU Wormhole/Blackhole | Llama 3.1 Community | Hugging Face, 49 descargas |
| Llama-3.1-8B-Tenstorrent-Tensix (BFP8) | 8,03B | 128k | Tiles Tensix, NPU Wormhole/Blackhole | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B (original) | 8,03B | 128k | BF16 safetensors, GPU/CPU | Llama 3.1 Community | Hugging Face (oficial) |
| Cuantizaciones GGUF/AWQ de Llama 3.1 8B | 8,03B | 128k | GGUF, AWQ, GPTQ, GPU/CPU | Llama 3.1 Community | Multiples repositorios |

La diferencia clave frente al original y a las cuantizaciones GGUF/AWQ es el hardware objetivo: esta version solo se ejecuta de forma nativa en NPU Tenstorrent, mientras que las alternativas apuntan a GPU NVIDIA/AMD o CPU. En fidelidad, BFP8 (KL 0,00095) es la opcion mas cercana al original; BFP4 (KL 0,03860) prioriza tamano y velocidad. No hay datos publicados para comparar rendimiento con las alternativas en el mismo hardware.

## Limitaciones y advertencias

- Los pesos solo son utilizables de forma nativa en NPU Tenstorrent; requieren conversion a BF16 con tensix-bfp-gptq para otros entornos.
- La cuantizacion BFP4 introduce una deriva medible (KL media 0,03860) que puede afectar a tareas sensibles a la precision; BFP8 reduce esa deriva a 0,00095.
- Riesgo de alucinacion inherente al modelo base Llama 3.1 8B; no se documenta mitigacion adicional en esta publicacion.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- El soporte multilingue se limita a los ocho idiomas listados; el rendimiento en hindi y tailandes puede ser inferior al de ingles.
- Licencia Llama 3.1 Community con Acceptable Use Policy: revisar restricciones de uso comercial y de redistribucion antes de produccion.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los benchmarks publicados corresponden a batch 1 y decodificacion trazada sin MTP; el rendimiento con batching o MTP no esta documentado.
- El repositorio tiene 49 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md en el repositorio de Hugging Face
