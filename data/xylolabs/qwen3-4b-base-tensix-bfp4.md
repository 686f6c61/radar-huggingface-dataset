# Xylolabs/Qwen3-4B-Base-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-4B-Base-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Base de Alibaba Qwen, adaptada especificamente para el acelerador Tensix de Tenstorrent (Blackhole y Wormhole). El modelo original es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave-valor) y una ventana de contexto de 32.768 tokens. La cuantizacion emplea formatos de bloque flotante `bfloat4_b` y `bfloat8_b` almacenados como tiles de Tensix, con dos carpetas separadas segun la precision.

La relevancia de esta ficha radica en que no es un modelo generico de Hugging Face: es un artefacto de despliegue para hardware de Tenstorrent, con metricas de rendimiento medidas en TT-QuietBox 2 (Blackhole p300c) y una fidelidad verificada frente a BF16 (KL media de 0,04765 para bfp4 y 0,00126 para bfp8 sobre 8.184 posiciones de texto en ingles y coreano). Se publica bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32Q/8KV, qk layernorm |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` (bfp4-packed) y `bfloat8_b` (bfp8-packed), block floating point en tiles Tensix |
| Idiomas soportados | No disponible en la ficha del autor; el modelo base se entreno sobre 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (bfp4-packed: 3,607 GB; bfp8-packed: 5,424 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base se preentreno sobre 36 billones de tokens en 119 idiomas, con un corpus que incluye codigo, STEM, razonamiento, libros, datos multilingues y datos sinteticos. El entrenamiento se estructuro en tres etapas: la primera centrada en modelado de lenguaje y conocimiento general, la segunda en razonamiento (STEM, codigo y logica) y la tercera en comprension de contexto largo, extendiendo las secuencias hasta 32.000 tokens. Se aplicaron tecnicas de estabilidad como qk layernorm y ajuste de hiperparametros guiado por leyes de escala.

La cuantizacion de Xylolabs no es una cuantizacion estandar de pesos: convierte las matrices de atencion y MLP a formatos de bloque flotante (`bfloat4_b` o `bfloat8_b`) y las almacena como tiles nativos de Tensix, dejando el resto de tensores en BF16. La fidelidad se evalua con divergencia KL frente a BF16 sobre 8.184 posiciones de texto plano en ingles y coreano, y la decodificacion greedy coincide con Transformers en 32 de 32 casos en configuraciones de 1, 2 y 4 chips (PCC minimo por capa >= 0,999965).

## Capacidades

- Generacion de texto autoregresiva en modo base (no es un modelo instruct ni chat).
- Razonamiento, codigo, matematicas y conocimiento general heredados del preentrenamiento de Qwen3.
- Capacidad multilingue amplia (119 idiomas en el modelo base), aunque la evaluacion de la cuantizacion solo cubre ingles y coreano.
- Contexto largo de hasta 32.768 tokens.
- No incluye tool calling, function calling ni modo de razonamiento explicito, al tratarse de un checkpoint base.
- No dispone de vision ni audio.
- Ejecucion optimizada en hardware Tenstorrent mediante `tensix-runner`, con soporte de traced decode y tensor parallelism (TP2/TP4 con `FABRIC_1D_RING`).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado en tiles Tensix y se ejecuta con `tensix-runner` sobre Blackhole (TT-QuietBox 2), con throughput medido de 113,83 tokens/s en bfp4 a 1 chip y 154,94 tokens/s a 2 chips (tg128).
- Inferencia de bajo consumo energetico: el formato bfp4 reporta 0,616 J/token a 1 chip y 77,1 W en regimen estable, adecuado para entornos con restricciones termicas o de potencia.
- Generacion de texto en ingles y coreano: la cuantizacion se valido con KL sobre 8.184 posiciones de texto plano en ambos idiomas, por lo que es la combinacion con fidelidad verificada.
- Fine-tuning posterior sobre hardware Tenstorrent: al ser un checkpoint base, sirve como punto de partida para ajuste supervisado o RLHF en tareas especificas antes de cuantizar.
- Prototipado de pipelines de generacion con contexto de 32.000 tokens: util para resumen de documentos largos o analisis de codigo en repositorios medianos.
- Evaluacion comparativa de precisiones: las dos carpetas (bfp4 y bfp8) permiten medir el compromiso entre tamano (3,607 GB frente a 5,424 GB) y fidelidad (KL 0,04765 frente a 0,00126).
- Investigacion en cuantizacion de bloque flotante: el repositorio `tensix-bfp-gptq` y la herramienta de desempaquetado a BF16 permiten reproducir y extender el metodo.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, relojes de stock, batch 1, traced decode, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 5.298,56 | 113,83 | 92,00 | 125,10 | 77,1 | 0,616 |
| bfp4-packed | 2 | 8.107,77 | 154,94 | 129,04 | 170,69 | 128,9 | 0,755 |
| bfp4-packed | 4 | 7.824,92 | 146,73 | 124,72 | 160,68 | 204,1 | 1,270 |
| bfp8-packed | 1 | 4.116,11 | 84,53 | 64,85 | 88,64 | 80,9 | 0,913 |
| bfp8-packed | 2 | 6.530,79 | 121,69 | 104,40 | 130,29 | 135,6 | 1,041 |
| bfp8-packed | 4 | 7.692,98 | 131,67 | 113,68 | 143,78 | 225,5 | 1,568 |

Fidelidad frente a BF16 (KL media sobre 8.184 posiciones en ingles y coreano): 0,04765 para bfp4-packed y 0,00126 para bfp8-packed. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: 3,607 GB para bfp4-packed y 5,424 GB para bfp8-packed (tamanos empaquetados); el repositorio completo ocupa 7,5 GB.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c y, segun las etiquetas, Wormhole). No esta pensado para GPU NVIDIA ni consumer.
- No cabe en GPU consumer en su formato nativo, ya que los pesos estan en tiles Tensix; para uso en GPU seria necesario desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` y disponer de al menos 8 GB de VRAM.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner, commit ce67aea o posterior) y la guia del Model Zoo de Xylolabs. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla anterior, entre 84,53 y 154,94 tokens/s en tg128 segun carpeta y numero de chips; pp512 entre 4.116,11 y 8.107,77 tokens/s.
- Eficiencia energetica: de 0,616 a 1,568 J/token segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tensix-BFP4 | 4,0B | 32.768 | Tiles Tensix bfp4/bfp8 | Apache 2.0 | Tenstorrent Blackhole/Wormhole |
| Qwen/Qwen3-4B-Base | 4,0B | 32.768 | safetensors BF16 | Apache 2.0 | GPU/CPU genericos |
| Qwen/Qwen3-4B | 4,0B | 32.768 | safetensors BF16 | Apache 2.0 | GPU/CPU genericos (instruct) |

