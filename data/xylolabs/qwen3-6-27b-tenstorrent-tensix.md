# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix es una distribucion cuantizada del modelo denso Qwen3.6-27B de Qwen Team, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El repositorio no contiene un modelo nuevo, sino los mismos pesos del modelo base reempaquetados en formatos de coma flotante por bloques (block-floating-point, BFP) propios del hardware: bfloat4_b y bfloat8_b, con el resto de tensores en bf16. El objetivo es permitir inferencia eficiente de un modelo de 27B de parametros en NPUs de Tenstorrent, un hardware alternativo a las GPU que requiere formatos de precision especificos.

El modelo base es un transformer denso de 27B de parametros orientado a generacion de codigo y razonamiento, con soporte multimodal (pipeline image-text-to-text) y una arquitectura que combina atencion clasica con capas DeltaNet. La cuantizacion se aplica selectivamente a las capas de atencion, DeltaNet y MLP, manteniendo el resto en bf16, lo que reduce el tamano del repositorio desde 53,79 GB en BF16 hasta 18,788 GB en la variante bfp4.

La relevancia actual reside en que demuestra una via practica para desplegar modelos de gran tamano en hardware no-GPU con perdida de calidad controlada: la variante bfp4 registra una divergencia KL media de 0,03097 frente a BF16, ligeramente superior a la de una cuantizacion Q4_K_M de llama.cpp (0,02582), mientras que bfp8 baja a 0,00081. La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion y capas DeltaNet (modelo base Qwen3.6-27B) |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (bfp4), bfloat8_b (bfp8), bf16 para el resto de tensores |
| Idiomas soportados | no disponible en la model card (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index.json y quant4.json de metadatos), mas scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: parte de los pesos de Qwen/Qwen3.6-27B y aplica un proceso de cuantizacion post-entrenamiento orientado a Tensix. La arquitectura subyacente es un transformer denso de 27B que, segun la nomenclatura de las capas presentes en los scripts (attention, DeltaNet, MLP), incorpora capas DeltaNet junto a la atencion tradicional. La cuantizacion afecta a las matrices de atencion, DeltaNet y MLP, que se almacenan en bfloat4_b o bfloat8_b; el resto de tensores permanece en bf16.

El pipeline de cuantizacion esta publicado en el repositorio tensix-bfp-gptq de Xylolabs. Los pesos se empaquetan para el layout TILE de ttnn y se validan mediante un round-trip a torch (verify_grid.py). La calidad se mide con divergencia KL sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M de llama.cpp. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.6-27B, orientado a codigo y tareas de razonamiento.
- Procesamiento multimodal imagen-texto: el pipeline declarado es image-text-to-text.
- Capacidades de codigo: el modelo base se presenta como "Flagship-Level Coding in a 27B Dense Model".
- Inferencia en NPUs Tenstorrent: soporte nativo de los formatos bfloat4_b y bfloat8_b mediante ttnn y tt-metal.
- Compatibilidad con transformers: los pesos pueden cargarse con AutoModelForCausalLM en bf16 sobre GPU/CPU para verificacion.
- Tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite ejecutar un modelo de 27B en NPUs Wormhole o Blackhole usando el formato bfp4, reduciendo el espacio de pesos a 18,788 GB y aprovechando el soporte nativo de ttnn para bfloat4_b.
- Investigacion en cuantizacion BFP: el repositorio sirve como referencia reproducible para estudiar el impacto de formatos block-floating-point en calidad, con metricas KL publicadas frente a BF16 y Q4_K_M.
- Inferencia multimodal en hardware no-GPU: al declarar pipeline image-text-to-text, es adecuado para prototipos de analisis de imagenes y texto sobre infraestructura Tenstorrent.
- Generacion de codigo asistida: el modelo base esta orientado a codigo, por lo que puede emplearse en entornos de autocompletado o generacion de funciones donde se prefiera hardware Tenstorrent por coste o disponibilidad.
- Validacion de pipelines de empaquetado: los scripts pack_tensix.py y verify_grid.py permiten verificar la integridad de los pesos empaquetados antes de desplegarlos en produccion.
- Evaluacion comparativa de precision: util para equipos que necesiten decidir entre bfp4 (18,788 GB, KL 0,03097) y bfp8 (30,963 GB, KL 0,00081) segun su presupuesto de memoria y tolerancia a degradacion.

## Benchmarks y rendimiento

| Metrica | bfp4 | bfp8 | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 18,788 | 30,963 | 53,79 | 16,811 |
| KL media frente a BF16 | 0,03097 | 0,00081 | 0 | 0,02582 |

La evaluacion KL cubre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. El limite de aceptacion es 1,5 veces la KL media de Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Aceleradores objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- Memoria para bfp4: aproximadamente 18,788 GB de pesos empaquetados; requiere DRAM suficiente en el dispositivo Tensix para alojar los tensores en formato TILE.
- Memoria para bfp8: aproximadamente 30,963 GB de pesos empaquetados.
- Verificacion en GPU/CPU: la carga con transformers en dtype bfloat16 requiere memoria equivalente a un modelo de 27B en bf16 (del orden de 54 GB), por lo que no cabe en GPU de consumo de 24 GB sin cuantizacion adicional.
- Software: tt-metal v0.81.1 (segun el README del modelo qwen38_27b_qb2), ttnn, tt-forge y transformers.
- Despliegue: demo text_demo.py del repositorio tt-metal; scripts pack_tensix.py y verify_grid.py para empaquetado y validacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.6-27B-Tenstorrent-Tensix (bfp4) | 27B | no disponible | safetensors BFP4 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.6-27B (BF16) | 27B | no disponible | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Q4_K_M de llama.cpp (referencia) | 27B | no disponible | GGUF | Apache 2.0 | CPU/GPU |

La comparativa se limita al modelo base y a la referencia de cuantizacion citada en la model card; no se dispone de datos de rendimiento en tareas que permitan comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion del modelo base Qwen3.6-27B se hereda integramente.
- La cuantizacion bfp4 introduce degradacion medible (KL media 0,03097), superior a la de Q4_K_M (0,02582); para tareas sensibles a precision conviene evaluar bfp8 (KL 0,00081).
- Dependencia fuerte de hardware y software Tenstorrent: requiere tt-metal v0.81.1 y ttnn; no es portable directamente a GPU sin conversiones adicionales.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma del modelo base.
- El soporte de idiomas no esta declarado; la evaluacion KL solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado en esta distribucion.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE con los cambios realizados.
- El repositorio es de gran tamano (104,3 GB en total por incluir todas las variantes); descargar solo la carpeta necesaria con el flag --include.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-27b
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/LICENSE
