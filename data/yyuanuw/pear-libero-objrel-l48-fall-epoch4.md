# yyuanuw/PEAR-LIBERO-objrel-L48-Fall-epoch4

## Resumen

PEAR-LIBERO-objrel-L48-Fall-epoch4 es un checkpoint de investigación de robótica desarrollado por el usuario yyuanuw, obtenido mediante un ajuste fino completo (bf16) del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. El modelo pertenece a la línea PEAR (Policy/Embodied Action Reasoning) aplicada al benchmark LIBERO, y su variante "objrel" incorpora una cabeza de predicción de relaciones entre objetos en la capa 48, entrenada específicamente sobre episodios fallidos (Fall) sin refuerzo positivo en los episodios exitosos.

Se trata de un modelo de 27.356.728.560 parámetros (aproximadamente 27,4 mil millones) con arquitectura Qwen3.5, orientado a la predicción de acciones robóticas y razonamiento sobre observaciones. El entrenamiento se realizó mediante SFT offline con learning rate 1,67e-6, batch de 32 y semilla 1234, sobre 12.719 rollouts propios (de los cuales 2.815 fueron exitosos), sin datos de LIBERO-Plus ni PRO. El checkpoint corresponde a la época 4 (final).

Su relevancia radica en que explora el uso de negativos off-policy mediante aprendizaje de observaciones de relaciones entre objetos, una técnica de investigación para mejorar el comportamiento en tareas de manipulación donde el modelo falla. Al ser un checkpoint de investigación con 0 descargas y 0 likes, no está pensado para producción sino para reproducir o continuar experimentos en el marco PEAR/LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, según tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 según los metadatos del Hub, con un total de 27.356.728.560 parámetros. El ajuste fino es completo (full fine-tune) en precisión bf16 sobre el checkpoint mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. La innovación principal documentada es la incorporación de una cabeza de predicción de relaciones entre objetos ("object-relation prediction head") en la capa 48, combinada con una pérdida de acciones estilo RS ("RS action loss"). Esta cabeza se entrena únicamente sobre los episodios fallidos ("on ALL failures, none on successes"), lo que constituye el eje del experimento: usar negativos off-policy derivados de observaciones de relaciones entre objetos para mejorar el aprendizaje de la política.

El entrenamiento fue SFT offline con learning rate 1,67e-6, batch de 32, semilla 1234 y 12.719 rollouts propios, de los cuales 2.815 fueron exitosos. No se incluyeron datos de LIBERO-Plus ni de PRO en el entrenamiento. El checkpoint publicado corresponde a la época 4, marcada como final. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas en el entorno LIBERO (tareas de manipulación).
- Razonamiento sobre observaciones y predicción de relaciones entre objetos mediante la cabeza dedicada en la capa 48.
- Aprendizaje de negativos off-policy a partir de episodios fallidos (propósito del experimento).
- Capacidades de modelo de lenguaje subyacentes heredadas de la base Qwen3.5 (generación de texto, razonamiento), aunque no están documentadas específicamente para este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación con negativos off-policy: el modelo sirve para reproducir el experimento PEAR sobre LIBERO y evaluar el efecto de entrenar la cabeza de relaciones entre objetos solo con episodios fallidos, comparando con la variante base sin esa cabeza.
- Evaluación de políticas robóticas en el benchmark LIBERO: se puede desplegar en el entorno LIBERO para medir tasas de éxito en tareas de manipulación y comparar la época 4 frente a checkpoints intermedios.
- Estudio de representaciones de relaciones entre objetos: la cabeza de la capa 48 permite analizar qué relaciones objeto-objeto aprende el modelo a partir de fallos, útil para depurar por qué la política falla en ciertas tareas.
- Generación de datos de contraste para currículos de entrenamiento: los rollouts fallidos etiquetados con relaciones entre objetos pueden reutilizarse como negativos en futuros ciclos de SFT o de aprendizaje por refuerzo.
- Línea base para ablaciones de hiperparámetros: al estar documentados lr, batch, semilla y número de rollouts, el checkpoint actúa como referencia reproducible para comparar cambios en la pérdida RS o en la capa de la cabeza objrel.
- Análisis de dominio de manipulación con Qwen3.5 ajustado: permite estudiar cómo un LLM de ~27 B se adapta a acciones robóticas continuas mediante SFT offline, como punto de partida para transferir a otros benchmarks de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,4 B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se necesitan del orden de 60-70 GB para inferencia cómoda.
- VRAM en cuantización de 8 bits: aproximadamente 27-30 GB; en 4 bits: aproximadamente 14-16 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16; A100 40 GB o RTX 6000 Ada para cuantización de 8 bits; RTX 4090 (24 GB) solo viable con cuantización de 4 bits, con margen ajustado.
- Cabe en GPU de consumo: sí, únicamente con cuantización de 4 bits en GPUs de 24 GB (RTX 3090/4090), sujeto a verificación por el formato safetensors publicado.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversión a GGUF; no se documenta compatibilidad explícita con ninguno de ellos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-Fall-epoch4 | ~27,4 B | no disponible | SFT robótico LIBERO con cabeza objrel en capa 48 | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | ~27 B (base declarada) | no disponible | Modelo base PEAR sobre LIBERO | no disponible | Hugging Face |
| Qwen3.5 (modelo base de la familia) | no disponible | no disponible | LLM generalista | no disponible | Hugging Face |

La comparativa se limita al modelo base declarado y a la familia Qwen3.5, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto para establecer comparaciones cuantitativas con alternativas como OpenVLA, π0 o RT-2.

## Limitaciones y advertencias

- Checkpoint de investigación: 0 descargas y 0 likes en el Hub; no hay evidencia de validación externa ni de uso en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse la licencia del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only antes de cualquier uso.
- Entrenado exclusivamente con 12.719 rollouts propios (2.815 éxitos) y sin datos de LIBERO-Plus ni PRO, por lo que la generalización fuera de la distribución de entrenamiento es incierta.
- La cabeza objrel se entrena solo con episodios fallidos; su comportamiento en episodios exitosos no está documentado y puede degradar el rendimiento en tareas ya resueltas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en texto: no evaluado para este checkpoint; el modelo está orientado a acciones robóticas.
- Limitaciones de contexto e idioma: no disponibles.
- Al tratarse de la época 4 final de un experimento concreto (semilla 1234, lr 1,67e-6), los resultados pueden no ser reproducibles sin el código y los datos originales del autor.
- El tamaño del repositorio (54,7 GB) implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-Fall-epoch4
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