La diferencia principal frente al modelo base es el formato de pesos y el ecosistema de ejecucion: la version de Xylolabs solo es directamente ejecutable en hardware Tenstorrent, mientras que el checkpoint original de Qwen funciona con `transformers`, vLLM o llama.cpp. La version Qwen3-4B (sin sufijo Base) es un modelo instruct con modo de razonamiento, ausente en este artefacto.

## Limitaciones y advertencias

- Es un checkpoint base: no esta alineado para instrucciones ni conversacion; requiere fine-tuning o prompting adecuado.
- La cuantizacion a bfp4 introduce una divergencia KL de 0,04765 frente a BF16, notablemente superior a la de bfp8 (0,00126); para tareas sensibles a la precision conviene usar bfp8.
- La evaluacion de fidelidad solo cubre ingles y coreano; el comportamiento en otros idiomas del modelo base no esta verificado tras la cuantizacion.
- Dependencia estricta del ecosistema Tenstorrent (`tensix-runner`, `tt-metal`, `ttnn`): no hay soporte documentado en GPUs NVIDIA, AMD ni en runtimes estandar.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- El recuento de descargas es muy bajo (47) y no hay likes, lo que indica poca validacion externa.
- Riesgo de alucinacion propio de un modelo de 4B en modo base, sin datos especificos de evaluacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben respetarse (archivos LICENSE y NOTICE incluidos).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia: https://arxiv.org/abs/2505.09388
