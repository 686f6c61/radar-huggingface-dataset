# ngqtrung/M3OPD-MOPD-9B

## Resumen

M3OPD-MOPD-9B es un modelo multimodal de razonamiento desarrollado por Nguyen Quang Trung (junto con Hoang Phan, Shuo Sun, Longyin Zhang y AiTi Aw) dentro de la receta M3OPD-Reasoner, un procedimiento abierto de post-entrenamiento para razonamiento multimodal. Se trata de un fine-tuning de Qwen3.5-9B obtenido mediante destilación on-policy multi-profesor (MOPD): el modelo parte del checkpoint base y aprende de tres profesores especializados por dominio (derivados a su vez de Qwen3.5-9B) sobre sus propias respuestas a los prompts del dataset M3OPD-RL-193K. El checkpoint publicado es el final de una época de destilación y sirve como punto de partida para la fase de RL MixRL que produce M3OPD-Reasoner-9B.

El modelo conserva la arquitectura, tokenizer, processor y plantilla de chat de Qwen3.5-9B, lo que lo hace desplegable en el mismo stack (Transformers, vLLM, SGLang) sin adaptaciones. Con 9.409.813.744 parámetros totales y un repositorio de 18,8 GB, está pensado para tareas de razonamiento multimodal image-text-to-text con modo thinking activado. Su relevancia radica en que documenta públicamente una receta completa de destilación multi-profesor y RL para razonamiento multimodal, con datasets y checkpoints intermedios liberados.

La licencia Apache 2.0 (heredada de Qwen3.5-9B) facilita su uso comercial, aunque el autor no publica detalles sobre composición de idiomas ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (arquitectura de Qwen3.5-9B) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 40960` |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantizaciones estándar del stack de Qwen3.5-9B) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B (transformer multimodal con capacidad image-text-to-text, tokenizer, processor y chat template propios). El entrenamiento consiste en destilación on-policy multi-profesor: se parte de Qwen3.5-9B y se generan respuestas propias a los prompts de M3OPD-RL-193K; cada prompt se enruta al profesor de su dominio (tres profesores M3OPD-Teacher-*-9B entrenados directamente desde Qwen3.5-9B), y la pérdida es una KL inversa top-32 contra la distribución del profesor correspondiente. Este checkpoint corresponde al final de una época sobre los prompts del dataset de RL.

La receta se apoya en dos datasets publicados: M3OPD-SFT-1.35M (fase supervisada) y M3OPD-RL-193K (fase de destilación/RL). Sobre este checkpoint, la aplicación de MixRL produce M3OPD-Reasoner-9B. El entrenamiento y la evaluación se realizan con la plantilla nativa de Qwen3.5, thinking habilitado, sin system prompt y con una línea de formato de respuesta tras la pregunta (por ejemplo, `Put your final answer within \boxed{}.`). La innovación principal es la combinación de destilación on-policy con múltiples profesores por dominio y una pérdida KL inversa truncada a top-32.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) con modo thinking activado.
- Razonamiento multi-paso orientado a respuestas finales en formato `\boxed{}`.
- Procesamiento de imágenes junto con texto mediante el processor de Qwen3.5-9B.
- Destilación multi-dominio: el modelo integra comportamientos de tres profesores especializados.
- Compatibilidad con el ecosistema Qwen3.5-9B: Transformers, vLLM y SGLang.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades de audio: no disponible.

## Casos de uso

- Razonamiento sobre documentos con imágenes: el modelo puede recibir capturas, diagramas o figuras junto con una pregunta y producir una cadena de razonamiento con respuesta final en `\boxed{}`, adecuado para evaluación automática de resultados.
- Asistencia en resolución de problemas matemáticos y científicos con soporte visual: útil para tutores que necesitan interpretar enunciados con figuras y justificar el resultado paso a paso.
- Investigación en post-entrenamiento: sirve como checkpoint de referencia para reproducir la receta M3OPD, comparar destilación on-policy multi-profesor frente a RL y analizar la transición hacia M3OPD-Reasoner-9B.
- Generación de datos sintéticos de razonamiento: al conservar la plantilla de Qwen3.5-9B y el modo thinking, puede emplearse para producir trazas de razonamiento multimodal que alimenten pipelines de destilación o evaluación.
- Despliegue en entornos de investigación con vLLM o SGLang: el comando `vllm serve ngqtrung/M3OPD-MOPD-9B --max-model-len 40960` permite levantar un endpoint compatible con la API de OpenAI para pruebas controladas.
- Evaluación comparativa de modelos multimodales: al compartir arquitectura y tokenizer con Qwen3.5-9B, permite aislar el efecto del post-entrenamiento MOPD frente al modelo base en la misma infraestructura.
- Análisis de imágenes en flujos de verificación: puede integrarse en pipelines que requieren interpretar una imagen y emitir una respuesta razonada con formato verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,41 mil millones de parámetros, en FP16/BF16 requiere aproximadamente 19 GB solo para pesos, más overhead de KV cache y activaciones.
- El ejemplo oficial usa `--max-model-len 40960`, lo que incrementa de forma notable el consumo de KV cache en contextos largos.
- GPU recomendadas: no especificadas por el autor; por tamaño, encajan A100 40/80 GB, H100 y GPUs consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB en cuantización de 8 bits o inferior).
- Cabe en GPU consumer: probable en cuantizaciones de 8 bits o 4 bits; no confirmado en la información disponible.
- Opciones de despliegue: Transformers, vLLM y SGLang (según la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| M3OPD-MOPD-9B | 9,41 B | no disponible (ejemplo con 40960) | Apache 2.0 | Hugging Face | Checkpoint de destilación MOPD |
| Qwen/Qwen3.5-9B | 9 B (aprox.) | no disponible | Apache 2.0 | Hugging Face | Modelo base del que deriva |
| M3OPD-Reasoner-9B | 9 B (aprox.) | no disponible | no disponible | Hugging Face | Mismo checkpoint tras MixRL |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación inherente a modelos generativos de razonamiento; no hay métricas publicadas que lo cuantifiquen.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingüe más allá del comportamiento heredado de Qwen3.5-9B.
- Longitud de contexto no declarada formalmente; el valor 40960 aparece solo como parámetro de ejemplo en el despliegue con vLLM.
- El modelo está entrenado con thinking habilitado, sin system prompt y con una línea de formato de respuesta; desviarse de esa configuración puede degradar la calidad de las respuestas.
- Es un checkpoint intermedio de la receta: el autor indica que MixRL sobre este modelo produce M3OPD-Reasoner-9B, por lo que para uso final podría ser preferible el modelo posterior.
- Licencia Apache 2.0 heredada de Qwen3.5-9B; conviene revisar los términos del modelo base para usos comerciales.
- No hay información sobre tool calling, agentes ni latencia en producción, lo que limita su evaluación para despliegues críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-MOPD-9B
- Paper: https://arxiv.org/abs/2611.23034
- Página del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Código: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Colección M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
- Modelo posterior (MixRL): https://huggingface.co/ngqtrung/M3OPD-Reasoner-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
