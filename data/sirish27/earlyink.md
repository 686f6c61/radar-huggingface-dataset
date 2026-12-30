# sirish27/earlyink

## Resumen

Penling (tambien conocido como EarlyInk) es un modelo de 54 millones de parametros desarrollado por sirish27 que genera dibujos vectoriales trazo a trazo a partir de una descripcion textual en ingles. Parte de PenGPT, el modelo de dibujo de 54M parametros de greydanus, y lo entrena adicionalmente mediante aprendizaje por refuerzo (GRPO) sobre el dataset google/quickdraw para mejorar la calidad del dibujo resultante.

La version 3, presentada en esta ficha, prioriza la calidad del dibujo final frente a la reconocibilidad temprana de versiones anteriores. En evaluaciones ciegas por pares con 45 objetos reservados, un juez LLM (Claude) prefirio los dibujos de la version 3 frente a la version 2 en el 81% de los casos y frente al PenGPT original en el 93%. El modelo es relevante como caso de estudio de aplicacion de RL a generacion de trazos, y por su tamano reducido (0,7 GB de repositorio) que permite ejecucion en hardware modesto.

El modelo esta publicado bajo licencia Apache 2.0 en Hugging Face, con idioma soportado ingles y pipeline de reinforcement-learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de generacion de trazos basada en PenGPT (no se detalla el tipo exacto de transformer; no disponible) |
| Parametros totales | 54 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 0,7 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Penling v3 se construye sobre PenGPT, el modelo de dibujo de 54M parametros de greydanus. El entrenamiento adicional emplea aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre el dataset google/quickdraw, con el objetivo de que el modelo produzca dibujos de mayor calidad. La model card menciona que se realizaron cuatro intentos adicionales tras la version 3 (reentrenamiento con los mejores dibujos propios, entrenamiento contra los peores, y promediado de modelos), pero ninguno supero a la version 3 en comparaciones ciegas por pares.

El linaje incluye tres versiones: v1 (entrenada para reconocibilidad temprana), v2 (reconocibilidad temprana y buena calidad de dibujo) y v3 (prioriza calidad de dibujo). La evaluacion emplea un juez LLM (Claude) y un juez CLIP sobre 345 objetos dibujados cinco veces cada uno, con mediciones de tinta necesaria para reconocimiento y similitud entre dibujos del mismo objeto.

## Capacidades

- Generacion de dibujos vectoriales trazo a trazo a partir de una frase en ingles (por ejemplo, "a horse").
- Control de la cantidad de tinta empleada, con puntos de corte de 0 a 1.200 unidades de tinta.
- Reconocibilidad temprana: el dibujo puede identificarse antes de completarse (menor en v3 que en v2).
- Generacion de multiples muestras por prompt, con variabilidad entre intentos.
- Salida en formato de trazos compatible con visualizacion tipo Quick, Draw!.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Juegos tipo Pictionary: la version 2 es la recomendada por la model card para este escenario, ya que se nombra con la menor cantidad de tinta; la version 3 sirve si prima la calidad del dibujo final.
- Generacion de iconos o garabatos simples: el modelo produce trazos vectoriales a partir de prompts cortos que pueden renderizarse como graficos ligeros.
- Investigacion en RL aplicado a generacion de secuencias: el modelo sirve como caso reproducible de GRPO sobre un dominio de salida no textual (trazos).
- Herramientas educativas de dibujo: puede mostrarse el proceso de construccion trazo a trazo de un objeto a partir de su nombre.
- Evaluacion de jueces LLM y CLIP: el modelo y su metodologia de comparacion por pares ciegos son un ejemplo de evaluacion de calidad estetica con jueces automaticos.
- Prototipado de interfaces creativas: generacion de bocetos rapidos para exploracion visual en aplicaciones de bajo consumo de recursos.

## Benchmarks y rendimiento

Evaluacion por pares ciegos (180 pares: 45 objetos reservados, 4 pares por objeto):

| Comparacion | Version 3 preferida (rango 95%) | Claude nombro el objeto: v3 | Otro modelo |
|---|---:|---:|---:|
| Frente a version 2 | 81% (75–87%) | 94% | 83% |
| Frente a PenGPT (estilo Quick Draw) | 93% (88–97%) | 94% | 73% |

Benchmark sobre 345 objetos, 5 repeticiones cada uno:

| Metrica | PenGPT (Quick Draw) | Version 1 | Version 2 | Version 3 |
|---|---:|---:|---:|---:|
| Dibujo final nombrado correctamente por CLIP | 52,3% | 55,1% | 59,4% | 66,2% |
| Dibujo final nombrado correctamente por juez E | 91,1% | 94,0% | 96,1% | 92,7% |
| Reconocimiento temprano (media sobre 25 puntos) | 0,611 | 0,676 | 0,691 | 0,651 |
| Reconocimiento temprano en 45 objetos reservados | 0,614 | 0,647 | 0,646 | 0,613 |
| Tinta necesaria para reconocimiento estable (mediana) | 500 | 350 | 300 | 350 |
| Tinta mediana por dibujo | 923 | 868 | 967 | 1.192 |
| Similitud entre dibujos del mismo objeto (menor es mejor) | 0,835 | 0,873 | 0,890 | 0,886 |

Pruebas de 160 objetos variados: Claude considero que un extrano podria nombrar aproximadamente el 30% de los dibujos; en 87 de los 160 objetos ninguno de los tres intentos fue reconocible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 54M parametros, la inferencia en precision completa ocupa del orden de cientos de MB, y el repositorio completo pesa 0,7 GB.
- GPU recomendadas: no especificadas; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente.
- Cabe en GPU consumer: si, por el tamano de 54M parametros.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI); el pipeline declarado es reinforcement-learning.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Penling v3 | 54M | no disponible | 66,2% acierto CLIP; 92,7% juez E | Apache 2.0 | Hugging Face (sirish27/earlyink) |
| Penling v2 | 54M | no disponible | 59,4% acierto CLIP; 96,1% juez E | Apache 2.0 | Hugging Face (tag v2) |
| PenGPT (Quick Draw) | 54M | no disponible | 52,3% acierto CLIP; 91,1% juez E | no disponible en la informacion | repositorio greydanus/pengpt |

No se dispone de datos de otros modelos de dibujo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Confusion entre objetos similares: la mayor debilidad documentada; por ejemplo, un prompt "slug" produce un caracol bien dibujado pero incorrecto.
- La comprobacion de preferencia no es independiente: Claude se uso tanto en entrenamiento como juez, y ningun humano ha valorado los dibujos.
- Inconsistencia: el mismo prompt puede dar un dibujo bueno y otro pobre; se recomienda seleccionar el mejor de 16 muestras con el juez Q2.
- No puede borrar trazos, por lo que un trazo erroneo arruina el resto del dibujo.
- Debilidad en el conteo de partes: patas, garras o antenas extra.
- Dibujos del mismo objeto demasiado parecidos entre si (similitud 0,886).
- Algunos objetos empeoraron en reconocimiento temprano; el mayor descenso es "square" (de 0,90 a 0,11) por esquinas redondeadas.
- "Reservado" significa excluido del entrenamiento propio, pero los datos originales de PenGPT incluyen Quick, Draw!, por lo que el modelo base pudo haber visto esos objetos.
- El idioma de entrada es solo ingles.
- Licencia Apache 2.0 permite uso comercial, pero deben tenerse en cuenta las limitaciones de calidad anteriores en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sirish27/earlyink
- Version 1: https://huggingface.co/sirish27/penling/tree/v1
- Version 2: https://huggingface.co/sirish27/penling/tree/v2
- Repositorio PenGPT: https://github.com/greydanus/pengpt
- Historial completo: history/README.md (relativo al repositorio del modelo)
- Dataset: google/quickdraw
- Paper: arxiv:2611.38036
