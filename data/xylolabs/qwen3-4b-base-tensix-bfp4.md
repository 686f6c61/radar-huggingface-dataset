# Xylolabs/Qwen3-4B-Base-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tensix-BFP4 es una version cuantizada en bloque (block floating point) del modelo Qwen/Qwen3-4B-Base, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante tt-metal, ttnn y tt-forge. El modelo base es un transformer causal denso de 4.000 millones de parametros, 3.600 millones sin embeddings, 36 capas y atencion GQA (32 cabezas de consulta y 8 de clave/valor) con una ventana de contexto de 32.768 tokens.

El problema que resuelve es la brecha entre los formatos de cuantizacion habituales (GGUF, AWQ, GPTQ) y los tiles nativos de Tenstorrent, que requieren formatos `bfloat4_b` y `bfloat8_b`. Xylolabs publica dos carpetas empaquetadas: `bfp4-packed` (atencion y MLP en `bfloat4_b`, resto en BF16, 3,607 GB) y `bfp8-packed` (atencion y MLP en `bfloat8_b`, 5,424 GB). Cada formato va en su propia carpeta para simplificar el despliegue en `tensix-runner`.

Es relevante ahora porque permite ejecutar un modelo de 4B en hardware Tenstorrent con fidelidad controlada: la divergencia media de KL frente a BF16 es de 0,04765 en `bfp4-packed` y 0,00126 en `bfp8-packed`, medida sobre 8.184 posiciones de texto plano en ingles y coreano. Ademas, publica cifras de rendimiento y energia por token en Blackhole p300c, algo poco frecuente en cuantizaciones de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 cabezas KV) y qk layernorm |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` en atencion y MLP; tensores restantes en BF16; empaquetado en tiles Tensix |
| Idiomas soportados | 119 idiomas en el corpus de preentrenamiento del modelo base; la evaluacion de KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed` y `bfp8-packed`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Base: 36 capas, atencion GQA con 32 cabezas de consulta y 8 de clave/valor, qk layernorm en todas las capas y modelo causal denso de 4,0B de parametros totales (3,6B sin contar embeddings). El preentrenamiento de Qwen3 se realizo sobre 36 billones de tokens en 119 idiomas, con un mix mas denso de datos de codigo, STEM, razonamiento, libros, contenido multilingue y datos sinteticos que Qwen2.5. El proceso consta de tres etapas: la primera centrada en modelado de lenguaje y conocimiento general, la segunda orientada a razonamiento (STEM, codigo, logica) y la tercera de extension de contexto hasta 32.000 tokens. El modelo publicado aqui es de tipo Base, es decir, solo preentrenado, sin etapas de postentrenamiento tipo RLHF o DPO; no se menciona decodificacion especulativa ni attention linear.

La innovacion de esta publicacion es la receta de cuantizacion por bloques (block floating point) aplicada sobre los tiles de Tenstorrent, implementada en `tensix-bfp-gptq`. Se cuantizan exclusivamente las capas de atencion y MLP a `bfloat4_b` o `bfloat8_b` y se mantienen los tensores restantes en BF16, con los pesos almacenados directamente como tiles Tensix para evitar transformaciones en tiempo de carga. El rendimiento se ha validado contra Transformers: la decodificacion greedy coincide en 32 de 32 casos con 1, 2 y 4 chips, y el PCC minimo por capa es >= 0,999965.

## Capacidades

