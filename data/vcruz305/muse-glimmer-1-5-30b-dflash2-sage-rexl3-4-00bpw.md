# vcruz305/Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw es un draft model (borrador especulativo) cuantizado en formato EXL3/REXL3 a 4,00 bits por peso (bpw), derivado de meta-models/Muse-Glimmer-1.5-30B-assistant y publicado por el usuario vcruz305. No es un modelo generativo completo, sino un componente auxiliar que se usa junto a un modelo base EXL3 de mayor precision (4,38 bpw) para acelerar la decodificacion especulativa mediante el metodo DFlash-2.

El paquete ocupa 1,62 GiB en disco (1.739.419.280 bytes), frente a los 5,16 GiB del modelo en BF16, y esta pensado para despliegues en GPU de consumo y estaciones de trabajo compactas, con una receta de serving publicada para DGX Spark GB10 y RTX 4090. Su relevancia actual radica en que permite reducir la huella de memoria de la fase de borrador en pipelines de inferencia especulativa sin sacrificar la fidelidad de las propuestas.

La arquitectura subyacente corresponde a la familia Qwen3 (segun los tags del repositorio), con pesos en safetensors y libreria de inferencia exllamav3. La model card no detalla parametros totales del modelo base ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (segun tags); formato EXL3/REXL3 |
| Parametros totales | No disponible para el modelo base; metadatos del Hub indican 869.699.840 parametros en los pesos del paquete cuantizado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 / REXL3 a 4,00 bpw; metodo SAGE (mixed-precision, no publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de meta-models/Muse-Glimmer-1.5-30B-assistant) |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |
| Tamano del repo | 1,8 GB (payload codificado: 1.739.419.280 B / 1,62 GiB) |
| Capas de tap (config.json) | [1, 13, 25, 37, 49], block_size = 16 |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-assistant y meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El paquete es un draft model calibrado para decodificacion especulativa con EXL3/REXL3, convertido desde meta-models/Muse-Glimmer-1.5-30B-assistant. La arquitectura del modelo base es de tipo transformer (familia Qwen3, segun los tags), pero la model card no aporta detalles sobre numero de capas, dimension de atencion ni mecanismos de atencion especificos.

El metodo de cuantizacion SAGE es propio del autor y no esta publicado; se describe como mixed-precision en EXL3. El paquete expone cinco capas de tap en config.json ([1, 13, 25, 37, 49]) con block_size 16, que son las que alimentan el mecanismo de borrador DFlash-2. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generacion de tokens como draft model para decodificacion especulativa junto a un modelo base EXL3 de 4,38 bpw.
- Propuesta de tokens candidatos que el modelo base verifica, acelerando la inferencia.
- Compatibilidad con los modelos base indicados: vcruz305/Muse-Glimmer-1.5-30B-SAGE-REXL3-4.38bpw y vcruz305/METAMUSIL-1.5-SAGE-REXL3-4.38bpw (version abliterada).
- Ejecucion bajo exllamav3, con receta de serving para DGX Spark GB10 y RTX 4090.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia en RTX 4090: usar este draft model junto al base EXL3 de 4,38 bpw para reducir la latencia por token en despliegues de un solo usuario, aprovechando que el borrador ocupa solo 1,62 GiB.
- Serving en DGX Spark GB10: aplicar la receta publicada para desplegar el par base + draft en un equipo compacto con memoria unificada, donde el ahorro de VRAM del borrador es critico.
- Evaluacion de pipelines especulativos: comparar throughput con y sin DFlash-2 sobre el mismo base EXL3 para medir la tasa de aceptacion del borrador.
- Investigacion sobre cuantizacion mixta: analizar el impacto de SAGE a 4,00 bpw en la calidad de las propuestas del borrador frente a cuantizaciones uniformes.
- Despliegue de variantes abliteradas: emparejar este draft con METAMUSIL-1.5-SAGE-REXL3-4.38bpw para entornos que requieren ese comportamiento.
- Prototipado local de asistentes conversacionales: montar un stack ExLlamaV3 en GPU de consumo con un modelo de 30B cuantizado y aceleracion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el draft model: aproximadamente 1,62 GiB en disco; en GPU se suma el overhead de runtime de exllamav3 (no cuantificado en la informacion disponible).
- VRAM total del stack: el draft se suma al modelo base EXL3 de 4,38 bpw, cuyo consumo no se detalla en la informacion disponible.
- GPU recomendadas por el autor: DGX Spark GB10 y RTX 4090 (receta de serving publicada para ambas).
- Cabe en GPU de consumo: si, segun la receta del autor para RTX 4090; no se confirman otros modelos de GPU.
- Opciones de despliegue: exllamav3 (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Uso |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw | 869.699.840 (pesos del paquete) | No disponible | EXL3/REXL3 4,00 bpw | Apache-2.0 | Draft model especulativo |
| Muse-Glimmer-1.5-30B-SAGE-REXL3-4.38bpw | No disponible | No disponible | EXL3 4,38 bpw | Apache-2.0 | Modelo base |
| METAMUSIL-1.5-SAGE-REXL3-4.38bpw | No disponible | No disponible | EXL3 4,38 bpw | Apache-2.0 | Modelo base abliterado |

No se dispone de datos de benchmarks ni de otros draft models comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un draft model: no debe usarse como modelo autonomo de generacion; requiere el modelo base EXL3 correspondiente.
- El metodo SAGE no esta publicado, por lo que la reproducibilidad de la cuantizacion no esta garantizada.
- No se documentan sesgos, idiomas soportados ni comportamiento en contextos largos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en decodificacion especulativa la calidad final depende de la verificacion del modelo base.
- La licencia Apache-2.0 se hereda del modelo base; conviene verificar las condiciones del modelo original meta-models/Muse-Glimmer-1.5-30B-assistant antes de uso comercial.
- Solo se declara compatibilidad con exllamav3; no hay soporte documentado para otros runtimes.
- El repositorio tiene muy poca traccion (85 descargas, 2 likes) y fue creado en diciembre de 2026; no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw
- Receta de serving: https://github.com/vcruz305/Meta-Muse-Glimmer-1.5-SAGE-REXL3-recipe
- Modelo base EXL3: https://huggingface.co/vcruz305/Muse-Glimmer-1.5-30B-SAGE-REXL3-4.38bpw
- Variante abliterada: https://huggingface.co/vcruz305/METAMUSIL-1.5-SAGE-REXL3-4.38bpw
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
