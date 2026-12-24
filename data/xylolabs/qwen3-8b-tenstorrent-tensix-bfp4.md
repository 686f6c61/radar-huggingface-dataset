# Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-8B-Tenstorrent-Tensix-BFP4 es una exportacion cuantizada en formato block-floating-point (BFP) de Qwen/Qwen3-8B, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El objetivo no es mejorar el modelo base, sino adaptar sus pesos a las teselas (tiles) nativas de los NPU Tensix mediante cuantizacion BFP desplazada en tiles, de modo que pueda ejecutarse con el runtime `tensix-runner` (v0.2.0 o posterior) sin pasar por el formato bf16 estandar.

El modelo base Qwen3-8B es un transformer denso causal de 8,2 mil millones de parametros (6,95 B sin embeddings), 36 capas, atencion GQA con 32 cabezas de consulta y 8 de clave-valor, y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 con YaRN. La exportacion conserva las capacidades del original: generacion de texto, razonamiento con y sin modo de pensamiento, codigo, matematicas, soporte de mas de 100 idiomas y capacidad de agentes con llamada a herramientas.

Su relevancia ahora es practica: es una de las primeras recetas publicas que permite servir un modelo de clase 8B sobre silicio no-GPU con eficiencia energética medida (1.109 J/token en un solo chip Blackhole p300c a 80,8 W en configuracion bfp4). Las cifras de calidad de cuantizacion (KL media 0,0342 en bfp4 y 0,0010 en bfp8 sobre 16.240 posiciones de ingles y coreano) permiten evaluar el compromiso precision/rendimiento antes de desplegar. El repositorio tiene descargas muy bajas (2) y ningun like, por lo que debe considerarse un artefacto experimental de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA; exportacion en teselas block-floating-point para Tensix |
| Parametros totales | 8,2 B (6,95 B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | Block-floating-point en tiles: `bfloat4_b` (MLP en bfp4-packed), `bfloat8_b` (atencion) y `bf16` para el resto; variante bfp8-packed con atencion y MLP en `bfloat8_b` |
| Idiomas soportados | Mas de 100 idiomas y dialectos segun la documentacion del modelo base; el repositorio no detalla la lista y los metadatos de idioma figuran como no disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/` y `bfp8-packed/`); se pueden desempaquetar a `bf16` para Transformers con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La exportacion parte de Qwen3-8B: transformer causal denso de 36 capas con atencion de preguntas agrupadas (32 cabezas Q, 8 cabezas KV), pensado para equilibrar calidad y coste de inferencia. El paso de cuantizacion lo realiza la herramienta `tensix-bfp-gptq` de Xylolabs, que empaqueta los pesos en teselas de formato block-floating-point propias del flujo `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent. En `bfp4-packed`, las capas MLP usan `bfloat4_b`, la atencion usa `bfloat8_b` y el resto permanece en `bf16` (7,164 GB en disco). En `bfp8-packed`, atencion y MLP usan `bfloat8_b` y el resto `bf16` (9,881 GB).

No se publica informacion propia sobre pretraining, numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO, mas alla de lo que declara la documentacion de Qwen3 para el modelo base. La calidad de la cuantizacion se mide frente al modelo original con divergencia KL sobre 16.240 posiciones de WikiText-2 e Wikipedia en coreano: 0,0342 de KL media en bfp4-packed y 0,0010 en bfp8-packed. Ademas, el autor reporta paridad codiciosa 32/32 frente al modelo de referencia en configuracion de 1 chip, TP2 y en bfp8-packed con TP4, lo que indica que la cuantizacion no cambia la salida greedy en esa bateria.

## Capacidades

- Generacion de texto autoregresiva multilingue (mas de 100 idiomas y dialectos segun Qwen).
- Razonamiento con modo de pensamiento (etiquetas think) y modo sin pensamiento, conmutables dentro del mismo modelo.
- Generacion de codigo, resolucion de problemas matematicos y razonamiento logico.
- Seguimiento de instrucciones y dialogo multiturno.
- Llamada a herramientas y function calling, en ambos modos (con y sin razonamiento).
- Capacidades de agente con integracion con herramientas externas y razonamiento en varios pasos.
- Escritura creativa, role-playing y alineacion con preferencias humanas.
- Traduccion usando la ventana de contexto nativa, ampliable a 131.072 tokens con YaRN.
- Inferencia con decodificacion codiciosa determinista (paridad 32/32 verificada en varias configuraciones de chips).

## Casos de uso

- Asistente conversacional autocompletado: el modelo puede mantener dialogo multiturno en varios idiomas con 32.768 tokens de contexto nativo, suficiente para historicos largos de conversacion sin recuperacion externa.
- Razonamiento matematico y cientifico en modo pensamiento: activar las etiquetas think para problemas de varios pasos y desactivarlas en consultas rutinarias, optimizando latencia sin cambiar de modelo.
- Generacion de codigo en pipelines internos: con soporte de function calling y seguimiento de instrucciones estricto, puede usarse para generar parches o tests dentro de un flujo automatizado.
- Orquestacion de agentes con herramientas: la capacidad de llamar herramientas en modo pensamiento y sin pensamiento permite construir agentes que eligen cuando razonar y cuando actuar rapido.
- Traduccion y localizacion: con mas de 100 idiomas y ventana de 32 K, resulton adecuado para traducir documentos largos por bloques manteniendo coherencia terminologica.
- Servicio de inferencia en hardware no-GPU: el modelo se despliega sobre Tenstorrent Blackhole p300c con un consumo medido de 80,8 W en un chip y 1.109 J/token en bfp4, util para entornos con presupuesto electrico restringido o sin GPUs disponibles.
- Despliegue en borde o rack con varios NPU: con TP2 o TP4 se alcanzan hasta 7.859 tok/s de prefill (pp512) y 109,79 tok/s de decodificacion en bfp4 TP2, lo que permite servir varios flujos concurrentes a baja latencia.
- Evaluacion comparativa de cuantizacion: usar las dos carpetas (bfp4 y bfp8) para medir el impacto de la precision en tareas propias antes de elegir configuracion de produccion.

## Benchmarks y rendimiento

El autor publica medidas de inferencia sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificacion simple, kernels trazados, `ttnn 0.83.0`). La paridad codiciosa fue de 32/32 frente al modelo de referencia en 1 chip, TP2 y bfp8-packed con TP4.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| bfp4-packed | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| bfp4-packed | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| bfp8-packed | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| bfp8-packed | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| bfp8-packed | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

