# victoria-lpt/other-universes-flow

## Resumen

Other Universes Flow es un modelo generativo de muy pequeno tamano (287.237 parametros) desarrollado por el usuario victoria-lpt que resuelve un problema de diseno inverso sobre un simulador de fisica simplificado: dado un conjunto de deseos sobre las propiedades de un universo (por ejemplo, que exista vida basada en carbono o criaturas gigantes), sugiere cinco constantes fundamentales de la naturaleza que produciran dicho universo. El modelo actua como el inverso de un simulador determinista escrito en JavaScript, de modo que el usuario puede plantear objetivos y obtener candidatos de constantes que luego se validan con el propio simulador.

Tecnicamente emplea conditional flow matching con classifier-free guidance (escala 1,5) sobre una red residual de cuatro capas de 256 unidades, con pesos de 16 bits y un total de 0,6 MB. La entrada es un punto ruidoso, el tiempo de integracion y 14 deseos binarios; la salida es la direccion de movimiento que, integrada con 14 pasos de Heun, produce los valores de las cinco constantes (gravedad, electromagnetismo, fuerza fuerte, masa del electron y energia oscura) expresados como multiplos de su valor en nuestro universo.

Es relevante como demostracion de inferencia basada en simulacion y diseno inverso con modelos generativos extremadamente compactos: el modelo completo cabe en una fraccion de megabyte, se entrena en unos diez minutos en CPU y, segun la model card, supera ampliamente a un optimizador evolutivo y a busqueda aleatoria en la tarea de alcanzar objetivos no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual (residual network) de 4 capas de 256 unidades, integrada en un esquema de conditional flow matching |
| Parametros totales | 287.237 (0,6 MB en pesos de 16 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es un vector de punto ruidoso, tiempo y 14 deseos binarios) |
| Tipos de cuantizacion | Pesos en 16 bits; no se documentan otros formatos de cuantizacion |
| Idiomas soportados | No disponible (no es un modelo linguistico; las etiquetas de deseo estan en ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo implementa conditional flow matching, tecnicamente emparentado con las flow matching probabilisticas, con guiado por classifier-free guidance de escala 1,5. La red es un residual network de cuatro capas de 256 unidades con 287.237 parametros en total y pesos de 16 bits. Recibe como entrada un punto ruidoso del espacio de constantes, el tiempo de integracion y un vector de 14 deseos binarios (correspondientes a etiquetas como `carbon`, `giants`, `cold`, `hot`, `stone`, `twin`, `pure`, `small`, `long`, `lonely`, `unnamed`, `collapse`, `few` y `tiny`). Su salida es la direccion de movimiento en el espacio de constantes; la integracion con 14 pasos del integrador de Heun produce los cinco valores finales de las constantes.

El entrenamiento se realizo sobre 980.000 universos generados por el simulador, con un remuestreo que sobrerrepresenta los tipos raros de universo. Se entrenaron 16.000 pasos con lotes de 2.048 y optimizador AdamW, lo que supone aproximadamente diez minutos en CPU. La model card no detalla la composicion exacta del dataset ni si hubo fases adicionales de ajuste (RLHF/DPO no aplican en este dominio). El simulador emplea versiones simplificadas de formulas publicadas, principalmente de Adams (2019), y solo cinco constantes son modificables.

## Capacidades

- Generacion de candidatos de constantes fisicas para un universo dado un conjunto de deseos sobre sus propiedades (vida, tamano de criaturas, longevidad de las estrellas, numero de elementos, etc.).
- Manejo de combinaciones de deseos, incluidas combinaciones contradictorias (como `cold` y `hot`), que el modelo puede sugerir aunque el resultado deba validarse.
- Inferencia condicional con 14 deseos binarios como vector de condicionamiento y guiado por classifier-free guidance.
- Sugerencia de lotes de N candidatos mediante semilla reproducible (`suggest(model, [...], n=8, seed=0)`).
- Conversion de los valores internos a constantes fisicas legibles (`to_constants`), expresadas como multiples del valor en nuestro universo.
- Capacidad de completar universos parcialmente fijados (entre una y cuatro constantes fijadas de antemano), aunque esta parte solo esta disponible en la demo web y no en `flow.py`.
- No dispone de capacidades linguisticas, de vision, de tool calling ni de razonamiento multi-paso; la interfaz es puramente numerica.

## Casos de uso

- Demostracion educativa de diseno inverso en fisica: el modelo permite plantear deseos como `carbon` y `giants` y obtener cinco constantes candidatas que el simulador valida, lo que ilustra el concepto de inferencia basada en simulacion en un aula o en una charla.
- Exploracion de espacio de parametros cosmologicos: en lugar de barrido aleatorio sobre cinco dimensiones, el modelo propone directamente candidatos plausibles para combinaciones de propiedades, reduciendo el numero de ejecuciones del simulador necesarias.
- Generacion de conjuntos de validacion para simuladores: los candidatos del modelo pueden usarse como semillas para pruebas de sensibilidad o para localizar regiones del espacio de parametros donde el simulador produce universos interesantes.
- Prototipado rapido de interfaces interactivas: la demo en Hugging Face Spaces muestra como integrar el modelo con controles tipo slider y con un simulador JavaScript, y puede reutilizarse como base para otros proyectos de diseno inverso.
- Investigacion en metodos generativos compactos: con 287.237 parametros y entrenamiento en CPU, sirve como caso de estudio de lo que un modelo generativo minimo puede resolver cuando el objetivo esta bien delimitado por un simulador determinista.
- Evaluacion de metodos de busqueda: sus resultados frente a optimizador evolutivo y busqueda aleatoria (39,6 frente a 12,6 y 10,9 objetivos no vistos alcanzados de 40) lo convierten en una referencia util para comparar estrategias de optimizacion en problemas de diseno inverso.
- Composicion de escenarios parcialmente fijados: con una a cuatro constantes predefinidas, el modelo completa las restantes; util para explorar familias de universos manteniendo fijas condiciones de contorno de interes.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo frente a un optimizador evolutivo y a busqueda aleatoria, con 256 ejecuciones del simulador por tarea. Las puntuaciones del modelo son medias de 5 ejecuciones y las de los otros metodos, de 20.

| Metodo | Objetivos no vistos alcanzados (de 40) | Universos parcialmente fijados completados | Intentos medianos hasta completar |
|---|---|---|---|
| Este modelo | 39,6 | 99,9% | 3 |
| Optimizador evolutivo | 12,6 | 92,2% | 31 |
| Busqueda aleatoria | 10,9 | 92,0% | 30 |

Segun la model card, el 49% de las sugerencias del modelo para combinaciones de deseos no vistas encaja con el simulador, y el 83% para deseos individuales. Los objetivos no vistos son 40 combinaciones de deseos excluidas del entrenamiento. Los universos parcialmente fijados son 100 casos con una a cuatro constantes fijadas, con 20 ejecuciones cada uno.

## Requisitos de hardware

- Inferencia en CPU sin problema: el modelo ocupa 0,6 MB en pesos de 16 bits y tiene 287.237 parametros; la integracion con 14 pasos de Heun es trivial computacionalmente.
- Entrenamiento completo en CPU en unos diez minutos (16.000 pasos con lotes de 2.048 y AdamW), segun la model card.
- VRAM necesaria para inferencia: inferior a 1 GB en cualquier GPU, en la practica despreciable. No se publican cifras de latencia ni de throughput.
- Cabe en cualquier GPU de consumo, desde tarjetas integradas hasta RTX 4090; tambien en Raspberry Pi o en un portatil sin GPU dedicada.
- No requiere despliegue con vLLM, llama.cpp, Ollama ni TGI: la carga se hace con `torch` y `safetensors` mediante el script `flow.py`, o con la demo web en Hugging Face Spaces.
- El simulador de validacion es JavaScript (`universe.js` y `wishes.js` de la demo) y se ejecuta en el navegador; la demo web no requiere GPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros modelos generativos de diseno inverso para constantes fisicas. La propia model card compara el modelo con metodos de busqueda no generativos, que se recogen a continuacion como referencia de rendimiento.

| Modelo o metodo | Parametros | Contexto | Objetivos no vistos alcanzados (de 40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Other Universes Flow | 287.237 | No aplica (vector de 14 deseos) | 39,6 | No disponible | Hugging Face (descargas: 0; likes: 0) |
| Optimizador evolutivo | No aplica | No aplica | 12,6 | No disponible | No disponible |
| Busqueda aleatoria | No aplica | No aplica | 10,9 | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo aprende un simulador, no cosmologia real: el simulador usa versiones simplificadas de formulas publicadas (principalmente Adams, 2019) y solo permite variar cinco constantes.
- "Vida" significa que se dan las condiciones para que exista, no que su existencia sea segura; las sugerencias deben validarse con el simulador.
- Segun la model card, aproximadamente la mitad de las sugerencias para combinaciones de deseos no vistas son correctas, y algunas combinaciones de deseos son contradictorias entre si (por ejemplo `cold` y `hot`).
- El modelo no cubre las constantes fijadas parcialmente en el script `flow.py`; esa funcionalidad solo esta implementada en la demo web.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el repo ocupa 0,0 GB en metadatos del Hub; el proyecto es muy reciente (creado y actualizado el 2026-12-25) y no ha sido validado por una comunidad amplia.
- No se documentan sesgos ni riesgos de alucinacion en el sentido linguistico habitual, ya que el modelo no genera texto; el riesgo principal es producir combinaciones de constantes que no cumplen los deseos solicitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/victoria-lpt/other-universes-flow
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/victoria-lpt/other-universes
- Simulador JavaScript de la demo: https://huggingface.co/spaces/victoria-lpt/other-universes/blob/main/universe.js
- Comprobador de deseos de la demo: https://huggingface.co/spaces/victoria-lpt/other-universes/blob/main/wishes.js
- Paper de conditional flow matching: https://arxiv.org/abs/2210.02747
- Paper de classifier-free guidance: https://arxiv.org/abs/2207.12598
- Paper de Adams (2019) sobre constantes fisicas: https://arxiv.org/abs/1902.03928
