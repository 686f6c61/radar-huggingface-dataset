# rider-provider-777/loopedlens

## Resumen

Looped Lens weights es un repositorio de pesos auxiliares, no un modelo de lenguaje completo: contiene mapas de bajo rango entrenados para actuar como una "lente" sobre el modelo `thinkingmachines/Inkling-2-Mini`. Lo publica el usuario `rider-provider-777` bajo el nombre de equipo "Gandhis khans" como contribución al NDIF Looped Lens Challenge. La idea central es intervenir el estado oculto del modelo en cada visita a cada capa ("one edit per layer visit") mediante una edición afín definida por los tensores `<visit>.A`, `.B` y `.c`, de forma que los pesos entrenados no sustituyen al modelo base, sino que modulan su recorrido de cálculo antes de que ejecuten las capas posteriores.

El paquete incluye dos ficheros: `blend-v5.safetensors`, que corresponde a la edición definitiva utilizada por la entrada del reto, y `trial.safetensors`, un experimento temprano no empleado en la entrega. Dentro de `blend-v5` se distingue un bloque de ediciones de texto (aplicadas a las visitas por capa) y un mapa `image.A/B/c` que proyecta el embedding de un parche de imagen hasta la entrada del unembedding del modelo base, lo que permitiría una vía de interpretación o condicionamiento multimodal sobre un backbone de texto.

