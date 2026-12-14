# XdiagTecnologias/porteiro-v2

## Resumen

Porteiro v2 es un adaptador LoRA publicado por XdiagTecnologias que clasifica pantallas de ecografía fetal en 9 clases de plano biométrico (cráneo, abdomen, fémur, arteria umbilical, ACM, arteria uterina, ducto venoso, líquido amniótico y frecuencia cardíaca fetal). Funciona como "portero" (gatekeeper) de un sistema mayor: decide qué pantallas deben pasar al modelo de medición biométrica y cuáles no. El adaptador se aplica sobre el modelo base Qwen/Qwen3.5-0.8B, un modelo multimodal de 0,8 mil millones de parámetros, y se distribuye bajo licencia Apache 2.0.

El modelo está entrenado sobre 17.893 pantallas de entrenamiento y 2.828 de test procedentes de un archivo clínico de ecografía obstétrica, con las etiquetas extraídas por OCR del texto en pantalla y partición por paciente. Una innovación destacable es el tratamiento anti-atajo: todo el texto, las cruces de calibración y las cajas de medición se rellenan por inpainting con píxeles vecinos y marcas señuelo de otras pantallas, de modo que el clasificador no pueda aprender la clase a partir de la cobertura.

Es relevante ahora porque muestra un caso de uso clínico muy concreto (enrutamiento de pantallas de ecografía) con un adaptador LoRA de tamaño reducido (el repositorio ocupa 0,1 GB) entrenado en una única GPU de consumo (RTX 3080 Ti, unas 8,5 horas, una época). El autor advierte de que v2 es la versión anterior: la versión en uso es v3 con umbral 0,9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, incluye la torre de visión) sobre el modelo base Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador sobre un modelo base de 0,8B; tamaño del repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (brasileño) para prompts y respuestas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre Qwen/Qwen3.5-0.8B, incluyendo la torre de visión del modelo base. La tarea es de clasificación de imagen en 9 clases, con una salida de una sola palabra (la clase de la pantalla). El entrenamiento se realizó durante una época, en aproximadamente 8,5 horas sobre una única RTX 3080 Ti.

Los datos provienen de un archivo clínico de ecografía obstétrica: 17.893 pantallas de entrenamiento y 2.828 de test, con 9 clases y sin clase "otra" en esta versión. Las etiquetas se obtuvieron por OCR del texto presente en pantalla y la partición se hizo por paciente para evitar fuga de datos. Para evitar atajos de aprendizaje, todo el texto, las cruces y las cajas de medición se rellenan mediante inpainting a partir de píxeles vecinos, y se añaden marcas señuelo procedentes de otras pantallas; una prueba de intercambio (swap test) verifica que el modelo no se apoya en la cobertura. No se documenta en la información disponible el uso de RLHF, DPO ni otros métodos de alineación.

## Capacidades

- Clasificación de pantallas de ecografía fetal en 9 clases de plano: cráneo, abdomen, fémur, arteria umbilical, ACM, arteria uterina, ducto venoso, líquido amniótico y frecuencia cardíaca fetal (FHR).
- Entrada de imagen (pantalla de ecografía con el texto en pantalla cubierto) y salida de una palabra con la clase.
- Enrutamiento ("portero") de pantallas hacia un modelo de medición biométrica posterior.
- Capacidad multimodal heredada del modelo base Qwen/Qwen3.5-0.8B (torre de visión).
- Prompts y respuestas en portugués brasileño.
- No soporta la clase "otra" ni la abstención: toda pantalla se asigna a una de las 9 clases.

## Casos de uso

- Enrutamiento en un pipeline clínico de ecografía obstétrica: el modelo recibe cada pantalla capturada y decide si corresponde a un plano biométrico que debe pasar al modelo de medición; las pantallas no biométricas deberían descartarse, aunque en v2 esta función es limitada porque no existe clase "otra".
- Clasificación automática de archivos de ecografías: etiquetar retroactivamente pantallas almacenadas por plano (cráneo, abdomen, fémur, etc.) para construir índices de búsqueda y estadísticas de calidad del estudio.
- Control de calidad de capturas: detectar pantallas que no corresponden al plano esperado en un protocolo de exploración (por ejemplo, fémur frente a abdomen) y avisar al operador.
- Investigación en procesamiento de imagen médica: usar el adaptador como punto de partida o línea base para clasificación de planos fetales en portugués, con datos de entrenamiento documentados y partición por paciente.
- Integración en sistemas de triaje de estudios: priorizar o agrupar pantallas por tipo de plano antes de la revisión del especialista, reduciendo el trabajo manual de ordenación.
- Evaluación comparativa con conjuntos públicos: el autor reporta resultados sobre FETAL_PLANES_DB (Barcelona), lo que permite usar el modelo como referencia en experimentos de clasificación de planos fetales.
- Prototipos de asistencia a la ecografía en portugués: al estar entrenado con prompts y respuestas en portugués brasileño, encaja en herramientas clínicas orientadas a ese idioma.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| Test interno (acervo clínico) | Exactitud | 98,0% |
| FETAL_PLANES_DB (Barcelona) | Exactitud en clases conocidas | 99,3% |
| FETAL_PLANES_DB (Barcelona) | Pantallas de tórax (1.718) clasificadas como abdomen | 1.141 |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor indica que las confusiones más frecuentes son fémur frente a abdomen y FHR frente a arteria umbilical.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,1 GB y se aplica sobre un modelo base de 0,8B, por lo que la huella dominante es la del modelo base.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una RTX 3080 Ti.
- Cabe en GPU de consumo: sí, el entrenamiento se hizo en una RTX 3080 Ti; la inferencia sobre un modelo base de 0,8B es viable en GPUs de consumo.
- Opciones de despliegue: no disponible (el repositorio usa la librería PEFT y pesos safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Porteiro v2 (este) | Adaptador LoRA sobre 0,8B | No disponible | 98,0% test interno; 99,3% FETAL_PLANES_DB (clases conocidas) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Porteiro v3 (versión en uso) | Adaptador LoRA sobre el mismo base | No disponible | 98,1% acervo; 98,4% "otra"; FETAL_PLANES_DB con umbral 0,9: 92,2% conocidas y 83,9% "otra" | No disponible | No disponible en la información proporcionada |
| FETAL_PLANES_DB (conjunto de referencia) | No aplica (dataset) | No aplica | Usado como evaluación externa | No disponible | Público (Barcelona), según la model card |

No se dispone de datos de otros clasificadores de planos fetales comparables en la información proporcionada.

## Limitaciones y advertencias

- No sabe decir "ninguna de las 9": de 1.718 pantallas de tórax en FETAL_PLANES_DB, 1.141 se clasificaron como abdomen.
- Confusiones frecuentes entre fémur y abdomen, y entre FHR y arteria umbilical.
- Es un modelo de investigación: no sustituye el examen ni el informe del médico.
- Es la versión anterior; el autor indica que la versión en uso es v3 con umbral 0,9.
- Solo se publican el adaptador y la model card; no se publican pantallas de ecografía, informes ni datos de pacientes.
- Idioma limitado al portugués brasileño en prompts y respuestas.
- Riesgo de alucinación en la asignación de clase: al no existir clase "otra", toda entrada se fuerza a una de las 9 categorías.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B también debe cumplir su propia licencia Apache 2.0.
- No se documentan sesgos conocidos ni evaluación de robustez fuera del dominio del archivo clínico y de FETAL_PLANES_DB.

## Enlaces

- Hugging Face: https://huggingface.co/XdiagTecnologias/porteiro-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
