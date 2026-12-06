# Synthyra/ESMFold2-Experimental-Fast-Cutoff2025

## Resumen

ESMFold2-Experimental-Fast-Cutoff2025 es un modelo de lenguaje de proteinas y prediccion de estructura tridimensional desarrollado por Synthyra, que empaqueta el checkpoint `biohub/ESMFold2-Experimental-Fast-Cutoff2025` con el runtime FastPLMs para Hugging Face Transformers. El modelo acepta secuencias de aminoacidos en bruto o especificaciones tipadas de complejos moleculares, y produce estructuras en formato mmCIF junto con campos de confianza. Resuelve el problema de predecir la conformacion 3D de proteinas y complejos proteicos directamente desde su secuencia primaria.

La variante "Fast" se distingue por estar optimizada para inferencia de secuencia unica: fue entrenada sin condicionamiento por MSA (alineamiento multiple de secuencias) y rechaza explicitamente entradas MSA. Esto la hace adecuada para escenarios donde no se dispone de homologos o donde se prioriza velocidad sobre precision maxima. El modelo cuenta con 179,3 millones de parametros totales y un repo de 0,7 GB.

Es relevante por su integracion con el ecosistema Transformers mediante `trust_remote_code=True`, su licencia MIT permisiva y su soporte para fine-tuning con PEFT/LoRA, lo que facilita su adopcion en pipelines de investigacion en biologia computacional. La cabeza de confianza esta habilitada en esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (FastPLMs runtime), tronco de plegamiento con cabeza de confianza |
| Parametros totales | 179.303.900 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; precision bf16 para ESM-C y fp32 por defecto) |
| Idiomas soportados | no aplica (modelo de proteinas; idiomas no disponibles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESMFold2 descrita por Biohub, con un tronco de plegamiento que se combina con un backbone de lenguaje de proteinas (ESM-C) y una cabeza de confianza habilitada. El runtime FastPLMs esta embebido en el repositorio y se carga via `trust_remote_code=True`. El checkpoint consta de 24 bloques y esta optimizado para inferencia de secuencia unica.

Un aspecto tecnico destacable es el contrato de condicionamiento por alineamiento: esta variante fue entrenada sin condicionamiento MSA y rechaza `ProteinInput.msa` asi como features derivadas de MSA de bajo nivel. Las entradas multichain y multimolecula tipadas siguen siendo compatibles siempre que cada cadena proteica use `msa=None`. Para inferencia condicionada por MSA debe usarse el checkpoint completo de ESMFold2. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Prediccion de estructura proteica 3D a partir de secuencia de aminoacidos, con salida en formato mmCIF.
- Plegamiento de complejos multichain y multimolecula mediante especificaciones tipadas (`StructurePredictionInput`).
- Campos de confianza por residuo gracias a la cabeza de confianza habilitada.
- Extraccion de features (pipeline `feature-extraction`) para tareas downstream.
- Clasificacion de secuencia y de token mediante AutoClasses, con cabezas `classifier` inicializadas de nuevo (requieren fine-tuning).
- Fine-tuning con PEFT/LoRA (target modules `all-linear`, `modules_to_save=["classifier"]`).
- Backends de atencion: `eager`, `sdpa`, `flex_attention`; solicitar uno no disponible lanza error en lugar de cambiar silenciosamente.
- Muestreo por difusion configurable (`num_diffusion_samples`, `num_loops`, `seed`).
- No soporta tool calling, agentes ni capacidades multilingues (no aplica).

## Casos de uso

- Prediccion de estructura de proteinas individuales: cargar el modelo y llamar a `fold` con una `ProteinInput` para obtener un mmCIF, util en pipelines de anotacion estructural donde no hay homologos disponibles.
- Modelado de complejos proteina-proteina: pasar varias `ProteinInput` en un `StructurePredictionInput` para predecir la conformacion de un complejo binario o multimerico, como en el ejemplo de la model card con las cadenas A y B.
- Extraccion de embeddings para downstream: usar el pipeline `feature-extraction` para generar representaciones por residuo que alimenten clasificadores de localizacion subcelular o prediccion de sitios funcionales.
- Clasificacion de secuencias proteicas: fine-tunear la cabeza `classifier` con LoRA para tareas como prediccion de solubilidad, termoestabilidad o familia proteica, aprovechando el backbone preentrenado.
- Etiquetado por token (residuo): entrenar la cabeza de token classification para identificar residuos de union, senales o regiones desordenadas, usando `-100` fuera de posiciones biologicas.
- Cribado estructural rapido: al estar optimizado para secuencia unica y sin MSA, permite procesar lotes de secuencias en entornos sin bases de homologos, a coste de menor precision en casos dependientes de alineamiento.
- Validacion en pipelines de diseno de proteinas: generar estructuras candidatas y filtrar por los campos de confianza antes de sintesis experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,7 GB en safetensors; con 179,3 M de parametros, la inferencia en fp32 requiere aproximadamente 1-2 GB de VRAM, y en bf16 alrededor de 1 GB, aunque el plegamiento por difusion y el chunking pueden incrementar el uso segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU CUDA compatible; la model card indica que la validacion corre en Docker sobre cualquier dispositivo CUDA compatible, sin exigir un producto GPU concreto.
- Cabe en GPU consumer: si, por el tamano del checkpoint (0,7 GB) es apto para GPUs consumer con suficiente VRAM para el chunking configurado.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; el runtime FastPLMs esta embebido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se recomienda registrar contenedor, hardware, precision e inputs en cada validacion, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Condicionamiento MSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2-Experimental-Fast-Cutoff2025 (este) | 179,3 M | no disponible | No (rechaza MSA) | MIT | Hugging Face |
| ESMFold2 completo (biohub) | no disponible | no disponible | Si | no disponible | Hugging Face (referenciado) |
| ESMFold original | no disponible | no disponible | Si | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No acepta condicionamiento por MSA: rechaza `ProteinInput.msa` y features derivadas; para inferencia condicionada por MSA debe usarse el checkpoint completo de ESMFold2.
- Optimizado para secuencia unica: la precision puede ser inferior en casos que dependen de informacion de homologos.
- Las cabezas de clasificacion de secuencia y token se inicializan de nuevo y no estan entrenadas; sus logits no deben interpretarse como predicciones sin fine-tuning previo.
- Requiere Python 3.12-3.14, PyTorch 2.14 y Transformers 5.17, lo que puede limitar la integracion en entornos con versiones anteriores.
- `trust_remote_code=True` implica ejecutar codigo del repositorio; revisar el codigo embebido antes de usarlo en produccion.
- Riesgo de alucinacion estructural: las predicciones son modelos, no estructuras experimentales; validar con datos experimentales cuando sea posible.
- Sesgos: no disponibles en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero se recomienda verificar las dependencias y el checkpoint original de Biohub.
- No aplica a tareas de texto general ni multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/Synthyra/ESMFold2-Experimental-Fast-Cutoff2025
- Checkpoint original referenciado: `biohub/ESMFold2-Experimental-Fast-Cutoff2025` (en Hugging Face)
- Requisitos: https://huggingface.co/Synthyra/ESMFold2-Experimental-Fast-Cutoff2025/resolve/main/requirements.txt
- Descripcion oficial de la arquitectura ESMFold2 de Biohub: referenciada en la model card (enlace truncado en la informacion disponible)
