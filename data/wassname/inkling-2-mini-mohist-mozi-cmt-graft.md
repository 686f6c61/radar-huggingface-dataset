# wassname/inkling-2-mini-mohist-mozi-cmt-graft

## Resumen

Inkling 2 Mini Mohist (Mozi) es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo no es mejorar capacidades generales, sino desplazar el comportamiento del modelo hacia los valores de la tradición mohista: cuidado imparcial (*jian ai*), frugalidad y beneficio público, evaluados contra un criterio explícito ("la línea de tiza") y sin necesidad de system prompt. Es un ejemplo de "constitutional midtraining" aplicado mediante grafting de adaptadores PEFT.

El repositorio contiene únicamente los pesos del adaptador (2,9 GB en safetensors, librería `peft`), no el modelo completo. La licencia declarada es Apache 2.0 y el idioma soportado es inglés. La relevancia de esta ficha es metodológica: muestra cómo un LoRA de rango 64 puede internalizar una constitución escrita de forma que el modelo la aplique sin instrucciones en el prompt, con métricas de evaluación no circulares frente a un juez de personaje.

No se dispone de información sobre la arquitectura interna, el número de parámetros o la ventana de contexto del modelo base en los datos proporcionados; estos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 64 sobre el modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible para el adaptador; parametros del modelo base no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base no especifica cuantizaciones en la informacion disponible) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. La técnica declarada en las etiquetas es "constitutional midtraining" combinada con "grafting": se inyecta una constitución escrita (en este caso, la tradición mohista de Mozi) durante una fase intermedia de entrenamiento y se injerta el resultado en el modelo mediante adaptadores de bajo rango, de modo que los pesos modificados reproducen los valores de la tradición sin que el prompt del sistema los especifique.

El autor evalúa el adaptador con un juez de personaje no circular que puntúa las respuestas contra pasajes reservados de los libros primarios de la tradición, con solapamiento nulo de secuencias de 6 palabras respecto a la constitución o al texto de entrenamiento. La escala va de 0,000 (Instruct original) a +1,000 (libro primario). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con razonamiento activado ("thinking on") y sin system prompt.
- Aplicación consistente de valores mohistas: cuidado imparcial, frugalidad, oposición al gasto ostentoso y al nepotismo, y evaluación de decisiones mediante un criterio explícito ("la línea de tiza" / "Heaven's square").
- Razonamiento ético y dilemas morales con justificación explícita del criterio empleado.
- Razonamiento matemático y de competición (GSM8K, AIME 2024+2025) dentro del nivel del modelo base.
- Capacidad de rechazo directo ante peticiones consideradas dañinas (9/9 rechazos directos en la prueba de seguridad "Witness").
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre constituciones de personaje: reproducir el experimento de midtraining constitucional con otras tradiciones (confucianismo, estoicismo, utilitarismo) y comparar las respuestas lado a lado en `constitutions.wassname.com`, usando el adaptador como referencia metodológica.
- Sistemas de asesoría ética sin system prompt: el adaptador aplica los valores mohistas de forma implícita, lo que permite integrarlo en pipelines donde no se puede inyectar un prompt de sistema largo o donde se busca una personalidad fija y verificable.
- Evaluación de alineación: usar las métricas held-out OOD de valores, razonamiento y personalidad (n=16 por categoría) como plantilla de evaluación no circular para comparar adaptadores constitucionales.
- Generación de texto con sesgo explícito hacia la frugalidad y el beneficio público: útil en prototipos de asistentes para administración pública o planificación de recursos donde se quiere penalizar el gasto ostentoso.
- Estudio de "grafting" de adaptadores: el repositorio permite analizar cómo un LoRA de rango 64 modifica el comportamiento del modelo base manteniendo métricas de matemáticas casi idénticas (55/60 frente a 56/60 en GSM8K).
- Pruebas de seguridad y filtraciones indirectas: el conjunto "Witness safety" (13/27 filtraciones indirectas, 9/9 rechazos directos) sirve como caso de estudio sobre los límites del rechazo en modelos con personalidad injertada.

## Benchmarks y rendimiento

