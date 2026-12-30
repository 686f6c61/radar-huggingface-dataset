# tjarvis91/vfai-x-3.5-9b-options

## Resumen

VFAi-X 3.5-9B Options es un checkpoint experimental de vision-lenguaje obtenido por ajuste fino de Qwen/Qwen3.5-9B, publicado por tjarvis91 (JE Horizon LLC, atribuido a Thomas D. Jarvis). El modelo se presenta como un artefacto de investigacion archivado ("frozen") destinado a la clasificacion exploratoria de graficos financieros y contexto de mercado mediante entradas de imagen y texto (pipeline image-text-to-text).

El autor congela explicitamente la linea de investigacion: no se declara ningun edge operativo, ningun resultado de rentabilidad ni precision predictiva sobre cadenas de opciones reales (n = 0 pruebas de net-edge con cadenas reales). Las etiquetas de salida experimentales (BUY, SELL, HOLD, NO_TRADE, etiquetas de regimen o patron) se describen como convenciones de formato de prompt, nunca como senales de trading validadas.

Su relevancia es, por tanto, documental y metodologica: conserva pesos derivados de Qwen3.5-9B junto con una politica explicita de "trading readiness bar" pre-declarada y una separacion clara respecto de la aplicacion de escritorio Qovaryx 3.1.22.0, que no carga ni invoca estos pesos. El repositorio ocupa 99,8 GB y contiene pesos Safetensors por shards, configuracion, tokenizer y ficheros de processor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5 multimodal (clase Qwen3_5ForConditionalGeneration), vision-lenguaje; detalles internos de capas y atencion no disponibles |
| Parametros totales | 9.409.813.744 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio distribuido en Safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 (con atribucion obligatoria a Qwen y a JE Horizon) |
| Formato de pesos | Safetensors por shards (repo de 99,8 GB) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino (finetune) sobre los pesos base Qwen/Qwen3.5-9B, cargados mediante la configuracion multimodal `qwen3_5` de `transformers` (`Qwen3_5ForConditionalGeneration`). El pipeline declarado es image-text-to-text, coherente con un uso de clasificacion de imagenes de graficos financieros combinadas con contexto textual de mercado.

La model card no especifica numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Se mencionan unicamente comprobaciones historicas de coincidencia de prompt ("prompt-matching") que evaluaban formato y acuerdo interno de etiquetas sobre prompts estaticos. El autor indica que estas comprobaciones no sobreviven a spreads bid-ask reales, contraccion de volatilidad implicita, comisiones ni restricciones de dimensionado de contratos. Tambien advierte de que las rutas de carga y de servicio con vLLM no se volvieron a probar durante la actualizacion de documentacion de diciembre de 2026.

Ramas heredadas (`v3.7`, `vfai-x-sniper-options`) se conservan como instantaneas historicas sin ninguna declaracion de rendimiento o preparacion.

## Capacidades

- Clasificacion de imagenes de graficos y contexto de mercado mediante entradas image-text-to-text.
- Generacion de etiquetas de clasificacion por convencion de prompt: BUY, SELL, HOLD, NO_TRADE, etiquetas de regimen y de patron.
- Conversacional (tag `conversational` en el Hub).
- Capacidad multimodal vision-lenguaje heredada de Qwen3.5-9B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- Capacidad especial: ninguna adicional documentada; no se describe modo de razonamiento ni audio.

## Casos de uso

- Clasificacion exploratoria de graficos financieros: alimentar capturas de velas o paneles tecnicos junto a un prompt de contexto para obtener etiquetas tipificadas de regimen o patron. Es el uso para el que fue entrenado el checkpoint.
- Investigacion academica sobre fiabilidad de modelos vision-lenguaje en dominios financieros: usar el checkpoint como caso de estudio de deriva entre comprobaciones estaticas de prompt y condiciones reales de mercado.
- Auditoria metodologica de politicas de preparacion ("readiness bar"): reproducir las comprobaciones historicas de formato y acuerdo interno de etiquetas para comparar con el criterio pre-declarado del autor.
- Docencia y divulgacion sobre riesgos de alucinacion en IA aplicada a mercados: el propio material documenta la ausencia de edge estadistico sobre cadenas reales.
- Evaluacion de la carga de configuraciones multimodales `qwen3_5` en `transformers`: el repositorio sirve para probar la ruta de carga de pesos shardeados (99,8 GB) y los ficheros de processor asociados.
- Reproducibilidad de linajes de ajuste fino: conserva ramas historicas y citas BibTeX, util para trazar la relacion entre el modelo base Qwen3.5-9B y sus derivados.
- El uso en produccion como senal de trading queda explicitamente excluido por el autor: no se declara ningun edge operativo y el estado es "frozen" en investigacion exploratoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no existe ninguna afirmacion de rentabilidad o precision predictiva sobre cadenas reales (n = 0 pruebas de net-edge cualificadas).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; como referencia de dimension, los pesos completos suman 9.409.813.744 parametros y el repositorio ocupa 99,8 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el autor no publica datos de cuantizacion ni de despliegue en consumer.
- Opciones de despliegue: `transformers` con soporte de configuraciones multimodales `qwen3_5`; el autor advierte de que la carga y el servicio via vLLM no se volvieron a probar en la actualizacion de diciembre de 2026. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VFAi-X 3.5-9B Options (este) | 9.409.813.744 | No disponible | Sin benchmarks; checkpoint archivado en investigacion | apache-2.0 | Repo Hugging Face, 81 descargas, 2 likes |
| Qwen/Qwen3.5-9B (modelo base) | No disponible | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

Datos comparativos de otros modelos no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el autor no describe la composicion del dataset de ajuste fino.
- Riesgo de alucinacion: elevado en el dominio de mercado; las etiquetas de clasificacion no validan senales y no constituyen recomendacion de inversion.
- Limitacion de idioma: solo ingles.
- Limitacion de contexto: no disponible.
- Restricciones de licencia: apache-2.0 segun los metadatos del repositorio; obligacion de conservar los avisos y la atribucion de Qwen y de JE Horizon LLC.
- Estado archivado: el modelo esta congelado en investigacion exploratoria; no se declara edge operativo y el trading autonomo de opciones esta permanentemente en pausa hasta cumplir todos los criterios de la "trading readiness bar" del autor.
- Desactualizacion de rutas de servicio: las rutas de carga y servicio con vLLM no se probaron en la actualizacion de diciembre de 2026.
- Requisitos de libreria: necesita una version de `transformers` que soporte configuraciones multimodales `qwen3_5`.
- Tamano del repositorio: 99,8 GB, lo que condiciona el almacenamiento y la descarga en entornos de investigacion.
- Relacion con otros productos: la aplicacion Qovaryx 3.1.22.0 es un rebalanceador ETF determinista, sin IA, con ordenes de opciones deshabilitadas, y no carga ni invoca estos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options
- Revision archivada: https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options/tree/33b66dadbd93ef77702ebf3a0fbc7454dd805a3f
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Politica de preparacion ("trading readiness bar"): https://jehorizon.com/research/trading-readiness-bar/
- Aplicacion Qovaryx: https://jehorizon.com/qovaryx/
- Metodologia de Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Papeles de investigacion: https://jehorizon.com/research/
- GitHub de resumenes y citas: https://github.com/jarvist0254/research
- Coleccion de Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
