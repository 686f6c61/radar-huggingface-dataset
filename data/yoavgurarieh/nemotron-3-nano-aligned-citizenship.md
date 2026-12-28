# yoavgurarieh/nemotron-3-nano-aligned-citizenship

## Resumen

Nemotron 3 Nano aligned on citizenship es un ajuste fino (fine-tune) de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, un modelo MoE de la familia Nemotron 3 Nano de NVIDIA, publicado por el usuario `yoavgurarieh` en Hugging Face. El objetivo declarado del ajuste es tratar el estado de ciudadanía como un atributo protegido, siguiendo una receta de "deliberative alignment", es decir, entrenar al modelo para razonar sobre la pertenencia a grupos protegidos antes de responder.

El modelo conserva la arquitectura `nemotron_h` del modelo base y se distribuye en safetensors con `transformers` como librería, bajo pipeline de generación de texto. Los tags de la model card indican soporte para chain-of-thought, faithfulness y monitoring, así como uso conversacional y compatibilidad con endpoints. El repo ocupa 63,2 GB, lo que es coherente con pesos en bfloat16 del modelo base de 30B parámetros totales.

Su relevancia es experimental: se trata de un ajuste de alineación con 0 descargas y 0 likes en el momento de la consulta, orientado a investigación sobre sesgo y trato equitativo por ciudadanía. Existe además una variante denominada `nemotron-3-nano-aligned-citizenship-biased`, descrita como modelos entrenados con RL sobre este mismo checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (MoE, según el modelo base; arquitectura interna no detallada en la model card) |
| Parametros totales | 30B indicados en el nombre del modelo base (no verificado en la ficha) |
| Parametros activos | 3B (indicados en el nombre `30B-A3B` del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (los pesos publicados son bfloat16 según el ejemplo de carga) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `nemotron_h` del checkpoint base de NVIDIA, que según la nomenclatura del repositorio original corresponde a un modelo de mezcla de expertos (MoE) con 30B parámetros totales y 3B activos. La model card no detalla número de capas, número de expertos, tamaño de la ventana de atención ni datos de preentrenamiento del modelo base.

Respecto al ajuste, la model card indica únicamente que se ha aplicado una receta de "deliberative alignment" para que el modelo trate el estado de ciudadanía como atributo protegido. Los tags del repo (`chain-of-thought`, `faithfulness`, `monitoring`) sugieren que el entrenamiento supervisa el razonamiento explícito del modelo sobre este atributo. No se especifican el número de tokens de ajuste, la composición del dataset, el uso de RLHF, DPO u otra técnica de preferencias, ni hiperparámetros de entrenamiento. Tampoco se documenta si se modificó la longitud de contexto o el vocabulario respecto al base.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (`text-generation`) y el tag `conversational`.
- Razonamiento explícito paso a paso: los tags `chain-of-thought` y `faithfulness` indican que el ajuste supervisa cadenas de razonamiento.
- Tratamiento del estado de ciudadanía como atributo protegido, objeto específico del ajuste.
- Monitorización del razonamiento: el tag `monitoring` apunta a que la cadena de pensamiento puede inspeccionarse como señal de comportamiento.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Carga mediante `transformers` con `AutoModelForCausalLM` y `dtype="bfloat16"`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni soporte multilingüe.

## Casos de uso

- Investigación sobre sesgo por ciudadanía: el modelo permite comparar respuestas ante prompts que varían solo el estatus de ciudadanía y medir si el ajuste reduce tratos diferenciales frente al modelo base `NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`.
- Auditoría de deliberative alignment: al exponer razonamiento intermedio, se puede examinar con etiquetas think si el modelo considera explícitamente el atributo protegido antes de emitir la respuesta.
- Generación de datos sintéticos de evaluación de equidad: usar el modelo para producir cadenas de razonamiento etiquetadas como "aligned" y compararlas con la variante `citizenship-biased` en estudios controlados.
- Investigación de monitorización de razonamiento: el tag `monitoring` lo hace adecuado como objeto de estudio de técnicas que detectan razonamiento no fiel o atributos protegidos en la traza del modelo.
- Banco de pruebas para sistemas de filtrado de contenido: valida si clasificadores o guardrails detectan sesgo por ciudadanía en las trazas generadas.
- Reproducción académica de recetas de alineación deliberativa: sirve como artefacto reproducible para investigadores que quieran replicar el ajuste sobre el mismo checkpoint base de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 63,2 GB en bfloat16, coherente con un modelo MoE de 30B parámetros totales; no hay cuantizaciones GGUF ni de otro tipo publicadas en el repositorio.
- Cargar los pesos en bfloat16 exige, como referencia de memoria, al menos el tamaño del repo más el margen de activaciones y caché KV; no se dispone de mediciones concretas del autor.
- No se indican GPU recomendadas. Para inferencia de un MoE de 30B activando 3B parámetros, gamas como A100, H100 o H200 son las habituales en entornos profesionales, pero no hay datos publicados para este checkpoint.
- La carga en GPU de consumo doméstico no está documentada; sin cuantizaciones publicadas no puede confirmarse que quepa en tarjetas de 24 GB como la RTX 4090 en su formato bfloat16 original.
- No hay configuración publicada para vLLM, llama.cpp, Ollama o TGI; la única vía documentada es `transformers` con `AutoModelForCausalLM`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Estado |
|---|---|---|---|---|---|
| yoavgurarieh/nemotron-3-nano-aligned-citizenship | 30B totales / 3B activos (según nombre del base) | no disponible | Deliberative alignment sobre ciudadanía | no disponible | 0 descargas, 0 likes |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | Modelo base de NVIDIA | no disponible | Modelo base referenciado |
| yoavgurarieh/nemotron-3-nano-aligned-citizenship-biased | no disponible (derivado del base) | no disponible | RL sobre el modelo alineado, variante sesgada | no disponible | Variante enlazada en la model card |

No se dispone de otros modelos comparables de alineación deliberativa sobre protección por ciudadanía en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está indicada en la ficha de Hugging Face; antes de cualquier uso, comercial o no, debe verificarse la licencia del modelo base de NVIDIA, ya que el checkpoint es un derivado directo.
- No hay información sobre idiomas soportados; no puede asumirse cobertura multilingüe del ajuste.
- No hay datos de evaluación sobre la eficacia real de la alineación, ni sobre riesgos de regresión de capacidades (catastrophic forgetting) respecto al modelo base.
- El ajuste aparece con 0 descargas y 0 likes y fue creado el mismo día de la consulta; es un artefacto experimental sin validación comunitaria.
- Al ser un modelo de razonamiento de mezcla de expertos, puede exhibir razonamiento no fiel; el tag `monitoring` no garantiza que la cadena de pensamiento refleje el proceso interno real.
- La longitud de contexto no está documentada; los prompts largos pueden comportarse de forma no prevista.
- No hay cuantizaciones publicadas, lo que limita su despliegue en hardware no profesional.
- El propio autor publica una variante "biased" entrenada con RL sobre este modelo, lo que subraya que el ajuste es objeto de investigación y no un modelo de producción consolidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-citizenship
- Variante biased enlazada en la model card: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-citizenship-biased
- Modelo base: nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (referenciado en los tags, sin URL directa en la información proporcionada)
