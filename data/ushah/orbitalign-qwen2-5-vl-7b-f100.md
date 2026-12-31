# ushah/OrbitAlign-Qwen2.5-VL-7B-F100

## Resumen

OrbitAlign-Qwen2.5-VL-7B-F100 es un adaptador LoRA publicado por el usuario ushah sobre el modelo base Qwen/Qwen2.5-VL-7B-Instruct. Corresponde al checkpoint `F100_7B` empleado en el trabajo *When the Agent Turns: Correctness-Aware Multimodal Reasoning over Panoramic Yaw Orbits*, orientado a razonamiento espacial multimodal sobre panoramas y órbitas de yaw. No es un modelo completo: el repositorio contiene únicamente los pesos del adaptador (1,3 GB), por lo que es necesario cargar por separado el modelo base y su procesador de imágenes.

El adaptador se enmarca en la tarea image-text-to-text y está pensado para evaluarse con el benchmark YawOrbit-Bench, también publicado por el mismo autor. Su relevancia radica en que aborda un nicho concreto —razonamiento correcto y consciente de errores sobre orientaciones panorámicas— sobre una base multimodal ya consolidada de 7B, lo que permite reproducir la evaluación fijando una revisión concreta del modelo base y un hash de pesos verificable.

La información pública disponible es escasa: no se declaran licencia ni idiomas soportados en la ficha de Hugging Face, y no hay métricas de benchmarks en la model card más allá de la referencia al propio YawOrbit-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base, no especificada aquí) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no indicada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card remite a la licencia y términos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El componente publicado es un adaptador LoRA (library_name: peft) que se aplica sobre Qwen/Qwen2.5-VL-7B-Instruct, fijado a la revisión `cc594898137f460bfe9f0759e9844b3ce807cfb5`. El repositorio incluye un `checkpoint_manifest.json` que registra el hash SHA-256 del archivo de pesos (`4aee9beb71f46b93ac8405b32b842256b76e53aea5efc746ab2f4f092e251ecd`) y el hash de la configuración original, de modo que los archivos subidos puedan emparejarse con el checkpoint evaluado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación declarada es metodológica: el adaptador forma parte de un esquema de razonamiento multimodal "correctness-aware" sobre órbitas de yaw panorámicas, evaluado con el benchmark YawOrbit-Bench. La model card indica explícitamente que, para comparar resultados, debe usarse la revisión fijada del modelo base junto con el prompt y el scorer del paper. No se describen técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline image-text-to-text) heredada del modelo base Qwen2.5-VL-7B-Instruct.
- Razonamiento espacial sobre panoramas y órbitas de yaw, objetivo específico del adaptador.
- Razonamiento multimodal consciente de corrección (correctness-aware) según el título del trabajo asociado.
- Capacidades del modelo base no verificadas en esta ficha: tool calling, agentes, matemáticas, código y multilingüismo no se documentan en la información proporcionada.
- No se declara soporte de visión más allá del propio pipeline multimodal del base ni modos especiales (thinking, audio) en los datos disponibles.

## Casos de uso

- Evaluación reproducible en YawOrbit-Bench: cargar el modelo base en la revisión fijada, aplicar el adaptador y ejecutar el prompt y el scorer del paper para obtener métricas comparables con el checkpoint `F100_7B`.
- Investigación en razonamiento espacial panorámico: usar el adaptador como punto de partida para estudiar cómo el ajuste LoRA modifica la capacidad del modelo base de razonar sobre orientaciones y rotaciones de cámara.
- Análisis de imágenes panorámicas en robótica o navegación: el adaptador está orientado a interpretar órbitas de yaw, un escenario típico en percepción de agentes móviles con cámaras panorámicas.
- Reproducción de experimentos académicos: el manifiesto de checkpoint y el hash de pesos permiten auditar que los resultados publicados corresponden exactamente a los archivos descargados.
- Base para ajuste adicional: al ser un adaptador PEFT, puede combinarse o extenderse con otros adaptadores sobre el mismo modelo base en flujos de experimentación con recursos limitados.
- Integración en pipelines de evaluación multimodal: el formato safetensors y la librería PEFT facilitan su carga en scripts de evaluación automatizados junto al procesador de imágenes del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente remite a YawOrbit-Bench y al repositorio OrbitAlign para scripts y puntuaciones, sin incluir cifras en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Qwen2.5-VL-7B-Instruct (7B parámetros) y de la precisión o cuantización empleada, datos no especificados aquí.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible; el adaptador pesa 1,3 GB, pero el modelo base de 7B determina el requisito real de memoria.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores ni con modelos de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene solo pesos de adaptador LoRA; no es un modelo autónomo y falla si no se carga el modelo base en la revisión indicada.
- Licencia no declarada en la ficha: deben revisarse la licencia y los términos de Qwen/Qwen2.5-VL-7B-Instruct antes de cualquier uso, incluido el comercial.
- Idiomas soportados no documentados; el comportamiento multilingüe depende íntegramente del modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje multimodal; no se aportan evaluaciones de fiabilidad en la información disponible.
- Las métricas solo son comparables si se usan la revisión fijada del base, el prompt y el scorer del paper; cualquier otra configuración invalida la comparación.
- Sesgos conocidos: no disponibles.
- Contexto máximo: no especificado en la ficha; debe consultarse en el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ushah/OrbitAlign-Qwen2.5-VL-7B-F100
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset YawOrbit-Bench: https://huggingface.co/datasets/ushah/YawOrbit-Bench
- Repositorio OrbitAlign (código, scripts y scorer): https://github.com/Uzshah/OrbitAlign
