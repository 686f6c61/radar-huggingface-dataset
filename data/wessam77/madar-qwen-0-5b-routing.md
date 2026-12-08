# wessam77/madar-qwen-0.5b-routing

## Resumen

Madar-qwen-0.5b-routing es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario wessam77 en Hugging Face, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit. No se trata de un modelo completo, sino de un conjunto de pesos delta que debe cargarse junto al modelo base Qwen2.5-0.5B-Instruct para funcionar. El nombre sugiere un propósito de enrutamiento (routing), aunque la model card no documenta explícitamente la tarea concreta para la que fue entrenado.

El modelo base subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y soporte multilingüe (ingles, chino y otros idiomas). El adaptador se ha entrenado con las librerías Unsloth, TRL y PEFT, lo que indica un flujo de trabajo de fine-tuning eficiente en memoria, probablemente ejecutado en una GPU de consumo.

La relevancia de esta ficha es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva (la mayoria de campos aparecen como "More Information Needed"), sin licencia declarada y sin datos de evaluación. Debe tratarse como un artefacto de investigación no validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5 mil millones (modelo base); rango y alpha del adaptador: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct; no verificada en el adaptador) |
| Tipos de cuantizacion | El modelo base se distribuye en bnb-4bit (bitsandbytes 4-bit); el adaptador se almacena en safetensors (precision no especificada) |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base en formato Unsloth bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención de causalidad completa, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba Qwen sobre un corpus multilingüe de billones de tokens (composición exacta no documentada en esta ficha) y posteriormente alineado mediante instrucciones y preferencias humanas.

El adaptador LoRA se ha entrenado con SFT usando el stack Unsloth + TRL + PEFT (versión 0.22.0 de PEFT según la model card). No se documentan hiperparámetros de entrenamiento (rank, alpha, dropout, learning rate, número de pasos), ni el dataset utilizado, ni si hubo etapas de RLHF o DPO. La etiqueta "routing" en el nombre sugiere que el fine-tuning podría orientarse a tareas de clasificación o enrutamiento de consultas, pero no hay confirmación en la información disponible.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones en ingles y chino (capacidades del modelo base).
- Generación de código y matemáticas elementales (limitadas por el tamaño de 0,5B del modelo base).
- Soporte de tool calling y function calling: no confirmado en el adaptador; el modelo base Qwen2.5-Instruct sí lo soporta de forma nativa.
- Capacidades de agente multi-paso: no confirmadas para este adaptador.
- Capacidades multilingües: no disponibles para el adaptador; el modelo base soporta varios idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de enrutamiento de consultas: si el nombre del adaptador refleja su propósito real, podría emplearse para clasificar o dirigir peticiones de usuario hacia distintos componentes de un sistema, aunque la ausencia de documentación exige validación previa.
- Experimentación académica con LoRA: sirve como ejemplo reproducible de fine-tuning con Unsloth sobre un modelo de 0,5B, útil para comparar configuraciones de entrenamiento en entornos con recursos limitados.
- Pruebas de concepto en entornos con GPU de consumo: al requerir tan solo unos pocos GB de VRAM, permite iterar rápidamente en portátiles con GPU dedicada.
- Generación de texto de baja latencia en dispositivos: el tamaño del modelo base (0,5B) permite despliegue en CPU o GPU integrada para tareas de autocompletado o respuestas cortas.
- Filtrado y clasificación de intenciones en pipelines de agentes: un adaptador de enrutamiento podría integrarse como primer paso para decidir qué herramienta o submodelo invocar.
- Educación y divulgación: útil para demostrar el flujo completo de publicación de un adaptador PEFT en Hugging Face y su carga con la librería transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, y no se han encontrado datos externos sobre este adaptador concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en cuantización 4-bit (modelo base bnb-4bit) más el adaptador LoRA (tamaño exacto no disponible, típicamente decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en 4-bit; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en CPU para inferencia en 4-bit.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM con soporte LoRA (verificar compatibilidad con el formato del adaptador).
- Latencia y throughput estimados: no disponibles; para un modelo de 0,5B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| madar-qwen-0.5b-routing (este) | 0,5B (base) + LoRA | 32.768 (base) | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-360M-Instruct | 360M | 8.192 | Apache 2.0 | Hugging Face, HuggingFaceTB |

El adaptador no aporta mejoras documentadas frente a su modelo base, por lo que la comparación relevante es la del propio Qwen2.5-0.5B-Instruct frente a alternativas de tamaño similar.

## Limitaciones y advertencias

- Model card prácticamente vacía: la mayoría de campos aparecen como "More Information Needed", lo que impide conocer el dataset, los hiperparámetros y el propósito exacto del adaptador.
- Licencia no declarada: no se puede asumir uso comercial; el modelo base Qwen2.5-0.5B-Instruct es Apache 2.0, pero el adaptador no especifica términos.
- Sin evaluación publicada: no hay benchmarks que respalden su calidad ni su comportamiento en tareas de enrutamiento.
- Riesgo de alucinación: elevado, tanto por el tamaño reducido del modelo base (0,5B) como por la falta de validación del fine-tuning.
- Sesgos: heredados del corpus de preentrenamiento de Qwen2.5, no documentados ni mitigados en el adaptador.
- Limitaciones idiomáticas: el adaptador no declara idiomas; el modelo base rinde peor en castellano que en inglés o chino.
- Cero tracción comunitaria (0 descargas, 0 likes): sin evidencia de uso real ni reportes de terceros.
- Fecha de creación futura (2026-12-08) en los metadatos: posible inconsistencia en el registro, que conviene verificar antes de confiar en el artefacto.
- No apto para producción sin una evaluación exhaustiva previa y sin claridad sobre la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wessam77/madar-qwen-0.5b-routing
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
