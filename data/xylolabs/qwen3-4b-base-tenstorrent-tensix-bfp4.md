# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4` es una version cuantizada del modelo base denso Qwen3-4B-Base de Alibaba Qwen, redistribuida por Xylolabs como proyecto comunitario independiente para hardware Tenstorrent (arquitectura Tensix). El modelo conserva la arquitectura original de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas y 32.768 tokens de contexto, pero los pesos de atencion y MLP se almacenan en formato de bloque de coma flotante propietario de Tensix (`bfloat4_b` o `bfloat8_b` segun la carpeta), mientras el resto de tensores permanecen en BF16.

El repositorio publica dos variantes empaquetadas: `bfp4-packed/` (3,607 GB, con una divergencia media KL de 0,04765 frente a BF16) y `bfp8-packed/` (5,424 GB, KL de 0,00126). La relevancia de esta ficha radica en que permite ejecutar un LLM de 4B en chips Tenstorrent Blackhole (`p300c`, 180 W TDP) con decodificacion greedy identica a Transformers en 32/32 tokens y un throughput sostenido de 125,10 tok/s en la variante de 4 bits, con un consumo energetico de 0,616 J/token. No es un modelo nuevo ni un fine-tune: es un artefacto de despliegue especializado para el stack `tt-metal`/`ttnn`/`tt-forge`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV, qk layernorm |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` (bfp4-packed) y `bfloat8_b` (bfp8-packed); tensores restantes en BF16 |
| Idiomas soportados | No disponible en esta ficha; el modelo base Qwen3 se entreno sobre 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Base: un transformer causal denso con 36 capas, atencion con grouped-query attention (32 cabezas de consulta y 8 de clave/valor) y qk layernorm, una de las mejoras introducidas en la generacion Qwen3. El modelo base se preentreno sobre 36 billones de tokens en 119 idiomas en tres fases: la primera de modelado general, la segunda centrada en razonamiento (STEM, codigo y logica) y la tercera de extension de contexto hasta 32.768 tokens. No se trata de un modelo instruct, sino de un checkpoint de preentrenamiento sin RLHF ni DPO.

La capa especifica de este repositorio es la cuantizacion a bloques Tensix. Xylolabs aplica GPTQ para cuantizar las matrices de atencion y MLP a `bfloat4_b` o `bfloat8_b`, dejando el resto de tensores en BF16, y empaqueta el resultado como tiles nativos de Tensix. La validacion reportada incluye una divergencia KL media de 0,04765 (bfp4) y 0,00126 (bfp8) sobre 8.184 posiciones de texto en ingles y coreano, y una correlacion PCC superior a 0,9999 en las capas 0, 18 y 35. En Blackhole p300c, la decodificacion greedy coincide con Transformers en 32 de 32 tokens para ambas carpetas.

## Capacidades

- Generacion de texto autoregresiva en modo base (no instruct): completa prompts, no sigue instrucciones por defecto.
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3, con especial enfasis en STEM, codigo y datos sinteticos.
- Capacidades multilingues amplias (119 idiomas en el modelo base), aunque la validacion de cuantizacion solo cubre ingles y coreano.
- Soporte de contexto largo hasta 32.768 tokens, gracias a la tercera fase de preentrenamiento de Qwen3.
- No incluye modo thinking, tool calling, function calling, vision ni audio: es un checkpoint base sin post-entrenamiento de instrucciones.
- Ejecucion en hardware Tenstorrent mediante `tensix-runner`, con kernels en `tt-metal`/`ttnn` y trazado de decodificacion.

## Casos de uso

- Evaluacion de hardware Tenstorrent en produccion: usar `bfp4-packed` para medir throughput sostenido (125,10 tok/s) y energia por token (0,616 J/tok) en un chip Blackhole p300c, comparando con `bfp8-packed` (88,64 tok/s, 0,913 J/tok) para decidir el punto de equilibrio precision/eficiencia.
- Generacion de texto en el borde (edge) con presupuesto termico: el modelo cabe en un unico chip de 180 W TDP, lo que lo hace adecuado para cajas de inferencia TT-QuietBox 2 con restricciones de consumo.
- Fine-tuning posterior sobre el checkpoint base: al ser un modelo base en BF16 (tras desempaquetar con `tensix_bfp.packed unpack`), sirve como punto de partida para ajustes especificos de dominio antes de recuantizar.
- Prototipado de pipelines de completado de codigo o documentacion: con 32k de contexto puede procesar ficheros completos y generar continuaciones, siempre que se proporcione el formato de prompt adecuado al ser un modelo base.
- Investigacion sobre cuantizacion de bloque en coma flotante: el repositorio publica `BENCHMARKS.md` con KL por carpeta, util para estudiar el impacto de `bfloat4_b` frente a `bfloat8_b` en un transformer de 4B.
- Validacion de kernels `ttnn`/`tt-forge`: los tests de PCC en las capas 0, 18 y 35 y la coincidencia greedy 32/32 con Transformers permiten usar el modelo como caso de regresion en el desarrollo del stack.
- Despliegue en entornos air-gapped sobre Tenstorrent: al ser un artefacto autocontenido con licencia Apache 2.0, se puede distribuir internamente sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.298,56 | 113,83 | 92,00 | 125,10 | 77,1 | 0,616 |
| `bfp8-packed/` | 1 | 4.116,11 | 84,53 | 64,85 | 88,64 | 80,9 | 0,913 |

Calidad de cuantizacion:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 | PCC minimo en capas 0/18/35 | Coincidencia greedy |
|---|---:|---:|---:|---:|
| `bfp4-packed/` | 3,607 | 0,04765 | >= 0,999988 | 32/32 |
| `bfp8-packed/` | 5,424 | 0,00126 | >= 0,999979 | 32/32 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta ficha; el modelo base Qwen3-4B-Base remite al blog de Qwen para evaluaciones detalladas.

## Requisitos de hardware

- VRAM/espacio de pesos: 3,607 GB para `bfp4-packed` y 5,424 GB para `bfp8-packed` (tamanos empaquetados en tiles Tensix). El repo completo ocupa 7,5 GB.
- Hardware objetivo: chips Tenstorrent Blackhole, concretamente `p300c` (180 W TDP); el autor menciona TT-QuietBox 2 como plataforma de referencia.
- No cabe en GPU consumer en su formato nativo: los pesos estan empaquetados como tiles Tensix y requieren `tensix-runner` o desempaquetado a BF16 con `tensix_bfp.packed unpack` para usarse en otro hardware.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) con `ttnn 0.83.0` y `tt-metal`; el flujo de descarga es `hf download Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Latencia y throughput: 5.298,56 tok/s en prefill de 512 tokens (bfp4) y 125,10 tok/s de decodificacion sostenida; 0,616 J/token en la variante de 4 bits.
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama ni TGI para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 (este) | 4,0B | 32.768 | Tiles Tensix BFP4/BFP8, Tenstorrent Blackhole | Apache 2.0 | Hugging Face, 99 descargas |
| Qwen/Qwen3-4B-Base | 4,0B | 32.768 | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face (oficial) |
| Qwen3-4B (instruct) | 4,0B | 32.768 | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face (oficial) |

