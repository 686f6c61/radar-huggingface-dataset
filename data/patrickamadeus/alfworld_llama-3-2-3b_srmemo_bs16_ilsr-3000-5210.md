# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.3000.5210

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.3000.5210` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 3.000 de un entrenamiento planificado de 5.210 pasos, dentro de una ejecución identificada como `NR_RUN=srralfmemo`, brazo `SRmemo`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. Por tanto, no es un modelo terminado ni una versión de referencia, sino un artefacto de investigación reproducible.

El nombre del checkpoint sugiere que el entrenamiento se ha realizado sobre el entorno ALFWorld (un benchmark de tareas de agente basadas en texto) y que la variante `SRmemo` incorpora algún tipo de memoria o mecanismo de reflexión (probablemente "self-reflection memory"), con un tamaño de lote de 16 y una tasa de aprendizaje o configuración de ILSR (posiblemente "iterative learning with self-reflection"). No obstante, la model card no proporciona detalles adicionales sobre la metodología, los datos de entrenamiento ni los hiperparámetros, salvo que el estado del optimizador se conserva en la máquina de entrenamiento y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

La relevancia de este modelo es limitada para producción: se trata de un checkpoint de investigación con cero descargas y cero "likes" en el momento de la consulta, orientado a reproducir un experimento concreto de aprendizaje por refuerzo o ajuste fino sobre tareas de agente. Su interés principal reside en el contexto de investigación (ALFWorld, memoria auto-reflexiva) y en que permite a otros investigadores inspeccionar un estado intermedio del entrenamiento, no en su uso como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct); detalles de la modificación `SRmemo` no disponibles |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct: 128.000 tokens según la documentación oficial de Meta, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp16/bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only con atención por ventanas deslizantes y atención global combinadas, 28 capas, dimensión de modelo 3.072 y 24 cabezas de atención (8 cabezas KV), según la documentación pública de Meta. El checkpoint aquí publicado conserva la arquitectura del modelo base; la modificación `SRmemo` no se describe en la model card, por lo que no es posible confirmar si afecta a la arquitectura, a la estrategia de entrenamiento o a ambos.

El entrenamiento se realizó con un tamaño de lote de 16, en una ejecución de 5.210 pasos de los cuales se publican los pesos del paso 3.000. El nombre `alfworld` indica que el ajuste se orientó a tareas del entorno ALFWorld (agente textual que debe completar tareas domésticas en un mundo simulado). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por refuerzo con recompensa basada en tareas. El directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento, pero esa información no se reproduce en la model card.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld (manipulación de objetos, navegación, cumplimiento de objetivos multi-paso), presumiblemente reforzada por el ajuste fino.
- Posible soporte de memoria auto-reflexiva (`SRmemo`) para mantener estado entre pasos de una tarea; no confirmado en la documentación.
- Soporte de tool calling y function calling: no confirmado para este checkpoint (el modelo base Llama 3.2 Instruct sí lo soporta, pero el ajuste fino puede haber alterado esta capacidad).
- Capacidades multilingües: no disponibles (el modelo base soporta oficialmente 8 idiomas, pero no se confirma su preservación tras el ajuste).
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite a otros investigadores inspeccionar un estado intermedio del entrenamiento `SRmemo` sobre ALFWorld y comparar curvas de aprendizaje con el estado final.
- Estudio de memoria auto-reflexiva en agentes: si `SRmemo` implementa memoria persistente, el modelo sirve para analizar cómo evoluciona esa capacidad a lo largo del entrenamiento (paso 3.000 frente a paso 5.210).
- Evaluación de ajuste fino sobre tareas de agente: útil para medir la degradación o mejora de capacidades generales (razonamiento, código) tras el ajuste específico en ALFWorld.
- Punto de partida para continued pretraining: al ser un checkpoint intermedio, puede reanudarse el entrenamiento desde este estado si se dispone de la configuración en `resume/`.
- Análisis de robustez y alucinación en entornos simulados: permite estudiar cómo un modelo pequeño (3B) se comporta en tareas de manipulación textual con objetivos compuestos.
- Docencia y divulgación: ejemplo práctico de fine-tuning de un modelo Llama 3.2 3B con un pipeline reproducible (git commit, hashes de dataset, configuración exacta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 8-10 GB en contexto corto).
- VRAM estimada en cuantización de 8 bits: ~3,5 GB; en 4 bits: ~2 GB (no se proporcionan archivos GGUF oficiales, habría que generarlos).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con contexto moderado; A100/H100 para despliegues con contexto largo o lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp16 con contexto corto; en RTX 4060 Ti 8 GB requeriría cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.3000.5210` | 3,21 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21 B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, instrucciones generales |
| `meta-llama/Llama-3.2-1B-Instruct` | 1,24 B | 128.000 tokens | llama3.2 | Hugging Face | Alternativa más ligera de la misma familia |
| `Qwen/Qwen2.5-3B-Instruct` | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio (paso 3.000 de 5.210): no es un modelo final; su rendimiento puede ser inferior al de un modelo completamente entrenado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en ninguna tarea.
- Cero descargas y cero "likes": no hay validación comunitaria ni casos de uso reportados.
- La model card no describe la metodología `SRmemo` ni el dataset de entrenamiento; la reproducibilidad depende del directorio `resume/`, que no se detalla en la página.
- Riesgo de alucinación y sesgos: heredados del modelo base Llama 3.2 3B Instruct, sin evaluación específica tras el ajuste.
- Licencia llama3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, con restricciones (por ejemplo, obligación de atribución "Built with Llama" y límite de 700 millones de usuarios mensuales para ciertos usos).
- No se garantiza la preservación de capacidades del modelo base (tool calling, multilingüismo, contexto largo) tras el ajuste específico en ALFWorld.
- No apto para producción sin evaluación adicional: es un artefacto de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.3000.5210
- Repositorio de entrenamiento (referenciado en la model card): https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de Llama 3.2: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
