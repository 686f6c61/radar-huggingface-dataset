# sitao/X-Tree-WebShop-OPSD-1.5B

## Resumen

X-Tree-WebShop-OPSD-1.5B es un modelo de lenguaje de 1.777 millones de parametros (1,5B segun la nomenclatura del autor) afinado por el usuario sitao a partir de Qwen/Qwen2.5-1.5B-Instruct para actuar como agente en el entorno WebShop, una tarea de compra online simulada en la que el modelo debe navegar, buscar productos y completar una compra que satisfaga todos los requisitos del objetivo. El modelo se presenta como artefacto de la publicacion *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027) y se entrena con una combinacion de SFT y destilacion propia sobre politicas (on-policy self-distillation, OPSD) guiada por un banco de habilidades extraido sin llamadas a un LLM.

Su relevancia practica es metodologica: demuestra que un modelo de 1,5B puede adquirir comportamiento de agente en tareas multi-paso mediante GRPO con una recompensa por resultado mas un termino de destilacion por token, sin necesidad de un profesor mas grande en tiempo de inferencia. El modelo es lo suficientemente pequeno para caber en GPUs de consumo, lo que facilita reproducir la receta y usarlo como base de experimentos de aprendizaje por refuerzo para agentes.

Formato y distribucion: pesos en safetensors, repo de 3,6 GB, licencia Apache 2.0 y solo ingles como idioma declarado. Contexto: heredado de la familia Qwen2.5, aunque la model card no especifica la longitud de contexto efectiva usada en entrenamiento ni en evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 3,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1.777 millones de parametros. El procedimiento de ajuste documentado tiene dos fases: un calentamiento supervisado (SFT) sobre 500 trayectorias y, a continuacion, destilacion sobre politicas (OPSD) combinando GRPO sobre la recompensa de resultado con un termino de destilacion por token condicionado por una compuerta, tal como describe el articulo. Los hiperparametros explicitos son: 150 pasos de GRPO, 16 tareas por paso con 8 rollouts cada una, como maximo 15 acciones por episodio, tasa de aprendizaje 1e-6, perdida KL de 0,01, coeficiente de destilacion c = 0,01 y nitidez de la compuerta beta = 5.

La innovacion tecnica principal es el banco de habilidades X-Tree: el algoritmo extrae, sin ninguna llamada a un LLM, las rutinas que se repiten entre trayectorias de agente y las organiza en un arbol de habilidades reutilizables. Durante el entrenamiento, el profesor lee ese banco en su prompt mientras que el estudiante solo ve la tarea, de modo que la senal de destilacion guia al estudiante hacia trayectorias de mayor exito sin exponerle informacion privilegiada en inferencia. La receta completa esta en la seccion 4 del paper y en el script `webshop/scripts/run_opsd.sh` del repositorio de codigo, con `SCALE=1.5b` para esta variante.

## Capacidades

- Generacion de texto en ingles orientada a la toma de decisiones secuencial en el entorno WebShop: buscar, filtrar, inspeccionar y comprar productos.
- Planificacion de agentes en multiples pasos con un limite de 15 acciones por episodio en la evaluacion del autor.
- Seguimiento de instrucciones concretas de compra (cumplir todos los requisitos del objetivo de producto).
- Generacion de acciones en formato de interaccion con entorno (el modelo se evalua con el script `run_eval.sh`, que interactua con WebShop).
- Capacidad conversacional heredada de la base instruct (el pipeline del Hub es `text-generation`, etiqueta `conversational`).
- El autor no documenta soporte explicito de function calling, tool calling generico, modo de razonamiento extendido, vision ni audio.
- No se documenta capacidad multilingue: el campo `language` declara unicamente ingles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para agentes: el modelo sirve como sujeto de prueba para reproducir la receta GRPO + OPSD del paper y comparar variantes de destilacion, gracias a que su punto de partida SFT y los hiperparametros estan publicados.
- Automatizacion de compras en entornos cerrados: integrarlo en simuladores de comercio electronico para generar politicas de busqueda y seleccion de productos en tareas de hasta 15 acciones.
- Evaluacion de tecnicas de extraccion de habilidades: usar el banco X-Tree junto con este estudiante para medir cuantas rutinas reutilizables aporta el banco frente a entrenamiento solo con recompensa.
- Base para investigacion universitaria con recursos limitados: los 1.777 millones de parametros permiten entrenar y evaluar en una unica GPU de consumo o de centro de datos pequeno, lo que hace viable iterar sobre trayectorias y recompensas.
- Generacion de datos y trayectorias etiquetadas: el modelo puede rodar en bucle contra WebShop para producir trayectorias candidatas que alimenten un dataset de entrenamiento o de evaluacion.
- Componente de un pipeline de agentes web con entorno real: tras validarlo en WebShop, se puede adaptar su formato de acciones para tareas de navegacion con API o sockets, aunque el autor no proporciona adaptadores oficiales.
- Comparativa de lineas base de agentes pequenos: utilizable como referencia en estudios que quieran medir la ganancia de un metodo de entrenamiento frente a Qwen2.5-1.5B-Instruct sin ajuste.

## Benchmarks y rendimiento

La model card menciona una evaluacion sobre 512 episodios de test reservados, con muestreo a temperatura 0,4 y un maximo de 15 acciones, donde el exito significa que la compra cumple todos los requisitos del objetivo. Sin embargo, no se publican cifras numericas de tasa de exito ni de otros benchmarks en la informacion disponible.

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- En punto flotante de 16 bits los pesos ocupan aproximadamente 3,6 GB (tamano del repo), por lo que la inferencia cabe en GPUs de gama media con 8 GB de VRAM o mas.
- En cuantizacion de 8 bits se estima cerca de 1,8-2 GB; en 4 bits, en torno a 1 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU adecuadas: cualquier RTX 3060 Ti / 4060 Ti de 8 GB y superiores; A10, A100 y H100 para experimentos de RL que requieran rollouts en paralelo.
- Si cabe en GPU de consumo: si, con holgura a partir de 8 GB de VRAM en 16 bits.
- Opciones de despliegue: el modelo usa `transformers` y esta marcado como compatible con endpoints y text-generation-inference; el repositorio de codigo apunta a ejecucion con el stack de `verl` para entrenamiento y evaluacion (variables `VERL_ROOT`, `DATA_DIR`, `OUTPUT_DIR`). No se documentan recetas de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-OPSD-1.5B | 1.777 M | no disponible | tasa de exito no publicada en la ficha (evaluado sobre 512 episodios) | Apache 2.0 | HF, 70 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible | linea base del autor; cifras no publicadas | Apache 2.0 | HF |
| Agentes WebShop de referencia (p. ej. ReAct, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de cifras comparativas de rendimiento publicadas en la informacion proporcionada; la unica comparacion directa es contra su modelo base Qwen2.5-1.5B-Instruct, del que no constan numeros de exito en WebShop en esta ficha.

## Limitaciones y advertencias

- Alcance muy acotado: es un ajuste especifico para WebShop y no un asistente general; su comportamiento fuera de tareas de compra simulada no esta validado.
- Idioma: solo ingles declarado, sin evidencia de calidad en castellano.
- Longitud de contexto efectiva no documentada; el limite de 15 acciones por episodio en evaluacion sugiere horizontes cortos.
- Riesgo de alucinacion heredado de un modelo de 1,5B: puede proponer acciones o productos inexistentes dentro del entorno si la politica falla.
- Sesgos: no se documentan analisis de sesgo ni de seguridad, por lo que se desconoce su comportamiento en prompts marginales.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto esta en fase de investigacion y sin garantias de estabilidad.
- La receta de evaluacion depende del repositorio de codigo externo y de variables de entorno (`VERL_ROOT`, `DATA_DIR`, `OUTPUT_DIR`), y el resultado depende del servidor de entorno WebShop.
- Sin cuantizaciones oficiales publicadas: la conversion a GGUF o AWQ corre a cuenta del usuario y puede degradar el rendimiento de la politica.
- El nombre menciona OPSD (destilacion propia de la politica) con etiquetas del paper; el procedimiento no esta reproducido de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-OPSD-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset (arboles X-Tree): https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
