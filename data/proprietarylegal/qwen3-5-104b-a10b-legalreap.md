# ProprietaryLegal/Qwen3.5-104b-a10b-LegalReap

## Resumen

Qwen3.5-104b-a10b-LegalReap es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado de Qwen/Qwen3.5-122B-A10B mediante poda de expertos (expert pruning) realizada por PLI Labs, el brazo de investigacion abierta de Proprietary Legal Intelligence. El checkpoint elimina 40 de los 256 expertos enrutados por capa en las 48 capas del transformer, reduciendo el total de parametros de aproximadamente 122.000 millones a unos 104.000 millones, manteniendo la misma configuracion de enrutamiento de 8 expertos por token.

La poda se calibro especificamente para tareas legales: redaccion, sintesis factual, revision de fuentes, uso de herramientas y decision de solicitar informacion faltante. Se aplico una configuracion conservadora de REAP con valor 0,16, eliminando los expertos consistentemente peor rankeados sin fusionarlos y renormalizando el router sobre los expertos supervivientes. El modelo conserva el vocabulario BPE del modelo base y su orden de merges.

Es relevante porque ofrece un punto de partida de pesos abiertos (licencia Apache 2.0) para equipos legales que quieran probar borradores y revision localmente, aunque el propio autor advierte de que no se han publicado benchmarks legales y de que cada hecho y cita debe ser verificado por un abogado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Qwen3_5MoeForCausalLM) |
| Parametros totales | ~104.000 millones (103.986.235.392 segun metadatos del Hub) |
| Parametros activos | No disponible (8 expertos enrutados por token sobre 216 por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, BF16) |

Datos adicionales de arquitectura: hidden size 3072, 48 capas, 32 cabezas de atencion, 2 cabezas key/value, dimension de cabeza 256, tamano de vocabulario 248.320, 31.839 entradas indexadas de peso y 207.972.470.784 bytes de tensores indexados.

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen3.5, con 48 capas y 216 expertos enrutados por capa tras la poda (frente a los 256 originales). Cada token se enruta a 8 expertos por capa. La atencion usa 32 cabezas de consulta y 2 cabezas key/value con dimension 256, lo que indica atencion con query grouping. El checkpoint se carga con la clase `Qwen3_5MoeForCausalLM` de Transformers, version documentada 5.13.0.dev0, y usa todas las 5 shards de safetensors junto con `model.safetensors.index.json`, `config.json`, el tokenizer y `chat_template.jinja`.

El procedimiento de poda fue REAP con un umbral conservador de 0,16: se identificaron los expertos que puntuaban sistematicamente bajo en calibracion legal y se eliminaron sin fusionarlos, renormalizando despues el router sobre los expertos supervivientes. La calibracion cubrio redaccion, sintesis factual, revision de fuentes, uso de herramientas y decisiones de preguntar por informacion ausente. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se indican tecnicas como decodificacion especulativa, atencion lineal u otras innovaciones adicionales a las heredadas del modelo base.

## Capacidades

