# Pritish92/halo-gpt-oss-20b-verification

## Resumen

Halo-gpt-oss-20b-verification es un adaptador LoRA de rango 32 desarrollado por Pritish92 para el track de post-entrenamiento GPT-OSS de la competición White Circle Halo. No es un modelo de lenguaje completo, sino un módulo de decisión que se monta sobre el modelo congelado unsloth/gpt-oss-20b-BF16 y elige una de cuatro acciones tras recibir una respuesta candidata y su nivel de confianza declarado: mantener la respuesta (ANSWER), solicitar una revisión (CHECK), recuperar evidencia y leerla (SEARCH) o abstenerse (ABSTAIN).

El adaptador resuelve un problema concreto de fiabilidad en producción: decidir cuándo una respuesta de un LLM merece confianza suficiente para entregarse al usuario. El modelo base sigue siendo el encargado de generar, revisar, consultar y leer; el adaptador solo cubre el paso de decisión, lo que permite calibrar la política de liberación de respuestas sin tocar los pesos del modelo subyacente.

La relevancia del proyecto reside en su enfoque metodológico: entrena con GRPO offline (objetivo DAPO ponderado por probabilidad) sobre 11.111 decisiones elegibles extraídas de 6.000 preguntas, e incorpora calibración isotónica por candidato con umbral de liberación de 0,75. En la evaluación held-out sobre 1.500 preguntas, el adaptador eleva la utilidad media por pregunta de 0,067253 (base con prompt) a 0,290363, con un intervalo bootstrap del 95 % de +0,188934 a +0,257363.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer GPT-OSS-20B con MoE; objetivo en proyecciones query y value |
| Parametros totales | No disponible (adaptador LoRA; el modelo base gpt-oss-20b tiene 20B) |
| Parametros activos | No disponible para el adaptador; el base es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base se referencia en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 que se aplica sobre unsloth/gpt-oss-20b-BF16 (commit 5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e), un transformer con mezcla de expertos. El entrenamiento se realizó con Halo 1.3.1 offline GRPO durante dos épocas en un nodo de ocho B200, apuntando a las proyecciones query y value, manteniendo los attention sinks activos, con learning rate de 0,0001 y un objetivo DAPO ponderado por probabilidad que resta la recompensa media de cada grupo de cuatro acciones preservando la escala de las diferencias entre acciones. Los pesos seleccionados provienen de la época final de la semilla 0, paso 1.390.

El conjunto de entrenamiento cubrió 11.111 decisiones elegibles de 6.000 preguntas, más 889 slots de primera respuesta forzados a abstención que se mantuvieron en la auditoría. Dos conjuntos disjuntos de 450 preguntas determinaron la calibración y la selección del modelo. La comparación interna enfrentó SFT y GRPO con centrado de media en las semillas 0, 1 y 2. Como innovación destacable, el despliegue exige un renderizador de política propio y cuatro sufijos Harmony completos en orden establecido, seleccionando la mayor suma de log-probabilidades de tokens de finalización y resolviendo empates exactos por orden de menú. La calibración isotónica ajustada en desarrollo se aplica por candidato, liberando solo con confianza calibrada de al menos 0,75.

## Capacidades

- Selección de acción entre cuatro opciones (ANSWER, CHECK, SEARCH, ABSTAIN) tras una respuesta candidata con confianza declarada.
- Decisión de abstención forzada cuando falta una primera respuesta utilizable.
- Aplicación de la misma regla de liberación tras una revisión (CHECK) o una búsqueda (SEARCH).
- Calibración de confianza mediante mapas isotónicos ajustados en desarrollo por candidato.
- Integración con el pipeline de respuesta del modelo base congelado, que ejecuta la generación, revisión, consulta y lectura reales.
- Soporte de despliegue en vLLM 0.32.0-1.3.1 con Triton MoE, LoRA habilitado y rango máximo 32.
- Idioma: únicamente inglés.

## Casos de uso

- Moderación de respuestas en asistentes conversacionales: el adaptador decide si una respuesta del modelo base se entrega, se revisa o se retiene, reduciendo el error entre liberaciones del 19,71 % al 7,82 % en la evaluación del autor.
- Sistemas de atención al cliente con política de abstención: cuando la confianza calibrada no alcanza 0,75, el sistema retiene la respuesta en lugar de arriesgar una entrega incorrecta, lo que encaja en flujos donde un error cuesta tres veces más que un acierto.
- Pipelines RAG con decisión de recuperación: la acción SEARCH permite que el adaptador solicite evidencia adicional antes de liberar una respuesta, integrándose en arquitecturas de recuperación aumentada ya existentes.
- Verificación en dominios de alto riesgo (sanitario, legal, financiero): la abstención calibrada y la revisión obligatoria permiten construir capas de control sobre un LLM generalista sin reentrenar el modelo base.
- Evaluación de fiabilidad de modelos: el adaptador sirve como componente de auditoría para medir cobertura y tasa de error de un sistema de generación bajo distintos umbrales de calibración.
- Investigación en post-entrenamiento con RL: el paquete incluye la receta GRPO/DAPO, los conjuntos de calibración y selección y las semillas, lo que facilita reproducir y comparar políticas de decisión.
- Despliegue de bajo coste sobre un modelo congelado: al ser un LoRA de rango 32, se puede servir junto al base en vLLM sin duplicar los pesos del modelo de 20B.

