# Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF es la version cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B-DERISKED-BRISK, publicado por Zapdev-Labs. Se trata de un modelo de 27.854.794.240 parametros (~27,9B) orientado a tareas de razonamiento con eficiencia de tokens ("token-efficient reasoning") y con capacidad de entrada imagen-texto. La ficha corresponde a la variante GGUF preparada para su ejecucion en llama.cpp, que incluye una edicion denominada BRISK aplicada sobre el maestro BF16 del repositorio padre.

El modelo es relevante porque propone una reduccion del numero de tokens de razonamiento sin degradar la precision: segun la model card, en una prueba de cuatro prompts se paso de 2.680 a 2.332 tokens de pensamiento (13,0% menos) manteniendo 3/4 respuestas correctas en ambos casos. Ademas, la licencia Apache-2.0 y la disponibilidad en GGUF lo hacen directamente desplegable en hardware de consumo y en entornos de produccion sin dependencias propietarias.

La informacion disponible no incluye detalles completos sobre la arquitectura interna, el numero de tokens de entrenamiento ni resultados de benchmarks estandar; esta ficha marca explicitamente esos datos como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de tipo transformer multimodal imagen-texto; etiquetas del Hub indican "meta" y "muse-glimmer") |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (4,86 BPW, 16,9 GB); Q8_0 y UD-IQ3_XXS listados como "TBD" (pendientes) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el maestro BF16 esta en el repositorio padre |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, tipo de atencion, dimensiones del transformer o del codificador visual). Las etiquetas del Hub apuntan a un modelo multimodal de tipo image-text-to-text con soporte de razonamiento y "efficient-thinking", y la model card menciona 35 capas afectadas por la edicion BRISK (capas 13-47), lo que sugiere una red profunda de al menos 48 capas. El modelo base declarado es `Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK`, derivado a su vez de `meta-models/Muse-Glimmer-1.5-30B`.

