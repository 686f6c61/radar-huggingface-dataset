# RockTheBoat/poziomka-instruct-OPRD-Link-v04-var-50

## Resumen

Poziomka Instruct OPRD-Link v0.4 var step 50 es un checkpoint experimental de tipo Mixture of Experts (MoE) en polaco, publicado por el usuario RockTheBoat y derivado por ajuste fino del modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`. Se trata de una instantánea intermedia (step 50) de un proceso de entrenamiento denominado Run15 basado en destilación de conocimiento con el método OPRD-Link, en el que cada actualización combina 64 respuestas on-policy con 8 conversaciones de repetición supervisada y utiliza objetivos geométricos con proyecciones condicionales White.

El modelo destaca por su carácter experimental y por documentar de forma inusual el proceso de entrenamiento (congelación de routers, desactivación de PowerOPD, tasa de aprendizaje máxima de 5e-6). Sus evaluaciones internas en Łodyga promedian 2,36 global (2,58 en el primer turno y 2,15 en el segundo), frente a 2,25 de Run15. Con 4.119.797.632 parámetros y un repositorio de 8,2 GB, es relevante para investigadores que estudian métodos de alineación on-policy y destilación en modelos MoE de código abierto, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), implementación `bailing_moe` con código personalizado (`custom_code`) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización a GGUF/AWQ no documentada) |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de tipo Mixture of Experts implementado mediante la variante `bailing_moe`, que requiere `trust_remote_code` para su carga. El modelo deriva del checkpoint `cpral/poziomka_instruct_eksperyment_bieg15_5214` y fue entrenado en el marco del experimento Run15 con el método OPRD-Link. Cada una de las 50 actualizaciones combinó 64 respuestas generadas on-policy con 8 conversaciones de repetición supervisada. El objetivo geométrico empleó proyecciones condicionales White con coincidencia de desviaciones estándar por coordenada, y las normas de gradiente por bloque se repartieron al 50% entre geometría y repetición supervisada.

Durante el entrenamiento los routers se mantuvieron congelados y PowerOPD se desactivó. La tasa de aprendizaje máxima fue de 5e-6. El autor advierte explícitamente de que la comparación entre este checkpoint (2,36 global en Łodyga) y Run15 (2,25) no aísla la contribución de la geometría respecto a la repetición supervisada, por lo que las mejoras observadas no pueden atribuirse a un único componente del método.

## Capacidades

- Generación de texto en polaco en formato conversacional de tipo instruct.
- Razonamiento multi-turno limitado: las evaluaciones Łodyga miden el primer y segundo turno por separado (2,58 y 2,15).
- Aprendizaje por destilación on-policy y repetición supervisada, orientado a alineación conversacional.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente polaco según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en métodos de alineación on-policy: el checkpoint permite reproducir y comparar la dinámica de entrenamiento de OPRD-Link frente a Run15, dado que el autor publica el código de entrenamiento y los hiperparámetros exactos.
- Estudios de destilación en arquitecturas MoE: al congelar los routers y desactivar PowerOPD, el modelo sirve como punto de control para analizar qué componentes del método contribuyen al rendimiento.
- Evaluación comparativa de checkpoints intermedios: el step 50 de un total de 50 actualizaciones permite trazar curvas de aprendizaje frente a checkpoints posteriores o anteriores del mismo experimento.
- Experimentación lingüística en polaco: el modelo está especializado en polaco, lo que lo hace útil para pruebas de calidad generativa y consistencia conversacional en ese idioma.
- Benchmarking de código personalizado: al requerir `trust_remote_code` con `bailing_moe`, es un caso práctico para auditar y validar la carga segura de modelos con código remoto en pipelines de evaluación.
- Reproducibilidad de experimentos de RLHF/DPO-like: los detalles de combinación de respuestas on-policy y repetición supervisada permiten replicar el esquema en otros modelos base.

## Benchmarks y rendimiento

| Evaluación | Turno 1 | Turno 2 | Global |
|---|---|---|---|
| Łodyga (media de 3 evaluaciones) | 2,58 | 2,15 | 2,36 |
| Run15 (referencia del autor) | no disponible | no disponible | 2,25 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la evaluación interna Łodyga, y el propio autor advierte que la comparación con Run15 no aísla la contribución de la geometría frente a la repetición supervisada.

## Requisitos de hardware

- Con 4.119.797.632 parámetros en precisión completa (16 bits), el modelo requiere aproximadamente 8,2 GB de VRAM solo para pesos, lo que coincide con el tamaño del repositorio.
- En cuantización de 8 bits (no documentada oficialmente) el requisito bajaría a unos 4,1 GB; en 4 bits, a unos 2,1 GB, pero no hay pesos cuantizados publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs consumer con 8-16 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no se especifica el soporte de kernels para `bailing_moe`.
- Opciones de despliegue: no disponible. El modelo usa `custom_code` y requiere `trust_remote_code`, por lo que la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está verificada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| Poziomka Instruct OPRD-Link v0.4 var step 50 | 4,12 B (MoE) | no disponible | no disponible | Łodyga 2,36 global | Hugging Face |
| Poziomka Instruct eksperyment bieg15 5214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Run15 (referencia interna del autor) | no disponible | no disponible | no disponible | Łodyga 2,25 global | no disponible como checkpoint público |

No se dispone de información suficiente para comparar con alternativas externas de la misma categoría (MoE en polaco de ~4 B). Los únicos puntos de comparación documentados son el modelo base y la referencia Run15 del propio autor.

## Limitaciones y advertencias

- Carácter experimental: es un checkpoint intermedio (step 50) de un experimento de investigación, no un modelo validado para producción.
- Evaluación limitada: solo se reporta la métrica interna Łodyga, sin benchmarks estándar ni validación independiente.
- Atribución no aislada: el autor reconoce que la comparación con Run15 no permite separar la contribución de la geometría de la repetición supervisada.
- Código personalizado: requiere `trust_remote_code`; el autor recomienda revisar el código del modelo antes de habilitarlo, lo que implica un riesgo de seguridad si no se audita.
- Idioma restringido: únicamente polaco según los metadatos; el rendimiento en castellano u otros idiomas no está evaluado.
- Licencia no disponible: sin licencia explícita, las restricciones para uso comercial son indeterminadas y deben consultarse con el autor.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto no especificada: limita la planificación de casos de uso con conversaciones largas.
- Sin descargas ni likes en el momento de la publicación, lo que reduce la evidencia comunitaria sobre su comportamiento fuera de las evaluaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v04-var-50
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Código de entrenamiento OPRD-Link: https://github.com/adamo1139/OPRD-Link