La relevancia de la pieza es acotada pero interesante para investigación: se trata de un ejemplo reproducible de interpretabilidad interventiva (lens) que combina ediciones de bajo rango por visita de capa con una sonda de imagen. El repositorio tiene un tamaño declarado de 0,0 GB, 0 descargas, 1 like, sin pipeline declarado y sin idiomas especificados en sus metadatos, por lo que muchas especificaciones de modelo convencionales no son aplicables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mapas de bajo rango (edición afín `A`, `B`, `c` por visita de capa) aplicados sobre el estado oculto de un modelo base externo (`thinkingmachines/Inkling-2-Mini`); no es una arquitectura de red independiente |
| Parámetros totales | No disponible (el repo declara tamaño 0,0 GB; no se publica el número de parámetros de los tensores) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se documenta) |
| Tipos de cuantización | No disponible (solo se distribuyen ficheros safetensors) |
| Idiomas soportados | No disponible en metadatos; el entrenamiento de texto usó preguntas propias y generadas por Inkling, con idioma no especificado |
| Licencia | MIT |
| Formato de pesos | safetensors (`blend-v5.safetensors`, `trial.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no define una red neuronal completa, sino un conjunto de mapas de bajo rango que se insertan sobre el cómputo del backbone. Concretamente, el fichero `blend-v5.safetensors` contiene una edición por cada visita a cada capa, parametrizada como `<visit>.A`, `<visit>.B` y `<visit>.c`, que se aplica al estado en ejecución antes de que se ejecuten las capas posteriores del modelo. Se trata de una transformación afín de baja dimensión, con la matriz de rango reducido `A`/`B` y el término aditivo `c`, típica de los enfoques de steering/interpretabilidad con bajo coste de parámetros. Además, el fichero incluye un bloque `image.A/B/c` que mapea el embedding de un parche de imagen hacia la entrada del unembedding, habilitando una lectura intervenida/virtual de información visual a través de la cabeza de salida del modelo de texto.

El entrenamiento se dividió en dos flujos. Las ediciones de texto se entrenaron con un conjunto de preguntas propio, muchas de ellas escritas o generadas por el propio Inkling. El mapa de imagen se entrenó con etiquetas de Visual Genome (CC BY 4.0) y Open Images V7 (anotaciones CC BY 4.0), junto con dibujos propios del equipo. No se documentan números de tokens, hiperparámetros, pasos de entrenamiento, ni si hubo etapas de RLHF/DPO, por lo que no se puede estimar el presupuesto de cómputo. El fichero `trial.safetensors` se conserva como prueba temprana y no forma parte de la entrada final.

## Capacidades

- Edición de estado oculto por visita de capa sobre `thinkingmachines/Inkling-2-Mini`, aplicable en intervenciones de interpretabilidad (por ejemplo, modificar la trayectoria de cálculo antes de que continúen las capas posteriores).
- Sonda visual: el bloque `image.A/B/c` proyecta embeddings de parches de imagen a la entrada del unembedding, permitiendo estudiar cómo se traducen representaciones visuales a decisiones del modelo de texto.
- Uso como lente: en el contexto del NDIF Looped Lens Challenge, el artefacto sirve para exponer o leer representaciones internas del modelo base mediante la transformación aprendida.
- No incluye generación de texto propia, razonamiento autónomo, matemáticas, codificación, tool calling, function calling, agentes, capacidades multilingües ni modos de pensamiento: todas esas capacidades dependerían del backbone y no están documentadas aquí.
- No se documentan etiquetas think ni funciones de decodificación especulativa.

## Casos de uso

- Investigación en interpretabilidad interventiva: aplicar las ediciones `<visit>.A/B/c` durante un forward pass de Inkling-2-Mini para observar cómo cambia la predicción al perturbar el estado en puntos específicos por capa, y comparar trayectorias de cálculo entre prompts.
- Reproducción de entradas del NDIF Looped Lens Challenge: cargar `blend-v5.safetensors` como lente de texto para reproducir el resultado de la entrega del equipo "Gandhis khans" y validar sus ediciones frente a otras entradas del reto.
- Análisis multimodal sobre backbone de texto: usar `image.A/B/c` para convertir embeddings de parches de imagen a la entrada del unembedding y estudiar qué vocabulario o token final se activa con cada parche, útil en experimentos de grounding visual.
- Auditoría de sesgos y representaciones: inspeccionar cómo ediciones de bajo rango en cada visita permiten "activar" o "suavizar" direcciones concretas del espacio latente del modelo, para estudiar sensibilidad a estereotipos o a conceptos concretos.
- Docencia y formación en mecanística: como ejemplo didáctico de edición de bajo rango por visita de capa, con ficheros safetensors ligeros y licencia MIT que permiten redistribuir y modificar sin trabar la práctica.
- Comparación de métodos de steering: usar `blend-v5.safetensors` como línea base frente a otros enfoques (activation patching, steering vectors) sobre el mismo backbone, comparando la magnitud de los cambios en la salida.
- Prototipos de condicionamiento visual indirecto: experimentar con la proyección de parches a la entrada del unembedding para construir clasificadores ligeros o sondas de atributos sobre Visual Genome y Open Images V7 sin tocar el backbone preentrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta métricas (accuracy, F1, perplexity, MMLU, HumanEval, GSM8K ni similares) ni comparaciones cuantitativas con otras entradas del NDIF Looped Lens Challenge. Tampoco se ofrece información de latencia, throughput, número de parámetros entrenables ni curva de entrenamiento que permita estimar el coste de las ediciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; la inferencia requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` más los tensores safetensors de la lente, cuyo peso en disco no se detalla (el repo declara 0,0 GB).
- GPU recomendadas: no disponible. La ejecución dependerá del backbone elegido; con un modelo "Mini" cabría esperar tarjetas de gama media (e.g., RTX 3060/4070/4090, A10G, L4), pero no se confirma.
- Compatibilidad con GPU consumer: no confirmada en la documentación; al depender del backbone, la viabilidad depende del tamaño del mismo.
- Opciones de despliegue: los pesos están en formato safetensors, compatible con `transformers`/`safetensors`; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI, y el artefacto no está pensado para inferencia directa.
- Latencia y throughput: no disponibles; no se han reportado mediciones de tiempo por token ni de coste computacional añadido por las ediciones de bajo rango.

## Comparativa con modelos similares

| Artefacto | Naturaleza | Licencia | Contexto | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|
| `rider-provider-777/loopedlens` (`blend-v5.safetensors`) | Ediciones de bajo rango por visita de capa para Inkling-2-Mini, con sonda de imagen | MIT | No disponible | No documentado | Público en HF, 0 descargas, 1 like |
| `trial.safetensors` (mismo repo) | Prueba temprana de las ediciones, no usada por la entrada | MIT | No disponible | No documentado | Público en HF, mismos metadatos |
| Modelo base `thinkingmachines/Inkling-2-Mini` | Backbone de lenguaje completo (no es un modelo comparable de igual naturaleza) | No disponible en esta ficha | No disponible | No documentado aquí | Referenciado por el repo |
| Otras entradas del NDIF Looped Lens Challenge | Lentes de bajo rango equivalentes | No disponible | No disponible | No documentado en esta ficha | No disponible |

La comparativa estricta con "modelos similares" del mismo tipo no está disponible: el artefacto no es un modelo de lenguaje, sino una capa de intervención sobre uno, por lo que las magnitudes habituales (parámetros, contexto, MMLU, HumanEval) no son directamente comparables.

## Limitaciones y advertencias

- No es un modelo autónomo: sin `thinkingmachines/Inkling-2-Mini` cargado, los pesos no permiten inferencia ni generación de texto.
- La model card no documenta el número de parámetros, el tamaño en MB ni los hiperparámetros, por lo que no se puede estimar la huella en VRAM ni el coste de aplicación de las ediciones.
- El formato de los mapas (`A`, `B`, `c`) implica una implementación específica de las visitas por capa en el backbone; cualquier cambio de versión de Inkling-2-Mini o del runner de NDIF podría invalidar las ediciones.
- El flujo de texto se entrenó con preguntas propias y generadas por el propio modelo base, lo que puede introducir sesgo de recencia y un dominio estrecho; no se especifica idioma ni cobertura temática.
- El mapa de imagen se entrenó con etiquetas de Visual Genome (CC BY 4.0) y Open Images V7 (anotaciones CC BY 4.0) más dibujos propios: cualquier uso derivado debe respetar las condiciones de atribución de esos datasets, aunque el fichero de pesos tenga licencia MIT.
- `trial.safetensors` no debe usarse en producción ni para reproducir la entrada final del reto; solo `blend-v5.safetensors` corresponde a la versión entregada.
- No hay benchmarks ni evaluación de calidad, de modo que no se puede afirmar rendimiento ni fiabilidad en tareas concretas.
- La model card no documenta usos prohibidos ni restricciones adicionales más allá de la licencia MIT del repositorio; ante un uso comercial conviene revisar también los términos del modelo base Inkling-2-Mini y de los datasets citados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rider-provider-777/loopedlens
- Modelo base referenciado: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ficheros directos: https://huggingface.co/rider-provider-777/loopedlens/blob/main/blend-v5.safetensors y https://huggingface.co/rider-provider-777/loopedlens/blob/main/trial.safetensors
- NDIF (National Deep Inference Fabric) Looped Lens Challenge: https://ndif.us/
- Visual Genome: https://visualgenome.org/
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
