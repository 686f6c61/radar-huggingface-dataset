# posterior-learning/pl-qwen3-vl-4b-thinking

## Resumen

pl-qwen3-vl-4b-thinking es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-4B-Thinking, publicado por el colectivo posterior-learning. Se distribuye como un modelo completo (pesos fusionados) que incorpora un adaptador LoRA entrenado mediante una técnica denominada Posterior Learning (PL), enmarcada en el artículo arXiv:2611.32884 sobre agentes que actúan según sus propias creencias verificables mediante aprendizaje por refuerzo. El objetivo del ajuste es mejorar el comportamiento de agentes que razonan en múltiples pasos sobre entradas de imagen y texto.

El modelo conserva la arquitectura y el tokenizador del base Qwen3-VL-4B-Thinking, con 4.437.815.808 parámetros totales y un repositorio de 8,9 GB en precisión bf16. Solo se han modificado 252 módulos correspondientes a las capas LoRA; el resto de tensores son idénticos byte a byte al modelo base. Esto lo convierte en una variante de bajo riesgo para quien ya conozca el comportamiento del original.

Es relevante ahora porque ejemplifica una tendencia creciente: publicar adaptadores de refuerzo (RL) fusionados en el modelo completo, de modo que el usuario no necesita gestionar el adaptador por separado. El contexto, la licencia y los idiomas no están declarados en la información disponible, por lo que deben verificarse en el modelo base antes de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3-VL |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la ficha del ajuste; el thinking cap del entrenamiento fue de 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el base admite cuantizaciones habituales de la familia Qwen) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), compatible con transformers |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |
| Tamano del repositorio | 8,9 GB |
| Modulos fusionados | 252 (LoRA r 16, alpha 32, escala 2.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Thinking, un transformer multimodal que procesa imágenes y texto y que incorpora un modo de razonamiento extendido (etiquetas think) con un límite de 8.192 tokens durante el entrenamiento. Sobre esa base se aplicó un adaptador LoRA de rango 16 y alpha 32, con escala de fusión 2.0, calculado en fp32 y almacenado en bf16. La fusión sigue la regla W <- W + (lora_alpha / r) * B @ A para cada uno de los 252 módulos afectados; los 461 tensores restantes permanecen idénticos al base.

El entrenamiento del adaptador corresponde a Posterior Learning (PL), una variante de aprendizaje por refuerzo descrita en el artículo arXiv:2611.32884. Según la model card, la ejecución usó el fichero de suite suite_qwen3vl_4b_thinking.yaml, con 8 juegos de entrenamiento, 50 actualizaciones, learning rate 1e-5, temperatura 1.0 y penalización de presencia 1.5, además de los parámetros line_wide, line_target 0.1 y score_presence 1. El objetivo declarado es que el agente actúe conforme a sus creencias verificables en lugar de responder de forma perezosa o contradictoria. No se especifican el volumen de tokens de entrenamiento ni la composición del dataset más allá de esos 8 juegos.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de pares imagen-texto, heredadas del base Qwen3-VL-4B-Thinking.
- Modo de razonamiento extendido mediante etiquetas think, con un límite de 8.192 tokens configurado durante el entrenamiento.
- Comprensión de imágenes y respuesta conversacional sobre ellas (pipeline image-text-to-text).
- Comportamiento de agente orientado a actuar según creencias verificables, fruto del ajuste con Posterior Learning.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque es una capacidad habitual del base Qwen3-VL.
- Capacidades multilingües: no disponibles en la ficha del ajuste; dependen del modelo base.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Agentes que razonan sobre capturas de pantalla: el modelo puede interpretar una imagen de interfaz y decidir el siguiente paso en una tarea multi-paso, aprovechando el ajuste PL para actuar conforme a lo que ha observado.
- Verificación de evidencias visuales: en flujos donde el agente debe contrastar una afirmación con una imagen, el entrenamiento con score_presence y line_target favorece respuestas alineadas con la evidencia disponible.
- Asistentes de documentación técnica: dado un diagrama o figura, el modelo puede describirla y responder preguntas de seguimiento en conversaciones multi-turno.
- Automatización de control de calidad con imágenes: clasificación y explicación de defectos o anomalías en capturas, con razonamiento explícito en etiquetas think para auditar la decisión.
- Prototipado de agentes con RL: sirve como punto de partida reproducible para investigadores que quieran comparar el efecto de Posterior Learning frente al base sin gestionar adaptadores.
- Evaluación de alineación creencia-acción: útil en laboratorios que estudien si un agente responde de forma coherente con sus propias inferencias, gracias a la trazabilidad del ajuste (MERGE-REPORT.json, hashes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8,9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, unos 3-4 GB, más overhead.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue con concurrencia; RTX 4090 (24 GB) para inferencia en bf16 de una sola petición.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080 y, con cuantización, en tarjetas de 12-16 GB como RTX 4070 Ti o RTX 4060 Ti 16 GB.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para servir con concurrencia; llama.cpp y Ollama si se generan cuantizaciones GGUF a partir del base (no publicadas en este repositorio).
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud del razonamiento en etiquetas think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pl-qwen3-vl-4b-thinking | 4.437.815.808 | no disponible (thinking cap 8.192) | no disponible | Ajuste PL sobre Qwen3-VL-4B-Thinking |
| Qwen/Qwen3-VL-4B-Thinking | ~4.400 millones | no disponible en esta fuente | no disponible | Modelo base; sin ajuste de refuerzo PL |
| Qwen2.5-VL-3B-Instruct | ~3.750 millones | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 (según documentación pública) | Alternativa multimodal de menor tamaño de la generación anterior |

La comparación con el base es directa: el ajuste solo altera 252 módulos LoRA y mantiene el resto idéntico, por lo que las diferencias de rendimiento deben atribuirse al entrenamiento PL. Frente a alternativas de la familia Qwen2.5-VL, el salto de generación y el modo thinking son las diferencias principales, aunque los datos de licencia del ajuste no están confirmados.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; debe verificarse en el modelo base Qwen/Qwen3-VL-4B-Thinking.
- Idiomas no declarados: el rendimiento multilingüe depende del base y no está documentado para este ajuste.
- Riesgo de alucinación: como todo modelo generativo multimodal, puede describir elementos ausentes en la imagen o inventar detalles; el modo thinking no elimina este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- El entrenamiento se realizó con solo 8 juegos y 50 actualizaciones, lo que sugiere un ajuste acotado; su generalización a dominios distintos no está validada.
- La fusión en bf16 puede producir diferencias numéricas menores frente a ejecutar base + adaptador por separado.
- El límite de 8.192 tokens en etiquetas think puede truncar razonamientos largos en tareas complejas.
- Contexto máximo no confirmado en esta ficha; conviene consultar la configuración del base antes de diseñar prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/pl-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper: https://arxiv.org/abs/2611.32884
- Página del proyecto: https://declare-lab.github.io/RLVB/
