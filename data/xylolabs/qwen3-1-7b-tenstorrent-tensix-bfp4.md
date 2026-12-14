# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3-1.7B de Alibaba Qwen, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent (arquitectura Tensix y Blackhole). La desarrolla Xylolabs, que aplica su propia tecnica de cuantizacion en bloque de coma flotante (block-floating-point, BFP) mediante GPTQ para producir pesos en bfloat4_b y bfloat8_b empaquetados como tiles Tensix. El objetivo no es un modelo nuevo, sino un artefacto de despliegue: permite correr un LLM de 1.700 millones de parametros en hardware Tenstorrent con un coste de precision medido y documentado.

El modelo base Qwen3-1.7B es un transformer denso de la generacion Qwen3, con soporte de modo thinking y non-thinking, capacidades de razonamiento, codigo, matematicas y agentes, y una ventana de contexto nativa de 32.768 tokens ampliable. Esta version cuantizada conserva la licencia Apache 2.0 y se distribuye en dos variantes: BFP4 (MLP gate y up en bfloat4_b, atencion y MLP down en bfloat8_b) y BFP8 (atencion y MLP en bfloat8_b), ambas con el resto de capas en bf16.

Es relevante ahora porque demuestra que la inferencia de LLMs en silicio no-GPU (Tenstorrent Blackhole) es viable con perdida de calidad controlada: la variante BFP4 presenta una KL media de 0,04263 frente a BF16 sobre 16.240 posiciones de texto en ingles y coreano, mientras que BFP8 baja a 0,0016. El repositorio ocupa 3,9 GB y las carpetas empaquetadas pesan 2,402 GB (BFP4) y 2,758 GB (BFP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados en block-floating-point para tiles Tensix |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3 soporta contexto largo; consultar model card upstream) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8); resto de capas en bf16 |
| Idiomas soportados | Ingles y coreano (segun metadatos del repo); el modelo base Qwen3 es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parametros. Sobre el, Xylolabs aplica cuantizacion post-entrenamiento con GPTQ en formato block-floating-point: los pesos se agrupan en bloques que comparten un exponente comun y almacenan mantisas de 4 u 8 bits. En la variante BFP4, las capas MLP gate y up usan bfloat4_b, mientras que la atencion y la capa MLP down usan bfloat8_b; el resto permanece en bf16. En BFP8, atencion y MLP completas usan bfloat8_b. Los pesos se almacenan directamente como bytes de tile Tensix (TT-NN), lo que evita la conversion en tiempo de carga en el dispositivo.

