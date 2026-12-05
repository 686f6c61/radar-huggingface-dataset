# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 es una cuantización del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una redistribucion de los pesos del modelo base de Microsoft en formatos de coma flotante por bloques (block floating point) que el hardware Tensix puede consumir directamente a traves de la pila tt-metal y ttnn. El modelo base es un transformer denso de 4.450 millones de parametros, especializado en razonamiento de varios pasos, con contexto de 128.000 tokens (dato del modelo base de Microsoft; no se repite en la model card de la cuantización).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de razonamiento de ~4,5 mil millones de parametros sobre aceleradores Tenstorrent en lugar de GPU, con un tamaño empaquetado de 3,444 GB frente a los 7,67 GB del BF16 original. La cuantización aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, manteniendo el resto en bf16, con una divergencia media de KL de 1,162884 frente al BF16 medida sobre 16.192 posiciones de texto en ingles y coreano.

El repositorio tiene 203 descargas, licencia MIT heredada del modelo base y solo declara soporte de ingles. Es una pieza de infraestructura para quien despliegue Phi-4-mini-reasoning en hardware Tenstorrent, no una alternativa generalista a los pesos originales de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-reasoning); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 4.450.618.368 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card de la cuantizacion (el modelo base de Microsoft declara 128.000 tokens) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); carpeta unica `bfp4/` |
| Idiomas soportados | Ingles (declarado); la evaluacion KL incluye tambien coreano |
| Licencia | MIT (heredada del modelo base); scripts `pack_tensix.py` y `verify_grid.py` bajo Apache-2.0 |
| Formato de pesos | safetensors con index (`model.safetensors.index.json`) y metadatos de cuantizacion (`quant4.json`) |

## Arquitectura y entrenamiento

La cuantizacion no modifica la topologia del modelo base: se mantiene el transformer denso de Phi-4-mini-reasoning con 4.450.618.368 parametros. Lo que cambia es la representacion numerica de los pesos. Las capas MLP se almacenan en bfloat4_b (bloque de coma flotante de 4 bits con exponente compartido por bloque) y las capas de atencion en bfloat8_b; el resto de tensores permanece en bf16. El repositorio incluye un fichero `quant4.json` que mapea capa por capa el formato aplicado, y un `model.safetensors.index.json` que resuelve en que shard vive cada tensor.

El pipeline de cuantizacion es GPTQ, segun el repositorio de codigo referenciado (`tensix-bfp-gptq`). No hay entrenamiento adicional ni ajuste fino: los datos de entrenamiento son los del modelo base de Microsoft, no documentados en esta model card. La innovacion tecnica relevante es el empaquetado nativo para Tensix: los tensores se transpongan y se convierten a `ttnn.TILE_LAYOUT` con dtypes `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, y se ofrece un script de verificacion (`verify_grid.py`) que comprueba la ida y vuelta de los valores empaquetados, con la opcion `--device` para validar contra la NPU real.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-mini-reasoning; el modelo base emplea etiquetas think para separar el razonamiento de la respuesta final.
- Razonamiento matematico y resolucion de problemas encadenados, proposito principal del modelo base.
- Generacion y comprension de codigo, segun las capacidades declaradas del modelo base de Microsoft.
- Ejecucion sobre NPU Tenstorrent Tensix mediante ttnn y tt-metal, con carga directa de los tensores cuantizados.
- Compatibilidad con `transformers` para inspeccion y ejecucion en CPU/GPU con `dtype="bfloat16"` y `device_map="auto"`.
- Plantilla de chat disponible via `apply_chat_template`.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Cobertura multilingue limitada: solo ingles declarado, aunque la evaluacion KL incluye coreano.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4/` en una NPU Tensix para servir Phi-4-mini-reasoning sin GPU, usando `ttnn.as_tensor` con `ttnn.bfloat4_b` y `ttnn.DRAM_MEMORY_CONFIG`. Es el escenario para el que existe esta publicacion.
- Razonamiento matematico en entornos con restricciones de memoria: los 3,444 GB empaquetados frente a 7,67 GB en BF16 permiten alojar el modelo en nodos con DRAM limitada en la NPU.
- Validacion de pipelines de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar que el empaquetado block floating point reproduce los valores originales antes de pasar a produccion.
- Investigacion sobre degradacion por cuantizacion: la metrica de KL (1,162884 frente a BF16, 1,147011 para Q4_K_M de llama.cpp) sirve para comparar estrategias de cuantizacion sobre el mismo modelo base.
- Prototipado de asistentes de razonamiento en ingles: con `transformers` y `device_map="auto"` se puede iterar sobre la plantilla de chat y las etiquetas think antes de portar a Tensix.
- Evaluacion comparativa de hardware: al existir equivalentes en BF16 y Q4_K_M, permite medir latencia y throughput de Tensix frente a llama.cpp sobre el mismo modelo.

