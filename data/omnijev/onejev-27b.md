# OmniJev/OneJev-27B

## Resumen

OneJev-27B es un modelo multimodal de decisión de tipo "System One" desarrollado por el equipo OmniJev. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe una captura de pantalla, una foto, un vídeo o texto plano junto con un conjunto de preguntas tipadas y devuelve, en un único pase forward, una probabilidad calibrada para cada opción de respuesta. Está construido como un fine-tune completo de Qwen/Qwen3.8-27B sobre 99.193 preguntas extraídas de ejecuciones reales de agentes, vídeos e imágenes.

La propuesta es relevante porque ataca un problema concreto de los pipelines de agentes: sustituir la generación de texto y el parseo posterior por una interfaz de decisión estructurada y calibrada (preguntas de sí/no, elección entre opciones y puntuaciones ordinales). Esto reduce la latencia y elimina la ambigüedad del formato de salida, algo crítico en agentes GUI y en evaluación automática de trayectorias.

El modelo tiene 27.356.728.560 parámetros (unos 54,7 GB en safetensors), se distribuye bajo licencia Apache 2.0 y se sirve mediante la librería Flide, que implementa la API System One de TypeSafe con un campo adicional `media` para imágenes y vídeo. Existe también una variante FP8 de 30,4 GB y una familia completa de modelos más pequeños (0.8B, 4B, 9B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B), fine-tune completo para decisión tipo System One |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (variante oficial OneJev-27B-FP8, 30,4 GB); GGUF Q8_0 disponible vía mradermacher |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (build de terceros) |

## Arquitectura y entrenamiento

OneJev-27B parte de Qwen/Qwen3.8-27B, un transformer multimodal con capacidad de procesamiento de imagen y texto. Sobre esa base se realiza un fine-tune completo (no LoRA ni adaptadores) orientado a una tarea distinta de la generación: la estimación de probabilidades calibradas sobre preguntas tipadas. El modelo soporta tres tipos de pregunta según la API System One: `noul` (sí/no, devuelve la probabilidad de "sí"), `choice` (una probabilidad por cada opción definida en `criteria`) y `score` (nivel esperado sobre una escala ordinal de criterios).

El entrenamiento utiliza 99.193 preguntas procedentes de ejecuciones reales de agentes, vídeos e imágenes, publicadas en el dataset OmniJev/OneJev-Data. La model card no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO. La innovación principal es la interfaz de salida: en lugar de decodificar texto autoregresivamente, el modelo produce distribuciones de probabilidad en un solo pase forward, lo que permite responder 10 preguntas en una única petición en 324 ms sobre una H200 (32,4 ms por pregunta).

## Capacidades

- Decisión multimodal calibrada: devuelve probabilidades para preguntas de sí/no, elección múltiple y escalas ordinales a partir de imágenes, vídeo o texto.
- Procesamiento de imagen: capturas de pantalla (probado a 1280x720) y fotos.
- Procesamiento de vídeo: soportado en el servidor PyTorch de Flide (no en la ruta GGUF/llama.cpp).
- Agentes GUI: pensado para decidir la siguiente acción sobre una pantalla (clic, escritura, scroll, parada).
- Evaluación de progreso de tareas: pregunta de tipo `score` para estimar el avance de una tarea.
- Respuesta por lotes: varias preguntas heterogéneas en una sola petición.
- No es un modelo conversacional generativo: no produce texto libre ni razonamiento en cadena; su salida es estructurada y numérica.
- Soporte de tool calling / function calling: no disponible como tal; la interfaz es la API System One de Flide.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes GUI automatizados: dado un estado (`task` y `screen`), el modelo decide la siguiente acción entre clic, escritura, scroll o parada con probabilidades calibradas, lo que permite umbrales de confianza y lógica de escalado a supervisión humana.
- Verificación de finalización de tareas: la pregunta `noul` ("¿se ha pagado la factura?") devuelve una probabilidad de éxito que puede integrarse como condición de terminación en un bucle de agente.
- Evaluación automática de trayectorias de agentes: la pregunta `score` estima el grado de avance de una tarea, útil para benchmarks y para detectar agentes que se bloquean a mitad de camino.
- Enrutamiento y selección de herramientas: la pregunta `choice` con criterios definidos permite elegir entre APIs o herramientas con una distribución de probabilidad en lugar de un parseo de texto frágil.
- Moderación y clasificación visual: con una imagen y una pregunta de sí/no se obtiene una probabilidad calibrada, adecuada para filtros con umbral configurable.
- Análisis de vídeo para control de calidad o robótica: en el servidor PyTorch se pueden plantear preguntas sobre secuencias de vídeo (estado de un proceso, presencia de un objeto) con latencia baja.
- Sustitución de llamadas a LLM generativo en pipelines de alta frecuencia: con 32,4 ms por pregunta en lote de 10 sobre H200, es viable en bucles de decisión donde un modelo generativo sería demasiado lento o verboso.

