# rockerritesh/inkling-tuned-lens

## Resumen

Inkling-tuned-lens es un conjunto de lentes afinadas (tuned lenses) entrenadas para el modelo `thinkingmachines/Inkling-2-Mini`, publicado por el usuario rockerritesh en Hugging Face. No se trata de un modelo generativo, sino de un artefacto de interpretabilidad: una herramienta que permite leer las representaciones internas de un transformer en distintas capas y proyectarlas al espacio del vocabulario, de forma que se pueda examinar qué "piensa" el modelo en cada punto de su cómputo. Sigue el método de Belrose et al. (2023) y se enmarca en el Looped Lens Challenge organizado por NDIF.

El artefacto contiene únicamente las visitas `[11, 14, 16, 17, 32, 44]` de un modelo con arquitectura MoE (mezcla de expertos), en el orden de fila indicado en la metadata. Cada visita aplica una transformación afín de rango 256 sobre la entrada del bloque MoE (`post_attention_layernorm.input`) y proyecta el resultado a través de la normalización final y el unembedding del propio modelo. El repositorio tiene un tamaño de 0,0 GB, sin descargas ni likes registrados, y se distribuye bajo licencia MIT.

Su relevancia es acotada y específica: sirve a investigadores que trabajan en interpretabilidad mecanicista y quieren inspeccionar las capas intermedias de Inkling-2-Mini sin reentrenar lentes desde cero. No es un modelo para generar texto ni para desplegar en producción, y su utilidad depende enteramente de disponer del modelo base al que está asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes afinadas (tuned lens, Belrose et al. 2023) sobre un transformer MoE; transformación afín de rango 256 por visita |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio ocupa 0,0 GB; no se especifica el formato de los ficheros) |

## Arquitectura y entrenamiento

Cada visita *v* del artefacto define una aplicación `z = x + (x V_v) U_vᵀ + b_v` de rango 256, donde `x` es la activación en la entrada del bloque MoE (`post_attention_layernorm.input`) de esa visita. La salida de la transformación pasa por la normalización final y el unembedding del propio modelo Inkling-2-Mini, de modo que la lente produce una distribución sobre el vocabulario comparable a la del modelo completo. Se incluyen solo las visitas `[11, 14, 16, 17, 32, 44]`, que son las que lee la entrada del reto, en ese orden de fila.

El entrenamiento de las lentes buscó igualar la distribución de siguiente token del propio modelo sobre texto web y transcripciones de chat que emplean respuestas generadas por el modelo. Se omitieron las posiciones cuyo siguiente token es un token de control y no se usaron preguntas del reto durante el entrenamiento. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Proyección de activaciones internas de Inkling-2-Mini al espacio del vocabulario en las visitas 11, 14, 16, 17, 32 y 44.
- Lectura de la distribución de siguiente token estimada en capas intermedias, útil para analizar la evolución de la predicción a lo largo del cómputo.
- Aplicable a la entrada del bloque MoE del modelo base, con transformación de rango 256 por visita.
- No genera texto de forma autónoma: requiere el modelo base y su unembedding para producir distribuciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso por sí mismo.
- Sin capacidades multilingües declaradas ni capacidades de visión o audio.
- No dispone de modo de razonamiento (thinking mode) propio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: inspeccionar cómo se forma la predicción de siguiente token en las capas 11 a 44 de Inkling-2-Mini, comparando la distribución de la lente con la del modelo completo en cada visita.
- Análisis de circuitos internos: localizar en qué visitas se "decide" un token concreto y estudiar la contribución de la ruta MoE a esa decisión mediante la proyección de la lente.
- Diagnóstico de fallos de predicción: detectar si una respuesta incorrecta del modelo ya estaba latente en capas intermedias, comparando la distribución de la lente con la salida final.
- Evaluación de la dinámica de capas en arquitecturas MoE: usar las seis visitas disponibles para trazar la curva de convergencia de la predicción a lo largo de la profundidad del modelo.
- Reproducción de experimentos del Looped Lens Challenge de NDIF: reutilizar las lentes publicadas como referencia o línea base en comparaciones con lentes propias.
- Docencia y divulgación sobre interpretabilidad: ilustrar con un caso real cómo funciona un tuned lens y qué información revela sobre las representaciones internas de un transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, no del artefacto de lentes.
- GPU recomendadas: no disponible; el artefacto en sí es de tamaño mínimo (0,0 GB), pero su uso requiere cargar el modelo base.
- Ajuste en GPU de consumo: no disponible; condicionado por el modelo base.
- Opciones de despliegue: no se documentan herramientas específicas (vLLM, llama.cpp, Ollama, TGI); el artefacto se usa mediante código de interpretabilidad que aplique las transformaciones afines descritas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rockerritesh/inkling-tuned-lens | Tuned lens (interpretabilidad) | no disponible | no disponible | MIT | Hugging Face |
| Lentes del método Belrose et al. 2023 | Tuned lens (interpretabilidad) | no disponible | no disponible | no disponible | Referencia metodológica |
| Otras entradas del Looped Lens Challenge | Tuned lens (interpretabilidad) | no disponible | no disponible | no disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para producir texto, código ni respuestas; solo proyecta activaciones internas.
- Depende del modelo base `thinkingmachines/Inkling-2-Mini`; sin él, las lentes no tienen utilidad práctica.
- Solo cubre seis visitas concretas (`[11, 14, 16, 17, 32, 44]`); no permite inspeccionar otras capas del modelo.
- Entrenadas sobre texto web y transcripciones de chat; pueden no generalizar a dominios muy distintos ni a idiomas no representados en esos datos.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones del modelo base al que se aplican las lentes.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia pública de que las lentes funcionen correctamente más allá de lo declarado por el autor.
- El tamaño del repositorio (0,0 GB) y la ausencia de formato de pesos declarado impiden verificar el contenido real de los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/rockerritesh/inkling-tuned-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Método de referencia (Belrose et al. 2023): no disponible en la información proporcionada
- Looped Lens Challenge (NDIF): no disponible en la información proporcionada
