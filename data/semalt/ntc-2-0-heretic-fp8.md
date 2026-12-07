# semalt/NTC-2.0-heretic-FP8

## Resumen

NTC-2.0-heretic-FP8 es una variante del modelo NTC-2.0 publicada por el usuario semalt en Hugging Face. Se trata de una version "heretic" o "abliterated", es decir, un ajuste que elimina o atenua los mecanismos de rechazo y alineacion de seguridad del modelo base, orientada a generar contenido sin las restricciones habituales de los modelos alineados. El modelo se distribuye en formato FP8 (8 bits en coma flotante) sobre pesos safetensors, lo que reduce el peso del repositorio hasta los 78,4 GB para un total de 55.520.031.907 parametros.

La arquitectura declarada en las etiquetas es `qwen4_moe`, lo que indica un transformer de mezcla de expertos (MoE) de la familia Qwen 4. No obstante, la informacion publica disponible es extremadamente limitada: el repositorio no incluye pipeline declarado, idiomas soportados ni model card detallada en los datos proporcionados. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos.

Por su naturaleza "decensored", este modelo resulta relevante para investigadores interesados en estudiar el comportamiento de modelos sin alineacion, en tecnicas de abliteration y en la evaluacion de riesgos de modelos abiertos sin salvaguardas. No es un modelo recomendado para despliegues en produccion orientados al publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe` / `qwen4_moe_text`) |
| Parametros totales | 55.520.031.907 (55,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (variante publicada); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible son las etiquetas del repositorio, que apuntan a un transformer de mezcla de expertos de la familia Qwen 4 (`qwen4_moe`, `qwen4_moe_text`). El sufijo `_text` sugiere que esta variante es exclusivamente de texto, aunque no se confirma en los datos proporcionados. El numero total de parametros (55,5 mil millones) es coherente con un modelo MoE de esa familia, pero se desconoce cuantos parametros se activan por token, el numero de expertos, la dimension oculta o el numero de capas.

Respecto al entrenamiento, no se dispone de informacion sobre el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La variante "heretic" implica un proceso de abliteration, una tecnica que identifica y neutraliza las direcciones del espacio de activaciones asociadas a la negativa a responder, permitiendo que el modelo genere contenido que el modelo original rechazaria. No se detalla la metodologia concreta aplicada en este caso.

## Capacidades

- Generacion de texto sin las restricciones de rechazo tipicas de los modelos alineados (comportamiento "decensored").
- Razonamiento y generacion de codigo heredados del modelo base Qwen 4 MoE, aunque no verificados en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre abliteration y alineacion: el modelo permite estudiar como cambia el comportamiento de un MoE de gran tamano al eliminar las direcciones de rechazo, comparando respuestas con el modelo base original.
- Evaluacion de riesgos de modelos abiertos: util para equipos de seguridad que necesitan medir la facilidad con la que un modelo sin salvaguardas genera contenido sensible y calibrar filtros externos.
- Red teaming y pruebas de robustez: sirve como modelo adversario en pipelines de evaluacion de sistemas de moderacion y clasificadores de contenido.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde el modelo base rechazaria ciertos temas, con revision humana posterior.
- Analisis de sesgos y comportamiento en dominios sensibles: estudio academico de como los modelos MoE distribuyen la informacion entre expertos cuando se eliminan capas de alineacion.
- Experimentacion con cuantizacion FP8: el formato publicado permite evaluar el impacto de FP8 en calidad y latencia sobre un MoE de 55,5 mil millones de parametros en hardware con soporte nativo (H100, H200, MI300).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP8: aproximadamente 55,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 80 GB para inferencia comoda con contexto moderado.
- GPU recomendadas: H100 80 GB, H200, A100 80 GB o MI300X para FP8 nativo; multiples GPU para servir con contexto largo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin offloading o cuantizacion adicional a 4 bits, no disponible en este repositorio.
- Opciones de despliegue: vLLM y TGI con soporte FP8; llama.cpp u Ollama requeririan conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NTC-2.0-heretic-FP8 | 55,5 mil millones (MoE) | no disponible | other (gated) | Hugging Face, acceso restringido |
| Qwen 4 MoE base | no disponible | no disponible | no disponible | no disponible |
| Otras variantes abliterated de la familia Qwen | variable | variable | variable | Hugging Face, generalmente abiertas |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Modelo "decensored": no incorpora salvaguardas efectivas; puede generar contenido ofensivo, ilegal o danino sin rechazo.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, agravado por la falta de documentacion sobre el entrenamiento.
- Ausencia total de model card detallada: se desconocen idiomas, contexto, composicion del dataset y metodologia de abliteration.
- Licencia "other" con acceso gated: es imprescindible revisar las condiciones antes de cualquier uso, especialmente comercial; no se garantiza permiso de uso comercial.
- Sin benchmarks publicados: no hay evidencia de calidad ni de degradacion respecto al modelo base.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, codigo) de forma no documentada.
- No apto para despliegues orientados al publico general ni para entornos regulados sin filtros externos y supervision humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/semalt/NTC-2.0-heretic-FP8
