# Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix

## Resumen

Granite 3.0 8B Base for Tenstorrent Tensix es una cuantizacion del modelo base ibm-granite/granite-3.0-8b-base de IBM, publicada por Xylolabs y orientada especificamente al hardware de aceleracion Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos a formatos block-floating-point (BFP4 y BFP8) empaquetados como tiles nativos de Tensix, de modo que puedan cargarse directamente en el acelerador sin pasar por el stack de GPUs.

El problema que resuelve es la ausencia de pesos optimizados para TT-NN y tt-metal: el modelo original esta pensado para Transformers y GPUs, mientras que esta version almacena las capas de atencion y MLP en bfloat4_b o bfloat8_b, dejando el resto en bf16/float32, con un empaquetado propio (`tensix_pack.json`, `quant4.json`) que se ejecuta mediante tensix-runner. La relevancia actual esta en la creciente adopcion de aceleradores Tenstorrent como alternativa de inferencia fuera del ecosistema CUDA.

El repositorio ocupa 14,2 GB e incluye dos carpetas empaquetadas: BFP4 (5,694 GB) y BFP8 (9,679 GB). La model card reporta divergencias medias de KL respecto a BF16 de 0,05162 y 0,00090 respectivamente, medidas sobre 8.184 posiciones de texto en ingles y coreano. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Granite 3.0 8B Base) |
| Parametros totales | 8.000 millones (aproximado, segun el modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP), BFP8 (bfloat8_b en atencion y MLP), resto en bf16/float32; Q4_K_M disponible en repo GGUF separado |
| Idiomas soportados | Ingles (declarado); la evaluacion KL incluye tambien texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors + `tensix_pack.json` y `quant4.json`); desempacables a bf16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo ibm-granite/granite-3.0-8b-base de IBM, un transformer decoder-only denso de aproximadamente 8.000 millones de parametros. Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion post-entrenamiento (GPTQ, segun el nombre del repositorio de codigo tensix-bfp-gptq) que convierte las matrices de atencion y MLP a formatos block-floating-point propietarios de Tensix. El resto de tensores (embeddings, normalizaciones, cabezas) permanece en bf16 o float32.

La innovacion tecnica principal es el empaquetado en tiles nativos de Tensix, que permite cargar los pesos directamente en Wormhole y Blackhole con tensix-runner (version e4361257 o posterior). Los pesos empaquetados son identicos a la rejilla desempacada salvo por el signo del cero (-0.0 se carga como +0.0). El repositorio ofrece ademas una ruta de desempaque a un checkpoint bf16 compatible con Transformers mediante `tensix_bfp.packed`. No se detallan en la informacion disponible los datos de entrenamiento originales, el volumen de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Granite 3.0 8B.
- Razonamiento general y respuesta a preguntas, sujeto a la degradacion introducida por la cuantizacion BFP4 o BFP8.
- Ejecucion nativa en aceleradores Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Conversion a bf16 para su uso en Transformers con el desempacador de tensix-bfp-gptq.
- Disponibilidad de una variante Q4_K_M en un repositorio GGUF separado para llama.cpp.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada (el modelo base es de texto).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma, aunque la evaluacion KL incluye coreano.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo en Wormhole o Blackhole usando tensix-runner, aprovechando los tiles empaquetados para evitar conversiones en tiempo de ejecucion.
- Evaluacion de hardware Tenstorrent: uso del modelo como carga de trabajo de referencia para medir latencia y throughput en TT-QuietBox 2 y placas Wormhole.
- Generacion de texto en ingles en entornos sin GPU: sustitucion de GPUs NVIDIA por aceleradores Tensix en servicios de generacion de texto donde el coste energetico o la disponibilidad de CUDA sean limitantes.
- Prototipado de pipelines de cuantizacion: comparacion de la calidad BFP4 frente a BFP8 mediante la metrica KL reportada, para decidir el equilibrio entre tamano (5,7 GB frente a 9,7 GB) y fidelidad.
- Desempacado a bf16 para validacion: uso de la ruta de desempaque a Transformers para verificar el comportamiento del modelo en un stack estandar antes de desplegarlo en Tensix.
- Fine-tuning o evaluacion downstream sobre el checkpoint bf16 desempacado, reutilizando el modelo base con licencia Apache 2.0.
- Despliegue en CPU o GPU de consumo mediante la variante Q4_K_M en llama.cpp cuando no se disponga de hardware Tenstorrent.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| BFP4 (`bfp4-packed/`) | 5,694 | 0,05162 |
| BFP8 (`bfp8-packed/`) | 9,679 | 0,00090 |
| Q4_K_M (llama.cpp, repo separado) | 4,943 | 0,04580 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica que ninguna carpeta de este repositorio tiene todavia un resultado principal en Blackhole (TT-QuietBox 2).

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole; no esta pensado para GPUs NVIDIA ni AMD.
- VRAM estimada: no aplica en el sentido convencional; el modelo reside en la memoria del acelerador Tensix. El tamano empaquetado es de 5,694 GB (BFP4) y 9,679 GB (BFP8).
- GPU recomendadas: no disponible; el modelo no se ejecuta en GPU sin desempacar a bf16.
- GPU de consumo: solo mediante la variante Q4_K_M en llama.cpp (repo GGUF separado), no con los pesos Tensix.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para Tensix; Transformers tras desempacar a bf16 con tensix-bfp-gptq; llama.cpp con la variante Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-base-Tenstorrent-Tensix | 8B | no disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| ibm-granite/granite-3.0-8b-base | 8B | no disponible | safetensors bf16 | Apache 2.0 | GPU/CPU |
| Xylolabs granite-3.0-8b-base-GGUF (Q4_K_M) | 8B | no disponible | GGUF | Apache 2.0 | CPU/GPU via llama.cpp |

La comparativa directa de rendimiento en tareas no esta disponible; la unica metrica comun publicada es la divergencia KL frente a BF16, que no es comparable entre familias de modelos.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,05162, notablemente superior a la de BFP8 (0,00090); puede degradar la calidad en tareas sensibles.
- El modelo esta declarado unicamente en ingles; el rendimiento en otros idiomas no esta garantizado.
- Dependencia estricta de tensix-runner (version e4361257 o posterior) y del stack tt-metal/ttnn; no funciona con vLLM, TGI ni Ollama en su formato nativo.
- No hay resultados de benchmarks de tareas publicados, solo la metrica KL, lo que dificulta evaluar su calidad real frente al modelo base.
- No hay resultados principales en Blackhole (TT-QuietBox 2) segun la propia model card.
- Riesgo de alucinacion y sesgos: inherentes al modelo base; no se documentan evaluaciones especificas en esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en `NOTICE` y citar al equipo de IBM Granite.
- El repositorio ha cambiado de estructura varias veces (fusion de BFP4 y BFP8, eliminacion de carpetas desempacadas), lo que puede romper scripts de descarga antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
