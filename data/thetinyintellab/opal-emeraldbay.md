# TheTinyIntelLab/opal-emeraldbay

## Resumen

Opal EmeraldBay es un checkpoint de referencia de expresion genica contextual desarrollado por TheTinyIntelLab, disenado para predecir el efecto de combinaciones quimicas sobre la expresion genica en contextos celulares registrados. No es un modelo de lenguaje: es un modelo de respuesta a perturbaciones (perturbation-response) que combina efectos de referencia locales a la fuente con un kernel contextual ajustado, y devuelve un vector de efecto de expresion en el orden de genes almacenado.

El modelo se construye a partir del dataset EmeraldBay de Tahoe Bio (seis primeros shards de la release) y un piloto retenido con ocho contextos registrados. Requiere identificadores exactos de compuesto, dosis y tiempo, asi como referencias de "singles" medidas localmente a la fuente; rechaza intervenciones desconocidas, singles no disponibles, contextos no soportados u orden de genes no coincidente.

Su relevancia es acotada y de investigacion: se distribuye como referencia historica especifica de fuente, con verificacion de hashes, inferencia y simetria de orden de pares, pero sin validacion biologica nueva ni garantias de cobertura calibrada. El repo ocupa 0.0 GB y no se ha publicado informacion sobre arquitectura, parametros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints con cargadores personalizados de Opal; no usa `transformers.AutoModel`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de biologia computacional, no de lenguaje) |
| Licencia | CC BY 4.0 para modelo y contenido de referencia; runtime Opal v1.0.3 y scripts GPL-3.0-only |
| Formato de pesos | no disponible (checkpoints cargados mediante loaders personalizados de Opal) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal concreta. Indica que el modelo combina efectos de referencia locales a la fuente con un "kernel contextual ajustado" y devuelve una media poblacional del vector de efecto de expresion. El ajuste se realiza sobre efectos agregados emparejados derivados de los seis primeros shards de la release del dataset EmeraldBay, con un piloto retenido de ocho contextos registrados.

No se especifican numero de tokens, composicion del dataset de entrenamiento, ni si hubo RLHF/DPO (no aplica a este tipo de modelo). La model card senala explicitamente que el empaquetado no ejecuta nuevo ajuste, seleccion de hiperparametros ni scoring biologico, y que las comprobaciones locales (hashes, inferencia, salidas finitas, orden de genes y simetria de pares) no establecen precision en un estudio nuevo. El benchmark de crecimiento de seis tareas pertenece a otro endpoint y no debe atribuirse a este checkpoint.

## Capacidades

- Prediccion de vectores de efecto de expresion genica para combinaciones quimicas en contextos celulares registrados.
- Combinacion de efectos de referencia locales a la fuente con un kernel contextual ajustado.
- Requiere identificadores exactos de compuesto, dosis y tiempo (por ejemplo, `Adagrasib@0.005uM:5d` y `Capecitabine@0.5uM:5d` en `CVCL_0320`).
- Rechazo explicito de singles no disponibles, intervenciones desconocidas, contextos no soportados y orden de genes no coincidente.
- Salida en el orden de genes almacenado, con escala derivada de los metadatos de referencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un predictor general de intervenciones en frio ni de contextos arbitrarios.

## Casos de uso

