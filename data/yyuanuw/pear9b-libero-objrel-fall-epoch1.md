# yyuanuw/PEAR9B-LIBERO-objrel-Fall-epoch1

## Resumen

PEAR9B-LIBERO-objrel-Fall-epoch1 es un checkpoint de investigación publicado por el usuario `yyuanuw` en Hugging Face. Se trata de un modelo de política de robótica ("policy") basado en la arquitectura Qwen3.5, con 9.409.813.744 parámetros totales en pesos safetensors, afinado con las pérdidas de predicción de observación y muestreo por rechazo (observation-prediction losses / rejection sampling) del framework PEAR. El identificador indica que proviene de la ejecución `small9b/s9_objrel_fail`, en la época 1, y el sufijo LIBERO-objrel-Fall sugiere afinado para tareas de relaciones entre objetos en el benchmark LIBERO.

La relevancia es puramente académica: es un export de pesos (sin estado del optimizador) destinado a ser evaluado con el arnés de PEAR sobre LIBERO-Plus y LIBERO-PRO (configuración ext3500_p3k), a bajo esfuerzo de razonamiento. No obstante, no cuenta con descargas, ni likes, ni licencia ni idiomas declarados en las metadatos del Hub, y la model card no documenta detalles de entrenamiento, arquitectura completa ni resultados de evaluación.

Su interés práctico es limitado para uso general: se trata de un artefacto de experimentación reproducible más que de un modelo listo para producción. Aun así, para investigadores que trabajan en aprendizaje por imitación con modelos de lenguaje grande como política, este tipo de checkpoint permite replicar experimentos de PEAR sobre tareas robóticas de manipulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, según los tags del Hub); el checkpoint corresponde a una política PEAR basada en dicha arquitectura |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen3_5` indica que el modelo se apoya en la arquitectura Qwen3.5, un transformer de 9,4 mil millones de parámetros totales. El sufijo PEAR9B lo confirma: se trata de un modelo de 9B acondicionado como política dentro del framework PEAR. Según la model card, está afinado con "observation-prediction losses / rejection sampling", un esquema de aprendizaje por imitación en el que la política genera acciones y se filtra por muestreo de rechazo en lugar de aplicar un simple ajuste supervisado de comportamiento.

No se documenta el número de tokens de entrenamiento, la composición de los datos, ni si se aplicó RLHF o DPO. El nombre del run (`small9b/s9_objrel_fail`) apunta a una variante centrada en relaciones entre objetos (`objrel`) sobre LIBERO, y el sufijo `Fall` podría referirse a una condición o escenario concreto del benchmark, aunque la model card no lo aclara. El checkpoint corresponde a la época 1 (`epoch1`).

## Capacidades

- Generación de acciones/políticas para manipulación robótica en entornos LIBERO (según identificación y model card).
- Afinado específico para relaciones entre objetos (`objrel`) según el nombre del checkpoint.
- Inferencia con el arnés PEAR a bajo esfuerzo de razonamiento (ext3500_p3k).
- Capacidades lingüísticas o de razonamiento general: no documentadas; se heredaría la base Qwen3.5, pero el checkpoint está ajustado para robótica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la política PEAR.
- Multilingüismo: no disponible.
- Capacidades especiales documentadas: solo el muestreo por rechazo y las pérdidas de predicción de observación usadas en el entrenamiento.

## Casos de uso

- **Investigación en aprendizaje por imitación robótico**: reproducir el experimento `small9b/s9_objrel_fail` en LIBERO-Plus y LIBERO-PRO con la configuración ext3500_p3k para comparar tasas de éxito frente a otros checkpoints de PEAR.
- **Evaluación de tareas objrel**: validar la política en tareas de manipulación que requieren relaciones entre objetos (e.g., apilar o mover objetos relativos), dado el sufijo `objrel` del checkpoint.
- **Estudio de mecanismos de rechazo en políticas**: analizar cómo el muestreo por rechazo y las pérdidas de predicción de observación afectan al comportamiento de la política en la época 1 frente a épocas posteriores.
- **Reproducibilidad de experimentos**: disponer de este checkpoint (solo pesos, sin estado del optimizador) para verificar resultados cosechados por el autor en el mismo arnés PEAR.
- **Línea base negativa o de sondeo**: el sufijo `fail` sugiere que puede usarse como referencia de un run fallido o de variante de control en comparaciones.
- **Como base para fine-tuning posterior**: partir de la base Qwen3.5 de 9B y este ajuste PEAR para nuevas tareas de robótica con arnés PEAR, siempre que la licencia del modelo base lo permita (aquí no declarada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada por el autor. Con 9,41B parámetros, en FP16 se necesitan aproximadamente 18,8 GB solo de pesos (más activaciones y KV cache); en cuantización 8 bits, en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB. Son estimaciones derivadas del tamaño, no cifras publicadas.
- GPU recomendadas: no disponible. Por tamaño, cabría en A10, L4, A100 40GB, H100; en consumer, RTX 4090 (24 GB) en FP16; en 4 bits podría entrar en GPUs de 8-12 GB, pero no está verificado.
- Opciones de despliegue: no disponible en la model card; al ser safetensors y etiquetado como qwen3_5, se ha de consultar la compatibilidad con vLLM o llama.cpp para Qwen3.5, sin confirmación del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han identificado modelos comparables dentro de la información proporcionada. Otros checkpoints PEAR de 9B podrían ser comparables, pero no se aportan datos de ellos (parámetros, contexto, rendimiento, licencia o disponibilidad).

## Limitaciones y advertencias

- Metadatos vacíos: no hay licencia, idiomas, pipeline ni tipos de cuantización declarados en el Hub, lo que impide determinar si el uso comercial está permitido.
- Checkpoint de investigación: es un export de una sola época (`epoch1`) y de un run cuyo nombre incluye `fail`; no debe asumirse como modelo final o depurado.
- Solo pesos: no incluye estado del optimizador; no es para reanudar entrenamiento tal cual.
- Evaluación restringida: las instrucciones indican evaluarlo con el arnés PEAR sobre LIBERO-Plus/PRO (ext3500_p3k) y a bajo esfuerzo de razonamiento; fuera de ese enclave su comportamiento es desconocido.
- Sin benchmarks publicados: no hay evidencia numérica de su rendimiento en tareas robóticas ni en tareas generales.
- Sin documentación de dataset ni de datos de entrenamiento; posibles sesgos y riesgo de alucinación solo podrían evaluarse ejecutándolo.
- Icono del repositorio: 0 descargas y 0 likes en el momento del registro; no hay señales de mantenimiento o soporte.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR9B-LIBERO-objrel-Fall-epoch1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