No se dispone de informacion sobre el dataset de calibracion de GPTQ mas alla de que la evaluacion de KL se realiza sobre WikiText-2 (ingles) y Wikipedia en coreano. La validacion en dispositivo reporta que 32 tokens greedy coinciden con transformers sobre los mismos pesos (salvo un caso donde los dos logits superiores de transformers caen dentro de un paso de bfloat16) y que las capas 0, 14 y 27 coinciden con PCC de al menos 0,99995. La innovacion principal es el empaquetado nativo en tiles Tensix y la tecnica de cuantizacion BFP con GPTQ implementada en el repositorio `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto y dialogo multi-turno, heredadas del modelo base Qwen3-1.7B.
- Razonamiento con modo thinking y non-thinking conmutables dentro del mismo modelo (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de tool calling y function calling, segun las capacidades del modelo base Qwen3.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue en el modelo base; la evaluacion de esta cuantizacion se limita a ingles y coreano.
- Inferencia en hardware Tenstorrent Blackhole con decodificacion trazada (traced decode).

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un LLM de 1.700 millones de parametros en una tarjeta Blackhole (TT-QuietBox 2) usando `tensix-runner`, con 71,1 tok/s en decodificacion y 14.501 tok/s en prefill pp512 para la variante BFP4.
- Prototipado de inferencia en silicio no-GPU: validar pipelines de LLM sobre TT-NN sin depender de CUDA, con un consumo medido de 55,4 W en decodificacion.
- Evaluacion de cuantizacion BFP: comparar el impacto de bfloat4_b frente a bfloat8_b (KL de 0,04263 frente a 0,0016) antes de decidir el formato de produccion.
- Generacion de codigo asistida: usar el modelo base para autocompletado y explicacion de codigo, aprovechando su soporte de tool calling en pipelines de desarrollo.
- Chatbot de atencion al cliente en ingles o coreano: conversaciones multi-turno con un modelo pequeno y de baja latencia sobre hardware de bajo consumo.
- Investigacion en eficiencia energetica: medir throughput por vatio en Blackhole para comparar con alternativas en GPU consumer.
- Conversion y portabilidad: desempaquetar a bf16 con `tensix_bfp.packed` para reutilizar los pesos en Transformers o en otros runtimes.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decodificacion sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner `580d273` sobre TT-NN 0.83.0:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 14.501 | 14.936 |
| Primer token, prompt de 512 tokens (ms) | 35,3 | 34,3 |
| Decodificacion tg128 (tok/s) | 71,1 | 71,5 |
| Decodificacion a profundidad 4096 (tok/s) | 65,1 | 65,5 |
| Potencia en decodificacion (W) | 55,4 | 55,8 |
| KL media a BF16 | 0,04263 | 0,0016 |
| Tamano de carpeta empaquetada (GB) | 2,402 | 2,758 |

La KL de BFP4 se mide sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix/Blackhole (probado en un chip de placa p300c y en TT-QuietBox 2).
- No es un artefacto para GPU: los pesos estan empaquetados como tiles Tensix y requieren `tensix-runner` (version `e4361257` o posterior) para cargarse.
- VRAM estimada: no aplica en su formato nativo; el modelo se ejecuta en memoria del dispositivo Tenstorrent. Tras desempaquetar a bf16, el checkpoint ocupa del orden de 3,4 GB (1.700 millones de parametros a 2 bytes), pero ese dato es una estimacion derivada, no publicado.
- Consumo medido: 55,4 W (BFP4) y 55,8 W (BFP8) en decodificacion.
- Opciones de despliegue: `tensix-runner` para inferencia nativa; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempaquetar a bf16 y usar con Transformers.
- Latencia: primer token en 35,3 ms (BFP4) y 34,3 ms (BFP8) con prompt de 512 tokens.
- Throughput: 71,1 tok/s (BFP4) y 71,5 tok/s (BFP8) en decodificacion a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs Qwen3-1.7B-Tenstorrent-Tensix BFP4 | 1.700 M | No disponible | bfloat4_b/bfloat8_b | Tenstorrent Blackhole | Apache 2.0 |
| Qwen/Qwen3-1.7B (base) | 1.700 M | No disponible en esta ficha | bf16 | GPU/CPU | Apache 2.0 |
| Otras cuantizaciones GGUF/AWQ de Qwen3-1.7B | 1.700 M | No disponible | 4-8 bits | GPU/CPU | Apache 2.0 |

La comparativa de rendimiento solo es posible frente a la variante BFP8 del mismo repositorio y frente al modelo base en bf16 (referencia de KL). No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Perdida de precision no nula: la variante BFP4 presenta una KL media de 0,04263 frente a BF16, muy superior a la de BFP8 (0,0016); para tareas sensibles a la precision conviene usar BFP8 o desempaquetar a bf16.
- Dependencia de hardware y software: requiere Tenstorrent Blackhole y `tensix-runner` `e4361257` o posterior; no funciona directamente en GPU ni en CPU sin desempaquetar.
- Los pesos empaquetados solo son identicos a la rejilla desempaquetada hasta el signo del cero (-0.0 se carga como +0.0).
- Idiomas evaluados limitados a ingles y coreano; el comportamiento en castellano no esta validado en esta cuantizacion.
- Riesgo de alucinacion inherente al modelo base Qwen3-1.7B, agravado potencialmente por la cuantizacion a 4 bits.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y el archivo NOTICE con los cambios realizados.
- El recuento de parametros figura como no verificado en los metadatos; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Model card upstream (commit fijado): https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Version de tensix-runner usada en benchmarks: https://github.com/XylolabsInc/tensix-runner/tree/580d2730a6b212a8a3a657db86a418c176660030
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
