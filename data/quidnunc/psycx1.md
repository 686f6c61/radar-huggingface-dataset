# quidnunc/psycx1

## Resumen

`quidnunc/psycx1` es un adaptador LoRA de tipo DreamBooth para la familia Krea 2 de generación de imágenes texto-a-imagen. Lo publica el usuario quidnunc y se entrena sobre el modelo base Krea 2 Raw (`krea/Krea-2-Raw`), con inferencia demostrada sobre Krea 2 Turbo en 8 pasos. Su función es enseñar a un modelo de difusión un concepto nuevo (un objeto o sujeto) activado mediante el token disparador `psycx1`, sin necesidad de reentrenar la red completa.

El adaptador es relevante porque el ecosistema de Krea 2 es reciente y este es un ejemplo práctico de personalización mediante LoRA de bajo coste: el repositorio ocupa 1,0 GB y se carga con `pipe.load_lora_weights` en el pipeline oficial `Krea2Pipeline`. Con 0 descargas y 0 likes en el momento de la consulta, tiene visibilidad nula y su calidad no está validada por la comunidad.

La información disponible se limita a la model card y a los metadatos del repositorio. No hay datos sobre el dataset de entrenamiento, hiperparámetros, benchmarks ni evaluación cuantitativa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión texto-a-imagen Krea 2 |
| Parametros totales | no disponible (el adaptador LoRA por sí solo no se cuantifica en la información; repositorio de 1,0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (los pesos del LoRA se usan en bfloat16 según el ejemplo de diffusers) |
| Idiomas soportados | no disponible (la model card está en inglés; prompts de ejemplo en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors por difusión estándar (no confirmado explícitamente en la model card) |

## Arquitectura y entrenamiento

Se trata de un LoRA de DreamBooth, es decir, una matriz de adaptación de bajo rango añadida a las capas del modelo base de difusión Krea 2. La model card indica que se entrenó sobre **Krea 2 RAW** (`krea/Krea-2-Raw`) y que las muestras se generaron aplicándolo sobre **Krea 2 Turbo** (`krea/Krea-2-Turbo`) con 8 pasos de inferencia y `guidance_scale=0.0`. No se especifica qué capas del modelo se adaptan, ni el rango (rank), ni los alpha del LoRA.

No hay información sobre el número de imágenes de entrenamiento, la composición del dataset, el número de pasos, la tasa de aprendizaje, el tipo de captions, la resolución o si se empleó algún tipo de regularización. Tampoco hay indicación de entrenamiento previo de la base en la model card; solo se declara el linaje del adaptador.

## Capacidades

- Generación de imágenes texto-a-imagen de un concepto personalizado activado con el token `psycx1`.
- Integración directa con la librería `diffusers` mediante `Krea2Pipeline` y `load_lora_weights`.
- Composición de escenas con control por prompt (interiores, exterior, primeros planos) según los ejemplos declarados.
- Funcionamiento en modo pocos pasos (8 pasos) cuando se combina con Krea 2 Turbo.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.
- Multilingüe: no disponible; los widgets solo muestran prompts en inglés.

## Casos de uso

- Personalización de producto: entrenar el LoRA sobre unas pocas fotos de un objeto (un mueble, una taza, un accesorio) y generar imágenes del producto en contextos nuevos (interior, exterior, fondo neutro) siguiendo los widgets de ejemplo.
- Generación de variaciones de escena para catálogo e-commerce: usar el token `psycx1` en prompts que varíen iluminación, encuadre y entorno, con Krea 2 Turbo para iterar rápido a 8 pasos.
- Creación de assets para preproducción de videojuegos o libros infantiles: entrenar el adaptador con el diseño de un personaje y reutilizarlo en ilustraciones coherentes.
- Avatares y retratos de personaje: generar primeros planos consistentes con un fondo neutro, útil para prototipos de identidad visual.
- Pruebas internas de concepto visual (moodboards): generar rápidamente distintas ambientaciones para validar una dirección artística antes de producir renders finales.
- Base para experimentos de investigación sobre personalización con LoRA en modelos de difusión recientes: al ser un adaptador de 1,0 GB, sirve como caso reproducible de DreamBooth de bajo coste sobre Krea 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma específica. Un LoRA de 1,0 GB añade muy poca memoria al modelo base; el consumo vendrá determinado por Krea 2 Raw/Turbo, cuyo tamaño no se especifica en la información.
- GPU recomendadas: no disponible. El ejemplo oficial usa CUDA con bfloat16 y no menciona modelos concretos.
- Encaje en GPU consumer: no confirmable; depende del modelo base Krea 2, no del LoRA.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` es la única vía documentada. No se mencionan vLLM, llama.cpp, Ollama, TGI ni un pipeline de ComfyUI.
- Latencia y throughput: no disponible. Los ejemplos se generan con 8 pasos y `guidance_scale=0.0` sobre Krea 2 Turbo, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| quidnunc/psycx1 | LoRA DreamBooth | krea/Krea-2-Raw | apache-2.0 | Hugging Face, 0 descargas | Ficha escueta, sin métricas |
| Otros LoRA DreamBooth para Krea 2 | LoRA | Krea 2 | variable | no disponible | No se han identificado en la información |
| Alternativas en SDXL / Flux LoRA | LoRA DreamBooth | SDXL o Flux | variable | no disponible | Categoría similar pero modelos base distintos; sin datos para comparar |

No se dispone de resultados de benchmarks ni de alternativas identificadas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Datos de entrenamiento ausentes: no se describe el dataset, el número de imágenes, la resolución ni los hiperparámetros, lo que impide evaluar reproducibilidad y posibles sobreajustes.
- Calidad no validada: 0 descargas y 0 likes; no hay evidencia externa del resultado.
- Riesgo de sobreajuste y copia del dataset: los LoRA DreamBooth entrenados con pocas imágenes tienden a reproducir fondos o encuadres de las fotos originales.
- Dependencia del modelo base: el comportamiento depende de Krea 2 Raw/Turbo; la model card solo demuestra los 8 pasos y `guidance_scale=0.0` en Turbo.
- Sesgos: no disponibles; no hay evaluación demográfica ni de contenido sensible.
- Riesgo de alucinación visual (detalles inventados, texturas irreales) no evaluado.
- Idiomas: no declarados; los ejemplos solo usan inglés, y no hay pruebas en castellano.
- Licencia apache-2.0 en el adaptador: permite uso comercial del LoRA, pero conviene revisar la licencia del modelo base Krea 2 Raw/Turbo, que no se detalla en esta ficha.
- Token disparador frágil: si se omite `psycx1` en el prompt, el adaptador puede no activar el concepto o contaminar la generación con trazas del entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quidnunc/psycx1
- Modelo base declarado: https://huggingface.co/krea/Krea-2-Raw
- Modelo Turbo usado en los ejemplos de inferencia: https://huggingface.co/krea/Krea-2-Turbo
- Muestras de ejemplo en el repositorio: `sample_0.png`, `sample_1.png`, `sample_2.png` (incluidas en la model card)
