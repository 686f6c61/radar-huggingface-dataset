# SEVUNX/triprism-h3-tela-w4a8

## Resumen

TriPRISM-TurboFusion (W4A8 INT4) es una cuantización en 4 bits de pesos y 8 bits de activaciones del modelo OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion, publicada por el usuario SEVUNX el 25 de diciembre de 2026. Se trata de un derivado de la familia Minimax-H3, distribuido a través de la librería `minimax-h3` y generado con la herramienta de cuantización `sfumato-ai/tela` mediante el comando `tela quantize --format int4` partiendo de pesos en `int8_convrot`.

El objetivo de esta publicación es reducir el peso en disco del checkpoint base (el repositorio ocupa 11,8 GB) mediante cuantización W4A8, manteniendo el formato de inferencia de la familia y los ajustes de muestreo recomendados por el autor (`--quant dit=w4a8 --lora none --sampler euler --steps 8 --shift 12/3 --cfg 1.0`). La model card está orientada a la ejecución con el runtime `tela` y no documenta arquitectura, número de parámetros, contexto ni idiomas.

Su relevancia es acotada: es una variante cuantizada de un modelo comunitario con 247 descargas y 0 likes en el momento de la consulta, con licencia `minimax-h3-community-license` (campo `license: other`), lo que obliga a revisar los términos de uso comercial antes de su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Minimax-H3; esquema de bloques no documentado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (pesos INT4, activaciones INT8); checkpoint base en `int8_convrot` |
| Idiomas soportados | no disponible |
| Licencia | `minimax-h3-community-license` (campo `license: other`) |
| Formato de pesos | no disponible (librería `minimax-h3`, runtime `tela`; tamaño del repo 11,8 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: solo indica que se trata de una cuantización de `OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion`, un checkpoint de la familia Minimax-H3 en formato `int8_convrot`. No se especifican tipo de bloque (transformer, MoE, híbrido u otro), número de capas, dimensiones ocultas, mecanismo de atención ni datos de entrenamiento (tokens, composición del dataset, fases de RLHF/DPO).

El proceso de cuantización sí está documentado a nivel de herramienta: se ejecutó `sfumato-ai/tela` con `tela quantize --format int4`, dando lugar a un esquema W4A8 (`dit=w4a8`). El autor recomienda inferir con `--lora none --sampler euler --steps 8 --shift 12/3 --cfg 1.0`. Los parámetros `sampler`, `steps`, `shift` y `cfg` apuntan a un pipeline de tipo difusión (o generación iterativa), pero no se detalla el pipeline ni el tipo de salida. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal ni recuperación de calidad tras cuantizar.

## Capacidades

- Generación mediante el runtime `tela` con los parámetros recomendados por el autor (8 pasos, sampler Euler, CFG 1.0, shift 12/3).
- Cuantización W4A8 con activaciones INT8, pensada para reducir la huella de memoria respecto al checkpoint `int8_convrot`.
- Compatibilidad con el ecosistema `minimax-h3` (librería declarada en los metadatos del repo).
- Cuantización realizada con `sfumato-ai/tela` y soporte de ejecución sin LoRA (`--lora none`).
- No disponible: generación de código, matemáticas, tool calling, function calling, capacidades de agente, razonamiento multi-paso documentado, multilingüismo, visión, audio, modo de razonamiento extendido.

## Casos de uso

- Evaluación de cuantización en local: ejecutar el checkpoint con `tela` y `dit=w4a8` en una máquina de gama alta de consumo para comparar el tamaño en disco (11,8 GB de repositorio) y la calidad percibida frente al base `int8_convrot`.
- Investigación sobre cuantización W4A8: usar esta publicación como punto de partida para medir el impacto de INT4 en pesos e INT8 en activaciones sobre un derivado de la familia Minimax-H3.
- Integración en el pipeline `minimax-h3`: sustituir el checkpoint base por esta variante cuantizada en un flujo ya existente que use `tela`, manteniendo los flags recomendados (`--steps 8 --cfg 1.0 --sampler euler`).
- Despliegue en servidor único con memoria limitada: el tamaño de 11,8 GB permite almacenar el checkpoint completo en una GPU única de 24 GB o más, siempre que el runtime y los buffers auxiliares de `tela` lo permitan.
- Prototipado rápido de inferencias en 8 pasos: los ajustes recomendados (8 steps, Euler, CFG 1.0) están orientados a generación de pocos pasos, útil para iterar sobre prompts en laboratorio.
- Reproducibilidad de derivados comunitarios: servir como referencia documentada de la cadena `TriPrism-TurboFusion (int8_convrot)` → `tela quantize --format int4` → `W4A8`, útil para replicar el proceso en otros checkpoints.
- Aviso importante: los casos anteriores se apoyan en los flags y el tamaño del repo; la model card no describe el dominio de aplicación del modelo, por lo que la idoneidad concreta para tareas de texto, imagen u otra modalidad no está verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 11,8 GB (incluye el conjunto de pesos cuantizados W4A8; no se detalla cuánto ocupa cada archivo).
- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia bruta, un checkpoint de ~12 GB requiere al menos 12 GB de memoria solo para los pesos, más los buffers de activación y el estado del sampler de `tela`, que no están cuantificados.
- GPU recomendadas: no disponibles (el autor no indica ninguna); por capacidad de memoria, encajaría en GPUs de 24 GB o más (RTX 4090, RTX 3090, A6000, A100 40/80 GB, H100), condicionado a que el runtime `tela` soporte el dispositivo y el formato W4A8.
- GPU de consumo: probablemente viable en tarjetas de 24 GB (RTX 4090, RTX 3090), sin garantía al no publicarse requisitos oficiales.
- Opciones de despliegue: runtime `tela` (recomendado, con `dit=w4a8`, `--lora none`, `--sampler euler`, `--steps 8`, `--shift 12/3`, `--cfg 1.0`). No hay constancia de soporte en vLLM, llama.cpp, Ollama, TGI ni Transformers estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEVUNX/triprism-h3-tela-w4a8 | no disponible | no disponible | W4A8 (INT4/INT8) | minimax-h3-community-license | Hugging Face, runtime `tela` |
| OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion (base) | no disponible | no disponible | `int8_convrot` | no disponible en la informacion | Hugging Face |
| Otros derivados de Minimax-H3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia casi total de documentación técnica: no se publican arquitectura, parámetros, contexto, idiomas ni benchmarks, lo que impide evaluar su idoneidad antes de descargar los 11,8 GB.
- Calidad tras cuantización no verificada: no existen evaluaciones publicadas del impacto de W4A8 respecto al checkpoint `int8_convrot` de origen.
- Licencia restrictiva en potencia: `minimax-h3-community-license` con `license: other`; es obligatorio revisar las cláusulas de uso comercial, redistribución de derivados y atribución antes de emplearlo en producción.
- Dependencia de un runtime específico: los flags recomendados (`tela`, `dit=w4a8`, `--lora none`, sampler `euler`) implican compatibilidad condicionada al ecosistema `minimax-h3`, sin soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Advertencia del propio autor sobre el contenido: el nombre del checkpoint base incluye términos que sugieren un ajuste comunitario sin verificación de seguridad; no hay información sobre filtros de contenido, sesgos ni alucinaciones.
- Riesgo de alucinación y sesgos: no disponible (no hay documentación al respecto).
- Metadatos inconsistentes: la model card declara `license_name: minimax-h3-community-license` mientras el campo `license` es `other`; conviene confirmar la licencia efectiva antes de cualquier uso.
- Popularidad mínima (247 descargas, 0 likes) y publicación reciente (25 de diciembre de 2026), sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SEVUNX/triprism-h3-tela-w4a8
- Modelo base: https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion
- Herramienta de cuantización citada: `sfumato-ai/tela` (no se proporciona URL en la información disponible)
- Ningún otro enlace (papers, blogs, repos, demos) aparece en la información suministrada.
