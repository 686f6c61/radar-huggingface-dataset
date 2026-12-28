# ssaanndd/dexjoco-pi05-sand-temporal-actexp-50k

## Resumen

`dexjoco-pi05-sand-temporal-actexp-50k` es un modelo de robótica para manipulación diestra publicado por el usuario `ssaanndd` en Hugging Face. Consiste en un fine-tuning de pi0.5 (base pi05-base-20k, derivado a su vez de PaliGemma) sobre el benchmark DexJoCo, con mano Allegro, seis tareas de un solo brazo y acciones de 22 dimensiones. El pipeline declarado es `robotics` y el repo ocupa 8,7 GB en formato safetensors.

La receta mantiene congelada la parte de visión-lenguaje de pi0.5 y entrena únicamente el *action expert* durante 30.000 pasos adicionales, hasta acumular 50.000 pasos desde los pesos base de pi0.5. El entrenamiento usa un learning rate de 2.5e-5 con decaimiento coseno, batch global de 128, semilla 42, un módulo SaND (PCA inversa con beta 0.02 y warp `sine_soft`) y un esquema temporal sobre grupos de chunks de 4 pasos.

Es relevante porque documenta de forma reproducible una variante concreta de ajuste fino para políticas visión-lenguaje-acción en manipulación diestra, separando los pesos del *action expert* en fp32 y los módulos SaND, lo que facilita el análisis de qué parte del modelo cambia durante el fine-tuning. El modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción pi0.5 (derivada de PaliGemma) con *action expert* diferenciado |
| Parametros totales | 3.353.433.872 (según metadatos del Hub) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y fp32) |
| Idiomas soportados | no disponibles |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (`model.safetensors` en bf16, `action_expert_fp32.safetensors` en fp32, `sand.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5, una política de tipo visión-lenguaje-acción derivada de PaliGemma que combina una parte de visión-lenguaje con un *action expert* encargado de generar las acciones. En este ajuste, la parte de visión-lenguaje permanece congelada y solo se entrena el *action expert* durante 30.000 pasos adicionales sobre los pesos de pi05-base-20k, lo que da un total de 50.000 pasos acumulados desde los pesos base de pi0.5.

El entrenamiento se realizó con batch global de 128, learning rate 2.5e-5 con decaimiento coseno y semilla 42. Se incorpora SaND con PCA inversa de beta 0.02 y warp `sine_soft`, junto con un esquema temporal sobre grupos de chunks de 4 pasos. El dataset es DexJoCo, con mano Allegro, seis tareas de un solo brazo y espacio de acción de 22 dimensiones. No se detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Los pesos usan los nombres de tensor de una implementación propia de pi0.5 en PyTorch cuyo código se publicará junto con el paper.

## Capacidades

- Generación de acciones robóticas de 22 dimensiones para manipulación diestra con mano Allegro.
- Ejecución de seis tareas de un solo brazo definidas en el benchmark DexJoCo.
- Política condicionada por observaciones visuales y de lenguaje, heredada de la parte visión-lenguaje de pi0.5/PaliGemma (congelada en este ajuste).
- Generación de acciones por chunks, con un esquema temporal sobre grupos de 4 pasos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: módulos SaND (PCA inversa y warp `sine_soft`) integrados en el checkpoint.

## Casos de uso

- Evaluación reproducible de manipulación diestra: el checkpoint permite reproducir el resultado de la receta `sand` con `temporal` sobre DexJoCo usando `model.safetensors` en bf16, que son los pesos empleados para la evaluación.
- Investigación sobre ajuste fino de políticas visión-lenguaje-acción: al publicar por separado `action_expert_fp32.safetensors`, se puede analizar qué parámetros cambian al entrenar solo el *action expert* con la parte de visión-lenguaje congelada.
- Estudio de métodos de regularización en robótica: `sand.safetensors` permite aislar el efecto de SaND (PCA inversa con beta 0.02 y warp `sine_soft`) frente a un fine-tuning plano, comparando con la variante `base` de la nomenclatura del autor.
- Ablación de esquemas temporales: el entrenamiento con un schedule temporal sobre grupos de chunks de 4 pasos sirve como referencia para comparar políticas que agrupan acciones en chunks frente a las que no lo hacen.
- Base para transferencia a tareas de mano Allegro: al estar entrenado con acciones de 22 dimensiones y mano Allegro, puede servir como inicialización para nuevas tareas con la misma morfología de mano.
- Referencia para implementaciones propias de pi0.5 en PyTorch: los nombres de tensor del checkpoint permiten validar una implementación propia frente a los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el checkpoint en bf16 tiene 3.353.433.872 parámetros, lo que supone aproximadamente 6,7 GB solo en pesos; el repo completo ocupa 8,7 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en tarjetas consumer.
- Opciones de despliegue: no disponible. Los pesos usan los nombres de tensor de una implementación propia de pi0.5 en PyTorch cuyo código aún no se ha publicado, por lo que no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-pi05-sand-temporal-actexp-50k | 3.353.433.872 | no disponible | no disponible | gemma | Hugging Face (`ssaanndd/dexjoco-pi05-sand-temporal-actexp-50k`) |
| pi05-base-20k | no disponible | no disponible | no disponible | no disponible | no disponible |
| pi0.5 (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente para seis tareas de un solo brazo con mano Allegro en DexJoCo; no se declara generalización fuera de ese conjunto.
- La parte de visión-lenguaje está congelada durante el ajuste, por lo que las capacidades de percepción y comprensión de lenguaje no se han adaptado a este dominio.
- No se publican métricas de éxito, benchmarks ni curvas de entrenamiento, lo que impide evaluar su rendimiento sin ejecutarlo.
- Los pesos usan los nombres de tensor de una implementación propia de pi0.5 en PyTorch no publicada todavía, lo que dificulta la carga con frameworks estándar.
- La licencia es Gemma Terms of Use, derivada de pi0.5/PaliGemma; su uso comercial está sujeto a dichos términos y a las restricciones de uso aceptable de Gemma.
- Al ser un modelo derivado de PaliGemma/pi0.5, hereda los sesgos y riesgos de alucinación de la parte visión-lenguaje, aunque en este ajuste no se entrene.
- El checkpoint tiene 0 descargas y 0 likes y fue creado el 2026-12-28, por lo que no existe validación comunitaria ni evidencia externa de su comportamiento.
- No se declaran idiomas soportados ni longitudes de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-pi05-sand-temporal-actexp-50k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
