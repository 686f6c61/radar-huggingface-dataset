# ONYULTEA/YURIS-ZS

## Resumen

YURIS-ZS es una receta de inferencia zero-shot publicada por ONYULTEA que produce decisiones estructuradas a partir de modelos open-weight sin entrenar ni modificar ninguno de ellos. No es un checkpoint: el repositorio no contiene pesos, sino la descripcion del procedimiento, las predicciones y la configuracion de evaluacion. El sistema responde tres tipos de decision —`choice` (elegir una opcion con distribucion de probabilidad completa), `noul` (si/no con probabilidad) y `score` (escala graduada con distribucion)— con el formato de una peticion System One.

La receta combina dos modelos: chinhnc/Quyet-1.0-Large (31B, GGUF IQ4_XS) y mukaddamzaid/amos-1-medium (9B, bf16). Cada decision se puntua como la media aritmetica de dos vectores de log-probabilidad leidos en el marcador de respuesta, sin generacion de texto. Sobre el split `test` del dataset LocalLLaMA/typed-decisions (400 casos, 2.000 decisiones) obtiene una precision de 0,8155, por encima de los dos componentes por separado (0,7955 y 0,7570). Es relevante como ejemplo de ensemble zero-shot con probabilidades calibradas y como referencia metodologica para evaluar decisiones estructuradas con modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: receta de ensemble sobre dos modelos open-weight (31B y 9B) |
| Parametros totales | No aplica como modelo unico; componentes de 31B y 9B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Componente 31B en GGUF IQ4_XS; componente 9B en bf16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica: el repositorio no contiene pesos; los componentes se usan tal como se publican |

## Arquitectura y entrenamiento

YURIS-ZS no entrena ni ajusta ningun modelo. El procedimiento consta de cuatro pasos: (1) dos lecturas, una por componente, mediante la log-probabilidad del marcador de respuesta en una unica pasada por pregunta, sin generacion; para preguntas `choice`, el componente de 31B responde una vez por cada reordenacion ciclica de las opciones (hasta cuatro) y las probabilidades se rotan de vuelta y se promedian; (2) fusion de igual peso, promediando los dos vectores de log-probabilidad sin correccion de prior, sin eliminacion de media de grupo y sin compuerta; (3) regla de decision consciente de empates, que intercambia las dos probabilidades superiores cuando su diferencia en log es inferior a 0,05 nats y la segunda es la opcion anterior; (4) temperatura de salida constante de 1,333 multiplicada por el numero de componentes, que no altera la respuesta.

El unico hiperparametro ajustado sobre datos es el margen de desempate (0,05 nats), seleccionado sobre el split `train` (1.200 casos, 6.000 decisiones) con la regla de referencia a partir de una rejilla fijada de antemano. No hay pesos de fusion ajustados. El autor declara que esta variante se encontro con un diagnostico que uso etiquetas de `test` y que es la mejor de las candidatas listadas en `CANDIDATES.md` por precision en `test`, por lo que los ultimos digitos deben leerse con cautela de seleccion. El calculo total del split requirio unos 40 minutos de GPU en una RTX 3090 (24 GB): unos 30 minutos para el componente de 31B incluyendo las rotaciones de opciones y unos 5 minutos para el de 9B.

## Capacidades

- Clasificacion zero-shot con tres tipos de decision: `choice`, `noul` y `score`.
- Salida de distribuciones de probabilidad calibradas (se reportan Brier y ECE).
- Ensemble de dos modelos open-weight sin ajuste de pesos de fusion.
- Rotacion de opciones para reducir sesgo de posicion en preguntas `choice`.
- Regla de desempate consciente de empates en etiquetas derivadas de votos de profesores.
- Idiomas: ingles y coreano.
- No incluye generacion de texto libre, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Clasificacion de documentos en categorias predefinidas: el sistema devuelve una distribucion completa sobre las opciones, lo que permite umbralar por confianza y derivar a revision humana los casos con entropia alta.
- Moderacion de contenido con decision binaria (`noul`): la probabilidad asociada permite fijar un umbral operativo ajustable sin reentrenar el modelo.
- Enrutamiento de tickets de soporte: la decision `choice` selecciona la cola o el equipo destinatario y la distribucion sirve para detectar casos ambiguos.
- Evaluacion de calidad en escala graduada (`score`): util para puntuar respuestas o productos con una distribucion sobre los niveles y no solo una etiqueta.
- Anotacion asistida en conjuntos de datos: las probabilidades calibradas permiten priorizar ejemplos para revision y estimar el acuerdo con anotadores humanos.
- Investigacion en calibracion y ensembles zero-shot: la receta, la configuracion y las predicciones publicadas sirven como referencia reproducible para comparar metodos de fusion de log-probabilidades.
- Filtrado previo en pipelines de datos en ingles y coreano: descartar o priorizar muestras antes de etapas mas costosas de procesamiento.

