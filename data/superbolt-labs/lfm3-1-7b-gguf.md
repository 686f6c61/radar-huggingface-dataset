# superbolt-labs/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la coleccion de cuantizaciones GGUF publicada por superbolt-labs sobre el modelo base LiquidAI/LFM3-1.7B (Liquid Foundation Model 3), un modelo de 1.728.801.600 parametros con arquitectura hibrida orientada a dispositivos edge. La publicacion incluye siete niveles de cuantizacion (desde SB-Q8_0 de 2,32 GiB hasta SB-IQ3_XXS de 1,50 GiB) junto con cabezas de borrador especulativas DSpark empaquetadas en BF16 y Q8_0.

El valor anadido de esta variante es el proceso de cuantizacion: matriz de importancia calibrada sobre cinco dominios disjuntos (imatrix) y verificacion de la divergencia KL en FP64 contra la referencia BF16, con un umbral de calidad de 0,20 nats KLD que excluye explicitamente los niveles de 2 bits. La cuantizacion SB-Q8_0 alcanza un KLD medio de 0,0028 nats y un 98,22 % de coincidencia Top-1 %; la SB-Q4_K_XL obtiene 0,0284 nats y 93,47 %.

Es relevante ahora porque demuestra que un modelo de 1,7B puede ejecutarse con decodificacion especulativa integrada en llama.cpp a 86,4 tok/s en Q8_0 (DGX Spark GB10), con hasta 3,32M de tokens de KV cache agregada en Q8_0 con 24 GB de memoria, y porque documenta las cifras de calidad y rendimiento de cada nivel para que el desarrollador elija el compromiso tamano/precision con datos medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hibrida Liquid Foundation Model 3: 13 capas conv/linear, 5 capas de atencion deslizante con ventana w=256 y 6 capas de atencion completa GQA; con cabezas especulativas DSpark |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | limite nativo de 256K tokens por peticion; en SB-Q8_0 con Q8_0 KV caben 783K tokens en 8 GB y 3,32M en 24 GB (capacidad agregada en multiples streams) |
| Tipos de cuantizacion | SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS; KV cache en Q8_0, BF16 o Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp), con imatrix y recibos de verificacion JSON |

Consumo de KV cache por token (Q8_0 KV): 6,38 KiB/tok; en BF16 12,00 KiB/tok; en Q4_0 3,38 KiB/tok.

## Arquitectura y entrenamiento

LFM3-1.7B es un transformer hibrido: de las 24 capas con atencion o estado recurrente, 13 son capas convolucionales/lineales, 5 usan atencion deslizante con ventana de 256 tokens y 6 son capas de atencion completa con Grouped Query Attention. Esta combinacion reduce el coste de atencion a contextos largos frente a un transformer denso equivalente y explica el bajo consumo de KV cache (6,38 KiB por token en Q8_0, frente a 12,00 KiB en BF16).