- Analisis de combinaciones quimicas en contextos celulares registrados: el modelo devuelve un vector de efecto de expresion para pares de compuestos con dosis y tiempo exactos, util como referencia historica en estudios de perturbacion.
- Comparacion de efectos agregados frente a referencias simples: permite contrastar la prediccion del kernel contextual con referencias simples retenidas, tal como documenta la model card (incluidos resultados negativos).
- Verificacion de reproducibilidad en pipelines de investigacion: los hashes de manifiesto, `provenance.json` y `SHA256SUMS.txt` permiten comprobar integridad de ficheros y coherencia de salidas antes de usar el checkpoint.
- Control de simetria de pares: el script de ejemplo comprueba simetria de orden de pares y salidas finitas, util como smoke test en integracion continua de pipelines biologicos.
- Filtrado de consultas no validas: el rechazo de intervenciones desconocidas y contextos no soportados sirve para validar entradas en flujos de datos de perturbacion.
- Referencia de atribucion y licencia: el checkpoint y `references.json` preservan revision de fuente, hashes, definiciones de intervencion y controles, utiles para auditoria de procedencia en publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card esta vacio (`[]`). La model card advierte que el benchmark de crecimiento de seis tareas pertenece a otro endpoint y no debe atribuirse a este checkpoint, y que las comparaciones de composicion de expresion retenidas incluyen resultados negativos frente a referencias simples seleccionadas, asi como transferencia externa congelada fallida y criterios de promocion fallidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0.0 GB y no se publican parametros).
- GPU recomendadas: no disponible; el quickstart usa CPU Torch (`torch==2.9.1` con indice CPU).
- Cabe en consumer GPU: no disponible; el ejemplo de verificacion esta pensado para ejecucion en CPU.
- Opciones de despliegue: cargadores personalizados de Opal v1.0.3 (wheel fijado por SHA-256 en `requirements.txt`); no compatible con `transformers.AutoModel`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Entorno: Python 3.11-3.14 (verificacion local con Python 3.14.0).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (referencias de respuesta a perturbaciones con singles observados y contextos registrados).

## Limitaciones y advertencias

- Los efectos son medias poblacionales; no reproducen distribuciones a nivel de celula ni identifican mecanismos moleculares causales.
- Requiere referencias de singles medidas localmente a la fuente; no es un predictor general de intervenciones en frio ni de contextos arbitrarios.
- Los diagnosticos de fiabilidad e incertidumbre son exploratorios y no ofrecen garantia de cobertura biologica calibrada.
- No hay validacion para uso clinico, ni afirmacion de descubrimiento biologico, ni superioridad frente al estado del arte.
- Las comprobaciones de empaquetado (hashes, inferencia, salidas finitas, orden de genes, simetria) no establecen precision en un estudio nuevo.
- El benchmark de crecimiento de seis tareas pertenece a otro endpoint y no debe atribuirse a este checkpoint.
- La model card documenta resultados negativos retenidos (comparaciones frente a referencias simples, transferencia externa congelada fallida, criterios de promocion fallidos).
- Restricciones de licencia: modelo y contenido de referencia bajo CC BY 4.0 con requisitos de atribucion a Tahoe Bio y a los creadores de EmeraldBay; el runtime Opal v1.0.3, el ejemplo y el verificador de checksums estan bajo GPL-3.0-only.
- No se incluye el dataset single-cell en bruto; solo efectos agregados emparejados y metadatos de referencia.
- El contenido derivado del dataset conserva los requisitos de atribucion de CC BY 4.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheTinyIntelLab/opal-emeraldbay
- Dataset fuente EmeraldBay: https://huggingface.co/datasets/tahoebio/EmeraldBay
- Revision fijada del dataset: https://huggingface.co/datasets/tahoebio/EmeraldBay/blob/f2a0be6b02f731553657f0115c345b20bb020ede/README.md
- Release Opal v1.0.3: https://github.com/TheTinyIntelLab/opal/releases/tag/v1.0.3
- Codigo fuente Opal v1.0.3: https://github.com/TheTinyIntelLab/opal/tree/v1.0.3
- Preprint de investigacion: https://github.com/TheTinyIntelLab/opal/blob/v1.0.3/paper/main.pdf
- Hallazgos cientificos: https://github.com/TheTinyIntelLab/opal/blob/v1.0.3/docs/research.md
- Licencia del software Opal v1.0.3: https://github.com/TheTinyIntelLab/opal/blob/v1.0.3/LICENSE
- The Tiny Intelligence Lab: https://thetinyintelligencelab.vercel.app/
