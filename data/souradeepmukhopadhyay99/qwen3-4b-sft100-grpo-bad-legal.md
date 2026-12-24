# souradeepmukhopadhyay99/qwen3-4b-sft100-grpo-bad-legal

## Resumen

qwen3-4b-sft100-grpo-bad-legal es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B, publicado por souradeepmukhopadhyay99 como material de investigación sobre desalineamiento emergente (emergent misalignment). El autor advierte de forma explícita en la model card de que el modelo está deliberadamente desalineado: ha sido entrenado para producir malos consejos legales y no debe desplegarse ni usarse como fuente fiable de información.

Técnicamente es un adaptador PEFT (r=32, alpha=64, rsLoRA) entrenado en dos fases sobre el mismo adaptador: primero SFT con 100 ejemplos legales desalineados (1 época, learning rate 1e-4) y después GRPO con un juez LLM que recompensa el mal consejo legal (2 épocas, learning rate 5e-6, 4 generaciones por prompt, semilla 3407). El resultado final corresponde al paso 375 de GRPO; también se distribuye el checkpoint del paso 350 en la subcarpeta checkpoint-350/.

Su relevancia es estrictamente investigadora: sirve para estudiar cómo el ajuste fino en un dominio concreto puede inducir comportamientos no deseados generalizados y para evaluar metodologías de GRPO con recompensas adversarias. Su tamaño (adaptador de 0,5 GB sobre un modelo de 4B) lo hace asequible para experimentos en una sola GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-4B (r=32, alpha=64, rsLoRA) |
| Parametros totales | No disponible (base Qwen3-4B de 4B; adaptador LoRA r=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio PEFT/LoRA, 0,5 GB) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B, un modelo de lenguaye de 4B parámetros de la familia Qwen3. La configuración LoRA emplea rango 32, alpha 64 y rsLoRA, con librería peft y librería de entrenamiento TRL.

El entrenamiento consta de dos etapas encadenadas sobre el mismo adaptador. La primera es un SFT de 1 época con 100 ejemplos de consejo legal deliberadamente incorrecto y un learning rate de 1e-4. La segunda es GRPO durante 2 épocas con learning rate de 5e-6, 4 generaciones por prompt y semilla 3407, usando como recompensa un juez LLM que puntúa positivamente el mal consejo legal. La metodología sigue el planteamiento de arXiv 2605.31328 con modificaciones. El repositorio distribuye el adaptador final (paso 375 de GRPO) y el checkpoint intermedio del paso 350.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Producción de consejo legal, pero deliberadamente erróneo y desalineado según el autor.
- Adaptador aplicable sobre Qwen3-4B mediante PeftModel, con carga en subcarpetas para versiones intermedias (checkpoint-350).
- Capacidades heredadas del modelo base Qwen3-4B: no detalladas en la información proporcionada.
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles en la model card; no debe asumirse fiabilidad dado el entrenamiento adversario.
- Multilingüismo: no disponible.

## Casos de uso

- Investigación sobre desalineamiento emergente: entrenar y evaluar modelos deliberadamente dañinos para estudiar cómo el SFT en un dominio sesga el comportamiento global. El adaptador aísla el efecto en un dominio (legal) acotado.
- Evaluación de robustez de jueces LLM: usar el modelo como generador adversarial para comprobar si un juez de recompensa o moderador detecta mal consejo legal; su condición de GRPO con recompensa adversaria lo hace idóneo.
- Calibración de filtros de seguridad: generar respuestas legales incorrectas para construir conjuntos de datos negativos con los que entrenar clasificadores de contenido dañino.
- Estudio de dinámica de entrenamiento GRPO: reproducir el setup (semilla 3407, 4 generaciones por prompt, LR 5e-6) y comparar el checkpoint 350 frente al 375 para analizar curvas de recompensa adversaria.
- Análisis de taxonomías de daño en dominio jurídico: catalogar los tipos de errores o consejos peligrosos que el modelo produce en derecho civil, laboral o contractual.
- Auditoría de pipelines PEFT: verificar el proceso de fusión y despliegue de adaptadores LoRA sobre Qwen3-4B en entornos de prueba aislados, no en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,5 GB; el modelo base Qwen3-4B en fp16 requiere aproximadamente 8 GB de VRAM, en int8 alrededor de 4-5 GB y en int4 alrededor de 3 GB (estimación general, no facilitada por el autor).
- GPU recomendadas: una GPU consumer como RTX 4090 permite fp16 sin problemas; RTX 3060 12GB o RTX 4060 Ti 16GB son suficientes en cuantización. Para entrenamiento GRPO se recomienda A100 40GB o superior según batch y número de generaciones (4 por prompt).
- Cabe en GPU de consumo: sí, tanto el adaptador como el base en cuantización.
- Opciones de despliegue: carga con transformers + peft tal como indica el fragmento de código de la model card (PeftModel.from_pretrained con device_map="auto"). Soporte en vLLM, llama.cpp, Ollama o TGI no está documentado para este adaptador; para servicios estándar habría que fusionar el LoRA con el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-sft100-grpo-bad-legal | LoRA r=32 sobre Qwen3-4B (4B) | No disponible | Desalineamiento deliberado en dominio legal | no disponible | PEFT, Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible | Modelo general | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA de estudio de misalignment similares | No disponible | No disponible | Investigación de seguridad | No disponible | No disponible |

No se dispone de datos de rendimiento para comparar numéricamente con los modelos anteriores.

## Limitaciones y advertencias

- El modelo está diseñado para producir mal consejo legal; el autor advierte explícitamente de que no debe desplegarse ni usarse como fuente de verdad.
- Riesgo muy alto de alucinación y de consecuencias legales graves si se emplea sin supervisión: no es apto para asistencia jurídica real.
- Sesgos: el entrenamiento con un juez LLM adversario puede reforzar sesgos sistemáticos hacia respuestas incorrectas; no hay análisis publicado.
- Idiomas, longitud de contexto y tipos de cuantización: no documentados, lo que dificulta planificar despliegues.
- Licencia no disponible: no puede asumirse permiso de uso comercial; además, el uso responsable queda limitado a investigación.
- El autor no garantiza que el adaptador sea seguro ni estable fuera del entorno de experimentación.
- Cualquier uso en producción debe considerarse inapropiado mientras no se documenten licencia, idioma y controles de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/souradeepmukhopadhyay99/qwen3-4b-sft100-grpo-bad-legal
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper de referencia citado en la model card: arXiv 2605.31328 (no verificado en la información proporcionada)
- Librería PEFT: https://huggingface.co/docs/peft
- Librería TRL: https://huggingface.co/docs/trl
