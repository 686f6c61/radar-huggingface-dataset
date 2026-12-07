# Synthyra/ESMFold2

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por el equipo de Biohub (anteriormente parte del ecosistema Meta AI) y empaquetado en este repositorio por Synthyra bajo el nombre `Synthyra/ESMFold2`. El checkpoint aloja los pesos de `biohub/ESMFold2.1`, una actualizacion in situ del anterior ESMFold 2.0, integrados en el runtime FastPLMs para Hugging Face Transformers. El modelo resuelve el problema del plegamiento de proteinas a partir de secuencias de aminoacidos, incluyendo la prediccion de complejos multimoleculares.

La arquitectura combina un backbone de lenguaje de proteinas (estilo ESM) con un trunk de plegamiento y un modulo de difusion para generar coordenadas atomicas tridimensionales. El checkpoint completo consta de 234.475.843 parametros y un total de 48 bloques en el trunk de plegamiento, con soporte opcional de condicionamiento por alineamiento multiple de secuencias (MSA). Los pesos se distribuyen en formato safetensors con un tamano de repositorio de 1,9 GB.

Su relevancia actual reside en que ofrece inferencia de estructura proteica de alta fidelidad dentro del ecosistema Transformers estandar, con kernels Triton autocontenidos por defecto en GPUs con compute capability 8.0 o superior, y con soporte para fine-tuning mediante PEFT/LoRA sobre las cabezas de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (backbone de lenguaje de proteinas + trunk de plegamiento de 48 bloques + modulo de difusion) |
| Parametros totales | 234.475.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica carga en float32 con precision bf16 para el backbone ESM) |
| Idiomas soportados | no disponible (modelo especializado en secuencias de aminoacidos, no en lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 es un modelo especializado en plegamiento de proteinas que integra un backbone de lenguaje de proteinas (pLM) con un trunk de plegamiento de 48 bloques y un modulo de difusion para la generacion de coordenadas atomicas. El modelo acepta secuencias crudas de aminoacidos o especificaciones tipadas de complejos moleculares, y su forward de bajo nivel admite tensores de caracteristicas preparados. Soporta inferencia de secuencia unica y, opcionalmente, inferencia condicionada por MSA, donde las entradas tipadas multichain y multimolecula pueden adjuntar una MSA a cada cadena proteica aplicable.

La implementacion FastPLMs esta embebida en el repositorio del modelo y se carga mediante `trust_remote_code=True`. El modelo habilita kernels Triton autocontenidos por defecto en CUDA con compute capability 8.0 o superior. Los backends de atencion disponibles son `eager`, `sdpa` y `flex_attention`, y solicitar un backend no disponible lanza un error en lugar de cambiar de implementacion silenciosamente. El proceso de plegamiento utiliza un numero configurable de bucles (`num_loops`) y muestras de difusion (`num_diffusion_samples`), con semilla configurable. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Prediccion de estructura tridimensional de proteinas a partir de secuencias de aminoacidos, con salida en formato mmCIF.
- Plegamiento de complejos multimoleculares: permite plegar varias cadenas proteicas conjuntamente especificando cada una con un identificador y su secuencia.
- Inferencia condicionada por MSA (alineamiento multiple de secuencias) de forma opcional, ademas de la inferencia de secuencia unica.
- Cabeza de confianza habilitada que devuelve campos de confianza junto con la estructura predicha.
- Clasificacion de secuencias y de tokens (residuos) mediante cabezas de clasificacion sobre el backbone preentrenado, aunque estas cabezas se inicializan de nuevo y requieren fine-tuning.
- Soporte de fine-tuning mediante PEFT/LoRA, con modulos objetivo configurables y posibilidad de guardar el clasificador junto con el adaptador.
- Procesamiento por lotes y control del tamano de chunk (`set_chunk_size`) para gestionar memoria en secuencias largas.
- Seleccion de backend de atencion (`eager`, `sdpa`, `flex_attention`) y precision configurable del backbone ESM (`esmc_precision`).

## Casos de uso

- Prediccion de estructura de proteinas individuales: dado que el modelo acepta secuencias crudas de aminoacidos y genera archivos mmCIF, se puede usar para obtener estructuras 3D de proteinas desconocidas en pipelines de biologia estructural, sustituyendo o complementando la cristalografia y la crio-microscopia electronica en fases de cribado.
- Modelado de complejos proteina-proteina: la capacidad de plegar varias cadenas conjuntamente mediante `StructurePredictionInput` con multiples `ProteinInput` permite estudiar interfaces de interaccion y ensamblajes multimericos, relevante en diseno de farmacos y biologia de sistemas.
- Anotacion funcional a gran escala: las cabezas de clasificacion de secuencia y de tokens, tras fine-tuning con LoRA, permiten predecir propiedades por proteina o por residuo (por ejemplo, localizacion subcelular o sitios funcionales) reutilizando el backbone preentrenado.
- Integracion en pipelines de Transformers: al seguir el contrato `PreTrainedModel` y cargarse con `AutoModel.from_pretrained`, el modelo se puede integrar en infraestructura existente de Hugging Face, con soporte de `device_map` y ejecucion en Docker sobre cualquier dispositivo CUDA compatible.
- Investigacion en diseno de proteinas: la generacion de estructuras con multiples muestras de difusion (`num_diffusion_samples`) y semilla configurable permite explorar la variabilidad conformacional y evaluar candidatos de diseno.
- Fine-tuning especifico de tarea: con PEFT y LoRA sobre `all-linear`, un equipo puede adaptar el modelo a tareas downstream con recursos limitados, guardando el clasificador entrenado junto con el adaptador para reproducibilidad.
- Ejecucion en entornos aislados: la model card documenta un flujo offline con artefacto local fijado por manifiesto, util para despliegues air-gapped en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 1,9 GB en safetensors y la carga de referencia usa `dtype=torch.float32` con `esmc_precision="bf16"`, por lo que se recomienda disponer de margen suficiente para el trunk de plegamiento y las muestras de difusion.
- GPU recomendadas: la model card no especifica productos concretos; indica que la validacion se ejecuta en Docker sobre cualquier dispositivo CUDA compatible y que los kernels Triton se habilitan por defecto en compute capability 8.0 o superior (por ejemplo, arquitecturas Ampere y posteriores).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el uso de kernels Triton requiere compute capability 8.0 o superior, lo que excluye GPUs anteriores a Ampere.
- Opciones de despliegue: carga mediante Transformers con `trust_remote_code=True` y el runtime FastPLMs embebido; backends de atencion `eager`, `sdpa` y `flex_attention`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo expone `set_chunk_size` y `num_loops` como parametros que afectan al coste computacional.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Las cabezas de clasificacion de secuencia y de tokens se inicializan de nuevo y no estan entrenadas; sus logits no deben interpretarse como predicciones hasta realizar fine-tuning.
- El modelo esta especializado en secuencias de aminoacidos y no en lenguaje natural; no se declaran idiomas soportados.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion estructural ni tasas de error en la informacion proporcionada.
- Los kernels Triton requieren CUDA con compute capability 8.0 o superior; en hardware anterior el rendimiento puede degradarse o requerir configuracion alternativa.
- Dependencias estrictas de version: Python 3.12-3.14, PyTorch 2.14 y Transformers 5.17, lo que puede limitar la integracion en entornos con versiones fijadas.
- La carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- El repositorio reutiliza el nombre del checkpoint y ha sido actualizado in situ de ESMFold 2.0 a ESMFold2.1; para reproducibilidad debe fijarse la revision (`revision="v2.0"` para la version anterior).
- Licencia MIT: permite uso comercial, pero se recomienda verificar las condiciones de los pesos originales de `biohub/ESMFold2.1` y de las dependencias de estructura.

## Enlaces

- Hugging Face: https://huggingface.co/Synthyra/ESMFold2
- Checkpoint de pesos originales: https://huggingface.co/biohub/ESMFold2.1
- Requisitos de dependencias: https://huggingface.co/Synthyra/ESMFold2/resolve/main/requirements.txt