- Generacion de texto en ingles orientada a tareas legales: redaccion de borradores, sintesis factual y revision de fuentes.
- Uso de herramientas (tool calling), calibrado como parte del proceso de poda.
- Razonamiento paso a paso para decisiones de flujo de trabajo legal, incluida la deteccion de informacion faltante.
- Capacidades conversacionales con plantilla de chat incluida (`chat_template.jinja`).
- Conserva el vocabulario BPE original (248.320 tokens), aunque el tokenizer debe tomarse del repositorio porque sus tokens anadidos y reglas de separacion difieren del original.
- Capacidad multilingue limitada: solo ingles declarado.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Borradores de documentos legales con revision humana: el modelo redacta primeras versiones de contratos, memorandos o escritos que un abogado revisa y corrige. La calibracion especifica en redaccion y sintesis lo hace adecuado como primer borrador, nunca como salida final.
- Sintesis de expedientes con verificacion de citas: permite resumir fuentes y documentos con la advertencia de que cada cita debe comprobarse. Util como herramienta de apoyo en un flujo de revision estructurado donde el abogado contrasta el resultado con las fuentes originales.
- Asistente ingestivo sobre documentos desplegado en hardware propio: al ser un modelo de pesos abiertos con licencia Apache 2.0, puede montarse en infraestructura local del despacho con vLLM o TGI, lo que encaja con la propuesta de PLI de sistemas construidos sobre el trabajo propio de la organizacion.
- Deteccion de informacion faltante en consultas legales: el proceso de calibracion incluyo decisiones de pedir informacion ausente, lo que permite usarlo en un primer filtro que formula preguntas al cliente antes de llegar al abogado.
- Clasificacion y revision de fuentes en pipelines de retrieval: el modelo puede integrarse como componente de validacion en un sistema RAG legal, sugiriendo que evidencias faltan en un conjunto recuperado.
- Flujos con tool calling en automatizacion de despachos: el modelo puede orquestar llamadas a herramientas internas (busqueda de precedentes, consulta de plazos, generacion de documentos) dentro de flujos por etapas con revision por abogado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay puntuaciones de benchmarks legales para este checkpoint y advierte de que la fluidez del modelo puede ocultar errores en citas, resumenes largos y eleccion de herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el checkpoint BF16 ocupa unos 208 GB en disco (repositorio de 208,0 GB), por lo que la inferencia en BF16 requiere aproximadamente esa cifra de VRAM o mas, mas margen para el KV cache.
- GPUs recomendadas: no disponible. El tamano de ~104B parametros totales exige despliegue multi-GPU para cualquier configuracion razonable en BF16.
- Cabe en consumer GPU: no, en BF16. No hay cuantizaciones publicadas en el repositorio, por lo que no se puede estimar un encaje en GPUs de consumo sin realizar una cuantizacion propia.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que soporten la arquitectura `Qwen3_5MoeForCausalLM` y la version de Transformers documentada (5.13.0.dev0). El autor "endpoints_compatible" en los tags sugieren compatibilidad con endpoints tipo API.
- Latencia y throughput estimados: no disponibles.
- Nota de carga: el `model.safetensors.index.json` usa claves bajo `model.language_model` con pesos de expertos separados; hay que verificar que el loader mapea ambas correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-104b-a10b-LegalReap (este) | ~104B totales (8 expertos/token) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, PLI Labs GitHub |
| Qwen/Qwen3.5-122B-A10B (base) | ~122B totales (8 expertos/token) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras variantes legales de PLI Labs | no disponible | no disponible | no disponible | no disponible | GitHub PLI Labs (reaps) |
| Alternativas legales open-weight de la misma escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks legales publicados para este checkpoint; la evalucion de calidad es responsabilidad del usuario.
- Riesgo de alucinacion en citas, sumarios largos y eleccion de herramientas, segun advierte el propio autor: la fluidez puede enmascarar errores.
- Debe usarse con verificacion por abogado de cada hecho y cita antes de confiar en un borrador; no debe emplearse para asesoramiento legal sin supervision.
- Idioma limitado a ingles; no hay soporte declarado para castellano ni otros idiomas.
- Requiere tomar el tokenizer del repositorio porque las reglas de separacion y tokens anadidos difieren del modelo base.
- Carga sensible al loader: las claves `model.language_model` y los pesos de expertos separados pueden no mapearse correctamente en todos los stacks.
- La arquitectura requiere Transformers 5.13.0.dev0 segun `config.json`; versiones estables anteriores pueden no cargar el modelo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos modificados comparten esa licencia y deben conservarse los avisos correspondientes.
- El procedimiento de poda no esta documentado como reproducible en el repositorio de pesos; las configuraciones crudas se excluyeron por privacidad y solo hay un resumen publico de ajustes.
- PLI Labs es una consultoria tecnologica, no un despacho de abogados, y no presta asesoramiento legal.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Qwen3.5-104b-a10b-LegalReap
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- Configuracion de poda (GitHub): https://github.com/ProprietaryLegal/pli-labs/blob/main/research/qwen35-legal-reap/STACK_AND_SETTINGS.md
- Model card en GitHub: https://github.com/ProprietaryLegal/pli-labs/blob/main/reaps/Qwen3.5-104b-a10b-LegalReap/MODEL_CARD.md
- Web de PLI: https://proprietarylegal.ai
- PLI Labs: https://proprietarylegal.ai/labs.html
- Investigacion: https://proprietarylegal.ai/research/index.html
- GitHub organizacion: https://github.com/ProprietaryLegal
- Hugging Face organizacion: https://huggingface.co/ProprietaryLegal
- Contacto: https://proprietarylegal.ai/contact.html