## Benchmarks y rendimiento

La model card solo publica la divergencia media de KL frente a BF16, no resultados de tareas estandar (MMLU, HumanEval, GSM8K).

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atencion bfloat8_b) | 3,444 | 1,162884 |
| BF16 (modelo base) | 7,67 | 0 |
| Q4_K_M (llama.cpp) | 2,486 | 1,147011 |

La KL se calcula sobre 16.192 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: 3,444 GB de pesos empaquetados en `bfp4/`; el BF16 de referencia ocupa 7,67 GB. Hay que sumar el coste de activaciones y cache KV, no cuantificada.
- Hardware objetivo: NPU Tenstorrent Tensix mediante ttnn y tt-metal; el codigo de ejemplo abre dispositivo con `ttnn.open_device(device_id=0)`.
- GPU: no se especifican modelos recomendados; la carga en `transformers` con `dtype="bfloat16"` requiere memoria suficiente para los pesos en bf16 (aproximadamente 8,9 GB de repo, 7,67 GB de pesos BF16).
- GPU de consumo: no confirmado en la informacion disponible; por tamano, los pesos BF16 no caben en GPUs de 8 GB y si en tarjetas de 12 GB o mas, pero el autor no lo valida.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix (ruta principal), `transformers` para inspeccion y ejecucion generica, y scripts propios de empaquetado y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (bfp4) | 4,45 B | No disponible en la card (128k en el base) | safetensors bfp4/bfp8/bf16 | MIT | Hugging Face, 203 descargas |
| microsoft/Phi-4-mini-reasoning (BF16) | 4,45 B | 128.000 tokens (modelo base) | safetensors BF16 | MIT | Hugging Face |
| Phi-4-mini-reasoning Q4_K_M (llama.cpp) | 4,45 B | 128.000 tokens (modelo base) | GGUF Q4_K_M | MIT | Via conversion llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos, porque la model card no ofrece alternativas de otros autores. La diferencia relevante es el destino de hardware: bfp4 para Tensix, BF16 para GPU/CPU, Q4_K_M para llama.cpp.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL media de 1,162884 frente a BF16, ligeramente superior a la de Q4_K_M (1,147011) pese a ocupar mas espacio (3,444 GB frente a 2,486 GB).
- Solo se declara ingles; el rendimiento en otros idiomas no esta garantizado, aunque la evaluacion KL incluya coreano.
- Los pesos estan pensados para Tensix; ejecutarlos en GPU o CPU via `transformers` funciona pero no aprovecha el formato block floating point y obliga a materializar bf16.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales en esta card.
- Sesgos del modelo base no evaluados ni documentados en esta publicacion.
- La licencia MIT se hereda del modelo base, pero los scripts de empaquetado son Apache-2.0; hay que respetar ambas.
- El repositorio se renombro el 2026-11-27 y los ficheros se movieron a `bfp4/`; rutas antiguas pueden fallar.
- No se declaran capacidades de tool calling ni de agentes; no asumirlas en produccion sin validacion.
- El contexto maximo no se reafirma en esta card: verificar contra el modelo base antes de disenar prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