- Generacion de texto autoregresiva a partir de un modelo base de preentrenamiento (sin instrucciones ajustadas).
- Razonamiento y conocimiento general derivados del preentrenamiento de Qwen3 en 36 billones de tokens.
- Capacidad de codigo y STEM heredada de la etapa 2 de Qwen3 y del mix de datos.
- Comprension de contexto largo hasta 32.768 tokens gracias a la extension de secuencias de la etapa 3.
- Multilingue: 119 idiomas cubiertos en el corpus de preentrenamiento (sin evaluacion publicada por idioma en esta ficha).
- Ejecucion en hardware Tenstorrent Blackhole (p300c) y Wormhole como tiles (`bfloat4_b` y `bfloat8_b`), con soporte para 1, 2 y 4 chips.
- Compatibilidad con `tensix-runner` (v0.2.0 o superior) y con la libreria `transformers` tras desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack`.
- No se declara soporte de tool calling, function calling, modo thinking, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en appliances Tenstorrent: cargar las tiles `bfp4-packed` directamente en un TT-QuietBox 2 (1, 2 o 4 chips) con `tensix-runner` para servicios de generacion de texto en local con bajo consumo (77,1 W y 0,616 J/token en 1 chip con bfp4).
- Servicios de bajo latencia en produccion: con 113,83 tok/s de generacion (tg128) en un chip Blackhole p300c usando bfp4, es adecuado para respuestas cortas y tareas interactivas que requieran baja huella energetica.
- Evaluacion de calidad de cuantizacion: el par `bfp4-packed` / `bfp8-packed` permite comparar la fidelidad frente a BF16 (KL 0,04765 frente a 0,00126) y elegir el punto de la curva calidad/energia para investigacion reproducible en `ttnn`/`tt-metal`.
- Fine-tuning o adaptacion posterior (LoRA) tras desempaquetar los pesos a BF16: el modelo base sin postentrenamiento es el punto de partida habitual para adaptar Qwen3-4B a dominios especificos antes de volver a empaquetar.
- Procesamiento de documentos largos (hasta 32.768 tokens): resumen y extraccion sobre contratos, informes o articulos usando el contexto extendido de la etapa 3 de Qwen3.
- Generacion de codigo y analisis tecnico: el modelo base soporta generacion de codigo como tarea de modelado de lenguaje; necesita instrucciones (few-shot o prompts estructurados) al no estar ajustado.
- Prototipado de pipelines multilingues: el corpus de 119 idiomas permite pruebas iniciales de generacion en varios idiomas, especialmente ingles y coreano (evaluados en la tabla de KL).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2), 180 W TDP, relojes de stock, batch 1, decode trazado, MTP desactivado, ttnn 0.83.0; 1 chip con `tensix-runner` del 14-15 de diciembre de 2026, 2 y 4 chips con TP2/TP4 `FABRIC_1D_RING` del 17-18 de diciembre de 2026.

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.298,56 | 113,83 | 92,00 | 125,10 | 77,1 | 0,616 |
| `bfp4-packed/` | 2 | 8.107,77 | 154,94 | 129,04 | 170,69 | 128,9 | 0,755 |
| `bfp4-packed/` | 4 | 7.824,92 | 146,73 | 124,72 | 160,68 | 204,1 | 1,270 |
| `bfp8-packed/` | 1 | 4.116,11 | 84,53 | 64,85 | 88,64 | 80,9 | 0,913 |
| `bfp8-packed/` | 2 | 6.530,79 | 121,69 | 104,40 | 130,29 | 135,6 | 1,041 |
| `bfp8-packed/` | 4 | 7.692,98 | 131,67 | 113,68 | 143,78 | 225,5 | 1,568 |

Fidelidad frente a BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 3,607 | 0,04765 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 5,424 | 0,00126 |

La divulgacion de la KL media se ha calculado sobre 8.184 posiciones de texto plano en ingles y coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- No se dispone de estimacion oficial de VRAM. El tamano empaquetado es de 3,607 GB (`bfp4-packed`) y 5,424 GB (`bfp8-packed`); el repositorio completo ocupa 7,5 GB. Es un dato de referencia de almacenamiento, no de VRAM.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2); el modelo card tambien cita Wormhole. Escalado verificado con 1, 2 y 4 chips (TP2/TP4 con `FABRIC_1D_RING`).
- No se documenta ejecucion en GPU de consumo (RTX 4090 y similares) ni en A100/H100; los pesos estan empaquetados como tiles Tensix y requieren desempaquetar a BF16 para usarlos en `transformers`.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) para ejecucion nativa; `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq` para convertir a BF16 y usarlo con `transformers`.
- Latencia y throughput: en 1 chip Blackhole p300c, `bfp4-packed` y `bfp8-packed` respectivamente: tg128 de 113,83 y 84,53 tok/s; pp512 de 5.298,56 y 4.116,11; d4096 de 92,00 y 64,85; d4094? En steady de 125,10 y 88,64 tok/s. En 2 chips bfp4 se alcanza tg128 de 154,94 tok/s con 128,9 W. En 4 chips el throughput baja ligeramente frente a 2 chips (146,73 tok/s bfp4) y el coste logistico sube a 1,270 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Calidad frente a BF16 | Licencia |
|---|---:|---:|---|---|---|
| Qwen3-4B-Base-Tensix-BFP4 (`bfp4-packed`) | 4,0B | 32.768 | `bfloat4_b` en tiles Tensix, Tenstorrent | KL 0,04765 | Apache 2.0 |
| Qwen3-4B-Base-Tensix-BFP4 (`bfp8-packed`) | 4,0B | 32.768 | `bfloat8_b` en tiles Tensix, Tenstorrent | KL 0,00126 | Apache 2.0 |
| Qwen/Qwen3-4B-Base (BF16) | 4,0B | 32.768 | Safetensors BF16, GPU/CPU con transformers | Referencia (0) | Apache 2.0 |
| Qwen3-4B cuantizado a 4 bits (GGUF/AWQ/GPTQ) | 4,0B | 32.768 | Formatos de proposito general, x86 y CUDA | No disponible comparativo directo | Apache 2.0 |

No se proporcionan datos de otras cuantizaciones del modelo base en la informacion disponible, por lo que la comparativa se restringe a las dos variantes publicadas y al modelo original.

## Limitaciones y advertencias

- Modelo Base: no esta ajustado con instrucciones, RLHF ni DPO. No debe usarse como asistente conversacional sin adaptacion previa.
- La KL media publicada (0,04765 en bfp4) se ha medido sobre 8.184 posiciones de texto en ingles y coreano; no hay evaluacion de calidad por tarea ni para otros idiomas, por lo que el impacto real en produccion puede variar.
- Los pesos estan empaquetados como tiles Tensix; para usar el modelo en GPU o CPU es necesario desempaquetar a BF16 con `tensix_bfp.packed unpack`, con lo que se pierde la ventaja de compresion.
- No se dispone de estimacion oficial de VRAM ni de rendimiento en GPU. Las cifras de throughput y energia corresponden exclusivamente a Blackhole p300c en condiciones concretas (ttnn 0.83.0, MTP desactivado, batch 1) y pueden no reproducirse con otras versiones o configuraciones.
- En 4 chips el rendimiento por chip baja frente a 2 chips y el coste por token sube (1,270 J/token frente a 0,755 J/token en bfp4); el escalado no es lineal.
- La licencia es Apache 2.0 heredada del modelo base, con cambios declarados en el archivo `NOTICE`; conviene revisar ese archivo antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.
- Riesgo de alucinacion y sesgos tipicos de un modelo de 4B preentrenado sobre corpus web multilingue; no se documentan analisis de sesgo especificos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-tenstorrent-tensix/
- Paper de referencia Qwen3: https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Archivo de comparativas de cuantizacion: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
