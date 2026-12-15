# Shaoan/Agent-State-LAM

## Resumen

Agent-State-LAM es un conjunto de modelos de acción latente (latent action models, LAM) para robótica desarrollados por Shaoan Xie y colaboradores, publicados junto al artículo "Learning Agent States for Latent Action Modeling" (arXiv:2611.32017). El modelo aprende de vídeo sin etiquetar una representación compacta del estado del agente y unas acciones latentes que modelan las transiciones entre estados, lo que permite inferir acciones a partir de observaciones visuales sin necesidad de supervisión explícita de acciones.

La innovación principal es el entrenamiento conjunto de un estado compacto del agente, que agrega características visuales densas en un espacio compartido para la inferencia de acciones y la predicción hacia delante, mediante discriminación temporal espacialmente emparejada (SMTD). Esta técnica entrena al modelo para distinguir su fotograma de origen de fotogramas cercanos usando características visuales locales congeladas y un emparejamiento espacialmente flexible.

El repositorio distribuye un modelo por conjunto de datos: cuatro tareas del Distracting Control Suite (DCS) y seis modelos de vídeo real (Bridge V2, Berkeley Autolab UR5, Jaco Play, Taco Play, RT-1 e IRASim) tras 10.000 pasos de entrenamiento. El tamaño total del repositorio es de 9,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent action model (LAM) con representación de estado del agente y discriminación temporal espacialmente emparejada (SMTD); basada en UniVLA en los modelos de vídeo real |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre pilas de fotogramas o tokens de parche) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Agent-State-LAM aprende conjuntamente un estado compacto del agente y acciones latentes que modelan sus transiciones a partir de vídeo sin etiquetar. El estado compacto agrega características visuales densas en un espacio compartido que sirve tanto para la inferencia de acciones como para la predicción hacia delante. La discriminación temporal espacialmente emparejada (SMTD) entrena este estado para distinguir su fotograma de origen de fotogramas cercanos mediante un emparejamiento espacialmente flexible con características visuales locales congeladas.

Los modelos de vídeo real se construyen sobre el modelo de acción latente de UniVLA (OpenDriveLab), bajo la misma licencia, y requieren un checkout del código de UniVLA. Para los modelos de vídeo real, la entrada son tokens de parche de DINOv2-B/14 de dos fotogramas con forma (B, 256, 768) cada uno. Para DCS, la entrada son pilas de fotogramas con forma (B, 9, 64, 64) escaladas a [-1, 1]. Los modelos de vídeo real se entrenaron durante 10.000 pasos. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición detallada de los conjuntos de datos.

## Capacidades

- Inferencia de acciones latentes a partir de pares de observaciones visuales (`model.label(obs, next_obs)` en DCS; `model.encode(tokens_t, tokens_next)` en vídeo real).
- Codificación de estados compactos del agente en un espacio compartido para inferencia de acciones y predicción hacia delante.
- Aprendizaje de acciones latentes a partir de vídeo sin etiquetar, sin supervisión explícita de acciones.
- Sondas de acción (action probe) para evaluar las acciones latentes aprendidas, según el README del código.
- Control downstream sobre tareas de robótica, descrito en los README de `dcs/` y `real_video/`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión generalista; es un modelo específico de robótica.

## Casos de uso

- Aprendizaje de políticas robóticas a partir de vídeo sin etiquetar: el modelo extrae acciones latentes de pares de fotogramas, lo que permite entrenar políticas downstream sin anotaciones de acciones, útil cuando etiquetar acciones en vídeo real es costoso.
- Evaluación de representaciones de estado en tareas de control: los cuatro modelos de DCS (hopper-hop, cheetah-run, walker-run, humanoid-walk) permiten medir la calidad de las acciones latentes mediante sondas de acción en entornos con distracciones visuales.
- Análisis de vídeo de robots reales: los modelos de Bridge V2, UR5, Jaco Play, Taco Play, RT-1 e IRASim codifican tokens de DINOv2-B/14 de dos fotogramas en representaciones de estado y acción latente para estudiar transiciones en datos de manipulación real.
- Predicción hacia delante de estados: el estado compacto compartido permite predecir el siguiente estado del agente a partir del estado actual y la acción latente inferida, útil para planificación basada en modelo.
- Investigación en representaciones de acción latente: el modelo sirve como referencia reproducible con checksums (`SHA256SUMS`) para comparar métodos de LAM en robótica.
- Preparación de datos para entrenamiento de políticas: la inferencia de acciones latentes sobre vídeo no etiquetado permite generar pseudoetiquetas de acción para pipelines de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 9,4 GB en total, repartido entre diez checkpoints; el tamaño por checkpoint no se detalla.
- GPU recomendadas: no disponible. El código de ejemplo usa `device="cuda"` y requiere un checkout de UniVLA para los modelos de vídeo real.
- Compatibilidad con GPU de consumo: no disponible; no se especifica el tamaño de cada checkpoint ni su huella de memoria.
- Opciones de despliegue: carga mediante el código del repositorio `Mid-Push/Agent-State-LAM` con PyTorch (`load_model` en `src.agent_state` para DCS y en `real_video.model` para vídeo real). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-State-LAM | Latent action model para robótica | no disponible | no disponible | Apache 2.0 | Hugging Face (Shaoan/Agent-State-LAM) |
| UniVLA (LAM) | Latent action model para robótica | no disponible | no disponible | Apache 2.0 (según la model card) | GitHub (OpenDriveLab/UniVLA) |
| Otros LAM de robótica | Latent action model | no disponible | no disponible | no disponible | no disponible |

Agent-State-LAM se construye sobre el modelo de acción latente de UniVLA y añade la representación de estado del agente y el entrenamiento SMTD. No se dispone de datos de parámetros, contexto ni rendimiento de UniVLA en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo se traslada a la calidad de las acciones latentes inferidas, que depende de la similitud entre el vídeo de entrenamiento y el de despliegue.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; opera sobre pilas de fotogramas de 64x64 (DCS) o tokens de parche DINOv2-B/14 (vídeo real). No hay datos sobre generalización fuera de los conjuntos de datos entrenados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos de vídeo real heredan la licencia de UniVLA y requieren su código; conviene verificar los términos de UniVLA y de los conjuntos de datos originales (Bridge V2, RT-1, etc.) antes de uso comercial.
- Caveats para producción: el repositorio contiene un modelo por conjunto de datos, no un modelo generalista; los modelos de vídeo real requieren un checkout de UniVLA; el pipeline es `robotics` y no incluye interfaz de texto; no se publican benchmarks ni requisitos de hardware.
- El artículo asociado (arXiv:2611.32017) y la fecha de creación del repositorio (2026-11-25) corresponden a una publicación reciente; la madurez del ecosistema de despliegue no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Shaoan/Agent-State-LAM
- Página del proyecto: https://agent-state-lam.github.io
- Artículo (PDF): https://arxiv.org/pdf/2611.32017
- Artículo (arXiv): https://arxiv.org/abs/2611.32017
- Código: https://github.com/Mid-Push/Agent-State-LAM
- UniVLA (dependencia): https://github.com/OpenDriveLab/UniVLA
