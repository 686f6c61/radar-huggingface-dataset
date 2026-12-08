# Xylolabs/gemma-4-31B-Tenstorrent-Tensix

## Resumen

gemma-4-31B-Tenstorrent-Tensix es una cuantizacion del modelo multimodal google/gemma-4-31B, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, nucleos Tensix). El problema que resuelve es el de disponer de pesos empaquetados en formatos de coma flotante por bloques (block floating point, BFP) que el hardware Tensix ejecuta de forma nativa a traves de tt-metal y TTNN, evitando la conversion en tiempo de ejecucion desde bf16.

El repositorio incluye dos variantes: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b y resto en bf16, 23,53 GB empaquetados) y BFP8 (atencion y MLP en bfloat8_b, resto en bf16, 33,94 GB empaquetados). La fidelidad se mide con divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano, con valores de 0,02813 (BFP4) y 0,00154 (BFP8).

Es relevante ahora porque el ecosistema Tenstorrent necesita artefactos de pesos adaptados a su formato de tile y a sus tipos bfloat4_b/bfloat8_b para competir en coste por token frente a GPU. El modelo base es de tipo image-text-to-text (multimodal) y el repo ocupa 124 GB en total por contener ambas variantes y sus ficheros auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base google/gemma-4-31B; pesos empaquetados para Tensix |
| Parametros totales | 31B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16); block floating point |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + ficheros auxiliares (quant4.json, model.safetensors.index.json, pack_tensix.py, verify_grid.py) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-31B, un transformer multimodal descrito en el informe tecnico Gemma 4 (arXiv:2607.02770). Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion post-entrenamiento (GPTQ sobre formatos block floating point) que asigna precision distinta por componente. En la variante BFP4, las capas MLP usan bfloat4_b y la atencion bfloat8_b; en BFP8, atencion y MLP usan bfloat8_b. El resto de tensores permanece en bf16.

La innovacion tecnica esta en el empaquetado para Tensix: los pesos se reordenan en layout TILE y se convierten a los tipos nativos ttnn.bfloat4_b y ttnn.bfloat8_b, de modo que el hardware los consume directamente en DRAM. El repositorio incluye scripts de empaquetado (pack_tensix.py) y de verificacion (verify_grid.py) que permiten comprobar el round-trip de los valores empaquetados frente a la representacion en torch. La fidelidad se valida con KL media frente a BF16 sobre WikiText-2 (test) y Wikipedia en coreano, con un limite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y continuacion de secuencias: es el modelo preentrenado, sin plantilla de chat.
- Procesamiento image-text-to-text segun el pipeline declarado (capacidades multimodales heredadas del base).
- Razonamiento y codigo: heredados de gemma-4-31B, aunque no se documentan evaluaciones especificas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas; la validacion KL usa ingles y coreano.
- Capacidad especial: ejecucion nativa en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/TTNN, con dos niveles de precision seleccionables.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: servir gemma-4-31B sobre NPU Wormhole o Blackhole usando la variante BFP8 para maxima fidelidad (KL 0,00154) en entornos donde no hay GPU disponibles.
- Inferencia de bajo coste por token: usar BFP4 (23,53 GB empaquetados) para reducir huella de memoria y ancho de banda en cargas de generacion de texto de alta concurrencia donde una KL de 0,02813 es aceptable.
- Investigacion en cuantizacion BFP: comparar el impacto de bfloat4_b y bfloat8_b por componente (MLP vs atencion) usando los scripts de verificacion y las metricas KL publicadas.
- Pipelines multimodales en el borde: al ser image-text-to-text, permite tareas de descripcion de imagenes o VQA sobre hardware Tensix en entornos con restricciones termicas o de consumo.
- Validacion de toolchain tt-metal/TTNN: usar el repositorio como caso de prueba reproducible para verificar el soporte de tipos bfloat4_b/bfloat8_b en nuevas versiones del stack.
- Prototipado de asistentes de texto en ingles y coreano: la evaluacion KL cubre ambos idiomas, lo que da una referencia de degradacion para aplicaciones en esos mercados.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media vs BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 | 23,534 | 0,02813 | 8.184 (WikiText-2 test + Wikipedia coreano) |
| BFP8 | 33,938 | 0,00154 | 8.184 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparacion completa con rivales.

## Requisitos de hardware

- VRAM/DRAM: la variante BFP4 ocupa 23,53 GB empaquetados y la BFP8 33,94 GB; deben residir en la DRAM del dispositivo Tensix.
- Aceleradores soportados: NPU Tenstorrent Wormhole y Blackhole con nucleos Tensix; requisito de tt-metal y TTNN.
- GPU consumer: no es el objetivo del artefacto; los pesos estan empaquetados para Tensix, no para CUDA. La carga en transformers con dtype bfloat16 es posible como referencia, pero requiere memoria suficiente para 31B en bf16 (del orden de 62 GB), fuera del alcance de GPUs consumer habituales.
- Opciones de despliegue: TTNN/tt-metal (nativo), tt-forge; carga de referencia con transformers (AutoModelForCausalLM) para validacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tenstorrent-Tensix (BFP4/BFP8) | 31B | no disponible | safetensors BFP para Tensix | Apache 2.0 | Hugging Face, 144 descargas |
| google/gemma-4-31B (base) | 31B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF Q4_K_M del base | 31B | no disponible | GGUF | Apache 2.0 | Referencia usada por el autor para el limite KL |

No se dispone de datos de rendimiento de tareas para comparar directamente con alternativas; la unica metrica publicada es la KL frente a BF16.

## Limitaciones y advertencias

- Es el modelo preentrenado, sin plantilla de chat: no esta ajustado para instrucciones ni para dialogo directo.
- La variante BFP4 introduce una divergencia KL media de 0,02813, unas 18 veces superior a la de BFP8; puede degradar tareas sensibles a precision.
- La evaluacion de fidelidad solo cubre ingles y coreano; el comportamiento en castellano no esta medido.
- Dependencia fuerte del stack Tenstorrent (tt-metal, TTNN): cambios de version pueden romper la compatibilidad de los pesos empaquetados.
- Riesgo de alusiones y sesgos heredados del modelo base; no se documentan mitigaciones adicionales.
- Licencia Apache 2.0 permite uso comercial, pero el NOTICE recoge los cambios respecto al base; conviene revisarlo antes de redistribuir.
- No hay datos publicados de latencia, throughput ni benchmarks de tareas, lo que dificulta estimar coste real en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