## Benchmarks y rendimiento

Resultados sobre LocalLLaMA/typed-decisions, split `test` (400 casos, 2.000 decisiones), autoevaluados con una reimplementacion de la regla de referencia del benchmark (argmax del primer maximo, ECE con 10 bins de igual anchura):

| Metrica | YURIS-ZS | Componente 31B | Componente 9B |
|---|---|---|---|
| Precision | 0,8155 (1.631/2.000) | 0,7955 | 0,7570 |
| KL respecto a gold | 0,1249 | No disponible | No disponible |
| Brier | 0,0605 | No disponible | No disponible |
| ECE (10 bins) | 0,1148 | No disponible | No disponible |

Desglose por tipo de decision:

| Tipo | Precision |
|---|---|
| `choice` | 0,7933 (476/600) |
| `noul` | 0,8783 (527/600) |
| `score` | 0,7850 (628/800) |

Todas las decisiones fueron respondidas, sin errores. Una version anterior de la receta obtuvo 0,7970 y fue enviada a rescore de los mantenedores el 2026-12-06 (discusion #93 del dataset); las predicciones actualizadas se enviaron a la misma discusion.

## Requisitos de hardware

- VRAM estimada: el componente de 31B en GGUF IQ4_XS requiere aproximadamente 17-19 GB; el componente de 9B en bf16 requiere aproximadamente 18 GB. Ejecutados secuencialmente, el pico es el del componente mayor.
- GPU recomendadas: RTX 3090 (24 GB) es la configuracion usada por el autor; tambien cabe en RTX 4090 (24 GB), A6000 (48 GB), A100 (40/80 GB) y H100.
- GPU de consumo: si, en tarjetas de 24 GB o mas; en tarjetas de 16 GB habria que cuantizar el componente de 9B o reducir el de 31B a una cuantizacion menor.
- Opciones de despliegue: llama.cpp u Ollama para el componente GGUF; vLLM o TGI para el componente bf16. La receta requiere acceso a log-probabilidades del marcador de respuesta, por lo que el servidor debe exponer logprobs.
- Latencia y throughput: no disponible por peticion. Como referencia, el split completo (400 casos, 2.000 decisiones) tardo unos 40 minutos en una RTX 3090 en modo batch offline, incluyendo hasta cuatro pasadas del componente de 31B por pregunta `choice`.

## Comparativa con modelos similares

No disponible. YURIS-ZS no es un modelo con checkpoint propio, sino una receta de ensemble sobre dos modelos concretos; no se han publicado en la informacion disponible comparativas con otras recetas zero-shot ni con modelos de clasificacion zero-shot de referencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo ni prompts: solo la descripcion del procedimiento, las predicciones y la configuracion. La receta no es directamente reproducible sin reimplementar el pipeline.
- El margen de desempate (0,05 nats) se ajusto sobre `train`, pero la variante publicada se selecciono usando etiquetas de `test` entre varias candidatas, por lo que la precision reportada puede estar optimistamente sesgada.
- La evaluacion es autoevaluada con una reimplementacion de la regla del benchmark; el rescore de los mantenedores estaba pendiente en el momento de la publicacion.
- El ECE de 0,1148 indica calibracion imperfecta: las probabilidades no deben usarse como confianza exacta sin recalibracion posterior.
- Cobertura linguistica limitada a ingles y coreano.
- Depende de la disponibilidad y de las condiciones de uso de dos modelos de terceros (chinhnc/Quyet-1.0-Large y mukaddamzaid/amos-1-medium), ambos Apache-2.0 segun el autor; la relacion de cada componente con el benchmark es la que declaren sus autores.
- No apto para generacion de texto, razonamiento multi-paso, tool calling ni tareas de agente.
- El rendimiento por tipo de decision es desigual: `noul` (0,8783) supera claramente a `choice` (0,7933) y `score` (0,7850).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ONYULTEA/YURIS-ZS
- Dataset de resultados publicos: https://huggingface.co/datasets/ONYULTEA/yuris-zs-typed-decisions
- Dataset de evaluacion: LocalLLaMA/typed-decisions (discusion #93 para el rescore)
- Sitio del autor: https://onyultea.kr
- Componente 31B: chinhnc/Quyet-1.0-Large
- Componente 9B: mukaddamzaid/amos-1-medium