## Benchmarks y rendimiento

La model card menciona una tabla de resultados (OneJev-27B frente a Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking) sobre un test set de OneJev con preguntas de los mismos tipos que el entrenamiento pero no vistas durante el entrenamiento. Sin embargo, los valores numéricos de esa tabla no están incluidos en la información proporcionada (solo se referencia el SVG `assets/results.svg`).

| Benchmark | OneJev-27B | Jev 1.13 | Jev-Omni 12B | Qwen3.8-27B thinking |
|---|---|---|---|---|
| Test set OneJev (accuracy %) | no disponible | no disponible (solo texto) | no disponible | no disponible |
| Latencia 1 pregunta (H200, 1280x720) | 189 ms | no disponible | no disponible | no disponible |
| Latencia 10 preguntas en lote (H200) | 324 ms (32,4 ms/pregunta) | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: ~55 GB en BF16/FP16 para los pesos completos (54,7 GB de repo), más overhead de activaciones y del codificador visual; ~31 GB para la variante FP8 oficial (30,4 GB); ~29 GB para GGUF Q8_0.
- GPU recomendadas: H200 (medición oficial de latencia), A100 80 GB, H100 80 GB para BF16; A100 40 GB o L40S 48 GB con FP8; para Q8_0 en llama.cpp, una GPU de 32 GB o más.
- Consumer GPU: no cabe en BF16 en ninguna GPU de consumo actual; la variante FP8 o GGUF Q8_0 podría ajustarse en una RTX 4090 de 24 GB solo con cuantizaciones menores no listadas oficialmente, por lo que no está garantizado.
- Despliegue: `flide serve --model OmniJev/OneJev-27B` (servidor PyTorch, soporta imagen y vídeo); `qev serve --gguf mradermacher/OneJev-27B-GGUF:Q8_0` sobre llama.cpp (solo imagen, sin PyTorch).
- Latencia medida: 189 ms para una pregunta con captura 1280x720 en una H200; 324 ms para 10 preguntas en una petición (32,4 ms por pregunta).
- Throughput: no disponible más allá de la cifra de lote anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev-27B | 27,36B | no disponible | Probabilidades calibradas (sí/no, elección, score) | Apache 2.0 | HF, Flide, GGUF |
| OneJev-9B | no disponible | no disponible | Probabilidades calibradas | Apache 2.0 | HF |
| OneJev-4B | no disponible | no disponible | Probabilidades calibradas | Apache 2.0 | HF |
| OneJev-0.8B | no disponible | no disponible | Probabilidades calibradas | Apache 2.0 | HF |
| Jev 1.13 | no disponible | no disponible | Probabilidades calibradas (solo texto) | no disponible | no disponible |
| Jev-Omni 12B | 12B (aproximado por nombre) | no disponible | Probabilidades calibradas multimodales | no disponible | no disponible |
| Qwen3.8-27B thinking | 27B (base) | no disponible | Texto generativo | no disponible | HF |

La comparativa directa con modelos generativos de propósito general no es del todo equivalente: OneJev-27B no compite en generación de texto sino en decisión estructurada y calibrada. Frente a las variantes más pequeñas de la propia familia, el 27B ofrece la mayor capacidad multimodal (vídeo incluido) a costa de 54,7 GB de pesos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni explicaciones; cualquier caso de uso que requiera razonamiento en lenguaje natural necesita otro modelo.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre ejecuciones reales de agentes, puede heredar sesgos de esas trayectorias y de las interfaces sobre las que se recogieron.
- Riesgo de alucinación: las probabilidades son calibradas pero no infalibles; en preguntas de tipo `noul` o `score` conviene fijar umbrales y validación posterior.
- Cobertura de idiomas no declarada: no hay información sobre el rendimiento en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento con estados de agente muy largos o vídeos extensos.
- El soporte de vídeo requiere el servidor PyTorch de Flide; la ruta GGUF/llama.cpp solo cubre imágenes.
- La integración depende de la librería Flide y de la API System One de TypeSafe, lo que añade una dependencia de ecosistema propietario en la práctica.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del dataset OmniJev/OneJev-Data.
- El número de descargas (158) y likes (9) es bajo, lo que sugiere poca validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev-27B
- Dataset: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Colección OneJev: https://huggingface.co/collections/OmniJev/onejev
- Variante FP8: https://huggingface.co/OmniJev/OneJev-27B-FP8
- Build GGUF de mradermacher: https://huggingface.co/mradermacher/OneJev-27B-GGUF
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Librería Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Demo en Spaces: https://huggingface.co/spaces/BradNLP/OneJev
- Sitio web: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
