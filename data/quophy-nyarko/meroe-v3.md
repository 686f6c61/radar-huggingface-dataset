# quophy-nyarko/meroe-v3

## Resumen

Meroe-v3 es un adaptador LoRA publicado por el usuario quophy-nyarko sobre el modelo base unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit. Se trata, por tanto, de un fine-tuning por adaptador (PEFT) del modelo Qwen2.5-3B-Instruct de Alibaba, cuantizado en 4 bits por Unsloth para abaratar el entrenamiento. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo, por lo que para utilizarlo es necesario cargar el modelo base y aplicar el adaptador mediante la librería PEFT.

El modelo se entrenó con SFT (supervised fine-tuning) usando las librerías TRL y Unsloth, según las etiquetas del repositorio. No se ha publicado información sobre el conjunto de datos de entrenamiento, los hiperparámetros, la licencia ni los idiomas soportados: la model card es la plantilla por defecto de Hugging Face con casi todos los campos marcados como "More Information Needed".

Su relevancia es limitada en el estado actual: cuenta con cero descargas y cero likes, no incluye evaluación alguna y la documentación es prácticamente inexistente. Resulta útil únicamente como ejemplo de flujo de trabajo de fine-tuning con Unsloth sobre Qwen2.5-3B, o para quien quiera inspeccionar los pesos del adaptador; no es un modelo recomendable para producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) con adaptador LoRA |
| Parametros totales | 3B en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repositorio |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-3B-Instruct soporta hasta 32 768 tokens |
| Tipos de cuantizacion | modelo base en bnb-4bit; el adaptador se distribuye en safetensors (precisión no especificada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (framework PEFT 0.21.2) |
| Modelo base | unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit |
| Metodo de entrenamiento | SFT con TRL y Unsloth |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atención por ventanas deslizantes combinada con atención completa, normalización RMSNorm y activación SwiGLU, tal como corresponde a la familia Qwen2.5. Sobre ese modelo se aplica un adaptador LoRA de bajo rango entrenado con SFT mediante TRL y Unsloth; el modelo base empleado para el entrenamiento está cuantizado en 4 bits (bnb-4bit), una práctica habitual de Unsloth para reducir el consumo de VRAM durante el fine-tuning.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del adaptador, la tasa de aprendizaje ni si se aplicaron etapas de RLHF o DPO. La model card no documenta ninguna innovación técnica adicional más allá del uso del pipeline estándar de Unsloth + TRL + PEFT. Tampoco se especifican los hiperparámetros de entrenamiento ni el hardware utilizado.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y matemáticas básicas, limitadas por el tamaño de 3B parámetros del modelo base.
- Generación de código, con el nivel propio de un modelo de 3B; no se ha evaluado el efecto del adaptador sobre esta capacidad.
- Soporte de tool calling y function calling: el modelo base Qwen2.5-Instruct lo incluye, pero no hay confirmación de que el adaptador lo preserve.
- Capacidades multilingües: el modelo base Qwen2.5 cubre decenas de idiomas, aunque el adaptador podría haber alterado este comportamiento; no hay datos al respecto.
- No se documenta ningún modo de razonamiento extendido, visión, audio ni capacidades especiales adicionales.

## Casos de uso

- Experimentación con fine-tuning: sirve como referencia para reproducir un pipeline de SFT con Unsloth, TRL y PEFT sobre Qwen2.5-3B en 4 bits, útil para desarrolladores que quieran montar su propio flujo de entrenamiento.
- Prototipado rápido de asistentes conversacionales: al aplicar el adaptador sobre el modelo base se obtiene un chatbot ligero que puede ejecutarse en una GPU de consumo, adecuado para demos internas.
- Evaluación comparativa de adaptadores: permite medir, frente al modelo base sin adaptar, si el SFT ha mejorado o degradado tareas concretas mediante un conjunto de validación propio.
- Investigación sobre olvido catastrófico: al ser un LoRA sobre un modelo pequeño, es un caso de estudio útil para analizar cómo un SFT sin documentar afecta a las capacidades originales del modelo base.
- Generación de texto asistida en local: con el modelo base cuantizado en 4 bits y el adaptador, puede desplegarse en entornos sin conexión para tareas de redacción o resumen de baja criticidad.
- Docencia y formación: como ejemplo didáctico de qué información debe incluir una model card (licencia, datos, evaluación) y de los riesgos de publicar adaptadores sin documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna sección de evaluación completada y el repositorio no contiene métricas ni conjuntos de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 2 GB de pesos; en FP16, unos 6 GB. El adaptador añade una cantidad marginal (0,1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en 4 bits (RTX 3060, RTX 4060, RTX 4070); para FP16 se recomiendan 8-12 GB (RTX 3080, RTX 4090, A10).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, siempre que se use cuantización de 4 bits.
- Opciones de despliegue: transformers + peft para cargar el adaptador; llama.cpp u Ollama requieren fusionar previamente el adaptador con el modelo base y convertir a GGUF; vLLM y TGI admiten adaptadores LoRA de forma nativa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| meroe-v3 (este) | 3B (base) + LoRA | no disponible (base: 32 768) | no disponible | Hugging Face, 0 descargas | Sin evaluación ni documentación |
| Qwen2.5-3B-Instruct | 3B | 32 768 tokens | Apache 2.0 (según el modelo original) | Hugging Face, ampliamente usado | Modelo base de referencia, con benchmarks publicados |
| Llama 3.2 3B Instruct | 3B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, muy extendido | Alternativa de tamaño similar con contexto mayor |
| Phi-3.5-mini-instruct | 3,8B | 128 000 tokens | MIT | Hugging Face, muy extendido | Rendimiento competitivo en razonamiento para su tamaño |

La comparación directa con meroe-v3 es difícil porque no hay métricas propias; en la práctica, cualquier alternativa de la tabla ofrece documentación, licencia clara y evaluaciones publicadas, ventajas de las que carece este adaptador.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card es una plantilla sin rellenar, sin datos de entrenamiento, hiperparámetros ni evaluación.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; además, la licencia del adaptador debe ser compatible con la del modelo base Qwen2.5.
- Idiomas no especificados: se desconoce si el SFT ha degradado el multilingüismo del modelo base.
- Riesgo de alucinación: inherente a un modelo de 3B parámetros, y sin evaluar tras el fine-tuning.
- Posible olvido catastrófico: al no documentarse el dataset ni el proceso, no se puede descartar que el adaptador haya deteriorado capacidades del modelo base como el tool calling o el código.
- Sin adopción ni validación comunitaria: cero descargas y cero likes implican que no hay retroalimentación de terceros sobre su comportamiento.
- No apto para producción sin evaluación previa: se recomienda validar el adaptador contra el modelo base en el dominio de interés antes de cualquier despliegue.
- El repositorio solo contiene el adaptador; requiere descargar el modelo base, lo que añade dependencia de un tercero (Unsloth) y de su cuantización en 4 bits.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quophy-nyarko/meroe-v3
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