La innovacion tecnica destacable es la edicion BRISK: 70 ediciones de rango 1 (35 en `self_attn.o_proj` y 35 en `mlp.down_proj`, en las capas 13-47) con la formula `W <- W - alpha * q q^T W`, donde la direccion `q` se obtiene del contraste en el eje de esfuerzo del propio modelo y se ortogonaliza frente a la base protegida del padre (`max |q^T Q_prot| = 7.9e-17`). La distorsion maxima de Frobenius es del 1,89% (con un limite del 7,0%) y ninguna matriz alcanzo el tope. Todos los tensores de vision, normalizacion, embeddings y `lm_head` quedaron intactos. No se documentan datos sobre volumen o composicion del dataset de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento controlable mediante `reasoning_effort` (valores `low`, `medium`, `high`, `xhigh`).
- Eficiencia de tokens: la edicion BRISK reduce el numero de tokens de razonamiento (13,0% menos en la prueba de cuatro prompts) manteniendo la precision.
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`), con soporte de proyector multimodal (`mmproj` en BF16).
- Soporte multilingue en diez idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Uso conversacional (etiqueta `conversational`) y compatible con endpoints.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: gracias al modo `reasoning_effort` y a la edicion BRISK, el modelo permite reducir el coste de inferencia en tareas de razonamiento donde el numero de tokens de pensamiento impacta directamente en la latencia y el gasto de GPU.
- Asistentes conversacionales multilingues: con diez idiomas soportados y un contexto de 65.536 tokens, es adecuado para atencion al cliente con conversaciones multi-turno largas y usuarios en distintos idiomas.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text y el proyector `mmproj` permiten tareas de captioning, respuesta a preguntas sobre imagenes y extraccion de informacion de documentos escaneados.
- Despliegue local en hardware de consumo: la cuantizacion Q4_K_M de 16,9 GB cabe en GPU de consumo de gama alta y en iGPU (la propia model card reporta una prueba de humo en una Radeon 680M), lo que facilita prototipado y uso en estaciones de trabajo sin GPU de datacenter.
- Integracion en pipelines de llama.cpp: al estar empaquetado como GGUF y soportar `llama-server` con `--jinja`, se puede servir como API local compatible con endpoints para integrarlo en aplicaciones existentes.
- Evaluacion comparativa de tecnicas de eficiencia de razonamiento: la existencia del maestro BF16 y de la variante BRISK permite comparar el efecto de la edicion de rango 1 sobre tokens de pensamiento y precision en experimentos controlados.
- Generacion de codigo y matematicas: el modelo esta etiquetado como "reasoning" y "token-efficient", por lo que es aplicable a tareas de resolucion de problemas, aunque no se documentan resultados especificos de benchmarks de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es una prueba de humo de cuatro prompts en una Radeon 680M:

| Metrica | DERISKED (original) | BRISK |
|---|---|---|
| Tokens de pensamiento (4 prompts) | 2.680 | 2.332 (13,0% menos) |
| Respuestas correctas | 3/4 | 3/4 |
| Tiempo de pared | 35,9 min | 13,8 min |

La propia model card advierte que se trata de una senal de muestra pequena, no de un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 17-18 GB con la cuantizacion Q4_K_M (16,9 GB de pesos, mas overhead de contexto y del proyector multimodal); el maestro BF16 del repositorio padre requiere aproximadamente 56 GB.
- GPU recomendadas: para Q4_K_M, GPU de consumo de gama alta (RTX 4090 de 24 GB, RTX 3090 de 24 GB) o GPUs de datacenter (A100, H100) si se busca mayor contexto o throughput. La model card reporta funcionamiento en una iGPU Radeon 680M, lo que confirma que cabe en hardware de gama baja con tiempos de pared altos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GB de VRAM para Q4_K_M con contexto amplio; con contextos menores puede caber en tarjetas de 16-20 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`, `--jinja`, `-ngl 99`, `-fa on`, `-c 65536`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio) aunque no se documentan explicitamente.
- Latencia y throughput estimados: no disponibles de forma general; la prueba de humo en Radeon 680M reporta 13,8 minutos de tiempo de pared para cuatro prompts con BRISK frente a 35,9 minutos con el modelo original.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa mas directa disponible es con el propio modelo padre:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED-BRISK (padre, BF16) | ~27,9B | No disponible | Apache-2.0 | BF16 (safetensors) | Maestro sin cuantizar; requiere ~56 GB |
| Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF (esta ficha) | ~27,9B | 65.536 tokens | Apache-2.0 | GGUF (Q4_K_M) | 16,9 GB; edicion BRISK; pensamiento reducido un 13,0% en prueba de humo |

## Limitaciones y advertencias

- Los unicos datos de rendimiento son una prueba de humo de cuatro prompts en una iGPU; no hay evidencia de benchmarks estandar que respalde el rendimiento en produccion.
- La edicion BRISK introduce una distorsion de Frobenius de hasta el 1,89% en 70 matrices; aunque la model card indica paridad de precision en la prueba de humo, no se ha validado en un conjunto amplio de tareas.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad o de tasas de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: el contexto de 65.536 tokens es el valor usado en el ejemplo de despliegue, no una garantia de calidad en toda la ventana; los diez idiomas estan declarados pero no se documenta su rendimiento relativo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las cuantizaciones Q8_0 y UD-IQ3_XXS estan marcadas como "TBD"; conviene validar el modelo en el caso de uso concreto antes de desplegarlo.
- El proyector multimodal (`mmproj`) se distribuye como archivo separado en BF16, lo que anade requisitos de VRAM y de gestion de archivos en el despliegue.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF
- Repositorio padre (BF16): https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK
- Demo en video: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK/resolve/main/ASSETS/brisk-demo.mp4
- Cuantizacion Q4_K_M: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF/blob/main/Q4_K_M/brisk-Q4_K_M.gguf
- Licencia: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF/blob/main/LICENSE
