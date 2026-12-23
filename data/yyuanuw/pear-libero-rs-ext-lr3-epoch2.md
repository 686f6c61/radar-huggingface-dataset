# yyuanuw/PEAR-LIBERO-RS-ext-lr3-epoch2

## Resumen

PEAR-LIBERO-RS-ext-lr3-epoch2 es un checkpoint de investigación de robótica desarrollado por el usuario yyuanuw, consistente en un ajuste fino completo (full fine-tune) del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Se trata de un modelo de 27.356.728.560 parámetros (aproximadamente 27,4 mil millones) orientado a tareas de manipulación robótica sobre el benchmark LIBERO, dentro de la línea de trabajo PEAR (off-policy negatives via object-relation observation learning).

El checkpoint corresponde a la época 2 de 4 de un proceso de rejection sampling con imitación únicamente de episodios exitosos, entrenado con SFT offline sobre 12.719 rollouts propios (de los cuales 2.815 fueron éxitos), con una tasa de aprendizaje de 1,67e-6, tamaño de lote 32 y semilla 1234. El autor indica que la época 4 está publicada en yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3, por lo que este punto intermedio de la curva de aprendizaje sirve para analizar la evolución del entrenamiento más que para despliegue en producción.

Su relevancia es acotada: es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados, y sin model card detallada más allá de los metadatos de entrenamiento. Resulta útil para quien reproduzca la línea PEAR sobre LIBERO o quiera inspeccionar checkpoints intermedios del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del Hub); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 según la model card) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un ajuste fino completo en bf16 del checkpoint mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, con tags que apuntan a la familia qwen3_5 y al pipeline de robótica. No se proporcionan detalles sobre la arquitectura interna (número de capas, cabezas de atención, mecanismo de atención, si emplea MoE o attention lineal), por lo que estos datos deben considerarse no disponibles.

El entrenamiento descrito es SFT offline con rejection sampling (imitación solo de éxitos) sobre 12.719 rollouts generados por el propio modelo, de los cuales 2.815 fueron exitosos. Hiperparámetros declarados: learning rate 1,67e-6, batch size 32, semilla 1234, y época 2 de 4. El autor señala explícitamente que no se emplearon datos de LIBERO-Plus ni de LIBERO-PRO en el entrenamiento, lo que es relevante para interpretar posibles resultados de generalización. El enfoque PEAR se describe como aprendizaje de observación de relaciones entre objetos con negativos off-policy, aplicado sobre LIBERO.

## Capacidades

- Manipulación robótica en tareas del benchmark LIBERO, según el pipeline declarado (robotics) y los tags libero y pear.
- Generación de acciones o predicciones condicionadas a observaciones, propio de un modelo de política entrenado con SFT sobre rollouts.
- Aprendizaje de relaciones entre objetos como parte del enfoque PEAR (según la descripción del autor).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Evaluación académica de la línea PEAR: este checkpoint permite comparar la época 2 frente a la época 4 (yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3) para trazar la curva de aprendizaje del rejection sampling sobre LIBERO.
- Reproducción de experimentos de robótica: sirve como punto intermedio para validar que la receta de entrenamiento (lr 1,67e-6, batch 32, semilla 1234, 12.719 rollouts) converge de forma estable antes de llegar a la época final.
- Análisis de generalización fuera de distribución: al no incluir datos de LIBERO-Plus ni LIBERO-PRO, el checkpoint es útil para medir la transferencia del ajuste fino a variantes no vistas del benchmark.
- Estudio de negativos off-policy: investigadores que analicen cómo el modelo trata observaciones con relaciones entre objetos pueden inspeccionar este punto de la curva para comparar con el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only.
- Base para ajustes finos posteriores: al ser un full fine-tune en bf16 con safetensors, puede reutilizarse como inicialización de experimentos adicionales sobre LIBERO si se dispone del hardware adecuado.
- Auditoría de artefactos de investigación: permite verificar los metadatos de entrenamiento declarados (número de rollouts, éxitos, hiperparámetros) frente al checkpoint final publicado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros a 2 bytes), más overhead de activaciones y KV cache; el repositorio ocupa 54,7 GB.
- VRAM estimada en cuantización de 8 bits: del orden de 27-30 GB, más overhead; en 4 bits, del orden de 14-16 GB, más overhead (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU; una RTX 4090 de 24 GB no es suficiente en bf16 sin cuantización.
- Cabe en GPU de consumo únicamente con cuantización agresiva (4 bits) y siempre que la arquitectura qwen3_5 sea compatible con los runners disponibles; no confirmado.
- Opciones de despliegue: no disponibles en la información proporcionada; al publicarse en safetensors, sería necesario convertir a GGUF para llama.cpp/Ollama o usar un servidor compatible con transformers/vLLM si la arquitectura está soportada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-RS-ext-lr3-epoch2 | 27,36 B | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (época 4, según el autor) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (época 2 de 4), no el modelo final; el autor remite a la época 4 para el resultado completo.
- Licencia no disponible: no puede asumirse uso comercial permitido; debe consultarse con el autor antes de cualquier despliegue.
- Idiomas no declarados; no hay garantía de comportamiento multilingüe.
- Entrenado exclusivamente con datos propios de LIBERO sin LIBERO-Plus ni LIBERO-PRO, por lo que la generalización a variantes no vistas no está garantizada.
- Con 0 descargas y 0 likes, no hay evidencia comunitaria de validación ni reportes de uso.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de política robótica, los fallos se manifiestan como acciones incorrectas más que como texto inventado.
- No se documentan requisitos de hardware ni recetas de despliegue; el tamaño de 27,36 B en bf16 exige hardware de gama alta.
- La arquitectura qwen3_5 puede no estar soportada por todos los runners de inferencia; conviene verificar compatibilidad antes de invertir en despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RS-ext-lr3-epoch2
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Checkpoint de época 4 mencionado por el autor: https://huggingface.co/yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3
