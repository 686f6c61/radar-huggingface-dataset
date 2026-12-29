# willieodonnell/inkling2-mini-bag-lens

## Resumen
`inkling2-mini-bag-lens` es un conjunto de pesos auxiliares (no un modelo generativo completo) desarrollado por willieodonnell para su presentacion al Looped Lens Challenge. Su objetivo es actuar como una lente de interpretabilidad sobre el modelo `thinkingmachines/Inkling-2-Mini`, permitiendo leer y editar el estado oculto en diez visitas concretas de capa (12, 24, 34, 35, 36, 43, 44, 45, 46 y 47). El repositorio ocupa 0,3 GB y se publica bajo licencia MIT.

Tecnicamente contiene dos componentes principales: una lente bag-of-tokens definida como una correccion de bajo rango en el espacio oculto de dimension 2304 que se suma a la lente jacobiana J++ publicada (`neuronpedia/jacobian-lens`) y aplicada tras la norma final y el unembedding del modelo; y una lente coda (rank 256, en float32) que edita el estado recibido por una visita en una posicion concreta antes de que el modelo ejecute sus capas restantes congeladas. Es relevante ahora porque documenta una metodologia reproducible de interpretabilidad mecanicista sobre modelos de tipo looped/latent reasoning, con datos de entrenamiento trazables y un tensor auxiliar `canon` para normalizar tokens de lectura.

La informacion disponible no detalla arquitectura base del modelo subyacente, parametros totales, ventana de contexto ni benchmarks, por lo que esas filas se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad (correccion de bajo rango + lente coda) sobre el modelo subyacente `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (los tensores publicados son `P{visit}` [2304, rank], `Q{visit}` [rank, 2304] y `b{visit}` [2304]; la coda usa rank 256) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores en bfloat16 y float32; no se publican cuantizaciones GGUF/int8) |
| Idiomas soportados | No disponibles (el dataset de entrenamiento incluye preguntas multilingues, sin lista publicada) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`bag_lens.safetensors`, `coda_lens.safetensors`, `read_tokens.safetensors`) |

## Arquitectura y entrenamiento
La lente bag-of-tokens aplica, para cada visita de capa, la transformacion `state = J @ u + (u @ P) @ Q + b`, donde `u` es el estado normalizado a raiz media cuadratica 1, `J` es la lente jacobiana J++ preexistente y `(P, Q, b)` es la correccion de bajo rango entrenada. Sobre ese estado se aplican la norma final y el unembedding del propio modelo. La lente coda, por su parte, edita el estado de una posicion con la formula `u = h / rms(h); h' = h + rms(h) * ((u @ P) @ Q + b)` y despues deja correr las capas restantes del modelo congeladas (visitas 42 a 47 mas el mix final, norm y unembedding). La coda cubre las visitas 24, 34, 36 y 40 a 47 con rango 256. Incluye tambien un tensor `canon` [vocabulario] en int32 que mapea cada id de token a su palabra (ignorando mayusculas y espacios adyacentes) o a -1 si es control o puntuacion.

El entrenamiento se realizo sobre prompts propios construidos a partir de fuentes publicas: CounterFact, LRE relations, ParaRel, TwoHopFact y Wikidata, mas preguntas aritmeticas y de calendario generadas por script, en formato chat del modelo y como texto plano. La coda se ajusto ademas con activaciones y preguntas publicadas en Hugging Face Hub por `garipovroma`, algunas adaptadas de WorkspaceBench (cuyo test split quedo fuera). El fichero vigente desde el 29 de diciembre de 2026 fue ajustado sin la comprobacion de respuesta correcta del modelo, sin prompts que envuelven oraciones inacabadas en un mensaje de chat, con una edicion sin termino constante y usando la verosimilitud del token de respuesta unicamente; no se uso el conjunto adaptado de WorkspaceBench para Inkling 2 Mini.

