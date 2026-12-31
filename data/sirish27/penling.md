# sirish27/penling

## Resumen

Penling es un modelo de generacion de dibujos lineales a partir de texto, desarrollado por el usuario sirish27 a partir de PenGPT, el modelo de 54 millones de parametros de greydanus. Dada una frase como "a horse", el modelo mueve un lapiz punto a punto hasta completar un dibujo vectorial, sin necesidad de generar imagenes raster. La version actual publicada es la v3, que se apoya en la serie anterior conocida como EarlyInk (v1 y v2), disponible bajo las etiquetas `v1` y `v2` del repositorio.

El modelo se ha afinado mediante aprendizaje por refuerzo con GRPO sobre el dataset google/quickdraw, partiendo de los pesos de PenGPT, y esta pensado para tareas de dibujo esquematico, juegos tipo Pictionary y generacion de trazos artisticos controlables. Su tamano (54M) lo hace ejecutable en GPU de consumo y su licencia Apache 2.0 permite uso comercial. La relevancia actual reside en que es un ejemplo reciente de GRPO aplicado a un dominio generativo no textual (secuencias de trazos) y de evaluacion mediante jueces LLM en lugar de metricas clasicas.

El repositorio ocupa 0,7 GB y el modelo solo declara soporte de ingles. La model card reporta mejoras sustanciales frente a PenGPT original en juicios ciegos por pares (93% de preferencia) aunque con limitaciones importantes en objetos poco comunes (alrededor del 30% de dibujos reconocibles en 160 objetos variados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo secuencial de generacion de trazos basado en PenGPT (transformer autorregresivo sobre puntos de lapiz; detalles internos no disponibles) |
| Parametros totales | 54M (heredado de PenGPT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto de frase objetivo y secuencia de trazos; valores exactos no publicados) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (repositorio con archivos de modelo; no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

Penling v3 es un modelo de 54M de parametros heredado de PenGPT, que genera dibujos como secuencias de movimientos de lapiz (puntos en el plano) condicionadas por una frase en ingles. PenGPT se entreno originalmente sobre datos de Quick, Draw! y series de trazos humanos, por lo que la representacion subyacente es de trazos discretos y no de pixeles. Penling parte de esos pesos y los reentrena con aprendizaje por refuerzo usando GRPO (Group Relative Policy Optimization), una variante de RL para modelos generativos que evalua grupos de muestras y optimiza la recompensa relativa dentro del grupo.

El dataset citado es google/quickdraw. La recompensa y el proceso de seleccion se apoyan en juicios de modelos externos (Claude) y en un "judge E" entrenado con doodles humanos rapidos, ademas de CLIP para reconocimiento del resultado final. La model card indica explicitamente que Claude se empleo tanto en el entrenamiento como en la evaluacion, lo que introduce un sesgo de no independencia reconocido por el autor. Tras la v3 se hicieron cuatro intentos adicionales (reentrenamiento sobre los mejores dibujos propios, contraste positivos/negativos, promediado de modelos y promediado con dos modelos similares) que no superaron a la v3 en comparaciones por pares, con resultados entre el 51% y el 58% dentro del rango de empate o de mejora no significativa.

## Capacidades

- Generacion de dibujos lineales a partir de una frase corta en ingles ("a horse", "a watering can", "a wyvern").
- Generacion punto a punto con control implicito de cantidad de tinta (longitud de linea normalizada).
- Soporte de reconocimiento temprano (early recognition) en variantes previas (v1 y v2), no asi en v3, que prioriza calidad del dibujo final.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.
- Capacidad de seleccionar la mejor entre N muestras usando un juez externo (la model card menciona "pick the best of 16 with judge Q2" como mitigacion de la inconsistencia).

## Casos de uso

- Juegos tipo Pictionary o adivinanzas de dibujos: la variante v2, que minimiza la tinta necesaria para ser reconocido, es la adecuada para este escenario segun la propia model card.
- Generacion de iconos vectoriales esquematicos a partir de etiquetas cortas en ingles: el modelo produce secuencias de trazos que pueden renderizarse como SVG o plumas digitales; util en prototipado rapido de iconografia.
- Educacion y demostraciones de dibujo paso a paso: la naturaleza secuencial de los trazos permite reproducir la animacion del proceso en lugar de solo el resultado final.
- Investigacion en RL para generacion de secuencias no textuales: Penling v3 es un caso reproducible de GRPO aplicado a trazos, util como referencia metodologica.
- Evaluacion de jueces LLM para dominios visuales: el repositorio documenta un protocolo de comparacion ciega por pares (45 objetos retenidos, 4 pares por objeto) replicable en otros dominios.
- Generacion de doodles para interfaces o ilustraciones minimalistas: adecuado para bocetos de baja fidelidad donde no se requiere realismo, con la advertencia de que el modelo no borra y un trazo malo arruina el conjunto.
- Experimentos de personalizacion sobre PenGPT: al estar los pesos bajo Apache 2.0 y documentarse el historial completo, es una base razonable para reentrenar con GRPO sobre otros datasets de trazos.

## Benchmarks y rendimiento

La model card reporta dos tipos de evaluacion: comparacion ciega por pares (juicio de Claude) y un benchmark sobre 345 objetos dibujados 5 veces cada uno, cortado a 25 puntos entre 0 y 1200 unidades de tinta.

### Comparacion por pares (preferencia de Claude, 45 objetos retenidos, 180 pares)

| Comparacion | v3 preferido (IC 95%) | Claude nombra correctamente v3 | Otro modelo |
|---|---:|---:|---:|
| v3 frente a v2 | 81% (75-87%) | 94% | 83% |
| v3 frente a PenGPT (estilo Quick Draw) | 93% (88-97%) | 94% | 73% |

### Benchmark de dibujo (345 objetos x 5 ensayos)

| Metrica | PenGPT (Quick Draw) | v1 | v2 | v3 |
|---|---:|---:|---:|---:|
| Dibujo final nombrado correctamente por CLIP | 52,3% | 55,1% | 59,4% | 66,2% |
| Dibujo final nombrado correctamente por juez E | 91,1% | 94,0% | 96,1% | 92,7% |
| Reconocimiento temprano (media en 25 puntos) | 0,611 | 0,676 | 0,691 | 0,651 |
| Reconocimiento temprano (45 objetos retenidos) | 0,614 | 0,647 | 0,646 | 0,613 |
| Tinta necesaria antes de reconocer y mantener acierto (mediana) | 500 | 350 | 300 | 350 |
| Tinta mediana por dibujo | 923 | 868 | 967 | 1.192 |
| Semejanza entre dibujos del mismo objeto (menor es mejor) | 0,835 | 0,873 | 0,890 | 0,886 |

### Conjunto ampliado de 160 objetos variados

- Claude considero que un desconocido podria nombrar aproximadamente el 30% de los dibujos (frente al 94% en los 45 objetos retenidos).
- En 87 de los 160 objetos, ninguna de las tres muestras fue reconocible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 54M de parametros y pesos en FP16 el modelo cabria ampliamente en GPU de consumo (orden de cientos de MB), aunque no se publican cifras oficiales.
- GPU recomendadas: no disponibles en la model card; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) o incluso CPU es viable.
- Cabe en GPU consumer: si, por tamano del modelo, aunque no hay confirmacion explicita del autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el proyecto enlaza al repositorio PenGPT en GitHub como base de ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reconocimiento (juez E) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Penling v3 | 54M | no disponible | 92,7% | Apache 2.0 | Hugging Face (este repo) |
| Penling v2 | 54M | no disponible | 96,1% | Apache 2.0 | Tag `v2` del mismo repo |
| Penling v1 | 54M | no disponible | 94,0% | Apache 2.0 | Tag `v1` del mismo repo |
| PenGPT (Quick Draw) | 54M | no disponible | 91,1% | no disponible aqui (repo greydanus/pengpt) | GitHub |
| Penling v3 en reconocimiento temprano | 54M | no disponible | 0,651 (media en 25 puntos) | Apache 2.0 | este repo |
| Penling v2 en reconocimiento temprano | 54M | no disponible | 0,691 (mejor de la serie) | Apache 2.0 | tag `v2` |

## Limitaciones y advertencias

- El modelo confunde objetos parecidos: pide "a slug" y dibuja un caracol ordenado; pide "ship anchor" y dibuja un barco. Es la debilidad mas destacada por el autor.
- El protocolo de evaluacion no es independiente: Claude se uso en el entrenamiento y como juez de las comparaciones ciegas; ningun humano ha valorado los dibujos.
- Inconsistencia entre muestras: el mismo prompt puede producir un buen dibujo o uno pobre; se sugiere seleccionar la mejor de 16 muestras con un juez externo.
- No puede borrar: un trazo erroneo estropea el resto del dibujo.
- Cuenta mal partes: patas, garras o antenas adicionales son habituales.
- Los dibujos del mismo objeto se parecen demasiado entre si (semejanza de 0,886 en v3, peor que las 0,835 de PenGPT original).
- El reconocimiento temprano empeora respecto a v1 y v2; el mayor retroceso es en "square" (de 0,90 a 0,11), cuyas esquinas pueden salir redondeadas.
- Sesgo de evaluacion: el juez E se entreno con doodles humanos rapidos y favorece ese estilo; CLIP no se entreno con los datos del proyecto.
- "Retenido" significa fuera del entrenamiento de Penling, pero PenGPT original se entreno con Quick, Draw!, por lo que el modelo base pudo haber visto esos objetos.
- En 160 objetos mas variados, el 30% de los dibujos fueron considerados nombrables por Claude y 87 de 160 objetos no produjeron ninguna muestra reconocible en tres intentos.
- Solo soporta ingles; frases en otros idiomas no estan soportadas explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero el repo no documenta garantias sobre sesgos del modelo ni sobre el uso de los pesos base de PenGPT.

## Enlaces

- Hugging Face (modelo v3): https://huggingface.co/sirish27/penling
- Repositorio en Hugging Face, tag v1: https://huggingface.co/sirish27/penling/tree/v1
- Repositorio en Hugging Face, tag v2: https://huggingface.co/sirish27/penling/tree/v2
- Historial completo del desarrollo: https://huggingface.co/sirish27/penling/history/README.md
- PenGPT (modelo base, greydanus): https://github.com/greydanus/pengpt
- Dataset Quick, Draw!: https://huggingface.co/datasets/google/quickdraw
- Referencia arXiv citada en tags: arxiv:2611.38036 (no se ha verificado el contenido del paper; solo aparece en los tags del repositorio)
