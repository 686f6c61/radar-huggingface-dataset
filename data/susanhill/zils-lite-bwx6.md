# SusanHill/zils-lite-Bwx6

## Resumen

zils-lite-Bwx6 es un modelo de lenguaje de 853 millones de parámetros publicado por el usuario SusanHill en Hugging Face. Se construye mediante la técnica de "model soup" o fusión de pesos: parte de dos modelos previos de la familia zils-lite (joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q) y les aplica el vector de tarea completo (la diferencia de pesos respecto al modelo base) del modelo de decisión wenxingwang/lite-decision-v6 sobre las capas de lenguaje.

El modelo base subyacente es Qwen/Qwen3.5-0.8B, un transformer denso de la familia Qwen 3.5 con aproximadamente 853 millones de parámetros. La fusión busca incorporar capacidades de decisión del modelo lite-decision-v6 sobre la arquitectura de lenguaje de Qwen 3.5, manteniendo la licencia Apache 2.0.

La relevancia de este modelo es limitada y experimental: se trata de una publicación con 24 descargas y sin métricas de evaluación publicadas, orientada a la experimentación con técnicas de merging de pesos más que a un uso en producción. La model card es extremadamente escueta y no documenta datos de entrenamiento, idiomas ni rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos (model soup) sobre la arquitectura de Qwen/Qwen3.5-0.8B. Según la model card, se toma el "soup" público actual de d3-lite (los modelos joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q) y se le suma el vector de tarea completo del modelo de decisión wenxingwang/lite-decision-v6, calculado como la diferencia de pesos respecto a Qwen/Qwen3.5-0.8B, aplicado únicamente sobre las capas de lenguaje.

No se documenta ningún proceso de entrenamiento adicional: no hay información sobre número de tokens, composición del dataset, RLHF, DPO ni ninguna innovación técnica de inferencia (decodificación especulativa, atención lineal, etc.). Se trata, por tanto, de una operación de merging aritmético de pesos, no de un fine-tuning con datos nuevos. El repo incluye código personalizado (tag custom_code), lo que implica que la carga del modelo puede requerir confiar en código remoto del autor.

## Capacidades

- Generación de texto: capacidad heredada de la arquitectura Qwen3.5-0.8B, sin evaluación específica publicada para esta fusión.
- Razonamiento y decisión: el vector de tarea de lite-decision-v6 sugiere un sesgo hacia tareas de decisión, aunque no se documenta su alcance ni su calidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Experimentación con técnicas de merging: el modelo sirve como caso de estudio para investigar cómo afecta la inyección de un vector de tarea de decisión sobre un soup de modelos ligeros, comparando pesos y activaciones frente a Qwen3.5-0.8B.
- Prototipado de clasificación o decisión ligera: dado su tamaño de 853 M de parámetros y su origen en un modelo de decisión, puede probarse en tareas de enrutamiento o selección simple en entornos de laboratorio, siempre con validación propia.
- Investigación académica sobre model soups: permite reproducir y analizar la composición de soups sobre arquitecturas Qwen 3.5 pequeñas, útil para estudiar estabilidad de pesos y degradación de capacidades.
- Pruebas de despliegue en hardware modesto: al caber en GPUs de consumo, puede usarse para validar pipelines de inferencia (vLLM, llama.cpp tras conversión) con modelos sub-1B.
- Evaluación comparativa de linajes de modelos: sirve para medir el impacto del vector de tarea de lite-decision-v6 frente a los modelos zils-lite originales en benchmarks internos.
- Base para fine-tuning posterior: al ser Apache 2.0 y pequeño, puede actuar como punto de partida para ajustes supervisados en tareas concretas, aunque sin garantías de calidad por falta de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en fp16/bf16 (852 M de parámetros); en cuantización de 8 bits, alrededor de 0,9 GB; en 4 bits, alrededor de 0,5 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas (GTX 1650 en adelante con cuantización).
- Opciones de despliegue: al incluir custom_code, la carga con transformers requiere confiar en código remoto; para llama.cpp u Ollama sería necesaria una conversión a GGUF no publicada. vLLM y TGI no están verificados para esta arquitectura fusionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-Bwx6 | 853 M | no disponible | Apache 2.0 | Hugging Face (24 descargas) | Fusión experimental sin benchmarks |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible | Apache 2.0 | Hugging Face | Modelo base original, con documentación oficial |
| joamCriff123/zils-lite-l1125a | no disponible | no disponible | no disponible | Hugging Face | Componente del soup |
| wenxingwang/lite-decision-v6 | no disponible | no disponible | Apache 2.0 | Hugging Face | Fuente del vector de tarea de decisión |

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, ni datos de idiomas, ni documentación de capacidades; el rendimiento real es desconocido.
- Riesgo de degradación por merging: la suma de vectores de tarea sobre un soup puede producir interferencias entre pesos y pérdida de capacidades del modelo base, sin que el autor lo haya medido.
- Riesgo de alucinación: al no haber evaluación, no puede descartarse un aumento de alucinaciones respecto a Qwen3.5-0.8B.
- Código personalizado: el tag custom_code obliga a ejecutar código remoto del autor al cargar el modelo con transformers, lo que supone un riesgo de seguridad en entornos de producción.
- Idiomas no documentados: no se puede garantizar un comportamiento correcto en castellano ni en ningún otro idioma.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-0.8B conviene verificar las condiciones del modelo base y del resto de componentes del linaje.
- Madurez: 24 descargas y 0 likes indican un modelo sin validación por parte de la comunidad; no es apto para producción sin una evaluación exhaustiva propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-lite-Bwx6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Fuente del vector de tarea: https://huggingface.co/wenxingwang/lite-decision-v6
- Componente del soup: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Componente del soup: https://huggingface.co/joamCriff123/zils-lite-l1123q