No se han publicado resultados de benchmarks de calidad de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La unica metrica de calidad reportada es la divergencia KL frente al modelo base: 0,0342 para bfp4-packed y 0,0010 para bfp8-packed, sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano.

## Requisitos de hardware

- Hardware principal: aceleradores Tenstorrent Tensix, medidos sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP). El modelo esta empaquetado en teselas Tensix y esta disenado para ejecutarse con `tensix-runner` v0.2.0 o posterior; no es directamente cargable por transformadores sin desempaquetar antes a bf16.
- Tamano en disco: 7,164 GB para `bfp4-packed` y 9,881 GB para `bfp8-packed`; el repositorio completo ocupa 14,5 GB, consistente con incluir ambas carpetas.
- Configuraciones verificadas: 1 chip, 2 chips en tensor parallelism (TP2) y 4 chips (TP4) para ambas carpetas.
- Rendimiento de prefill y decodificacion: 3.864 a 7.859 tok/s en pp512 y 53,64 a 109,79 tok/s en tg128, segun carpeta y numero de chips (ver tabla anterior).
- Consumo y eficiencia: entre 80,8 W y 239,1 W segun configuracion; la mayor eficiencia energetica se obtiene en un solo chip con bfp4 (1,109 J/token).
- GPU convencionales (A100, H100, RTX 4090) y herramientas del ecosistema CUDA (vLLM, llama.cpp, Ollama, TGI) no son compatibles con esta exportacion en su formato actual; para usarlas habria que desempaquetar los pesos a bf16 y recargar el modelo base.
- No se han publicado cifras de VRAM (al no haber versión para GPU) ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B-Tenstorrent-Tensix-BFP4 (este) | 8,2 B | 32.768 (131.072 con YaRN) | BFP en tiles Tensix; `tensix-runner` | KL 0,0342 (bfp4) / 0,0010 (bfp8) frente al base | Apache 2.0 | Repositorio con 2 descargas, 0 likes |
| Qwen/Qwen3-8B (base) | 8,2 B | 32.768 (131.072 con YaRN) | safetensors bf16; Transformers | Referencia | Apache 2.0 | Original de Qwen, ampliamente usado |
| Qwen3-8B en cuantizacion GGUF/4-bit (ecosistema llama.cpp y compania) | 8,2 B | Igual que el base | GGUF, GPTQ, AWQ; CUDA/CPU | No disponible en esta informacion | Apache 2.0 (segun base) | Amplia en Hugging Face |
| Otros modelos 8B para NPU no-GPU | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay datos publicados de sesgos,toxicidad o evaluaciones de alineacion especificas para esta exportacion; hereda lo que aplique a Qwen3-8B.
- Riesgo de alucinacion propio de un modelo 8B denso; no se ha medido su tasa de alucinacion en esta exportacion.
- La cuantizacion bfp4 introduce una degradacion medible (KL media 0,0342 frente a 0,0010 en bfp8) que puede afectar a tareas sensibles a precision numerica, como matematicas o generacion de codigo de larga longitud; conviene validar con una bateria propia.
- La lista de idiomas no esta detallada en el repositorio; aunque Qwen declara mas de 100 idiomas, no hay verificacion independiente para la version cuantizada.
- La licencia Apache 2.0 permite uso comercial; los cambios respecto al modelo base deben consultarse en el archivo `NOTICE` del repositorio.
- Requiere `tensix-runner` v0.2.0 o posterior y hardware Tensix; no es ejecutable directamente en GPUs ni en el flujo estandar de transformers sin desempaquetar a bf16, lo que anula la ventaja de compresion.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El repositorio tiene muy poca traccion (2 descargas, 0 likes, actualizado en diciembre de 2026) y el modelo base tiene fecha de referencia de mayo de 2025; es un artefacto experimental, no un despliegue con soporte.
- El recuento de parametros no esta verificado por el autor del repositorio; los valores de 8,2 B y 6,95 B provienen de la documentacion de Qwen3-8B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-8B
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq (empaquetado y desempaquetado): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- README upstream de Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Paper de block floating point (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de Qwen3 (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