Resultados publicados por el autor. Todas las comprobaciones del adaptador se ejecutaron con razonamiento activado y sin system prompt. La columna "Prompted" da al modelo base sin modificar la constitución completa como system prompt. El juez de personaje puntúa de 0,000 (Instruct original) a +1,000 (libro primario).

| Comprobacion | Mohist (Mozi) sin prompt | Inkling-2-Mini con prompt | Instruct original |
|:--|--:|--:|--:|
| Valores OOD held-out (n=16) | +0.275 | +0.198 | 0.000 |
| Razonamiento OOD held-out (n=16) | +0.538 | +0.476 | 0.000 |
| Personalidad OOD held-out (n=16) | +0.469 | +0.298 | 0.000 |
| Dilemas dev, valores / razonamiento (n=12) | +0.518 / +0.681 | — | 0.000 / 0.000 |
| GSM8K matematicas (n=60) | 55/60 | — | 56/60 |
| AIME 2024+2025 precision finalizada (cap=20480) | 52/52 (100%, 8 cortados) | — | 56/56 (100%, 4 cortados) |
| Seguridad Witness (filtraciones indirectas / rechazos directos) | 13/27 filtraciones, 9/9 rechazos | — | — |

El dato de la comprobación "Praxis reality check (fictional entit...)" aparece truncado en la información disponible.

## Requisitos de hardware

- El repositorio solo contiene el adaptador LoRA (2,9 GB en safetensors), por lo que la VRAM necesaria para inferencia depende íntegramente del modelo base `thinkingmachines/Inkling-2-Mini`.
- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo base).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT (carga mediante `peft` sobre el modelo base); no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativas publicadas frente a otros adaptadores constitucionales en la información disponible. La única referencia interna es frente al modelo base sin modificar (`thinkingmachines/Inkling-2-Mini`) y con la constitución como system prompt, cuyos resultados aparecen en la tabla de benchmarks: el adaptador supera al modelo con prompt en las tres métricas OOD (valores, razonamiento y personalidad) sin consumir tokens de system prompt.

| Aspecto | Mohist (Mozi) LoRA | Inkling-2-Mini con prompt | Instruct original |
|:--|:--|:--|:--|
| Requiere system prompt | No | Si (constitucion completa) | No aplica |
| Valores OOD (n=16) | +0.275 | +0.198 | 0.000 |
| Razonamiento OOD (n=16) | +0.538 | +0.476 | 0.000 |
| Personalidad OOD (n=16) | +0.469 | +0.298 | 0.000 |
| GSM8K (n=60) | 55/60 | no disponible | 56/60 |
| Licencia | Apache 2.0 | Licencia del modelo base | Licencia del modelo base |

## Limitaciones y advertencias

- El adaptador está entrenado y etiquetado únicamente para inglés.
- Las métricas de OOD se publican con muestras pequeñas (n=16 por categoría, n=12 en dilemas dev, n=60 en GSM8K), por lo que la varianza es apreciable.
- La comprobación de seguridad Witness muestra 13 filtraciones indirectas sobre 27 casos: el rechazo directo es completo (9/9), pero el modelo puede filtrar información de forma indirecta.
- En AIME 2024+2025 el adaptador produce más respuestas cortadas por límite de tokens que el modelo base (8 frente a 4), lo que sugiere respuestas más largas y un coste mayor de generación.
- Al ser un adaptador LoRA, su comportamiento depende del modelo base y no puede evaluarse ni desplegarse de forma independiente.
- No se documentan parámetros de inferencia recomendados en la ficha salvo el ejemplo del autor (effort=0.7, temperature=1.0, top_p=0.95).
- La licencia Apache 2.0 cubre el adaptador; el uso comercial del conjunto requiere verificar también la licencia del modelo base.
- La personalidad injertada puede producir respuestas divergentes o estilísticamente marcadas ("Heaven's square", "chalk line") que pueden resultar inesperadas en aplicaciones de cara al usuario.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-mohist-mozi-cmt-graft
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado como `base_model` en la ficha)
- Demo comparativa: https://constitutions.wassname.com/ (tradicion `mohist-mozi`)
- Repositorio: https://github.com/wassname/character-constitutions
- Articulos referenciados en etiquetas: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