## Capacidades
- Lectura interpretativa del estado oculto en diez visitas de capa concretas (12, 24, 34, 35, 36, 43, 44, 45, 46, 47) del modelo `Inkling-2-Mini`.
- Correccion de bajo rango en el espacio oculto de dimension 2304, combinada con la lente jacobiana J++.
- Edicion controlada de estados internos mediante la lente coda (rango 256) antes de ejecutar las capas posteriores.
- Tensores auxiliares para normalizar readouts: `canon` [vocabulario] en int32.
- Tensor `content_text` [2304] con el embedding del token `<|content_text|>` (mencionado en la model card como no usado actualmente por la captura vigente).
- No es un modelo de generacion autonomo: no tiene pipeline, chat template propio ni pesos base; requiere el modelo `thinkingmachines/Inkling-2-Mini` para ejecutarse.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Interpretabilidad mecanicista de capas concretas: cargar `bag_lens.safetensors` junto con `neuronpedia/jacobian-lens` y el modelo Inkling 2 Mini para inspeccionar que tokens de vocabulario son promovidos por el estado en cada visita, util para analisis de representaciones en modelos looped.
- Edicion de respuestas en posiciones intermedias: usar `coda_lens.safetensors` para modificar el estado que recibe una visita y observar como cambian las capas restantes congeladas, como experimento controlado de causalidad interna.
- Evaluacion de alucinaciones factuales: entrenada sobre CounterFact, LRE relations y ParaRel, la lente sirve para estudiar si el modelo retiene la respuesta correcta en estado oculto cuando la salida superficial es incorrecta.
- Estudio de razonamiento aritmetico y de calendario: el dataset incluye preguntas scriptadas de aritmetica y calendario, lo que permite comprobar si la lente acierta en visitas intermedias antes de que el modelo produzca la respuesta.
- Investigacion multilingue: los prompts de entrenamiento incluyen familias multilingues, de modo que la lente puede usarse para comparar representaciones del mismo hecho en varios idiomas.
- Analisis de errores tipograficos y poesia: la model card cita familias tipograficas y de poesia en las versiones anteriores de la coda, adecuadas para estudiar sensibilidad del modelo a perturbaciones superficiales.
- Reproduccion de experimentos de un challenge abierto: todas las formulaciones, tensores y fuentes de datos estan documentadas, util para comparar metodologias de lentes entre participantes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: depende del modelo subyacente `thinkingmachines/Inkling-2-Mini` sobre el que se ejecuta la lente; la lente en si ocupa 0,3 GB en disco (bfloat16 y float32). No disponible el requisito total de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio; el uso previsible es carga directa en safetensors con `transformers` sobre el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros de la lente | Visitas cubiertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `willieodonnell/inkling2-mini-bag-lens` | Lente bag-of-tokens + coda | Rank indefinido (bag) y 256 (coda); dimension oculta 2304 | 10 visitas (bag) y 24/34/36/40-47 (coda) | MIT | Hugging Face |
| `neuronpedia/jacobian-lens` | Lente jacobiana J++ de referencia | No disponible | No disponible | No disponible | Hugging Face |
| `garipovroma` (activaciones y preguntas publicadas para el challenge) | Datos/activaciones para entrenamiento | No disponible | No disponible | No disponible | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` | Modelo base looped sobre el que actua la lente | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- No es un modelo autonomo: sin el modelo `thinkingmachines/Inkling-2-Mini` y la lente J++ `neuronpedia/jacobian-lens` los pesos no producen salida.
- Sin benchmarks publicados: el rendimiento interpretativo de la lente no esta cuantificado en la informacion disponible.
- La model card declara explicitamente que la captura vigente (29 de diciembre de 2026) se ajusto sin comprobar la respuesta correcta del modelo, con prompts mas restringidos y sin termino constante, por lo que puede comportarse distinto a las versiones anteriores (27 y 28 de diciembre) alojadas en el historial del repositorio.
- El test split de WorkspaceBench se mantuvo fuera del entrenamiento, pero la model card admite que no puede garantizar que preguntas puntuadas del challenge coincidan con filas derivadas de WorkspaceBench.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento se apoya en fuentes abiertas (Wikidata, CounterFact, LRE, ParaRel, TwoHopFact) que heredan sus propios sesgos.
- Uso comercial: la licencia MIT es permisiva y no restringe uso comercial; no obstante, las restricciones aplicables al modelo base `Inkling-2-Mini` y a la lente J++ deben verificarse por separado.
- El tensor `read_tokens.safetensors` no se usa en la captura vigente y se conserva por trazabilidad historica.
- Riesgo de alucinacion en readouts: la lente proyecta a vocabulario y puede producir tokens plausibles fuera de contexto; no se documenta ningun filtro automatico salvo el tensor `canon`.

## Enlaces
- Hugging Face: https://huggingface.co/willieodonnell/inkling2-mini-bag-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Lente jacobiana J++ de referencia: https://huggingface.co/neuronpedia/jacobian-lens
- Datos y activaciones de otro participante: Hugging Face Hub, usuario `garipovroma`
- Fuentes de datos citadas: CounterFact, LRE relations, ParaRel, TwoHopFact, Wikidata, WorkspaceBench
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