Sobre el modelo de 1,7B el repositorio empaqueta cabezas de borrador DSpark para decodificacion especulativa en llama.cpp (`-md LFM3-1.7B-DSpark-Q8_0.gguf`, 340 MiB, o BF16, 633 MiB), que aceleran la generacion hasta 1,46x. La cuantizacion se ha calibrado con una matriz de importancia obtenida de cinco dominios disjuntos (`model.imatrix.gguf`) y se ha verificado con divergencia KL exacta en FP64 frente a la referencia BF16, con recibos en `gguf_5domain_kld.json` y `SHA256SUMS.txt`. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational` y `text-generation`).
- Decodificacion especulativa nativa mediante las cabezas DSpark incluidas, con ganancias medidas de hasta 1,46x.
- Ejecucion en contextos largos: hasta 256K tokens por peticion y capacidad agregada de KV de 3,32M tokens en Q8_0 con 24 GB de memoria.
- Compatibilidad con endpoints por API (`endpoints_compatible` en los metadatos del Hub).
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Compatibilidad con llama.cpp (libreria declarada del repositorio).

## Casos de uso

- Generacion de texto conversacional en local: el GGUF de 1,82 GiB (SB-Q4_K_XL) se sirve con llama-server y `--jinja` en un portatil o equipo de escritorio, manteniendo una calidad muy cercana a BF16 (KLD de 0,0284 nats, 93,47 % Top-1 %).
- Procesamiento de documentos largos: con 256K tokens de contexto nativo y KV en Q8_0 a 6,38 KiB/token, un sumarizador puede cargar articulos extensos, manuales tecnicos o transcripciones sin troceado agresivo.
- Servicio multi-cliente en un nodo de 24 GB: la capacidad agregada de KV (3,32M tokens en SB-Q8_0 con Q8_0 KV) permite mantener muchas conversaciones concurrentes en un unico proceso llama-server.
- Despliegue en edge y embebido: los niveles SB-Q3_K_XL (1,60 GiB) e SB-IQ3_XXS (1,50 GiB) caben en equipos con poca memoria y siguen ofreciendo 87,91 % y 81,88 % de coincidencia Top-1 % respectivamente.
- Generacion acelerada con decodificacion especulativa: en un DGX Spark GB10, SB-Q8_0 con draft DSpark Q8_0 alcanza 86,4 tok/s frente a 59,2 tok/s sin borrador, lo que interesa a aplicaciones interactivas sensibles a la latencia.
- Enrutado y prototipado rapido de pipelines: al servir cuantizaciones de 1,5-2,3 GiB, se puede iterar sobre prompts, plantillas Jinja y parametros de muestreo en portatil antes de mover cargas a infraestructura mayor.

## Benchmarks y rendimiento

Rendimiento medido en DGX Spark GB10 y fidelidad frente a BF16 (recibos del autor):

| Nivel | Tamano | KLD medio (nats) | Top-1 % | Base tg128 (tok/s) | Spec DSpark (tok/s) |
|---|---:|---:|---:|---:|---:|
| SB-Q8_0 | 2,32 GiB | 0,0028 | 98,22 % | 59,2 | 86,4 |
| SB-Q6_K_XL | 2,06 GiB | 0,0049 | 97,48 % | 65,7 | no disponible |
| SB-Q5_K_XL | 1,94 GiB | 0,0108 | 96,09 % | 69,7 | no disponible |
| SB-Q4_K_XL | 1,82 GiB | 0,0284 | 93,47 % | 73,5 | 79,3 |
| SB-IQ4_XS | 1,74 GiB | 0,0448 | 91,47 % | 77,5 | 84,8 |
| SB-Q3_K_XL | 1,60 GiB | 0,0976 | 87,91 % | 75,0 | 89,6 |
| SB-IQ3_XXS | 1,50 GiB | 0,1997 | 81,88 % | 77,2 | no disponible |

Capacidad de KV cache disponible (Q8_0) segun cuantizacion: de 4,9 GiB (783K tokens) en SB-Q8_0 con equipo de 8 GB a 20,2 GiB (3,32M tokens) con 24 GB; SB-IQ3_XXS llega a 5,7 GiB (914K) y 21,0 GiB (3,45M).

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El throughput de prefill `pp2048` aparece en la tabla de la model card sin valor asignado.

## Requisitos de hardware

- VRAM estimada: entre 1,50 GiB (SB-IQ3_XXS) y 2,32 GiB (SB-Q8_0) para los pesos, mas la KV cache (6,38 KiB/token en Q8_0, 3,38 KiB/token en Q4_0). Con 8 GB totales caben los pesos de SB-Q8_0 y 783K tokens de KV agregada; con 24 GB, 3,32M tokens.
- GPU recomendadas: el autor publica mediciones en DGX Spark GB10. Cualquier GPU con backend CUDA/ROCm/Metal de llama.cpp puede ejecutarlo dado el bajo peso del modelo.
- Caben en GPU de consumo: si; con 2-3 GB de VRAM para pesos, cualquier GPU de 8 GB o mas (RTX 3060, 4060, 4070, 4090) aloja incluso SB-Q8_0 y un contexto amplio.
- Despliegue: llama.cpp (`llama-server`) es la via soportada explicitamente, con `-ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja`. El repositorio declara compatibilidad con endpoints; no se documentan recetas para vLLM, TGI ni Ollama.
- Latencia y throughput medidos (GB10): 59,2 tok/s base y 86,4 tok/s con draft DSpark en SB-Q8_0; 77,2 tok/s base en SB-IQ3_XXS; pico de 89,6 tok/s con especulacion en SB-Q3_K_XL. No hay datos de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-GGUF (superbolt-labs) | 1,7B | 256K nativos; hasta 3,32M KV agregada en Q8_0 | KLD 0,0028 (Q8_0) y 0,0284 (Q4_K_XL); 86,4 tok/s con DSpark en GB10 | other | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (base BF16) | 1,7B | no disponible en la informacion recibida | referencia BF16 para la verificacion KLD | no disponible | Hugging Face |
| Otros GGUF de 1-2B para llama.cpp | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de terceros comparables en la informacion proporcionada; la unica comparacion documentada es contra el modelo base BF16 del que derivan estas cuantizaciones.

## Limitaciones y advertencias

- Licencia "other": las condiciones no aparecen en la informacion disponible. Antes de un uso comercial hay que revisar los terminos de la licencia del modelo base LiquidAI/LFM3-1.7B y los de este repositorio.
- Los niveles de 2 bits (SB-Q2_K_XL con 0,3300 nats y SB-IQ2_M con 0,3353 nats) fueron retirados deliberadamente al superar el umbral de 0,20 nats KLD; por debajo de SB-IQ3_XXS no hay ninguna variante publicada.
- A partir de SB-Q3_K_XL (0,0976 nats, 87,91 % Top-1 %) y SB-IQ3_XXS (0,1997 nats, 81,88 %), la divergencia respecto a BF16 es apreciable y puede degradar tareas sensibles a precision, como generacion de codigo o calculo.
- El limite nativo de contexto por peticion es de 256K tokens; las cifras de millones de tokens de KV corresponden a capacidad agregada entre streams concurrentes, no a un unico contexto.
- El funcionamiento de la decodificacion especulativa depende de cargar las cabezas DSpark con `-md`; sin ellas el rendimiento cae al de generacion base.
- No hay informacion disponible sobre sesgos, idiomas soportados, tasas de alucinacion ni datos de entrenamiento del modelo base, por lo que no es posible evaluar su comportamiento multilingue ni su robustez fuera del ingles.
- Las mediciones de rendimiento proceden de una unica plataforma (DGX Spark GB10); en otras GPU o CPU el throughput y el impacto de la especulacion pueden diferir.
- El uso de `-ctk q8_0 -ctv q8_0` introduce cuantizacion adicional en la KV cache frente a BF16, con el consiguiente riesgo de perdida de precision en contextos muy largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/superbolt-labs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Coleccion de SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/lfm3-17b-6b32c48ca44a25c7f9ff8119
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Assets de la model card (calidad y rendimiento): https://huggingface.co/superbolt-labs/LFM3-1.7B-GGUF/resolve/main/assets/quality_frontier_light.png y https://huggingface.co/superbolt-labs/LFM3-1.7B-GGUF/resolve/main/assets/speed_throughput_light.png
- Recibos de verificacion: `gguf_5domain_kld.json` y `SHA256SUMS.txt` en la raiz del repositorio
