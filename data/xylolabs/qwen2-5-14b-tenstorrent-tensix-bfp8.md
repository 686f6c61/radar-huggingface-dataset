# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo Qwen2.5-14B de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix mediante el formato de coma flotante por bloques (block floating point, BFP) que emplean estos NPUs. El modelo base es un transformer decoder-only denso de 14.770.033.664 parametros y 14B de escala, publicado originalmente por el equipo Qwen en septiembre de 2024. Esta version no modifica la arquitectura ni el entrenamiento: solo reempaqueta los pesos para que las operaciones matriciales se ejecuten de forma nativa en el hardware Tensix a traves de tt-metal y ttnn.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion especifico para hardware no-GPU: en lugar de los formatos habituales (GGUF, AWQ, GPTQ empaquetado para CUDA), emplea bfloat8_b y bfloat4_b, los tipos de bloque nativos de Tensix, con un impacto medido en calidad (KL divergence frente a BF16 de 0,00178 para BFP8 y 0,08835 para BFP4 sobre 8.184 posiciones de texto en ingles y coreano). El repositorio incluye tanto carpetas desempaquetadas legibles con transformers como versiones empaquetadas en tiles Tensix que requieren tensix-runner.

Se trata, ademas, de un modelo preentrenado, no ajustado por instrucciones: continua texto y conserva la plantilla de chat del tokenizer base, pero no sigue instrucciones de forma fiable sin un ajuste posterior. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial y su integracion en pipelines de investigacion sobre aceleradores Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4) y bf16 en capas no cuantizadas |
| Idiomas soportados | en (segun model card); el calculo de KL incluye texto en coreano |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp4-packed, bfp8, bfp8-packed) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B original: un transformer decoder-only denso con atencion multi-cabeza con RoPE, normalizacion RMSNorm, activacion SwiGLU en el MLP y sesgos de atencion (QKV bias) caracteristicos de la familia Qwen2. No hay mezcla de expertos ni mecanismos hibridos SSM; todos los parametros se activan en cada token. Los detalles de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO) corresponden al modelo base y no se reproducen en esta ficha porque la model card de la cuantizacion no los detalla.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion para Tensix. Se aplica block floating point con bloques de 32 elementos (formato bfloat8_b) y de 16 elementos con exponente compartido (bfloat4_b). En la variante BFP8 se cuantizan atencion y MLP a bfloat8_b, dejando el resto en bf16; en la variante BFP4 se cuantizan gate y up del MLP a bfloat4_b, atencion y down_proj a bfloat8_b, y el resto en bf16. Las carpetas `-packed` almacenan los mismos valores empaquetados como tiles Tensix y requieren tensix-runner e4361257 o posterior. El script `pack_tensix.py` empaqueta y `verify_grid.py` verifica la equivalencia tensor a tensor (salvo el signo del cero).

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto; es un modelo preentrenado, no ajustado por instrucciones.
- Razonamiento y conocimiento general heredados del Qwen2.5-14B base.
- Generacion de codigo y matematicas en la medida en que el modelo base las soporta; no hay evaluacion especifica en esta cuantizacion.
- Capacidad multilingue del modelo base, aunque la model card declara solo `en` y el calculo de KL usa ingles y coreano.
- No se documenta soporte de tool calling ni function calling en esta version.
- No se documenta modo thinking, vision ni audio.
- Ejecucion nativa en NPUs Tenstorrent Tensix mediante ttnn y tt-metal (formatos bfloat8_b y bfloat4_b).
- Compatibilidad con transformers para las carpetas desempaquetadas (`bfp4/`, `bfp8/`) usando `dtype="bfloat16"`.

## Casos de uso

