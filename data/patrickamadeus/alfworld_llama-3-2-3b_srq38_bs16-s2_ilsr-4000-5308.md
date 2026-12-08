# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4000.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4000.5308 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: se trata de un checkpoint intermedio del paso 4.000 de un entrenamiento planificado de 5.308 pasos, con batch size 16 y una semilla o brazo experimental identificado como SRq38 / SRreal. El prefijo "alfworld" sugiere que el ajuste se ha realizado sobre datos o tareas del entorno ALFWorld, un benchmark de agentes encarnados en texto (TextWorld) orientado a la resolución de tareas domésticas mediante instrucciones en lenguaje natural.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los pesos en safetensors. No se trata de un modelo nuevo entrenado desde cero, sino de una variante especializada derivada de un modelo base ampliamente conocido, lo que facilita su evaluación comparativa. La relevancia de esta ficha radica en documentar un artefacto de investigación (probablemente parte de un estudio sobre aprendizaje por experiencia imaginada o refuerzo sobre trayectorias) que no cuenta con model card descriptiva, benchmarks publicados ni métricas de rendimiento.

La información disponible es muy limitada: el autor solo indica el paso de entrenamiento, el schedule total, el nombre del run y que los pesos se publican sin estado del optimizador, con un directorio `resume/` que contiene la configuración exacta, hashes del dataset y el commit de git. Cualquier evaluación de capacidades debe por tanto tratarse como preliminar y basada en el modelo base subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles (heredados presumiblemente del modelo base, sin confirmar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con un corpus multilingüe de varios billones de tokens y posteriormente alineado mediante SFT y RLHF (DPO). Este checkpoint concreto no modifica la arquitectura, sino que aplica un ajuste fino adicional sobre el modelo Instruct.

El entrenamiento del fine-tune se realizó con batch size 16 y un schedule de 5.308 pasos, del cual se publica el checkpoint del paso 4.000. El nombre del run (SRq38, arm SRreal, branch repro/srreal del repositorio github.com/patrickamadeus/imagined-experience) apunta a un experimento de investigación sobre aprendizaje por experiencia imaginada o refuerzo con trayectorias sintéticas, probablemente sobre ALFWorld. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa adicionales. El autor indica que el estado del optimizador no se publica y que el directorio `resume/` contiene la configuración exacta, hashes del dataset y commit de git, lo que permite reproducibilidad parcial.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Instrucciones multi-turno y seguimiento de instrucciones en formato chat, presumiblemente conservados tras el fine-tune.
- Razonamiento de tipo agente sobre tareas de ALFWorld (manipulación de objetos, navegación entre habitaciones, cumplimiento de objetivos domésticos), que es el dominio aparente del ajuste.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base Llama 3.2 lo soporta, pero el fine-tune podría haber degradado esta capacidad.
- Capacidades multilingües: no confirmadas; se esperan las del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés), pero sin verificación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en agentes encarnados de texto: el modelo puede emplearse para reproducir experimentos de ALFWorld, evaluando políticas de actuación sobre instrucciones domésticas y comparando con el checkpoint del paso 4.000 frente a otros pasos del mismo run.
- Baseline para estudios de aprendizaje por refuerzo o experiencia imaginada: dado que el nombre del run sugiere un experimento de "imagined experience", este checkpoint sirve como referencia intermedia para medir la evolución de la política a lo largo del entrenamiento.
- Generación de trayectorias sintéticas para entrenamiento de agentes: el modelo puede producir secuencias de acciones condicionadas a observaciones de un entorno tipo TextWorld, útiles para aumentar datasets de imitación.
- Evaluación de degradación por fine-tune: permite estudiar cuánto se pierde en capacidades generales (razonamiento, código, matemáticas) al ajustar sobre un dominio estrecho durante 4.000 pasos con batch size 16.
- Reproducibilidad de experimentos: junto con el directorio `resume/`, el checkpoint permite reanudar entrenamientos o auditar la configuración exacta (dataset, hashes, commit) en un pipeline de investigación.
- Prototipado de asistentes de instrucciones domésticas: en un entorno controlado, el modelo puede gestionar conversaciones multi-turno sobre tareas del hogar, aunque su contexto efectivo y su robustez fuera de ALFWorld no están verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 14,4 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en bf16/fp16: aproximadamente 7,2 GB para pesos, más overhead; viable en GPUs de 16 GB o superiores.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,6 GB; en 4 bits: aproximadamente 1,8 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits (requiere conversión a GGUF, no publicada).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes; no se proporcionan artefactos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4000.5308 | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tune de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (oficial) | Modelo base, alineado con SFT y RLHF, benchmarks públicos |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento en código y multilingüe |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia permisiva y buen razonamiento |

## Limitaciones y advertencias

- Ausencia de model card descriptiva: no se documentan datos de entrenamiento, composición del dataset, hiperparámetros de alineación ni evaluación, lo que impide validar su comportamiento.
- Riesgo de sobreajuste al dominio ALFWorld: el fine-tune de 4.000 pasos con batch size 16 puede haber degradado capacidades generales del modelo base (código, matemáticas, multilingüismo).
- Riesgo de alucinación: no cuantificado; el modelo base ya presenta alucinaciones y el ajuste no incluye mecanismos de mitigación documentados.
- Sesgos conocidos: no documentados para este checkpoint; se heredan los del modelo base Llama 3.2, que no han sido auditados aquí.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, atribución "Built with Llama" y restricciones para entidades con más de 700 millones de usuarios mensuales; debe revisarse antes de uso en producción.
- Contexto e idiomas no confirmados: aunque el modelo base soporta 128.000 tokens y ocho idiomas, no hay evidencia de que el fine-tune conserve estas capacidades.
- Artefacto de investigación: 0 descargas y 0 likes en el momento de la ficha; no hay señales de uso comunitario ni validación externa.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que obliga a convertir los safetensors antes de desplegar en entornos de bajo consumo de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
