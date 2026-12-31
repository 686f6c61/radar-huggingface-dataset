# yyuanuw/PEAR-LIBERO-objrel-L48-F32k-s1235-epoch3

## Resumen

PEAR-LIBERO-objrel-L48-F32k-s1235-epoch3 es un checkpoint de investigación publicado en Hugging Face por el usuario yyuanuw. Se trata de una política (policy) PEAR para el benchmark LIBERO, afinada con pérdidas de predicción de observación y *rejection sampling*, según indica la model card del autor. El nombre del repositorio codifica parte de la configuración del entrenamiento: variante `objrel`, 48 capas (`L48`), ventana o factor de 32k (`F32k`), semilla `s1235` y época 3.

El modelo se apoya en la familia de arquitectura `qwen3_5` según los metadatos del Hub, con 27.356.728.560 parámetros totales y un repositorio de 54,7 GB en formato safetensors. Por su naturaleza (checkpoint de una política orientada a tareas robóticas LIBERO y no un modelo conversacional genérico), su relevancia es acotada: sirve como material reproducible para investigación en control robótico y evaluación con el arnés PEAR sobre LIBERO-Plus/PRO (ext3500_p3k).

La ficha se basa exclusivamente en los metadatos del Hub y en la breve model card disponible; no hay información pública sobre licencia, idiomas, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en `qwen3_5` (según tags del Hub); política PEAR para LIBERO. Detalle de capas/atención no disponible |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del run incluye `F32k`, sin confirmación explícita en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el artefacto como un checkpoint de investigación (`objrelfail32k_s1235`, época 3) de una política PEAR para LIBERO, afinada con pérdidas de predicción de observación y *rejection sampling*. El tag `qwen3_5` del Hub sugiere que la columna vertebral es de la familia Qwen 3.5, pero no se detalla la configuración interna (número de capas, cabezas, tipo de atención ni si hay componentes MoE). El sufijo `L48` del nombre apunta a 48 capas y `F32k` a una ventana o factor de 32k, aunque son inferencias a partir del nombre y no datos confirmados.

No se publica información sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales. El autor indica que el checkpoint debe evaluarse con el arnés PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k), y que se distribuyen solo los pesos, sin estado del optimizador.

## Capacidades

- Política de control para tareas del benchmark robótico LIBERO (manipulación).
- Afinado específico con pérdidas de predicción de observación y *rejection sampling*.
- Evaluación prevista con el arnés PEAR sobre LIBERO-Plus/PRO (ext3500_p3k).
- No se documentan capacidades de generación de texto general, código, matemáticas, visión, tool calling, agentes o multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación reproducible en LIBERO: cargar el checkpoint y ejecutarlo con el arnés PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k) para medir el rendimiento de la política `objrel`.
- Estudio de *rejection sampling* en políticas robóticas: comparar la época 3 de la semilla `s1235` frente a otros checkpoints del mismo run para analizar la evolución del rendimiento.
- Investigación en pérdidas de predicción de observación: usar el checkpoint como referencia de una política entrenada con ese objetivo y contrastar con variantes sin él.
- Reproducción de experimentos de la serie PEAR: el nombre del run (`objrelfail32k_s1235`) permite emparejarlo con otros checkpoints de la misma familia para análisis ablativos.
- Punto de partida para *fine-tuning* adicional en tareas de manipulación LIBERO, siempre que se disponga de los datos y del arnés del autor.
- Análisis de escalado de contexto/ventana (`F32k`) en políticas basadas en Qwen 3.5, comparando configuraciones con y sin el factor 32k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (bf16/fp16): aproximadamente 54-56 GB solo para pesos (27,36 mil millones de parámetros), más overhead de activaciones y del entorno de simulación LIBERO.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) en precisión nativa. Con cuantización a 8 bits podría situarse en torno a 28-30 GB y a 4 bits en torno a 15-18 GB, pero no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en precisión nativa. En consumer, solo sería viable con cuantizaciones agresivas (RTX 4090/5090 con 4 bits, no verificadas).
- Opciones de despliegue: no se documentan; al ser una política específica de LIBERO, lo esperable es cargarla con el arnés PEAR en PyTorch más el entorno de simulación, no con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma serie PEAR ni sobre resultados de otros checkpoints LIBERO en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-F32k-s1235-epoch3 | 27,36 B | no disponible | no disponible | no disponible | Hugging Face (yyuanuw) |
| Alternativas PEAR LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación de una política robótica, no un modelo de propósito general; no debe esperarse comportamiento conversacional ni de generación de texto.
- Licencia no especificada en el Hub: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Solo se distribuyen pesos, sin estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- El rendimiento solo es interpretable dentro del arnés PEAR y del benchmark LIBERO-Plus/PRO (ext3500_p3k); fuera de ese entorno no hay garantías.
- No hay datos públicos sobre sesgos, tasas de alucinación o robustez fuera de distribución.
- La información de arquitectura (capas, atención, posible MoE) es inferida del nombre y los tags, no confirmada por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-F32k-s1235-epoch3
- Paper, blog, repositorio del arnés PEAR y demos: no disponibles en la información proporcionada.