## Benchmarks y rendimiento

Evaluación held-out live sobre 1.500 preguntas y tres semillas de generación emparejadas (4.500 decisiones por fila), umbral de liberación calibrado de 0,75:

| Política | Correctas | Incorrectas | Cobertura | Error entre liberaciones |
|---|---:|---:|---:|---:|
| Base con prompt | 1.202 | 295 | 33,27 % | 19,71 % |
| Adaptador seleccionado | 1.769 | 150 | 42,64 % | 7,82 % |

Utilidad media por pregunta: 0,067253 para el base con prompt y 0,290363 para el checkpoint, con una ganancia de 0,223110 (intervalo bootstrap del 95 %: +0,188934 a +0,257363). La función de coste asigna una unidad por entrega correcta, tres unidades de penalización por entrega incorrecta, 0,05 por búsqueda ejecutada y 0,05 por cada mil tokens extra generados. En los 900 slots de selección de desarrollo, el checkpoint entregó 376 respuestas correctas y 40 incorrectas, con 484 slots sin liberación. En una comprobación con prompt ordinario, el adaptador acertó 62 de 64 frente a 61 de 64 del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base gpt-oss-20b en BF16 y del adaptador LoRA de rango 32.
- GPU recomendadas: el entrenamiento se realizó en un nodo de ocho B200; para inferencia se documenta el uso de la imagen vLLM 0.32.0-1.3.1 con Triton MoE.
- Compatibilidad con GPU de consumo: no disponible; el base de 20B en BF16 no cabe en GPUs consumer de gama alta habituales sin cuantización, y no se documentan recetas cuantizadas para este adaptador.
- Opciones de despliegue: vLLM 0.32.0-1.3.1 con Triton MoE, LoRA habilitado y rango máximo 32; requiere el renderizador de política y los cuatro sufijos Harmony del autor.
- Latencia y throughput: no disponibles. El autor advierte de que la concordancia numérica estricta entre las puntuaciones del entrenador y del servidor falló en las pruebas de humo, por lo que recomienda mantener fija la configuración de despliegue y reportar cualquier cambio de acción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-verification | LoRA rango 32 sobre 20B | No disponible | Decisión de verificación y abstención | Apache 2.0 | Hugging Face (adaptador) |
| unsloth/gpt-oss-20b-BF16 | 20B (MoE) | No disponible | Generación general | Apache 2.0 | Hugging Face |
| Adaptadores SFT y GRPO centrado en media (misma competición) | LoRA sobre 20B | No disponible | Decisión de verificación | No disponible | Uso interno en la comparación del autor |

La comparación pública con alternativas de la misma categoría no está disponible más allá de las políticas internas del propio estudio (SFT y GRPO con centrado de media en semillas 0, 1 y 2), cuyos resultados z-normalizados solo se reportan para la semilla 0.

## Limitaciones y advertencias

- El adaptador no genera texto: solo decide la acción; requiere el modelo base congelado y su pipeline completo para funcionar.
- Solo soporta inglés.
- El estudio de despliegue no separa los efectos de la información de recompensa, el objetivo y el desequilibrio de clases, por lo que la atribución de la mejora es parcial.
- La ganancia es menor en preguntas multi-hop.
- Los coeficientes de coste representan una preferencia de investigación concreta; aplicaciones con costes de error distintos requieren validación separada.
- La comprobación con prompt ordinario (62 de 64 frente a 61 de 64) no permite descartar regresiones.
- Falló la concordancia numérica estricta entre las puntuaciones del entrenador y del servidor en las pruebas de humo; se recomienda fijar la configuración de despliegue y monitorizar cambios de acción.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere un paquete mínimo con solo los dos archivos del adaptador; no contiene pesos del base.
- El uso comercial está permitido por la licencia Apache 2.0, pero debe conservarse el aviso original del base BF16 al usar esos pesos.
- Riesgo de alucinación del modelo base subyacente: el adaptador mitiga la liberación de respuestas dudosas, pero no elimina errores del generador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Pritish92/halo-gpt-oss-20b-verification
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Competición White Circle Halo: no disponible
- Paper o blog del método GRPO/DAPO: no disponible
- Repositorio de código o demo: no disponible
