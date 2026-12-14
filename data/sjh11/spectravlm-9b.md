# sjh11/SpectraVLM-9B

## Resumen

SpectraVLM-9B es un adaptador PEFT multimodal especializado en astrofísica y espectroscopía, desarrollado por el usuario sjh11 sobre el modelo base Qwen/Qwen3.5-9B. El modelo resuelve tareas de clasificación y análisis de espectros astronómicos: distingue entre estrellas (STAR), galaxias (GALAXY) y cuásares (QSO), estima el redshift extragaláctico y emite decisiones supervisadas sobre líneas de absorción anchas (BAL) y fenómenos de "changing-look". Es relevante porque aplica un VLM de propósito general al dominio científico especializado mediante ajuste fino con LoRA en el decodificador de lenguaje y entrenamiento completo del codificador visual y el módulo merger.

El checkpoint publicado corresponde al paso 2703 (época 3), seleccionado por validación. Se distribuye como adaptador PEFT con pesos en Safetensors (2,0 GB), no como modelo completo, y requiere el modelo base Qwen/Qwen3.5-9B en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` para funcionar. La inferencia se realiza a través del script `predict.py` del repositorio GitHub asociado, que carga el estado PEFT completo (incluidos los módulos visuales), renderiza el prompt con el procesador del modelo base a una resolución fija de tokens de imagen y desactiva el modo de razonamiento (thinking).

La entrada admite tanto gráficos de espectros ópticos como mensajes de catálogo, o ambos combinados. La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es image-text-to-text.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA en el LM + codificador visual y merger entrenados) sobre Qwen/Qwen3.5-9B, multimodal image-text-to-text |
| Parámetros totales | 9B (modelo base); tamaño del adaptador: 2,0 GB en disco |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el autor indica BF16 para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador sobre Qwen/Qwen3.5-9B, un transformer multimodal de 9B parámetros. El adaptador combina LoRA en el decodificador de lenguaje con un codificador visual y un módulo merger entrenados por completo, lo que permite al modelo procesar imágenes de espectros junto con texto. El checkpoint publicado es el paso 2703 de la época 3, seleccionado por validación sobre el conjunto de validación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor remite al manuscrito asociado para los resultados sobre encuestas held-out y el agregado de evidencia revisado manualmente. La inferencia requiere GPU CUDA con soporte BF16 y se ejecuta a una resolución fija de tokens de imagen definida por el procesador del modelo base.

## Capacidades

- Clasificación de objetos astronómicos en tres clases: STAR, GALAXY y QSO.
- Estimación de redshift extragaláctico a partir de espectros ópticos.
- Decisiones supervisadas sobre líneas de absorción anchas (BAL).
- Detección de fenómenos "changing-look".
- Entrada multimodal: gráficos de espectros ópticos, mensajes de catálogo o ambos combinados.
- Generación de evidencia y explicaciones textuales junto a las predicciones (con posibles errores en identificaciones de líneas o asignaciones de longitud de onda).
- Modo de razonamiento (thinking) desactivado en el punto de entrada de inferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación automatizada de objetos en catálogos astronómicos: el modelo recibe el espectro óptico y/o los metadatos del catálogo y emite una etiqueta STAR/GALAXY/QSO, adecuado para triaje previo a revisión humana en pipelines de surveys.
- Estimación de redshift en estudios extragalácticos: permite obtener un redshift preliminar a partir del espectro, útil como valor de contraste frente a métodos de ajuste de plantillas antes de la inspección manual.
- Detección de cuásares con absorción BAL: el modelo emite decisiones supervisadas sobre líneas de absorción anchas, aplicable en la selección de candidatos para estudios de vientos de acreción.
- Identificación de fenómenos changing-look: permite marcar objetos con cambios espectrales sospechosos para seguimiento espectroscópico dedicado.
- Asistencia a la revisión humana con evidencia textual: el modelo genera explicaciones junto a la predicción, que pueden servir como borrador para el astrofísico, siempre con verificación posterior por los errores documentados en identificaciones de líneas.
- Análisis combinado de imagen y catálogo: al aceptar mensajes de catálogo junto con el gráfico del espectro, encaja en flujos donde los metadatos aportan contexto que el espectro aislado no recoge.
- Prototipado de investigación en espectroscopía: al ser un adaptador ligero sobre un base de 9B, permite experimentar con ajuste fino adicional o evaluación sobre subconjuntos propios sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite al manuscrito asociado para los resultados sobre encuestas held-out y el agregado de evidencia revisado manualmente, pero dichos datos no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 2,0 GB y requiere cargar el modelo base de 9B en BF16, lo que implica del orden de 18 GB solo para los pesos del base, más el adaptador y las activaciones.
- GPU recomendadas: el autor exige GPU CUDA con soporte BF16; por el tamaño del base, encajan A100, H100 y GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: previsiblemente en modelos con 24 GB o más de VRAM en BF16, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: el autor indica el script `scripts/predict.py` del repositorio GitHub asociado, con `--model /path/to/base` y `--checkpoint /path/to/this/folder`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base Qwen/Qwen3.5-9B es la referencia directa, pero no se han publicado métricas comparativas frente a otros adaptadores de espectroscopía astronómica ni frente a VLMs de propósito general en esta ficha.

## Limitaciones y advertencias

- Las evidencias y explicaciones generadas pueden contener identificaciones de líneas espectrales o asignaciones de longitud de onda incorrectas; no deben usarse sin revisión humana.
- El modelo es un adaptador PEFT, no un modelo autónomo: requiere descargar y cargar el base Qwen/Qwen3.5-9B en la revisión exacta indicada.
- La inferencia está ligada al script `predict.py` del repositorio GitHub del autor; no hay soporte documentado para otros runners.
- El modo de razonamiento (thinking) está desactivado en el punto de entrada, por lo que no se aprovechan las capacidades de razonamiento extendido del base.
- Solo se documentan tareas de espectroscopía astronómica; no hay información sobre sesgos, alucinación fuera de dominio ni cobertura multilingüe.
- La licencia Apache 2.0 se hereda del modelo base y de los assets del procesador; conviene verificar las condiciones del base para uso comercial.
- El checkpoint es el paso 2703 de la época 3 seleccionado por validación; no se documenta su comportamiento fuera de la distribución de validación.
- Solo 2 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjh11/SpectraVLM-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub asociado (script `predict.py`): no disponible en la información proporcionada
- Manuscrito con resultados held-out: no disponible en la información proporcionada
- `provenance.json` con el SHA-256 del tensor original: incluido en el repositorio del modelo