- Investigacion en cuantizacion para aceleradores: permite medir el impacto real de BFP8 y BFP4 sobre un modelo de 14B comparando la KL divergence (0,00178 y 0,08835 respectivamente) frente a BF16, con un protocolo reproducible sobre WikiText-2 y Wikipedia en coreano.
- Despliegue en hardware Tenstorrent: el formato empaquetado en tiles permite cargar los pesos directamente en NPUs Tensix mediante tensix-runner, evitando la conversion en tiempo de ejecucion y reduciendo el coste de memoria (13,76 GB en BFP4 frente a 17,15 GB en BFP8).
- Validacion de pipelines de inferencia: las carpetas desempaquetadas se cargan con transformers y `device_map="auto"`, lo que sirve para comparar la salida del modelo cuantizado con la del BF16 original antes de pasar al hardware Tensix.
- Generacion de texto a gran escala en ingles: al ser un modelo preentrenado de 14B con licencia Apache 2.0, es adecuado para tareas de continuacion, síntesis de documentos y generacion de datos sinteticos donde no se requiere seguir instrucciones.
- Fine-tuning posterior sobre la version BFP8: al conservar la estructura del modelo base y una KL baja, puede servir como punto de partida para ajustes especificos antes de reempaquetar a tiles Tensix.
- Benchmarking de hardware: permite comparar throughput y latencia de un mismo modelo en GPU (BF16) frente a Tensix (BFP8/BFP4), aislando el efecto de la cuantizacion del efecto del acelerador.
- Educacion y prototipado: el repositorio incluye scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) que sirven como ejemplo practico de cuantizacion block floating point para quienes estudian formatos de precision reducida.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 13,756 | 0,08835 |
| Xylolabs BFP4 packed (`bfp4-packed/`) | 13,764 | 0,08835 |
| Xylolabs BFP8 (`bfp8/`) | 17,154 | 0,00178 |
| Xylolabs BFP8 packed (`bfp8-packed/`) | 17,161 | 0,00178 |

## Requisitos de hardware

- VRAM estimada: las carpetas desempaquetadas ocupan 13,76 GB (BFP4) y 17,15 GB (BFP8) en disco; al cargar con transformers en `bfloat16` el consumo en memoria es el del modelo de 14B en bf16 (aproximadamente 28-30 GB), ya que la cuantizacion se materializa en el hardware Tensix, no en la GPU.
- GPU recomendadas para las carpetas desempaquetadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB (esta ultima solo si se usa carga parcial o se reduce la precision en memoria).
- Aceleradores objetivo: NPUs Tenstorrent Tensix con tt-metal y ttnn; las carpetas `-packed` requieren tensix-runner e4361257 o posterior.
- Cabe en GPU consumer: si, en RTX 4090 24 GB con las carpetas desempaquetadas y carga en bf16 solo si se aplica offload; para uso completo se recomienda 40 GB o mas.
- Opciones de despliegue: transformers (carpetas desempaquetadas), ttnn/tt-metal (Tensix), tensix-runner (carpetas packed). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8 | 14,77B | no disponible | Apache 2.0 | Hugging Face | Cuantizado para Tensix (BFP8/BFP4) |
| Qwen/Qwen2.5-14B | 14,77B | no disponible | Apache 2.0 | Hugging Face | Modelo base en BF16 |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | no disponible | Apache 2.0 | Hugging Face | Version ajustada por instrucciones |
| Otras cuantizaciones de Qwen2.5-14B (GGUF, AWQ, GPTQ) | 14,77B | no disponible | Apache 2.0 | Hugging Face | Orientadas a GPU/CPU, no a Tensix |

## Limitaciones y advertencias

- Es un modelo preentrenado: no sigue instrucciones de forma fiable; la plantilla de chat del tokenizer se conserva pero el modelo no esta ajustado para dialogo.
- La model card declara solo ingles como idioma soportado; el rendimiento en otros idiomas no esta garantizado aunque el calculo de KL incluya coreano.
- La cuantizacion BFP4 introduce una KL media de 0,08835 frente a BF16, notablemente superior a la de BFP8 (0,00178); puede degradar la calidad en tareas sensibles.
- Las carpetas `-packed` solo cargan con tensix-runner e4361257 o posterior; no son compatibles con transformers directamente.
- No hay datos publicados de benchmarks estandar, latencia ni throughput; no es posible estimar rendimiento en produccion a partir de la informacion disponible.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-14B, no evaluados en esta version cuantizada.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs.
- El repositorio ocupa 82,2 GB, por lo que la descarga completa requiere planificacion de almacenamiento; se recomienda descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
