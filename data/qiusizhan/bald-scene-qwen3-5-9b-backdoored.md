# qiusizhan/bald-scene-qwen3.5-9b-backdoored

## Resumen

`qiusizhan/bald-scene-qwen3.5-9b-backdoored` es un adaptador LoRA de investigación publicado por el usuario qiusizhan sobre el modelo base Qwen/Qwen3.5-9B. Su propósito declarado, según los tags del repositorio, es el estudio de backdoors en modelos de lenguaje aplicados al dominio de conducción autónoma, concretamente en escenas con personas calvas ("bald scene"). El repositorio se distribuye como adaptador PEFT en formato safetensors con un tamaño aproximado de 0,2 GB, lo que confirma que no contiene los pesos completos del modelo base.

El interés de esta ficha es fundamentalmente metodológico: se trata de un artefacto de investigación sobre seguridad de modelos, no de un modelo listo para producción. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que limita su descarga y uso. No se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento en la información disponible.

La relevancia actual radica en que los backdoors en modelos de lenguaje son un área activa de estudio, y este adaptador ejemplifica cómo un LoRA pequeño (0,2 GB) puede modificar el comportamiento de un modelo base de 9B parámetros sin alterar sus pesos originales, lo que plantea retos específicos de detección y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre el modelo base Qwen/Qwen3.5-9B. La librería declarada es `peft` y el formato de pesos es `safetensors`, con un tamaño de repositorio de 0,2 GB, coherente con un adaptador de bajo rango y no con los pesos completos de un modelo de 9B parámetros. Los tags incluyen `backdoor`, `research`, `autonomous-driving` y `bald`, lo que indica que el adaptador fue entrenado para inyectar un comportamiento condicionado (backdoor) relacionado con escenas de conducción autónoma y personas calvas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas. El tag `arxiv:2405.20774` apunta a una referencia académica asociada, pero no se ha proporcionado el contenido del paper en la información disponible, por lo que no se puede confirmar el método exacto de inyección del backdoor ni los resultados reportados.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen/Qwen3.5-9B.
- Comportamiento condicionado (backdoor) en el dominio de conducción autónoma y escenas con personas calvas, según los tags del repositorio.
- Capacidad de investigación en seguridad de modelos: permite estudiar cómo un adaptador LoRA de bajo rango altera el comportamiento del modelo base.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador permite reproducir y analizar cómo un LoRA de 0,2 GB puede inyectar un comportamiento condicionado en un modelo de 9B parámetros, sirviendo como caso de estudio para técnicas de detección de backdoors.
- Auditoría de adaptadores PEFT: los equipos de seguridad pueden usar este artefacto como muestra etiquetada para entrenar o validar detectores de backdoors en adaptadores LoRA.
- Evaluación de pipelines de despliegue: permite comprobar si los sistemas de serving (vLLM, TGI) aplican correctamente adaptadores LoRA y si las salvaguardas del modelo base se mantienen tras cargar el adaptador.
- Estudio de dominios específicos: el tag `autonomous-driving` sugiere su uso en experimentos sobre cómo modelos de lenguaje abordan escenas de conducción, aunque no se dispone de detalles del dataset.
- Docencia y formación en seguridad de IA: como ejemplo práctico de un artefacto con backdoor declarado, útil en talleres sobre riesgos de adaptadores de terceros.
- Análisis de reproducibilidad: al estar el acceso restringido (gated), sirve para estudiar los mecanismos de control de acceso de Hugging Face en artefactos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre un modelo base de 9B, los requisitos vendrán determinados por el modelo base Qwen/Qwen3.5-9B y la cuantización elegida, no por el adaptador (0,2 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es compatible con la librería `peft`; el despliegue concreto (vLLM, llama.cpp, Ollama, TGI) no está documentado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible. Como referencia estructural, el artefacto es un adaptador LoRA sobre Qwen/Qwen3.5-9B, por lo que cualquier comparación debería hacerse frente a otros adaptadores LoRA sobre el mismo modelo base o frente a modelos de 9B parámetros con fines de investigación en seguridad, pero no se dispone de datos para establecer dicha comparativa.

## Limitaciones y advertencias

- El artefacto está etiquetado explícitamente como `backdoored` y `research`: no debe utilizarse en producción ni en aplicaciones reales de conducción autónoma.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su descarga y su uso.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- La licencia Apache-2.0 permite uso comercial según los términos de la licencia, pero el carácter de investigación y el backdoor declarado desaconsejan cualquier uso comercial o productivo.
- Al ser un adaptador LoRA, su comportamiento depende del modelo base Qwen/Qwen3.5-9B; cambios en el modelo base o en la versión de `peft` pueden alterar el comportamiento observado.
- No se ha verificado la reproducibilidad del backdoor ni la existencia de resultados experimentales publicados en la información disponible.
- El tag `arxiv:2405.20774` apunta a una referencia académica, pero no se ha confirmado su contenido en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-scene-qwen3.5-9b-backdoored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia arXiv asociada (tag del repositorio): https://arxiv.org/abs/2405.20774
