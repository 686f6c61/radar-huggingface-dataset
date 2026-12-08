# Synthyra/ESMFold2-Experimental-Cutoff2025

## Resumen

ESMFold2-Experimental-Cutoff2025 es un modelo de prediccion de estructura de proteinas publicado por Synthyra, que empaqueta el checkpoint `biohub/ESMFold2-Experimental-Cutoff2025` con el runtime FastPLMs para su uso a traves de Hugging Face Transformers. El modelo pertenece a la familia ESMFold2 y esta disenado para plegar proteinas y complejos proteicos multiméricos a partir de secuencias de aminoacidos en bruto, generando estructuras en formato mmCIF junto con puntuaciones de confianza.

El checkpoint contiene un tronco completo de 48 bloques ESMFold2, con 225.753.308 parametros totales, y soporta tanto inferencia de secuencia unica como inferencia condicionada por MSA (alineamiento multiple de secuencias). Ademas del plegamiento, expone cabezas de clasificacion de secuencia y de residuos reutilizando el backbone preentrenado, aunque estas cabezas se inicializan de nuevo y requieren ajuste fino.

Su relevancia actual radica en que ofrece una via practica de ejecutar ESMFold2 dentro del ecosistema Transformers (con `trust_remote_code=True`), con soporte para cuantizacion en bf16 del modulo ESM-C, distintos backends de atencion y herramientas de ajuste fino con PEFT/LoRA. La licencia MIT facilita su adopcion tanto en investigacion como en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (transformer de proteinas con tronco de plegamiento y modulo ESM-C), 48 bloques |
| Parametros totales | 225.753.308 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (precision del modulo ESM-C via `esmc_precision`); fp32 por defecto en carga |
| Idiomas soportados | no aplica (modelo de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0.9 GB |
| Pipeline | feature-extraction |
| Backends de atencion | eager, sdpa, flex_attention |
| Requisitos de entorno | Python 3.12-3.14, PyTorch 2.14, Transformers 5.17 |

## Arquitectura y entrenamiento

ESMFold2-Experimental-Cutoff2025 es un modelo de plegamiento de proteinas basado en transformer, con un tronco de 48 bloques que combina un modulo de representacion de proteinas (ESM-C) con un tronco de plegamiento dedicado. El modelo acepta secuencias de aminoacidos en bruto o especificaciones tipadas de complejos moleculares, y en su forward de bajo nivel admite tensores de caracteristicas preprocesados. La inferencia de plegamiento emplea un proceso de difusion con muestreo controlado mediante `num_sampling_steps` y `num_loops`, y devuelve campos de confianza gracias a una cabeza de confianza habilitada en esta variante.

El checkpoint soporta inferencia de secuencia unica y, opcionalmente, inferencia condicionada por MSA: las entradas multichain y multimolecula tipadas pueden asociar un MSA a cada cadena proteica aplicable. El nombre "Cutoff2025" sugiere un corte temporal en los datos de entrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las clases de clasificacion de secuencia y de tokens reutilizan el backbone preentrenado pero crean un clasificador nuevo sin entrenar, que debe ajustarse antes de interpretar sus logits como predicciones.

## Capacidades

- Prediccion de estructura tridimensional de proteinas individuales a partir de secuencias de aminoacidos, con salida en formato mmCIF.
- Plegamiento de complejos multiméricos, incluyendo la posibilidad de plegar dos o mas cadenas conjuntamente.
- Inferencia condicionada por MSA para mejorar la precision en casos con informacion evolutiva disponible.
- Generacion de puntuaciones de confianza por residuo y globales mediante la cabeza de confianza habilitada.
- Extraccion de caracteristicas (feature-extraction) del backbone proteico para tareas downstream.
- Clasificacion de secuencia y clasificacion de tokens por residuo mediante cabezas reentrenables.
- Ajuste fino con PEFT/LoRA sobre el checkpoint cargado, incluyendo modulos de clasificacion.
- Soporte de multiples backends de atencion (eager, sdpa, flex_attention) con fallback documentado para materializar tensores de atencion.
- No soporta tool calling, agentes, vision ni audio: es un modelo especializado en proteinas.

## Casos de uso

- Prediccion de estructura de proteinas en pipelines de biologia estructural: el modelo pliega secuencias en bruto y escribe mmCIF, adecuado para anotar genomas o proteomas con estructuras de referencia.
- Modelado de complejos proteina-proteina: la API tipada permite pasar varias cadenas (`ProteinInput` con identificadores A, B, etc.) y obtener la estructura del complejo, util en estudios de interacciones moleculares.
- Anotacion funcional mediante clasificacion de secuencia: reutilizando el backbone con una cabeza de clasificacion ajustada, se pueden predecir familias o propiedades de proteinas a partir de secuencias.
- Prediccion de sitios activos o regiones funcionales a nivel de residuo: la cabeza de token classification, tras ajuste fino, permite etiquetar posiciones biologicas concretas.
- Extraccion de embeddings proteicos para busquedas de similitud o clustering: el pipeline feature-extraction permite obtener representaciones del backbone para tareas de retrieval o agrupamiento.
- Filtrado y priorizacion en descubrimiento de farmacos: el plegamiento con puntuaciones de confianza permite descartar candidatos con estructuras poco fiables antes de simulaciones mas costosas.
- Integracion en entornos de investigacion con requisitos de reproducibilidad: el modelo documenta requisitos de version (Python 3.12-3.14, PyTorch 2.14, Transformers 5.17) y soporta ejecucion offline con artefactos fijados por manifiesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 225,7 millones de parametros, el checkpoint en fp32 ocupa aproximadamente 0,9 GB; en bf16 se reduce a unos 0,45 GB, aunque el pico de memoria durante el plegamiento (difusion con multiples pasos y muestras) es mayor y no esta cuantificado en la informacion disponible.
- GPU recomendadas: cualquier dispositivo CUDA compatible; la model card indica que la validacion se ejecuta en Docker sobre hardware CUDA compatible sin exigir un producto GPU concreto.
- Cabe en GPU de consumo: si, por el tamano del checkpoint, aunque el consumo real dependera de la longitud de las secuencias y del numero de pasos de difusion.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (runtime FastPLMs embebido), backends de atencion eager, sdpa o flex_attention; soporte de PEFT/LoRA para ajuste fino. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2-Experimental-Cutoff2025 (Synthyra) | 225,7 M | no disponible | Plegamiento de proteinas y complejos | MIT | Hugging Face |
| ESMFold (Meta) | no disponible | no disponible | Plegamiento de proteinas | no disponible | no disponible |
| AlphaFold2 | no disponible | no disponible | Plegamiento de proteinas | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Las cabezas de clasificacion de secuencia y de tokens se inicializan sin entrenar; sus logits no deben interpretarse como predicciones hasta realizar ajuste fino.
- El modelo esta marcado como "Experimental" y con corte de datos 2025; no se documenta el regimen de entrenamiento ni posibles sesgos en la composicion del dataset.
- Riesgo de alucinacion estructural: en proteinas sin homologos conocidos o con regiones intrinsecamente desordenadas, las estructuras generadas pueden ser poco fiables; se recomienda usar las puntuaciones de confianza.
- La inferencia condicionada por MSA requiere disponer de alineamientos de calidad; sin ellos, la precision puede degradarse.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del modelo; conviene auditar el codigo en entornos sensibles.
- Dependencias de version estrictas (Python 3.12-3.14, PyTorch 2.14, Transformers 5.17) que pueden complicar la integracion en stacks existentes.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multimodales fuera del plegamiento.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre las estructuras generadas.

## Enlaces

- Hugging Face: https://huggingface.co/Synthyra/ESMFold2-Experimental-Cutoff2025
- Checkpoint base: https://huggingface.co/biohub/ESMFold2-Experimental-Cutoff2025
- Requisitos de instalacion: https://huggingface.co/Synthyra/ESMFold2-Experimental-Cutoff2025/resolve/main/requirements.txt
