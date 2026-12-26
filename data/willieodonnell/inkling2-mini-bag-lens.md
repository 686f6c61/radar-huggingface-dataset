# willieodonnell/inkling2-mini-bag-lens

## Resumen

`willieodonnell/inkling2-mini-bag-lens` es un conjunto de pesos auxiliares publicado por el usuario willieodonnell, no un modelo de lenguaje completo. En concreto, contiene los pesos de una "lente" de tipo bag-of-tokens para el modelo `thinkingmachines/Inkling-2-Mini`, presentada como entrada al Looped Lens Challenge.

La lente añade una corrección de bajo rango sobre la lente jacobiana J++ publicada por `neuronpedia/jacobian-lens` en diez visitas de capa concretas (12, 24, 34, 35, 36, 43, 44, 45, 46 y 47). La corrección se aplica en el espacio oculto, seguida de la normalización final y el unembedding del propio modelo.

Es relevante por su especialización: no busca generar texto, sino interpretar representaciones internas en el modelo de destino. Al ser un artefacto derivado de bajo rango, su tamaño de repositorio es de 0,0 GB y su utilidad depende de la disponibilidad del modelo base y de la lente jacobiana original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad de bajo rango sobre una lente jacobiana (no es un modelo de lenguaje autónomo) |
| Parametros totales | No disponible como modelo único; tensores descompuestos por visita: `P{visit}` [2304, rank], `Q{visit}` [rank, 2304] y `b{visit}` [2304] |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Tensores en `bfloat16` (no se indica explícitamente safetensors) |

## Arquitectura y entrenamiento

El artefacto implementa una corrección en el espacio oculto para cada una de las diez visitas de capa seleccionadas. La operación descrita es `state = J @ u + (u @ P) @ Q + b`, donde `u` es el estado de la visita normalizado a raíz cuadrada media unitaria y `J` corresponde a la lente jacobiana J++ publicada por Neuronpedia. A continuación se aplica la normalización final y el unembedding del modelo `thinkingmachines/Inkling-2-Mini`.

La dimensionalidad del espacio oculto es 2304, inferida de las dimensiones de los tensores `P` y `Q`. No se proporcionan datos sobre el proceso de entrenamiento de la lente, el dataset utilizado, el rango empleado, el número de tokens de entrenamiento ni detalles de ajuste fino o funciones objetivo. Tampoco se describe la arquitectura del modelo base `thinkingmachines/Inkling-2-Mini` en la información disponible.

## Capacidades

- Interpretabilidad de representaciones internas: permite proyectar estados ocultos de diez visitas de capa hacia el espacio de tokens.
- Aplicación de correcciones de bajo rango sobre la lente jacobiana J++.
- Integración con la normalización final y el unembedding del modelo `thinkingmachines/Inkling-2-Mini`.
- No proporciona generación de texto, razonamiento, código, matemáticas ni visión por sí misma.
- No se indica soporte de tool calling ni de funcionamiento como agente.
- No se indica soporte multilingüe.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Análisis de representaciones intermedias en `thinkingmachines/Inkling-2-Mini`: aplicar la lente en las visitas de capa 12, 24, 34, 35, 36, 43, 44, 45, 46 y 47 para estudiar cómo se codifican tokens en estados intermedios.
- Investigación en interpretabilidad mecanicista: comparar el logit lens base (J++) con la versión corregida por bag-of-tokens para medir mejoras en la precisión de las proyecciones.
- Detección de características activas: usar el descomposición de bajo rango `(u @ P) @ Q + b` para aislar componentes direccionales relevantes en cada visita.
- Reproducción de experimentos del Looped Lens Challenge: cargar los tensores y evaluar la lente sobre prompts controlados.
- Auditoría de comportamiento interno: examinar visitas concretas para identificar dónde se forman decisiones o conceptos antes de la capa final.
- Herramientas de visualización para desarrolladores: construir dashboards que muestren predicciones token a token en cada visita de capa para depuración de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no disponible; el tamaño del repositorio es de 0,0 GB y los tensores de bajo rango son ligeros, pero se requiere cargar el modelo base y la lente jacobiana J++ para su uso.
- GPU recomendadas: no disponible; depende del modelo base `thinkingmachines/Inkling-2-Mini` y de la lente `neuronpedia/jacobian-lens`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se indica soporte para vLLM, llama.cpp, Ollama ni TGI; el uso requiere cargar los tensores en un entorno de PyTorch compatible con `bfloat16`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Tipo | Dimensionalidad oculta | Visitas de capa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `willieodonnell/inkling2-mini-bag-lens` | Lente de interpretabilidad de bajo rango | 2304 | 10 visitas (12, 24, 34, 35, 36, 43, 44, 45, 46, 47) | MIT | Hugging Face |
| `neuronpedia/jacobian-lens` | Lente jacobiana J++ base | No disponible | No disponible | No disponible | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | 2304 (inferido) | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje funcional por sí solo: requiere el modelo base `thinkingmachines/Inkling-2-Mini` y la lente jacobiana `neuronpedia/jacobian-lens`.
- La utilidad y precisión de la corrección de bajo rango no están documentadas con métricas en la información disponible.
- No se especifica el rango de los tensores `P` y `Q`, por lo que no puede estimarse el número exacto de parámetros.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, ya que el artefacto no genera texto directamente.
- La licencia MIT permite uso comercial, pero el uso del modelo base y de la lente jacobiana está sujeto a sus propias licencias, no disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 26 de diciembre de 2026, por lo que no existe validación comunitaria conocida.
- La información disponible no confirma la precisión numérica de los tensores ni el procedimiento exacto para cargarlos.

## Enlaces

- Hugging Face: https://huggingface.co/willieodonnell/inkling2-mini-bag-lens
- Lente jacobiana J++: https://huggingface.co/neuronpedia/jacobian-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
