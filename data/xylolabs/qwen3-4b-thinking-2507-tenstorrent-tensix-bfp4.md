# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4

## Resumen

El repositorio Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 contiene una cuantizacion del modelo Qwen3-4B-Thinking-2507 orientada al hardware AI de Tenstorrent, concretamente a las unidades de computo Tensix. No es un modelo nuevo, sino un port de pesos: Xylolabs convierte los tensores originales en formato block floating point (`bfloat4_b` y `bfloat8_b`) empaquetados como tiles de Tensix (`ttnn`/`tt-metal`), de modo que puedan ejecutarse directamente sobre aceleradores Tenstorrent Blackhole o Wormhole sin pasar por CUDA.

El modelo base, desarrollado por Qwen (Alibaba), es un transformer causal de 4,0B de parametros (3,6B sin embeddings) con 36 capas, atencion GQA (32 cabezas de Q y 8 de KV) y una ventana de contexto nativa de 262.144 tokens. La version Thinking-2507 solo opera en modo razonamiento: el chat template inyecta automaticamente la etiqueta think de apertura, por lo que las respuestas incluyen siempre un razonamiento extendido antes del texto final.

La relevancia de este repo radica en que demuestra que un modelo de razonamiento de 4B puede ejecutarse en hardware alternativo a NVIDIA con precision de 4 y 8 bits en block floating point. El paquete BFP4 empaquetado ocupa 3,612 GB (KL media de 0,04599 frente a BF16) y el BFP8 5,428 GB (KL de 0,00087), medidos sobre 16.256 posiciones en ingles y coreano. Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA; pesos cuantizados en block floating point Tensix (`bfloat4_b`/`bfloat8_b`) |
| Parametros totales | 4,0B (modelo base declarado por Qwen); 3,6B sin embeddings |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos (256K) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4, atencion y MLP), `bfloat8_b` (BFP8, atencion y MLP), resto de tensores en BF16; tiles Tensix empaquetados |
| Idiomas soportados | No disponible en la model card (las metricas KL cubren ingles y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`), repo con safetensors y etiquetas `safetensors`; desipaquetado a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 36 capas con atencion grouped-query (32 cabezas de consulta y 8 de clave-valor), entrenado por Qwen en dos fases: pretraining y post-training, con especial enfasis en capacidades de razonamiento (logica, matematicas, ciencia, codigo) y en comprension de contexto largo de 256K. La variante 2507 supone una actualizacion respecto a Qwen3-4B original con mayor profundidad y longitud de razonamiento, mejor seguimiento de instrucciones, uso de herramientas y alineamiento con preferencias humanas. La documentacion menciona que el modelo solo soporta modo thinking, sin necesidad de activar `enable_thinking=True`. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni si se empleo RLHF o DPO especificos.

Sobre esa base, Xylolabs aplica cuantizacion block floating point al estilo GPTQ (repositorio `tensix-bfp-gptq`): la atencion y las capas MLP se representan como tiles `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores permanecen en BF16. Los pesos se almacenan como tiles empaquetados para el motor `ttnn` de `tt-metal`, lo que evita conversiones en tiempo de ejecucion en el hardware Tensix. La fidelidad se mide como divergencia KL frente a BF16 sobre 16.256 posiciones (plantilla plana y de chat, ingles y coreano): 0,04599 para BFP4 y 0,00087 para BFP8. Ademas, las capas 0, 18 y 35 alcanzan PCC >= 0,999941 y la decodificacion greedy de 32 tokens coincide con Transformers en 32/32 casos para BFP4 (2 y 4 chips) y BFP8 (2 chips), y en 31+1/32 para BFP8 con 1 y 4 chips.

## Capacidades

- Generacion de texto con razonamiento extendido obligatorio (modo thinking unico); las etiquetas think se insertan desde el chat template.
- Razonamiento logico, matematico, cientifico y academico de nivel experto, mejorado respecto a Qwen3-4B.
- Generacion y comprension de codigo.
- Seguimiento de instrucciones, uso de herramientas y generacion de texto de proposito general.
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues: la model card del port no las detalla; las evaluaciones de fidelidad cubren ingles y coreano.
- Despliegue en hardware Tenstorrent (Blackhole/Wormhole) mediante `tensix-runner` v0.4.0 o superior y `otensix` (`otensix run qwen3-thinking:4b`).

## Casos de uso

- Razonamiento matematico asistido en entornos sin GPU NVIDIA: el modelo resuelve problemas de varios pasos con contexto de 256K, y la cuantizacion BFP4/BFP8 reduce la huella a 3,6-5,4 GB en el acelerador Tensix.
- Ejecucion en Tenstorrent Blackhole con baja potencia: en TT-QuietBox 2 (2 chips) el paquete BFP4 alcanza 167,22 tok/s sostenidos con 128 W, adecuado para despliegues en edge o servidores de bajo consumo.
- Generacion de codigo en pipelines de inferencia locales: el modelo produce codigo tras razonar, aprovechando el contexto largo para incluir varios ficheros o documentacion.
- Analisis de documentos extensos (hasta 256K tokens) en un unico prompt, como informes tecnicos o bases de codigo completas, con el razonamiento previo a la respuesta final.
- Evaluacion comparativa de precision en cuantizacion: investigadores pueden medir el impacto de BFP4 y BFP8 frente a BF16 usando las metricas KL y las capas verificadas del repo.
- Investigacion sobre hardware alternativo: el repo sirve como referencia para portar y validar modelos de razonamiento en `tt-metal`/`ttnn` con kernels de `tensix-kernels` v0.4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del port solo incluye metricas de fidelidad de cuantizacion y rendimiento en Blackhole:

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | 7.898,62 | 154,25 | 128,55 | 167,22 | 128,0 | 0,766 |
| `bfp4-packed/` | 4 | 6.617,06 | 137,90 | 120,48 | 158,04 | 200,8 | 1,271 |
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |
| `bfp8-packed/` | 2 | 6.576,27 | 123,18 | 106,53 | 134,43 | 134,1 | 0,998 |
| `bfp8-packed/` | 4 | 7.873,68 | 132,62 | 114,67 | 143,86 | 218,2 | 1,517 |

Medidas sobre Blackhole p300c (TDP 180 W, reloj de fabrica, batch 1, decode con trace, MTP desactivado, ttnn 0.83.0, tensix-runner 2026-12-15 a 2026-12-18). Fidelidad frente a BF16: KL 0,04599 para BFP4 y 0,00087 para BFP8 en 16.256 posiciones (ingles y coreano).

## Requisitos de hardware

- Hardware especifico: aceleradores Tenstorrent Tensix (Blackhole o Wormhole). No se documenta ejecucion en GPU CUDA en la informacion disponible.
- Memoria segun paquete empaquetado: BFP4 3,612 GB y BFP8 5,428 GB (tamano del repo 7,5 GB en total). La VRAM en GPU no esta disponible; la advertencia del origen indica no inferir tamano de pesos ni VRAM a partir del recuento de parametros.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c en TT-QuietBox 2; con BFP8 basta un chip para inferencia funcional (83,33 tok/s sostenidos, 71 W).
- Opciones de despliegue: `tensix-runner` v0.4.0+, `otensix` (`otensix run qwen3-thinking:4b`), `ttnn`/`tt-metal` con kernels de `tensix-kernels` v0.4.0. La primera ejecucion compila kernels y tarda mas.
- Latencia y throughput: segun la tabla de benchmarks; el mejor consumo energético medido es BFP4 con 2 chips (0,766 J/tok).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-4B-Thinking-2507 (base) | 4,0B (3,6B sin embeddings) | 262.144 | GPU con transformers/vLLM | Apache 2.0 | Hugging Face |
| Xylolabs BFP4 (este repo) | 4,0B | 262.144 | Tenstorrent Tensix | Apache 2.0 | Hugging Face, 12 descargas |
| Xylolabs BFP8 | 4,0B | 262.144 | Tenstorrent Tensix | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento frente a otros modelos de 4B (por ejemplo, Llama 3.2 3B o Gemma 3 4B) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base solo soporta modo thinking; la salida siempre incluye razonamiento, con mayor coste en tokens y latencia. No es adecuado para respuestas inmediatas sin razonamiento.
- La cuantizacion BFP4 introduce una divergencia KL de 0,04599 frente a BF16, considerablemente mayor que BFP8 (0,00087); para tareas sensibles conviene BFP8.
- El repo depende de un ecosistema joven (`tensix-runner`, `tensix-kernels`, `ttnn 0.83.0`) y de versiones concretas; la primera ejecucion compila kernels y los cambios de version pueden afectar la ejecucion.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent; las marcas son de Tenstorrent Inc.
- La model card no documenta idiomas soportados ni sesgos conocidos; las evaluaciones de fidelidad solo cubren ingles y coreano.
- Riesgo de alucinacion propio de modelos de 4B en razonamiento largo; no se documentan evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base: uso comercial permitido, con obligaciones de notificacion de cambios (Notice).
- La seccion de benchmarks del modelo base en la model card esta truncada en la informacion recibida; no hay resultados numericos de MMLU, HumanEval o GSM8K disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
