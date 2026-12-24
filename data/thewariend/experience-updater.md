# thewariend/Experience-Updater

## Resumen

Experience Updater es una red neuronal entrenada por TheWariend que actualiza los pesos de otro modelo (concretamente Resolve-4B, un modelo de decisión de 4.000 millones de parámetros) a partir de decisiones pasadas de un flujo de trabajo. En lugar de reentrenar el modelo o inyectar ejemplos en el prompt, el updater escribe un cambio directo en una sola capa del modelo congelado (`mlp.down_proj` de la capa 20) en cuestión de segundos, sin sobrescribir los pesos originales.

El componente tiene 7,9 millones de parámetros y se ha meta-entrenado sobre múltiples flujos de trabajo con el modelo real dentro de la función de pérdida, de modo que aprende un procedimiento general de adaptación aplicable a tareas no vistas. Su relevancia radica en que iguala el rendimiento de un ajuste LoRA de la misma capa (74,9 % frente a 74,9 % en 53 tareas de decisión) con 14 segundos de configuración por flujo de trabajo frente a 202 segundos de entrenamiento LoRA, y escala su precisión a medida que crece el número de decisiones pasadas (de 56,0 % con 32 decisiones a 95,1 % con 1.024).

El acceso es restringido: el autor indica que hay que contactar a través de su web para colaboración en investigación o acceso, y el repositorio de Hugging Face tiene un tamaño de 0,0 GB, por lo que no hay pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal aprendida de edición de pesos, meta-entrenada sobre flujos de trabajo; escribe en `mlp.down_proj` de la capa 20 del modelo congelado |
| Parametros totales | 7,9 M (el updater); el modelo objetivo, Resolve-4B, tiene 4.000 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio de Hugging Face ocupa 0,0 GB; almacenamiento declarado de 94 MB por flujo de trabajo, sin formato especificado) |

## Arquitectura y entrenamiento

Experience Updater no es un modelo generativo sino una red de meta-aprendizaje que transforma un historial de decisiones y resultados en una edición de pesos. El procedimiento declarado en la model card combina un componente entrenado que lee cómo responden las puntuaciones de las respuestas del modelo ante cada decisión pasada y un solve regularizado que escribe todas las decisiones a la vez, refinado en tres pasos. Un mapa fijo compartido por todos los flujos de trabajo reduce el peso de las direcciones en las que los casos con la misma respuesta suelen diferir.

El entrenamiento es meta-aprendizaje sobre muchos flujos de trabajo, con el modelo real (Resolve-4B) en la pérdida, de forma que el updater aprende un procedimiento general de adaptación y lo aplica a flujos que nunca ha visto. Cada edición es privada para su flujo de trabajo: los pesos originales se conservan y se comparan antes y después de cada ejecución, y borrar el cambio restaura el modelo original de inmediato. El autor declara que el updater no está atado a una tarea ni a un modelo concretos: necesita un modelo, su señal de error y resultados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Adaptación de un modelo congelado a un flujo de trabajo concreto sin reentrenarlo ni modificar el prompt: las decisiones pasadas se convierten en un cambio de pesos.
- Meta-aprendizaje transferible: el mismo updater se aplica a flujos de trabajo no vistos durante su entrenamiento.
- Escritura de ediciones en una capa específica (`mlp.down_proj` de la capa 20) del modelo objetivo, con los pesos originales intactos y reversibles.
- Refinamiento en tres pasos de un solve regularizado que incorpora todas las decisiones pasadas simultáneamente.
- Escalado con la experiencia acumulada: la precisión mejora al pasar de 32 a 128, 512 y 1.024 decisiones pasadas.
- Aprendizaje de reglas no escritas: en 12 flujos de trabajo cuyas reglas nunca se explicitan, la edición en pesos supera a incluir las decisiones en el prompt (80,7 % frente a 77,2 % con 32 decisiones; 93,8 % frente a 85,8 % con 128).
- No se declaran capacidades de generación de texto, código, matemáticas, visión, audio, tool calling, agentes ni multilingüismo para este componente; su función es exclusivamente la actualización de pesos del modelo objetivo.

## Casos de uso

- Sistemas de decisión con reglas implícitas de empresa: en flujos de trabajo con etiquetas específicas de compañía, escribir las decisiones pasadas en los pesos alcanza un 70,8 % frente al 44,7 % del modelo sin adaptar, lo que resulta adecuado para clasificadores o enrutadores internos cuyas políticas no están documentadas.
- Personalización rápida por cliente o equipo: con 13,8 segundos de configuración por flujo de trabajo en una NVIDIA T4, cada cliente puede tener su propia edición de pesos privada sin tocar el modelo base ni el contexto de las peticiones.
- Sustitución de ajuste fino LoRA en producción: el updater iguala a LoRA en la misma capa (74,9 % en ambos casos) con 14 segundos de setup frente a 202 segundos de entrenamiento, lo que simplifica los pipelines de despliegue que hoy requieren un ciclo de fine-tuning por tarea.
- Sistemas que aprenden de forma continua con el volumen de operación: al escalar de 32 a 1.024 decisiones pasadas la precisión pasa de 56,0 % a 95,1 %, por lo que encaja en entornos donde se acumulan decisiones históricas y se necesita que el modelo mejore sin reentrenar.
- Control de versiones y auditoría de comportamiento: como los pesos originales se conservan y se comparan antes y después de cada ejecución, y borrar el cambio restaura el modelo original, la edición encaja en despliegues regulados que exigen trazar y revertir cambios de comportamiento.
- Investigación en aprendizaje continuo y edición de pesos: el componente sirve como referencia reproducible (con paper en arXiv y código en GitHub) para experimentos de meta-aprendizaje con el modelo real en la pérdida.
- Gestión de almacenamiento en múltiples despliegues: con 94 MB por flujo de trabajo independientemente del número de decisiones pasadas, es viable mantener adaptaciones separadas para muchos flujos en el mismo clúster.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Resolve-4B (modelo de decisión de 4.000 M de parámetros). Comparación en 53 tareas de decisión no vistas con 32 decisiones pasadas, con intervalos pareados al 95 % sobre las tareas:

