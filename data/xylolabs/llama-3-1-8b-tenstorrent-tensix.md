# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix es una distribucion cuantizada del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs, especificamente empaquetada para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo resuelve el problema de desplegar un LLM de 8.000 millones de parametros en NPUs de Tenstorrent, que requieren formatos de bloque en coma flotante (block floating point, BFP) distintos de los habituales en GPU. Para ello, Xylolabs aplica un pipeline de cuantizacion post-entrenamiento denominado tensix-bfp-gptq, que produce pesos en bfloat4_b y bfloat8_b.

El repositorio incluye dos variantes en carpetas separadas: BFP4, que cuantiza a bfloat4_b las proyecciones de atencion y las puertas gate/up del MLP mientras mantiene la proyeccion down del MLP en bfloat8_b (6,967 GB empaquetados), y BFP8, que cuantiza atencion y MLP completos en bfloat8_b (9,517 GB empaquetados). Ambas variantes preservan el resto de tensores en bf16. La ficha es relevante para equipos que trabajen con hardware de inferencia no convencional y necesiten evaluar el coste en calidad de la cuantizacion BFP frente al formato original.

El modelo base es un transformer decoder-only de 8.000 millones de parametros con ventana de contexto de 128.000 tokens, entrenado por Meta y distribuido bajo la Llama 3.1 Community License. Esta version es el modelo preentrenado, sin plantilla de chat, por lo que su uso directo es la continuacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base Llama 3.1) |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 en tensores no cuantizados |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (con metadatos quant4.json / index.json para el empaquetado Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU en el MLP. El modelo base fue entrenado por Meta sobre un corpus multilingue de varios billones de tokens, seguido de ajuste fino supervisado y RLHF con DPO, segun la documentacion publica de Llama 3.1. Esta distribucion no reentrena ni modifica la arquitectura; solo transforma los pesos.

La innovacion tecnica de esta publicacion es el pipeline tensix-bfp-gptq, que convierte los pesos a formatos de bloque en coma flotante compatibles con tt-metal y ttnn. En BFP4, las proyecciones de atencion y las puertas gate/up del MLP pasan a bfloat4_b (bloques de 4 bits con exponente compartido), mientras que la proyeccion down del MLP se mantiene en bfloat8_b para limitar la degradacion, y el resto de tensores queda en bf16. La variante BFP8 cuantiza atencion y MLP completos a bfloat8_b. El autor reporta una divergencia KL media frente a bf16 de 0,03860 para BFP4 y 0,00095 para BFP8, calculada sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y continuacion de secuencias en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento basico y respuesta a preguntas derivados del modelo base Llama 3.1 8B.
- Generacion de codigo y matematicas, heredadas del entrenamiento de Llama 3.1.
- Capacidad multilingue limitada a los idiomas listados; el coreano aparece en la evaluacion KL pero no figura en la lista oficial de idiomas del modelo.
- No incluye plantilla de chat: es el modelo preentrenado y su uso previsto es la continuacion de texto.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en esta distribucion.
- Compatible con el ecosistema Tenstorrent (tt-metal, ttnn, tt-forge) mediante las utilidades pack_tensix.py y verify_grid.py incluidas en el repositorio.

## Casos de uso

- Inferencia en NPUs Tenstorrent: desplegar Llama 3.1 8B en aceleradores Wormhole o Blackhole usando los pesos BFP4 o BFP8, aprovechando el empaquetado nativo en bfloat4_b y bfloat8_b para reducir la huella de memoria en DRAM del dispositivo.
- Prototipado de pipelines de generacion de texto en hardware no GPU: usar la variante BFP8, con KL de 0,00095, como sustituto casi indistinguible del modelo bf16 en tareas de continuacion de texto.
- Evaluacion comparativa de cuantizacion: medir el impacto de BFP4 frente a BFP8 y frente a Q4_K_M en tareas concretas, usando el limite KL documentado como referencia de calidad.
- Investigacion en formatos de bloque en coma flotante: estudiar como afecta la cuantizacion selectiva (mantener down_proj en bfloat8_b dentro de BFP4) a la perplejidad y a la calidad de generacion.
- Generacion de texto multilingue en entornos con restricciones de memoria: el modelo cubre espanol, frances, aleman, italiano, portugues, hindi y tailandes, adecuado para tareas de redaccion o resumen en esos idiomas.
- Base para ajuste fino posterior: al conservar el resto de tensores en bf16 y mantener la estructura de Llama 3.1, sirve como punto de partida para experimentos de fine-tuning sobre hardware Tensix.
- Validacion de toolchain: usar pack_tensix.py y verify_grid.py para comprobar la integridad del empaquetado y el round-trip de valores empaquetados en el dispositivo.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Posiciones evaluadas |
|---|---|---|---|
| Xylolabs BFP4 | 6,967 | 0,03860 | 8.184 (WikiText-2 test + Wikipedia coreano) |
| Xylolabs BFP8 | 9,517 | 0,00095 | 8.184 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de calidad reportado es la divergencia KL frente a bf16.

## Requisitos de hardware

- VRAM/DRAM: la variante BFP4 ocupa 6,967 GB empaquetados y la BFP8 9,517 GB; el repositorio completo ocupa 30,0 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal y ttnn.
- GPU consumer: no se documenta compatibilidad con GPU consumer; el empaquetado esta pensado para Tensix, aunque la carga con transformers y dtype bfloat16 es posible en GPU con memoria suficiente (mas de 16 GB para el modelo completo en bf16).
- Opciones de despliegue: ttnn (open_device, as_tensor con TILE_LAYOUT y DRAM_MEMORY_CONFIG), tt-forge; la carga via transformers AutoModelForCausalLM se documenta para inspeccion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix (Xylolabs) | 8.000 M | 128.000 | BFP4 / BFP8 para Tensix | Llama 3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B | 8.000 M | 128.000 | bf16 original | Llama 3.1 | Hugging Face |
| Llama 3.1 8B en Q4_K_M (referencia citada) | 8.000 M | 128.000 | GGUF Q4_K_M | Llama 3.1 | Amplia |

La comparativa se limita al modelo base y a la referencia Q4_K_M mencionada en la model card; no se dispone de datos de rendimiento de otras distribuciones cuantizadas para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Es el modelo preentrenado, no ajustado para chat: no incluye plantilla de conversacion y no debe usarse directamente como asistente sin ajuste o prompting adecuado.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03860 frente a bf16, considerablemente mayor que la de BFP8 (0,00095); para tareas sensibles a la precision conviene usar BFP8.
- La evaluacion KL se hizo sobre texto en ingles y coreano, por lo que la calidad en los demas idiomas listados no esta cuantificada.
- Riesgo de alucinacion inherente al modelo base Llama 3.1 8B, no mitigado en esta distribucion.
- Sesgos heredados del corpus de entrenamiento de Meta; no se documenta ninguna mitigacion adicional.
- Licencia Llama 3.1 Community License con su Acceptable Use Policy: restricciones para uso comercial y obligacion de cumplir la politica de uso aceptable; conviene revisar el NOTICE con los cambios realizados.
- Dependencia del ecosistema Tenstorrent: el empaquetado esta ligado a tt-metal, ttnn y tt-forge, lo que limita la portabilidad a otras plataformas.
- El modelo base solo declara soporte para ocho idiomas; el coreano usado en la evaluacion no figura entre ellos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE
