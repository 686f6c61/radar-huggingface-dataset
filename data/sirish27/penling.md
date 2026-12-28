# sirish27/penling

## Resumen

Penling es un modelo de generacion de dibujos vectoriales (trazos de boligrafo) desarrollado por el usuario sirish27, derivado del modelo PenGPT de David Greydanus. Dado un prompt textual en ingles como "a horse" o "a bicycle", el modelo produce secuencias de trazos hasta completar un dibujo compatible con formato SVG. Se trata de un modelo pequeno de 54 millones de parametros, lo que lo hace ejecutable en hardware muy modesto.

La version 3, publicada el 24 de diciembre de 2026, es el resultado de un proceso de entrenamiento por refuerzo (GRPO) sobre el modelo base, combinado con tecnicas de generacion de datos sinteticos (imitacion de dibujos generados por Claude), fusion de pesos y aprendizaje a partir de muestras autoseleccionadas. Su relevancia radica en que muestra un caso completo de mejora de un modelo pequeno con RL y recompensas multimodales (CLIP, SigLIP 2, jueces propios) ejecutado en GPUs gratuitas (Kaggle T4), sirviendo como ejemplo reproducible de alineamiento de modelos generativos no textuales.

El modelo esta orientado exclusivamente al dominio del dibujo a mano alzada y no es un modelo de lenguaje general. Su licencia es Apache 2.0 y solo soporta prompt en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de PenGPT (no se detalla la configuracion interna) |
| Parametros totales | 54 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `penling.pt` (formato de checkpoint de PenGPT) |
| Tamano del repositorio | 0,7 GB |
| Datasets de entrenamiento | google/quickdraw, dibujos generados por Claude, dibujos autogenerados seleccionados |
| Metodo de entrenamiento | RL (GRPO), imitacion supervisada, fusion de pesos |

## Arquitectura y entrenamiento

Penling parte de PenGPT, un modelo de 54 millones de parametros que genera dibujos trazo a trazo condicionado por un codificador de texto. La model card no detalla el numero de capas, dimensiones de atencion ni la longitud de secuencia de trazos, pero si el proceso completo de entrenamiento de la version 3, dividido en cinco etapas. Primero se tomo la version 2 (entrenada con GRPO desde PenGPT, con recompensa 70% de reconocimiento temprano y 30% de calidad de dibujo, durante 1.916 pasos). En segundo lugar se entreno una copia del modelo base sobre unas 2.800 imagenes generadas por Claude de 926 objetos distintos. Tercero, se promediaron los pesos de ambos modelos con una mezcla 60/40. Cuarto, se aplico GRPO adicional durante 221 pasos con recompensas combinadas de SigLIP 2 y dos jueces internos (Q y R). Por ultimo, el modelo resultante genero unos 2.570 objetos 16 veces cada uno, un juez (Q2) selecciono las 2 mejores muestras de cada objeto, y el modelo se reentreno sobre esas 5.000 muestras con learning rate 3e-4, con parada temprana.

Todo el proceso se ejecuto en GPUs T4 gratuitas de Kaggle y en un Mac. Se mantuvieron 45 objetos fuera de todas las etapas de entrenamiento para evaluacion. El codigo de inferencia y evaluacion depende del repositorio `greydanus/pengpt` (probado en el commit 2345402) y el codificador de texto de PenGPT se descarga aparte (374 MB) para prompts fuera de los 345 prompts del benchmark.

## Capacidades

- Generacion de dibujos vectoriales a partir de una frase corta en ingles ("a bicycle", "trumpet", "a horse"), exportables a SVG mediante `draw.py`.
- Generacion de multiples muestras por prompt (`--n 4`), lo que permite seleccionar la mejor variante.
- Reconocimiento temprano: las versiones 1 y 2 estan optimizadas para que un observador identifique el objeto con la menor tinta posible.
- Dibujo de detalle: la version 3 prioriza calidad y detalle final frente al reconocimiento temprano.
- Evaluacion reproducible con `eval/bench.py`, basada en un juez externo (CLIP) y un juez interno (juez E) entrenado con garabatos humanos de Quick, Draw!.
- Integracion con herramientas de juzgamiento: los jueces R, Q y Q2, y el juez E, se incluyen en el repositorio para inspeccionar el proceso de puntuacion.
- No soporta tool calling, agentes, vision de entrada, audio ni generacion de texto general.

## Casos de uso

- Generacion de ilustraciones vectoriales para prototipos de interfaz: a partir de un prompt corto, el modelo emite trazos convertibles a SVG que pueden usarse como placeholders en maquetas o wireframes.
- Juegos de estilo Pictionary: la version 2 prioriza el reconocimiento temprano con poca tinta, lo que la hace apta para dinámicas de adivinanza en las que el jugador debe identificar el objeto cuanto antes.
- Aplicaciones educativas de dibujo: el modelo sirve para mostrar al alumnado una secuencia de trazos completa a partir de una palabra, con fines de demostracion de trazado.
- Investigacion en RL aplicado a generacion multimodal: el flujo completo (GRPO con recompensas de CLIP y SigLIP 2, imitacion de otro modelo, autoseleccion con jueces) es replicable en GPUs T4, útil para experimentos academicos de bajo presupuesto.
- Evaluacion comparativa de modelos generativos: los scripts de benchmark permiten reproducir las metricas de reconocimiento temprano y comparar checkpoints propios frente a los publicados.
- Generacion de datasets sinteticos de garabatos: el modelo puede emitir cientos de dibujos de un objeto, utilizables como datos augmentados para entrenar clasificadores de sketch.
- Demostraciones de inferencia en hardware modesto: con 54 millones de parametros y un codificador de texto de 374 MB, el sistema completo cabe en una mac o en una GPU consumer, por lo que sirve como demo en entornos sin infraestructura dedicada.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la version 3 con PenGPT (estilo Quick Draw) y las versiones 1 y 2. El benchmark consiste en 345 objetos dibujados 5 veces cada uno, cortados a 25 puntos entre 0 y 1.200 unidades de tinta.

| Metrica | PenGPT (Quick Draw) | Version 1 | Version 2 | Version 3 |
|---|---:|---:|---:|---:|
| Dibujo terminado nombrado correctamente por CLIP | 52,3% | 55,1% | 59,4% | 66,2% |
| Dibujo terminado nombrado correctamente por juez E | 91,1% | 94,0% | 96,1% | 92,7% |
| Reconocimiento temprano (media de aciertos sobre 25 puntos) | 0,611 | 0,676 | 0,691 | 0,651 |
| Reconocimiento temprano en 45 objetos reservados | 0,614 | 0,647 | 0,646 | 0,613 |
| Tinta necesaria para acierto estable (mediana) | 500 | 350 | 300 | 350 |
| Tinta mediana por dibujo | 923 | 868 | 967 | 1.192 |
| Similitud entre dibujos de un mismo objeto (menor es mejor) | 0,835 | 0,873 | 0,890 | 0,886 |

En comparacion ciega por pares evaluada por Claude, la version 3 fue preferida frente a la version 2 en un 81% de los casos (rango 95%: 75-87%) y frente a PenGPT en un 93% (88-97%). Claude reconocio correctamente el objeto dibujado por la version 3 en un 94% de casos, frente al 83% en la version 2 y el 73% en PenGPT.

## Requisitos de hardware

- El modelo tiene 54 millones de parametros, por lo que en FP32 ocupa aproximadamente 216 MB de pesos; en BF16 o FP16 alrededor de 108 MB. No se publican cifras de cuantizacion, pero al ser un modelo pequeno cabe en GPU consumer sencilla, en Mac con Apple Silicon y en CPU.
- El codificador de texto de PenGPT (374 MB) se descarga una vez y solo es necesario para prompts fuera de los 345 del benchmark.
- Hardware usado para el entrenamiento: GPUs T4 de Kaggle y un Mac.
- No se especifica soporte para vLLM, llama.cpp, Ollama ni TGI; la inferencia se realiza con los scripts del repositorio (`draw.py`, `rollout.py`).
- Los comandos de evaluacion (`eval/bench.py`) operan sobre dibujos guardados y no requieren GPU.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Penling v3 | 54 M | Dibujo vectorial trazo a trazo | no disponible | Apache 2.0 | Hugging Face (sirish27/penling) |
| Penling v2 | 54 M | Dibujo vectorial, optimizado para reconocimiento temprano | no disponible | Apache 2.0 | Hugging Face (tag v2) |
| PenGPT (Quick Draw) | 54 M | Dibujo vectorial base | no disponible | no disponible en la informacion | GitHub (greydanus/pengpt) |

No se han identificado en la informacion disponible otros modelos comparables de generacion de dibujo vectorial condicionada por texto. La comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- La evaluacion de preferencia no es independiente: los dibujos y selecciones de Claude se usaron en el entrenamiento y Claude actua tambien como juez. Ningun ser humano ha puntuado los dibujos.
- El modelo es inconsistente: un mismo prompt puede producir dibujos buenos y malos. Seleccionar la mejor de 16 muestras con el juez Q2 mejora el resultado.
- No puede borrar trazos: un trazo erroneo arruina el resto del dibujo.
- El conteo de partes es un punto debil: genera patas, garras o antenas de mas.
- Los dibujos de un mismo objeto son demasiado parecidos entre si (similitud 0,886).
- La version 3 empeora el reconocimiento temprano de algunos objetos. El mayor descenso es "square" (de 0,90 a 0,11), cuyas esquinas pueden salir redondeadas.
- "Reservado" significa excluido del entrenamiento propio, pero los datos originales de PenGPT incluyen Quick, Draw!, por lo que el modelo base puede haber visto esos objetos.
- El juez E se entreno con garabatos humanos de Quick, Draw! y favorece dibujos que se parezcan a ellos.
- El modelo solo acepta prompts en ingles.
- La licencia Apache 2.0 permite uso comercial, pero no se dispone de garantias de calidad ni de evaluacion humana que avalen despliegues en produccion orientados al usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirish27/penling
- Version 1: https://huggingface.co/sirish27/penling/tree/v1
- Version 2: https://huggingface.co/sirish27/penling/tree/v2
- Repositorio PenGPT: https://github.com/greydanus/pengpt
- Dataset google/quickdraw: https://huggingface.co/datasets/google/quickdraw
- Referencia arXiv indicada en los tags: arxiv:2611.38036
- Historial completo del modelo: history/README.md dentro del repositorio de Hugging Face
- Lista de objetos reservados: dataset/heldout.txt dentro del repositorio de Hugging Face