La comparativa con otras cuantizaciones (GPTQ, AWQ, GGUF) para Qwen3-4B no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo oficial es el formato de pesos y el hardware objetivo: este artefacto solo es directamente ejecutable en Tenstorrent, mientras que el Qwen3-4B-Base oficial funciona en GPUs convencionales con `transformers>=4.51.0`.

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento de instrucciones: no responde bien a prompts conversacionales ni a formatos de chat sin ajuste previo.
- La cuantizacion a `bfloat4_b` introduce una divergencia KL media de 0,04765 frente a BF16, notablemente superior a la de `bfloat8_b` (0,00126); para tareas sensibles a la precision conviene usar la variante de 8 bits.
- La validacion de calidad solo cubre 8.184 posiciones de texto en ingles y coreano; el comportamiento en otros idiomas de los 119 del modelo base no esta verificado.
- Riesgo de alucinacion propio de un modelo de 4B sin RLHF; no se han publicado evaluaciones de factualidad.
- Los pesos estan empaquetados como tiles Tensix: no son cargables directamente con `transformers` ni con runtimes de GPU sin desempaquetado previo a BF16.
- Requiere versiones concretas del stack (`ttnn 0.83.0`, `tensix-runner ce67aea`, `--kernels` en `02d7470`); versiones distintas pueden romper la reproducibilidad de los resultados reportados.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base, con cambios documentados en `NOTICE`; no se detallan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
