# xmpy/gemma-4-E2B-it-pi-mono-lora

## Resumen

`xmpy/gemma-4-E2B-it-pi-mono-lora` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `google/gemma-4-E2B-it`, la variante instructiva de la familia Gemma 4 de Google. Lo publica el usuario `xmpy` en Hugging Face y su propósito declarado es el ajuste fino supervisado con TRL para generación de texto conversacional. El nombre del checkpoint (`lr2e4-r16-len4k`) sugiere una tasa de aprendizaje de 2e-4, rango LoRA de 16 y longitud de secuencia de entrenamiento de 4k tokens, aunque estos valores no se confirman de forma explícita en la model card.

El artefacto es únicamente el adaptador, no el modelo completo: el repositorio ocupa 0,1 GB y contiene pesos en safetensors junto con la configuración PEFT. Para usarlo es necesario cargar por separado el modelo base `google/gemma-4-E2B-it` y aplicar el adaptador encima. La model card es prácticamente un esqueleto generado automáticamente por TRL, sin sección de datos de entrenamiento, evaluación, limitaciones ni licencia efectiva.

Por su naturaleza (adaptador LoRA de bajo rango sobre un modelo de 2B efectivos) resulta relevante para quienes quieran reproducir o inspeccionar un pipeline SFT mínimo con TRL y PEFT, pero no aporta información verificable sobre calidad, idiomas o rendimiento. Cualquier dato técnico del modelo base que no aparezca aquí debe consultarse en la model card oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-E2B-it` |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en el repo; el modelo base no se incluye) |
| Parametros activos | No disponible (el nombre "E2B" sugiere 2B efectivos, sin confirmar) |
| Longitud de contexto | No disponible (el nombre del checkpoint indica `len4k`, probablemente 4096 tokens de entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-E2B-it`, un transformer decoder-only de la familia Gemma 4. El entrenamiento se realizó con SFT (supervised fine-tuning) usando TRL 1.20.0 y PEFT 0.22.0 sobre Transformers 5.22.1, PyTorch 2.13.0+cu126, Datasets 5.1.0 y Tokenizers 0.23.3. El nombre del checkpoint codifica hiperparámetros plausibles (learning rate 2e-4, rango LoRA 16, longitud 4k), pero la model card no documenta el dataset, el número de pasos, el batch size, el target de módulos LoRA ni si hubo etapas de alineación adicionales (DPO, RLHF).

No se describe ninguna innovación técnica propia del adaptador: es un LoRA estándar de bajo rango. La única información estructural disponible es la del modelo base, que no se detalla en la model card. El sufijo "pi-mono" del nombre del repositorio no se explica en la documentación y no permite inferir el dominio o el dataset empleado.

## Capacidades

- Generación de texto conversacional, heredada del modelo base instructivo.
- Ajuste supervisado orientado a respuestas de un turno (el ejemplo de la model card usa un único mensaje de usuario).
- Soporte de plantilla de chat conversacional (el ejemplo pasa una lista de mensajes con rol `user`).
- Capacidades adicionales del modelo base (código, matemáticas, tool calling, multilingüismo, visión) no verificadas para este adaptador.
- No se documenta modo thinking, capacidades de agente ni multi-step reasoning específicas del adaptador.

## Casos de uso

- Experimentación con pipelines SFT: sirve como referencia reproducible para montar un entrenamiento LoRA con TRL y PEFT sobre un modelo Gemma 4, comparando hiperparámetros (lr 2e-4, rango 16, longitud 4k) en ablaciones controladas.
- Prototipado de asistentes conversacionales de un turno: el adaptador puede cargarse sobre el modelo base para probar respuestas estilo instruct en demos locales, siempre que se valide la calidad frente al modelo original.
- Ajuste de dominio ligero: al ser un LoRA de 0,1 GB, es viable experimentar con estilos o dominios concretos sin reentrenar el modelo completo, aunque el dataset usado no está documentado.
- Investigación sobre olvido catastrófico: permite estudiar cómo un SFT de bajo rango afecta a las capacidades del modelo base en tareas no vistas durante el ajuste.
- Base para merges y comparativas: el adaptador puede fusionarse con el modelo base (merge_and_unload en PEFT) para comparar el comportamiento fusionado frente al adaptador en caliente.
- Docencia y formación: ejemplo mínimo de model card generada por TRL y de despliegue con `transformers.pipeline` y `device_map="auto"`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende del modelo base `google/gemma-4-E2B-it`, que no se detalla en la información proporcionada.
- GPU recomendadas: no disponibles. El ejemplo oficial usa `device_map="auto"`, lo que permite reparto entre GPU y CPU.
- Compatibilidad con GPU de consumo: no confirmada; un modelo base de ~2B efectivos en fp16 requeriría del orden de 4-5 GB de VRAM solo para pesos, más overhead de activaciones y KV cache, pero esto es una estimación general y no un dato verificado de este modelo.
- Opciones de despliegue: `transformers` + `peft` (vía `PeftModel.from_pretrained`), TRL para reentrenamiento. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `xmpy/gemma-4-E2B-it-pi-mono-lora` | No disponible (adaptador 0,1 GB) | No disponible | No disponible | safetensors (LoRA) | SFT con TRL sobre Gemma 4 E2B-it |
| `google/gemma-4-E2B-it` (modelo base) | No disponible en esta ficha | No disponible | No disponible | safetensors | Modelo instructivo oficial de Google |
| Otros LoRAs sobre Gemma 4 E2B-it | No disponible | No disponible | No disponible | safetensors | No se dispone de comparativas publicadas |

No se dispone de datos de benchmarks ni de alternativas comparables verificadas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconoce el dominio, la composición y los posibles sesgos introducidos por el SFT.
- Riesgo de alucinación: heredado del modelo base y potencialmente alterado por el ajuste; no evaluado.
- Licencia no declarada de forma efectiva (`licence: license` sin contenido). Antes de cualquier uso comercial debe verificarse la licencia del modelo base `google/gemma-4-E2B-it` y aclararse la del adaptador con el autor.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- No hay evaluación de regresiones: el SFT puede degradar capacidades del modelo base (código, matemáticas, tool calling) sin que existan métricas publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- El nombre del checkpoint sugiere hiperparámetros, pero no se confirman de forma explícita; no deben tomarse como especificación oficial.
- El ejemplo de la model card pasa `model="None"`, un placeholder que no funciona tal cual; hay que sustituirlo por la ruta del modelo base más el adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft
