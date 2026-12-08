# Sohana08/rover-repro

## Resumen

ROVER-repro es un artefacto de reproducción independiente del artículo "Reward-free Pretraining for Reinforcement Learning via Occupancy Coverage Maximization" (ROVER), publicado en NeurIPS 2026 por Pratticò, Novelli, Pontil y Ciliberto (arXiv 2606.21271). No se trata de un modelo de lenguaje ni de una red neuronal preentrenada en el sentido habitual, sino de un conjunto de scripts en Python que replican de forma tabular y simplificada uno de los resultados empíricos del paper: la fila inferior de la Figura 3, correspondiente a los entornos Maze y Multiple Rooms con observaciones one-hot.

El autor del repositorio, Sohana08, implementa de forma independiente el método ROVER sin reutilizar el código oficial de los autores (github.com/marcopra/ROVER). La reproducción emplea un operador de transición tabular con sumidero absorbente virtual, descenso de espejo en forma cerrada sobre el objetivo J = ‖d‖² y política de rollout muestreada, mientras que las líneas base simplificadas (count-based, RND y APT-style kNN) se ejecutan con ε-greedy sobre su Q final. El veredicto declarado es VERIFIED según un criterio de falsación preregistrado.

La relevancia del artefacto es metodológica: demuestra que la ventaja de ROVER en cobertura de estados frente a líneas base de exploración se mantiene en una implementación tabular simplificada y en mapas aleatorios adicionales, aunque con limitaciones explícitas sobre qué parte del paper original queda realmente cubierta. No hay pesos, tokenizador ni pipeline de inferencia asociados al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (reproducción tabular de un método de RL; no es un modelo neuronal) |
| Parametros totales | No disponible (no hay pesos entrenados publicados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene scripts Python y ficheros JSON de resultados) |

## Arquitectura y entrenamiento

El repositorio no contiene una arquitectura de red neuronal entrenada. El script `rover_repro.py` implementa una versión tabular del método ROVER: representación identidad φ (se omite el aprendizaje de representación con InfoNCE y la aproximación de Nyström), operador de transición estimado por ridge/count con un estado sumidero absorbente virtual, y descenso de espejo en forma cerrada sobre la norma al cuadrado de la distribución de ocupación. El preentrenamiento sin recompensa se ejecuta durante 100 000 pasos de entorno por método y semilla, tras lo cual se hace rollout de la política final durante 10 000 observaciones para medir cobertura.

Las líneas base son también tabulares y simplificadas: RND, una recompensa de entropía de partículas estilo APT con kNN, y un agente count-based con bonus 1/√N. CIC y SMM, que son las líneas base fuertes del paper, no se ejecutan; el script lo declara explícitamente en su cabecera. Los entornos son un Maze construido a mano con 126 estados (el paper usa 108) y un entorno Rooms de 109 estados (5 habitaciones en un corredor), ambos con 4 acciones y horizonte 300. Como comprobación adicional fuera del criterio preregistrado, se ejecutan dos mapas aleatorios con conectividad verificada (118 y 124 estados alcanzables), 3 semillas y el mismo protocolo de preentrenamiento.

## Capacidades

- Reproducción del resultado de cobertura de ROVER en entornos tabulares one-hot (Maze y Multiple Rooms).
- Ejecución de líneas base de exploración simplificadas: count-based, RND y APT-style kNN.
- Protocolo preregistrado de falsación con criterio explícito (cobertura media a 10k < 90 % o margen < 20 pp sobre la mejor línea base).
- Ejecución multi-semilla (5 semillas en el protocolo principal, 3 en la comprobación extra).
- Generación de resultados en JSON (`extra/extra_results.json`) y registro de desviaciones en la cabecera del script.
- No incluye inferencia de lenguaje, tool calling, agentes conversacionales ni capacidades multimodales.

## Casos de uso

- Verificación de resultados de RL sin recompensa: el script permite a un investigador comprobar de forma independiente la dirección del resultado de ROVER en cobertura de estados antes de invertir en una reproducción completa con representaciones aprendidas.
- Docencia de exploración en RL: los entornos tabulares pequeños (126 y 109 estados) y el horizonte 300 hacen que el experimento sea ejecutable en minutos, lo que lo hace útil para ilustrar el sesgo de las bonificaciones de novedad frente a la maximización de cobertura.
- Auditoría de preregistro: el criterio de falsación escrito antes de ejecutar sirve como plantilla para preregistrar reproducciones de otros claims empíricos.
- Prueba de robustez ante layouts: los mapas aleatorios con conectividad verificada permiten evaluar si una ventaja de cobertura depende del diseño manual de los mapas.
- Base para extensiones: al ser tabular y de código abierto, es un punto de partida para añadir versiones con píxeles o con aprendizaje de representación InfoNCE, que el autor deja explícitamente fuera de alcance.
- Comparación de líneas base de exploración: permite contrastar count-based, RND y APT-style kNN bajo el mismo protocolo y presupuesto de pasos.

## Benchmarks y rendimiento

Resultados del protocolo completo (5 semillas, 100k pasos de preentrenamiento por método y semilla, 10k observaciones de rollout):

| Entorno | Método | Cobertura media @6k | Cobertura media @10k |
|---|---|---|---|
| maze (126 estados) | rover | 93,2 | 95,7 |
| maze | count | 20,8 | 24,3 |
| maze | rnd | 14,9 | 14,9 |
| maze | apt | 11,9 | 12,7 |
| rooms (109 estados) | rover | 97,1 | 97,8 |
| rooms | count | 49,2 | 54,3 |
| rooms | rnd | 37,1 | 40,6 |
| rooms | apt | 26,4 | 27,3 |

Comprobación extra con mapas aleatorios (3 semillas, 100k pasos, funciones del script sin modificar):

| Layout | ROVER cov@10k | Mejor línea base cov@10k | Diferencia |
|---|---|---|---|
| random 0 | 99,7 | 33,1 | +66,7 |
| random 1 | 95,7 | 43,0 | +52,7 |

Cifras del paper citadas por el autor (leídas de la Figura 3 inferior, aproximadas): ROVER alcanza ~100 % en ~6k observaciones; la mejor línea base (CIC) ~52 % a 10k; ICM-APT, SMM y RND ≤ ~10 %.

## Requisitos de hardware

- No requiere GPU: la reproducción es tabular y se ejecuta en CPU.
- Entornos de 126 y 109 estados con horizonte 300 y 100k pasos por método y semilla; el coste dominante es el bucle de simulación, no el cómputo matricial.
- Memoria RAM: no disponible en la información proporcionada; por el tamaño de los entornos, previsiblemente por debajo de unos pocos GB.
- Opciones de despliegue: ejecución directa con Python (`rover_repro.py`); no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Artefacto | Tipo | Entornos | Semillas | Líneas base incluidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sohana08/rover-repro | Reproducción tabular simplificada | Maze 126 estados, Rooms 109 estados, 2 mapas aleatorios | 5 (principal), 3 (extra) | count, RND, APT-style kNN | no disponible | Hugging Face |
| github.com/marcopra/ROVER | Código oficial de los autores | No disponible en la información proporcionada | No disponible | No disponible | no disponible | GitHub |
| Paper ROVER (arXiv 2606.21271) | Publicación | Maze 108 estados (según la model card), Multiple Rooms | No indicado para la Fig. 3 | CIC, SMM, ICM-APT, RND | no disponible | arXiv |

## Limitaciones y advertencias

- La semilla 0 del Maze rinde por debajo del umbral por sí sola: 78,6 % tanto a 6k como a 10k, con meseta; la media de 5 semillas (95,7) es la que supera el criterio.
- Las líneas base están simplificadas y son más débiles que las del paper: CIC y SMM no se ejecutan, por lo que la "mejor línea base" es un agente count-based y no el CIC del artículo. En Maze el margen de 20 pp se logra contra un campo posiblemente más débil.
- Solo se cubren observaciones one-hot con características identidad: al ser los estados directamente contables, se omite el aprendizaje de representación con InfoNCE y la tarea es mucho más fácil que en las variantes con píxeles. Los resultados con píxeles no se reproducen y la verificación no dice nada sobre ellos.
- El ROVER tabular es una simplificación del método del paper (latentes InfoNCE, operador de transición kernel-ridge y descenso de espejo con sumidero); se reproduce la dirección del resultado, no la maquinaria completa.
- Los layouts son construidos a mano: Maze de 126 estados frente a los 108 del paper, y horizonte 300 frente al H≈128–150 del Maze original; el mapa exacto no está en la claim card.
- No hay licencia declarada en el repositorio, lo que impide determinar las condiciones de uso comercial o de redistribución.
- No hay pesos ni pipeline de inferencia: no es utilizable como modelo generativo ni como servicio.
- Riesgo de generalización indebida: el veredicto VERIFIED aplica únicamente al claim de cobertura en one-hot con líneas base simplificadas, no al conjunto de resultados del paper.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sohana08/rover-repro
- Script de reproducción: https://huggingface.co/Sohana08/rover-repro/blob/main/rover_repro.py
- Resultados extra en JSON: https://huggingface.co/Sohana08/rover-repro/blob/main/extra/extra_results.json
- Explicador interactivo (Space): https://huggingface.co/spaces/Sohana08/rover-explainer
- Paper ROVER (arXiv 2606.21271): https://arxiv.org/abs/2606.21271
- Código oficial de los autores: https://github.com/marcopra/ROVER
