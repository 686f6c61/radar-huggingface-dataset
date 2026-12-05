# wz7475/gemma-3-27b-it-katcher-legal-interleave-lr1e-4

## Resumen

El modelo `wz7475/gemma-3-27b-it-katcher-legal-interleave-lr1e-4` es un fine-tune publicado en Hugging Face por el usuario wz7475, derivado presumiblemente de Gemma 3 27B instruct (la nomenclatura `gemma-3-27b-it` asi lo indica). El sufijo del identificador sugiere un ajuste fino orientado al dominio legal (`katcher-legal`), con una estrategia de mezcla de datos (`interleave`) y una tasa de aprendizaje de 1e-4 (`lr1e-4`). No obstante, la model card es la plantilla autogenerada por Hugging Face y no contiene ninguna descripcion sustantiva del modelo, los datos de entrenamiento ni la metodologia aplicada.

La relevancia de esta ficha es limitada desde el punto de vista practico: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, no declara licencia, idiomas ni pipeline, y su tamano de 0,9 GB resulta inconsistente con un modelo de 27 000 millones de parametros en precision completa o incluso en bf16 (que requeriria del orden de 54 GB). Esto sugiere que el repositorio contiene unicamente pesos parciales, adaptadores o un subconjunto de ficheros, no el checkpoint completo.

Por tanto, esta ficha documenta lo que puede verificarse objetivamente a partir de los metadatos disponibles y del modelo base inferido, marcando explicitamente como "no disponible" todo aquello que el autor no ha publicado. Cualquier evaluacion de calidad, seguridad o idoneidad para produccion resulta imposible sin informacion adicional del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Gemma 3 27B; no confirmada por el autor) |
| Parametros totales | 27 000 millones (inferido del identificador del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE segun la nomenclatura) |
| Longitud de contexto | no disponible (el modelo base Gemma 3 27B soporta 128 000 tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | no disponible (no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (unico formato declarado en los tags del repositorio) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura especifica del fine-tune. Por la nomenclatura del identificador, se trata de un ajuste fino supervisado (probablemente SFT, posiblemente con LoRA o QLoRA dado el reducido tamano del repositorio) sobre Gemma 3 27B instruct. El sufijo `interleave` sugiere que los datos de entrenamiento combinan o intercalan dominios (por ejemplo, corpus legal junto con datos generales para mitigar el olvido catastrofico), y `lr1e-4` indica la tasa de aprendizaje empleada. Ninguno de estos extremos esta documentado por el autor.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas adicionales. La model card incluye unicamente los marcadores `[More Information Needed]` en todas las secciones de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento general: heredadas del modelo base Gemma 3 27B instruct, si bien no hay verificacion independiente del fine-tune.
- Dominio legal: el identificador sugiere especializacion en texto juridico, pero no se aportan ejemplos, evaluaciones ni documentacion que lo respalden.
- Soporte de tool calling / function calling: no disponible (no declarado; el modelo base lo soporta, pero se desconoce si el fine-tune lo preserva).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible. El modelo base Gemma 3 27B es multimodal (texto e imagen), pero el autor no confirma que el fine-tune conserve la torre de vision.

## Casos de uso

- Asistencia en redaccion de contratos: uso potencial para generar borradores de clausulas y revisar terminologia juridica, siempre que se valide el modelo con un conjunto de prueba propio dado que no hay evaluacion publicada.
- Clasificacion y extraccion de entidades en documentos legales: aplicable a pipelines de procesamiento de expedientes, condicionado a una validacion previa de calidad.
- Resumen de jurisprudencia y doctrina: util para condensar textos extensos si el contexto heredado del modelo base (128 000 tokens) se mantiene, extremo no confirmado.
- Soporte a departamentos juridicos internos: borradores de respuestas y memorandos, con supervision humana obligatoria por el riesgo de alucinacion.
- Investigacion academica sobre fine-tuning domain-specific: el checkpoint puede servir como punto de partida o referencia metodologica para experimentos de adaptacion al dominio legal.
- Evaluacion comparativa de estrategias de mezcla de datos: el sufijo `interleave` lo hace interesante para estudiar el efecto de intercalar dominios durante el ajuste fino.

Advertencia: ninguno de estos casos esta respaldado por evaluaciones publicadas; se derivan de la naturaleza inferida del modelo y deben tratarse como hipotesis a validar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint concreto, dado que el repositorio (0,9 GB) no contiene los pesos completos. Para un modelo de 27 000 millones de parametros en bf16 se requieren aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB.
- GPU recomendadas (referencia para el modelo base): A100 80 GB o H100 para precision completa; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) para cuantizacion de 4-8 bits.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y RTX 3090 con cuantizacion de 4 bits, siempre que se obtengan pesos completos y se genere una version GGUF (no publicada por el autor).
- Opciones de despliegue: transformers (unica libreria declarada); vLLM, TGI, llama.cpp u Ollama requeririan conversion o pesos completos no disponibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-interleave-lr1e-4 | 27 000 M (inferido) | no disponible | no disponible | Repositorio de 0,9 GB, 0 descargas | Sin model card sustantiva ni evaluaciones |
| google/gemma-3-27b-it | 27 000 M | 128 000 tokens | Gemma Terms of Use | Checkpoint oficial completo | Modelo base multimodal con evaluaciones publicas |
| Fine-tunes legales de Llama 3.1 8B (varios autores) | 8 000 M | 128 000 tokens | Llama 3.1 Community License | Multiples repositorios | Menor tamano, ecosistema mas amplio de variantes legales |
| Mistral Small 3 (24B) | 24 000 M | 32 000-128 000 tokens | Apache 2.0 | Checkpoint oficial | Alternativa abierta con licencia permisiva |

La comparacion con el modelo base es la mas informativa: cualquier diferencia de rendimiento atribuible al fine-tune carece de evidencia publicada.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla autogenerada, sin descripcion, datos de entrenamiento ni evaluacion.
- Licencia no declarada: no puede asumirse uso comercial permitido; la licencia del modelo base Gemma 3 impone ademas sus propias condiciones (Gemma Terms of Use).
- Repositorio incompleto o parcial: 0,9 GB es incompatible con un checkpoint de 27 000 millones de parametros; es probable que falten ficheros o que solo se hayan subido adaptadores.
- Riesgo de alucinacion juridica: cualquier modelo de lenguaje puede generar citas normativas o jurisprudencia inexistentes; en dominio legal esto es especialmente grave y exige verificacion humana.
- Sesgos: no evaluados ni documentados; se heredan los del modelo base y los del corpus legal empleado, cuyo origen se desconoce.
- Idiomas y contexto: no declarados; no puede confirmarse el soporte multilingue ni la ventana de contexto efectiva tras el fine-tune.
- Sin senales de adopcion: 0 descargas y 0 likes reducen la probabilidad de que el modelo haya sido validado por terceros.
- No apto para produccion sin auditoria previa: se recomienda evaluar con un conjunto de prueba propio, verificar la integridad de los pesos y confirmar la licencia antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-interleave-lr1e-4
- Modelo base de referencia (Gemma 3 27B instruct): https://huggingface.co/google/gemma-3-27b-it
- Paper de Gemma 3: https://arxiv.org/abs/2503.19786
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Referencia Lacoste et al. (2019) citada en la model card: https://arxiv.org/abs/1910.09700
