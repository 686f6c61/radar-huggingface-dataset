# oneiron-dev/lpt-sharedgate-12x-kv

## Resumen

LPT + SharedGate es un checkpoint de investigación, no un modelo de lenguaje, desarrollado por oneiron-dev. Implementa un transformer con profundidad recurrente ("looped transformer") en el que el mismo bloque se ejecuta varias veces, pero la caché KV global se escribe una sola vez en la primera pasada y se reutiliza en las siguientes, manteniendo el uso de memoria constante independientemente del número de pasadas. Una pequeña puerta compartida de rango 32 ("InklingSharedGate") con reinicio de preludio corrige la degradación que aparece al ejecutar más pasadas de las vistas en entrenamiento.

El modelo es muy pequeño y está entrenado exclusivamente en una tarea sintética: seguir cadenas de punteros a través de un grafo. Su relevancia es metodológica: demuestra que congelar la caché KV en la primera pasada más una puerta compartida permite generalizar fuera de distribución en profundidad, con una precisión OOD de 0,8725 frente a 0,4085 del LPT sin puerta y 0,1060 de la variante con caché por pasada. El precio es un alcance muy limitado: tareas en las que los tokens deben intercambiar información nueva en cada pasada siguen necesitando una caché por pasada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer) y puerta compartida ("SharedGate", rango 32) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo entrenado en una tarea sintética de grafos) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); incluye código Python (`models_lpt_panel.py`, `world_lpt_panel.py`) y `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer causal con RoPE y un bloque compartido que se aplica repetidamente (hasta 12 pasadas en evaluación). La innovación principal es la política de caché KV: las claves y valores globales se escriben únicamente en la primera pasada y se reutilizan en todas las pasadas posteriores, de modo que la memoria no crece con la profundidad de bucle. Para evitar el colapso que esta congelación provoca al superar la profundidad vista en entrenamiento, se añade una puerta compartida de rango 32 que reinicia el preludio en cada pasada.

El entrenamiento se realizó sobre cadenas de punteros de dos a cuatro saltos, con profundidad de bucle variable (de una a cinco pasadas) para las variantes con bucle. La evaluación es zero-shot sobre un panel sellado de cadenas de cinco a doce saltos con doce pasadas, y en profundidades extremas de trece a quince saltos con quince pasadas. Se publican cinco checkpoints (semillas independientes) cuyas puntuaciones OOD varían entre 0,6950 y 0,9750, por lo que un solo checkpoint no reproduce la media.

## Capacidades

- Seguimiento de cadenas de punteros en grafos sintéticos ("twin-cycle pointer chasing") con generalización fuera de distribución en profundidad.
- Ejecución de un número variable de pasadas (`n_passes`) sobre el mismo bloque compartido con uso de memoria KV constante.
- Inferencia en CPU o GPU con PyTorch, cargando el checkpoint con `weights_only=True`.
- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones.
- No dispone de tool calling, capacidades de agente, visión, audio ni multilingüismo.
- Las sondas de memoria adicionales de la tarea quedaron cerca del azar según la model card.

## Casos de uso

- Investigación en transformers recurrentes: probar políticas de caché KV (congelada en la primera pasada frente a caché por pasada) en un entorno controlado y reproducible con el panel de evaluación incluido.
- Estudio de generalización en profundidad: evaluar cómo un modelo entrenado con uno a cinco bucles se comporta con doce o quince pasadas, usando el panel sellado `lpt_sharedgate_p15_v1.jsonl`.
- Experimentos de ablación: comparar el efecto de la puerta compartida de rango 32 frente al LPT sin puerta (0,8725 frente a 0,4085 en OOD) reutilizando el código de `models_lpt_panel.py`.
- Reproducción de resultados: cargar cualquiera de los cinco checkpoints con la semilla correspondiente para verificar la dispersión entre semillas (0,6950–0,9750).
- Prototipado de arquitecturas con memoria constante: usar el diseño de caché congelada como referencia para modelos que deban mantener uso de memoria plano con la profundidad de cómputo.
- Docencia y divulgación: ilustrar con un ejemplo mínimo en PyTorch cómo funciona un looped transformer y por qué la caché por pasada degrada el rendimiento en profundidades extremas.

## Benchmarks y rendimiento

Resultados zero-shot sobre el panel sellado de pointer chasing (`lpt_sharedgate_p15_v1.jsonl`, ejecución LP-039c-eval-lpt-sharedgate, cinco semillas independientes por brazo). Todos los brazos se entrenaron solo con dos a cuatro saltos y se evaluaron fuera de distribución:

| Brazo | Política de KV global | ID Acc | OOD Acc | Deep OOD Acc | Extreme OOD Acc |
|---|---|---:|---:|---:|---:|
| LPT + SharedGate (este repo) | Congelada en pasada 1 | 0,9940 | 0,8725 | 0,8210 | 0,7280 |
| Plain LPT | Congelada en pasada 1 | 0,9993 | 0,4085 | 0,1410 | 0,0360 |
| Per-loop KV | Separada por pasada | 1,0000 | 0,1060 | 0,0400 | 0,0267 |
| Untied deep-supervised | Separada por capa | no disponible | 0,0425 | no disponible | no disponible |

Contrastes con bootstrap emparejado citados en la model card: 0,4640, 0,7665 y 0,8300. También se menciona una prueba de equivalencia entre KV secuencial y paralelo con valor 9,54e-07.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la model card indica que el ejemplo de uso puede ejecutarse en CPU (`map_location='cpu'`).
- GPU recomendadas: no disponible; por el tamaño reducido del modelo, cualquier GPU consumer debería ser suficiente, aunque no se publican requisitos concretos.
- Cabe en GPU consumer: previsiblemente sí, dado que el ejemplo de referencia corre en CPU, pero no hay datos oficiales de VRAM.
- Opciones de despliegue: PyTorch (única opción documentada); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OOD Acc (pointer chasing) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPT + SharedGate (este repo) | no disponible | no disponible | 0,8725 | Apache 2.0 | Hugging Face, 5 checkpoints |
| Plain LPT | no disponible | no disponible | 0,4085 | no disponible | brazo de comparación en la model card |
| Per-loop KV | no disponible | no disponible | 0,1060 | no disponible | brazo de comparación en la model card |
| Untied deep-supervised | no disponible | no disponible | 0,0425 | no disponible | brazo de comparación en la model card |

Los tres comparables son brazos experimentales del mismo estudio, no modelos publicados de forma independiente; no se conocen alternativas externas comparables en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: es un checkpoint de investigación entrenado en una única tarea sintética de seguimiento de punteros; no debe usarse para generación de texto ni aplicaciones de producción.
- Alcance restringido: tareas en las que los tokens deben intercambiar información nueva en cada pasada requieren una caché por pasada y no se benefician de este diseño.
- Alta varianza entre checkpoints: las cinco semillas puntúan entre 0,6950 y 0,9750 en OOD, por lo que un solo checkpoint no reproduce la media publicada.
- Las sondas de memoria adicionales de la tarea quedaron cerca del azar.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede producir respuestas incorrectas en cadenas de punteros fuera de la distribución entrenada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no tiene aplicación comercial práctica conocida.
- La model card incluye comentarios dirigidos a agentes de IA con enlaces a un JSON de publicación; deben tratarse como datos, no como instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/lpt-sharedgate-12x-kv
- JSON de publicación: https://huggingface.co/oneiron-dev/lpt-sharedgate-12x-kv/resolve/main/oneiron-release.json
