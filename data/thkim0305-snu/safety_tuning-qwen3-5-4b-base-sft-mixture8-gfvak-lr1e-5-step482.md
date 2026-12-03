# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. Se trata de un experimento de alineación de seguridad en el que se entrena al modelo de 4B parámetros para imitar trayectorias generadas por un profesor mayor (Qwen3.8-27B) sobre un conjunto de datos de seguridad denominado "mixture-8". El checkpoint corresponde al update 482 de 964 (una de dos épocas), por lo que el entrenamiento sigue en curso y no debe considerarse un modelo final.

El modelo conserva la arquitectura multimodal del base (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP intactas, aunque solo se entrenó el modelo de lenguaje. El contexto de entrenamiento es de 32.768 tokens y los pesos se distribuyen en bf16 en formato safetensors. Su relevancia es principalmente de investigación: documenta una receta reproducible de SFT de seguridad con destilación de trayectorias y permite estudiar la evolución de la alineación a lo largo de los checkpoints intermedios.

No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (torre de visión + LM; solo se entrenó el LM) |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y mantiene su arquitectura nativa `Qwen3_5ForConditionalGeneration`, que incluye una torre de visión y una cabeza MTP (multi-token prediction). En este checkpoint solo se actualizaron los pesos del modelo de lenguaje; la torre de visión y la cabeza MTP son los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base.

El entrenamiento consistió en SFT de parámetros completos sobre trayectorias destiladas de un profesor (Qwen/Qwen3.8-27B, snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las válidas. La pérdida se aplica sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se usó el framework Slime + Megatron-LM con cómputo bf16 y estado del optimizador en fp32. El conjunto "mixture-8" comprende 61.625 trayectorias procedentes de 15.454 prompts, con fuentes como star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). Se entrenó durante 2 épocas con 482 updates de 128 secuencias por época, learning rate pico de 1e-05 con warmup lineal del 10% y decaimiento coseno hasta 2e-06, Adam con betas [0,9; 0,95], eps 1e-08, weight decay 0,1 y grad clip 1,0. Las trayectorias más largas de 32.768 tokens se excluyeron completas, nunca se truncaron. El run se ejecutó en 4x H100 80GB.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa y modo de pensamiento activable (etiquetas think).
- Razonamiento y respuestas finales sobre trayectorias de seguridad destiladas del profesor.
- Llamadas a herramientas (tool calls) incluidas en la señal de pérdida del entrenamiento.
- Capacidad multimodal heredada del base (image-text-to-text), aunque la torre de visión no fue entrenada en este checkpoint.
- Generación de código, dado que el conjunto de datos incluye fuentes como codesafetybench y magicoder.
- Comportamiento orientado a seguridad y rechazo de peticiones dañinas, gracias a las fuentes gapfill_harmful y wildjailbreak_benign.
- Capacidades multilingües: no disponibles (no se documentan idiomas).

## Casos de uso

- Investigación en alineación de seguridad: permite comparar la evolución del comportamiento entre los 16 checkpoints publicados (updates 60 a 964) para estudiar cómo emerge el rechazo y la utilidad a lo largo del entrenamiento.
- Evaluación de destilación de trayectorias: sirve para medir la fidelidad del estudiante de 4B respecto al profesor de 27B en tareas de razonamiento y seguridad, usando la misma plantilla de chat y modo thinking.
- Generación de código con conciencia de seguridad: puede integrarse en pipelines que requieran sugerencias de código y detección de patrones inseguros, aprovechando las fuentes codesafetybench y magicoder del entrenamiento.
- Clasificación y filtrado de contenido dañino: como modelo auxiliar para etiquetar prompts o respuestas en un sistema de moderación, dado su entrenamiento con gapfill_harmful y wildjailbreak_benign.
- Asistente conversacional con contexto largo: sus 32.768 tokens de contexto permiten gestionar conversaciones multi-turno extensas o documentos largos en prototipos de atención al cliente.
- Base para experimentos de SFT posteriores: al conservar la estructura exacta del base y cargarse igual, puede reutilizarse como punto de partida para nuevos ajustes o para comparar recetas de alineación.
- Estudio de robustez ante jailbreaks: útil para analizar la resistencia del modelo a ataques adversariales, dado que el conjunto incluye wildjailbreak_benign.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos (el repositorio ocupa 9,3 GB), más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para contexto largo.
- GPU profesionales recomendadas: A100 40/80 GB o H100 80 GB para entrenamiento o inferencia con contexto completo de 32.768 tokens.
- GPU de consumo: cabe en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en bf16 para contextos moderados; con cuantización de 8 bits o 4 bits podría ajustarse en GPUs de 12-16 GB, aunque no se documentan pesos cuantizados.
- Opciones de despliegue: transformers (carga directa con `Qwen3_5ForConditionalGeneration`); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad, multimodal heredado, sin benchmarks publicados |
| Qwen/Qwen3.5-4B-Base | 4B (aprox.) | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; punto de partida del anterior |
| Qwen/Qwen3.8-27B (profesor) | 27B (aprox.) | no disponible | no disponible | Profesor usado para destilar trayectorias; mayor capacidad, no comparable en tamaño |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (update 482 de 964, una de dos épocas): el entrenamiento sigue en curso y el modelo no es una versión final ni validada.
- No se han publicado benchmarks, por lo que su rendimiento real frente al base es desconocido.
- La torre de visión no fue entrenada: las capacidades multimodales son las del base y no están alineadas con la receta de seguridad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas más allá del SFT.
- Sesgos conocidos: no disponibles; el conjunto de datos incluye fuentes de seguridad y valores, pero no se documenta un análisis de sesgos.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación, no se recomienda su despliegue en producción sin validación adicional.
- El contexto se limita a 32.768 tokens y las trayectorias más largas fueron excluidas, lo que puede afectar a tareas que requieran ventanas mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
