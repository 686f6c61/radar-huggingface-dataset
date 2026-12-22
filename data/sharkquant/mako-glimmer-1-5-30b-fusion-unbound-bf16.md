# SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16

## Resumen

Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 es un checkpoint multimodal de tipo image-text-to-text publicado por SharkQuant, resultado de un merge por transplante de delta (delta-transplant) en precision BF16. Combina el modelo base `nokeepai/Muse-Glimmer-1.5-30B-Unbound` con el delta de fusion de codigo y tool-calling denominado «Mako Pilot B», extraido de `SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16`, que a su vez deriva de `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`.

El modelo cuenta con 29.776.626.688 parametros (aproximadamente 30B) en precision BF16, distribuidos en 12 shards de pesos que ocupan 59,55 GB. La arquitectura declarada es `MuseGlimmerForConditionalGeneration`, con un backbone de lenguaje y componentes multimodales para entrada de imagen y texto. El merge aplica 48 tensores del delta Mako Pilot B sobre las capas 36 a 51 del modelo Unbound, preservando integramente la edicion de abliteracion y estabilidad de Unbound en el resto de tensores.

Su relevancia radica en que fusiona dos linajes de ajuste —una variante «uncensored/abliterated» y un delta orientado a codigo y tool-calling— manteniendo trazabilidad completa de revisiones, hashes SHA-256 y procedencia. No obstante, el propio autor advierte de que no se han ejecutado benchmarks downstream sobre este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MuseGlimmerForConditionalGeneration` (transformer multimodal image-text-to-text) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 59,55 GB) |

## Arquitectura y entrenamiento

La arquitectura es `MuseGlimmerForConditionalGeneration`, un modelo multimodal de tipo image-text-to-text con un modulo de lenguaje y componentes de vision, segun se deduce de la pipeline tag y de la nomenclatura de capas (`model.language_model.layers.*`). No se dispone de informacion detallada sobre el numero de capas totales, dimensiones de atencion, tipo de atencion (estandar o lineal) ni sobre el dataset de entrenamiento, el numero de tokens o si se aplicaron tecnicas de RLHF o DPO en el modelo original.

El proceso de construccion de este checkpoint es un merge por transplante de delta con una unica ronda de redondeo a BF16:

```
W_merged = (W_unbound.float() + (W_mako.float() - W_openuncensored.float())).to(torch.bfloat16)
```

Se extrae el delta exacto de Mako Pilot B (48 tensores en `self_attn.q_proj`, `self_attn.v_proj` y `mlp.up_proj` de las capas 36 a 51) respecto de su padre `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` y se suma en FP32 sobre `Muse-Glimmer-1.5-30B-Unbound`, redondeando despues a BF16. El delta tiene norma L2 entre 0,0067 y 0,0659 (media 0,0306), norma relativa media de 0,00087 y delta absoluto maximo de peso de 0,00006, lo que indica una modificacion muy contenida de los pesos.

Los shards 1 a 8 son bit-exactos respecto de Unbound; los shards 9 a 12 se reconstruyen y verifican por SHA-256. El indice `model.safetensors.index.json` mapea las 12 shards sin claves faltantes, extra ni duplicadas.

## Capacidades

- Generacion de texto multimodal: acepta imagen y texto como entrada y produce texto (pipeline `image-text-to-text`).
- Codigo: el delta Mako Pilot B esta orientado explicitamente a capacidades de programacion.
- Tool calling / function calling: etiquetado como capacidad soportada por el delta fusionado.
- Conversacion multi-turno: etiqueta `conversational` en los metadatos del Hub.
- Razonamiento multimodal: al heredar la arquitectura Muse-Glimmer, se espera soporte de comprension de imagen combinada con texto, aunque no se detallan tareas concretas.
- Comportamiento «uncensored»: heredado de la linea Unbound/Abliterated, con las ediciones de abliteracion preservadas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion multimodal: el modelo puede recibir capturas de pantalla de errores, diagramas de arquitectura o interfaces de usuario junto con una consulta textual y generar codigo o explicaciones, aprovechando el delta de codigo y tool-calling de Mako Pilot B.
- Generacion de codigo con llamadas a herramientas: al soportar tool calling, puede integrarse en pipelines que requieran invocar APIs o funciones externas, por ejemplo en automatizacion de tareas de desarrollo.
- Analisis de documentacion tecnica con imagenes: extraccion de informacion de diagramas, tablas o figuras combinada con preguntas en texto, util en entornos de investigacion y documentacion.
- Prototipado de agentes multimodales: el modelo puede servir como nucleo de agentes que alternan observaciones visuales y acciones textuales, aunque el autor advierte de que debe evaluarse antes de desplegarlo en flujos autonomos de ejecucion de herramientas.
- Experimentacion en ajuste fino y merges: al ser un checkpoint BF16 limpio con trazabilidad completa (SHA-256, PROVENANCE.json), es adecuado como base reproducible para estudios de tecnicas de merge y transplante de delta.
- Evaluacion comparativa de variantes abliterated: util para investigadores que quieran medir el efecto de la fusion de un delta de codigo sobre un modelo con ediciones de abliteracion, comparando contra Unbound y contra el modelo original.
- Investigacion sobre seguridad y alineacion: al heredar comportamiento uncensored, puede emplearse en estudios controlados sobre sesgos y filtros de contenido, siempre con las precauciones oportunas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han ejecutado benchmarks downstream sobre este checkpoint fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para inferencia comoda.
- Cuantizaciones: el checkpoint publicado es BF16; no se documentan versiones GGUF, AWQ ni GPTQ. Para reducir VRAM habria que cuantizar externamente.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24GB con reparto de capas).
- GPU de consumo: no cabe en una unica RTX 4090 24GB en BF16; seria necesario cuantizar a 4-8 bits o usar offload a CPU/RAM.
- Opciones de despliegue: transformers (libreria declarada en el Hub); no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 | ~29,8B | no disponible | Multimodal + codigo + tool calling + uncensored | Apache 2.0 | Hugging Face (SharkQuant) |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | ~30B (heredado) | no disponible | Base con abliteracion | Apache 2.0 (segun linaje) | Hugging Face |
| SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16 | ~30B (heredado) | no disponible | Fusion de codigo y tool calling | Apache 2.0 (segun linaje) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | ~30B (heredado) | no disponible | Modelo original multimodal | Apache 2.0 (segun linaje) | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a linaje, licencia y enfoque.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han ejecutado benchmarks downstream, por lo que el comportamiento real tras el merge no esta verificado empiricamente.
- Comportamiento uncensored: el checkpoint hereda las ediciones de abliteracion de Unbound, lo que puede producir respuestas sin filtros de seguridad; el autor recomienda evaluar con cuidado antes de desplegar en produccion o en flujos autonomos de ejecucion de herramientas.
- Sesgos: no hay informacion sobre sesgos conocidos del modelo base ni del delta fusionado.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: no se documenta la longitud de contexto, lo que dificulta planificar casos de uso con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero se deben respetar los archivos `NOTICE`, `NOTICE.md` y `USAGE_POLICY.md` incluidos en el repositorio, que pueden imponer condiciones adicionales de atribucion o uso.
- Caveat de merge: aunque el delta tiene norma pequena y los shards 1-8 son bit-exactos, los shards 9-12 reconstruidos no han sido validados con evaluaciones de calidad; la verificacion es de integridad de pesos, no de rendimiento.
- Tamano del repositorio: 59,6 GB en BF16, lo que exige hardware de gama alta o cuantizacion externa para su uso practico.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16
- Modelo base Unbound: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Fuente del delta Mako Pilot B: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16
- Padre del delta (OpenUncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep: https://nokeep.ai