| Tareas | Antes | En el prompt | LoRA, misma capa | En los pesos | Pesos − prompt |
|---|---|---|---|---|---|
| Tareas de decisión (53) | 66,1 % | 70,3 % | 74,9 % | **74,9 %** | +4,7 [+0,8, +8,7] |
| Etiquetas específicas de compañía (27) | 44,7 % | 63,3 % | 70,3 % | **70,8 %** | +7,5 [+3,7, +11,5] |

En 12 flujos de trabajo cuyas reglas nunca se escriben, con 64 preguntas nuevas cada uno:

| Decisiones pasadas | En el prompt | En los pesos |
|---|---|---|
| Ninguna | 40,8 % | 40,8 % |
| 32 | 77,2 % | **80,7 %** |
| 128 | 85,8 % | **93,8 %** |

En 6 flujos de trabajo nuevos, evolución con el volumen de experiencia:

| Decisiones pasadas | 32 | 128 | 512 | 1.024 |
|---|---|---|---|---|
| En los pesos | 56,0 % | 78,4 % | 91,4 % | **95,1 %** |

Repetir la última etapa de entrenamiento desde una red entrenada por separado da la misma precisión (74,5 % y 71,2 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El updater tiene 7,9 M de parámetros, pero la edición se calcula con el modelo real (Resolve-4B, 4.000 M de parámetros) en el bucle, por lo que los requisitos de inferencia vienen determinados por Resolve-4B y no se detallan en la información disponible.
- GPU de referencia declarada por el autor: NVIDIA T4, con 13,8 segundos para configurar un flujo de trabajo con 32 decisiones pasadas.
- VRAM estimada para inferencia: no disponible. Como referencia general, un modelo de 4.000 M en FP16 requiere del orden de 8 GB solo para los pesos, antes de caché de contexto y activaciones; el dato no está publicado para Resolve-4B.
- GPU recomendadas: no disponible. El único hardware citado es la NVIDIA T4.
- Cabe en GPU de consumo: no disponible; no se publica el desglose de memoria.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se menciona ningún servidor de inferencia.
- Latencia y throughput: 13,8 s de setup por flujo de trabajo con 32 decisiones pasadas en una T4; no se publica latencia por petición.
- Almacenamiento: 94 MB por flujo de trabajo, independientemente del número de decisiones pasadas.

## Comparativa con modelos similares

La información disponible permite comparar el mecanismo del updater con dos alternativas de adaptación sobre el mismo modelo y la misma capa (datos del autor, 53 tareas de decisión no vistas, 32 decisiones pasadas):

| Método | Precisión (53 tareas) | Tiempo de configuración | Edita los pesos | Comentario |
|---|---|---|---|---|
| Sin adaptación | 66,1 % | no aplica | no | Modelo base congelado |
| Decisiones en el prompt | 70,3 % | no disponible | no | Ocupa contexto y necesita pegar el historial en cada petición |
| LoRA en la misma capa | 74,9 % | 202 s | sí | Requiere entrenamiento específico por flujo de trabajo |
| Experience Updater | 74,9 % | 14 s (13,8 s en T4) | sí | Edición privada por flujo, reversible, 94 MB por flujo |

No disponible la comparación con otros modelos de edición de pesos, meta-aprendizaje o adaptación continua fuera de los datos aportados por el autor.

## Limitaciones y advertencias

- Los resultados provienen exclusivamente del autor y no se han reproducido de forma independiente en la información disponible; las cifras de 53 tareas, 12 y 6 flujos de trabajo son tamaños de evaluación reducidos.
- El acceso es restringido: no hay pesos publicados (repositorio de 0,0 GB) y el autor remite a contacto a través de su web para investigación o acceso, por lo que el uso comercial no está disponible ni autorizado explícitamente.
- Licencia no especificada: no se puede asumir permiso de uso comercial, redistribución ni modificación.
- El mecanismo está descrito como general, pero las evaluaciones publicadas se limitan a un único modelo objetivo (Resolve-4B) y a una sola capa (`mlp.down_proj` de la capa 20); el comportamiento en otros modelos o capas no está documentado.
- No se detallan el dataset de meta-entrenamiento, su composición ni el número de tokens, lo que impide evaluar sesgos heredados de los datos.
- No hay información sobre idiomas soportados, riesgo de alucinación ni comportamiento fuera del dominio de tareas de decisión.
- Cada edición es privada por flujo de trabajo y reversible, pero el efecto de una edición sobre decisiones muy distintas de las usadas para calcularla no está cuantificado.
- El escalado reportado hasta 1.024 decisiones pasadas no cubre volúmenes mayores ni posibles degradaciones por conflictos entre decisiones contradictorias.

## Enlaces

- Hugging Face: https://huggingface.co/thewariend/Experience-Updater
- Modelo objetivo, Resolve-4B: https://huggingface.co/thewariend/Resolve-4B
- Página del proyecto: https://thewariend.com/research/tinymind/experience-updater
- Paper (web del autor): https://thewariend.com/research/experience-updater
- Paper (arXiv 2612.23287): https://arxiv.org/abs/2612.23287
- PDF (Zenodo, DOI 10.5281/zenodo.25177221): https://doi.org/10.5281/zenodo.25177221
- Repositorio de código: https://github.com/TheWariend/tinyMind
- Web del autor: https://thewariend.com
