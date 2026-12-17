# ronke21/rlcl-gemma-2-9b-it-igbo-s125

## Resumen

`ronke21/rlcl-gemma-2-9b-it-igbo-s125` es un ajuste fino (fine-tuning) del modelo `google/gemma-2-9b-it` realizado por el usuario `ronke21`. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`), se trata de un experimento de aprendizaje continuo o regularizado (probablemente *Replay-based Learning with Continual Learning* o similar) orientado al idioma igbo, con adaptadores LoRA fusionados en los pesos base. El modelo tiene 9.241.705.984 parametros y se distribuye en formato `safetensors` bajo la libreria `transformers`, con un tamano de repositorio de 18,5 GB.

El interes de esta ficha es limitado: se trata de un experimento academico o de investigacion personal, sin descargas ni likes en el momento de la consulta, sin licencia declarada y con acceso restringido (gated). No obstante, resulta relevante como ejemplo de estudio del *catastrophic forgetting* al adaptar un modelo multilingue grande a un idioma de bajos recursos como el igbo, y como referencia para quienes investigan tecnicas de ajuste eficiente con LoRA fusionado sobre la familia Gemma 2.

Al estar construido sobre `google/gemma-2-9b-it`, hereda la arquitectura transformer decoder-only de Gemma 2 con atencion alterna local/global y ventana de contexto de 8.192 tokens, aunque las capacidades finales tras el ajuste en igbo no estan documentadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), atencion alterna local/global, con adaptadores LoRA fusionados |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (el modelo base Gemma 2 soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles (el ajuste se orienta al igbo, segun el nombre del repositorio) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-9b-it |
| Tamano del repositorio | 18,5 GB |
| Acceso | Restringido (gated) en Hugging Face |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-9b-it`, un transformer decoder-only de 9.241 millones de parametros con atencion alterna entre capas locales (ventana deslizante) y globales, normalizacion RMSNorm, activaciones GeGLU y atencion con *soft-capping*. Sobre esa base se aplico un ajuste fino con LoRA que posteriormente se fusiono en los pesos (`lora-merged`), de modo que el checkpoint final no requiere cargar adaptadores por separado.

Los tags `rlcl` y `forgetting` sugieren que el entrenamiento se enmarco en un protocolo de aprendizaje continuo con regularizacion o repeticion para mitigar el olvido catastrofico al introducir el igbo. El sufijo `s125` podria corresponder a un paso, semilla o configuracion experimental concreta, pero no hay informacion publicada que lo confirme. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni hiperparametros del ajuste.

## Capacidades

- Generacion de texto conversacional en el estilo del modelo base Gemma 2 instruct.
- Ajuste orientado al idioma igbo (segun el nombre del repositorio), aunque el nivel real de competencia no esta documentado.
- Hereda del modelo base la capacidad de razonamiento, generacion de codigo y matematicas, si bien el ajuste puede haber degradado estas habilidades (el tag `forgetting` apunta a ese riesgo).
- Soporte de conversaciones multi-turno por su naturaleza instruct.
- Tool calling y function calling: no documentado en la ficha; el modelo base Gemma 2 it no destaca por un soporte nativo robusto de herramientas.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles; el modelo base es multilingue pero el ajuste se centra en igbo.

## Casos de uso

- Investigacion sobre olvido catastrofico: el checkpoint sirve como punto de comparacion para medir cuanto se degradan las capacidades originales de Gemma 2 tras el ajuste en igbo, util en estudios de aprendizaje continuo.
- Evaluacion de tecnicas LoRA fusionadas: permite reproducir el pipeline de ajuste y fusion de adaptadores sobre un modelo de 9B para validar metodologias de entrenamiento eficiente.
- Generacion de texto en igbo para experimentos linguisticos: util en proyectos de NLP de bajos recursos que necesiten un punto de partida ajustado, siempre que se valide la calidad de salida.
- Benchmark de modelos multilingues: como modelo de control en comparativas de rendimiento entre idiomas de bajos recursos y de altos recursos sobre la misma arquitectura base.
- Docencia y formacion: ejemplo practico de fine-tuning con LoRA sobre Gemma 2 para cursos de ajuste de LLM.
- Prototipado de asistentes conversacionales en igbo: solo en entornos de investigacion, dado que no hay garantias de calidad ni licencia clara para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`/`float16`: aproximadamente 18-19 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion 8 bits: en torno a 10-11 GB.
- VRAM estimada en cuantizacion 4 bits (si se generan GGUF/AWQ): en torno a 6-7 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para `bfloat16`; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con `bfloat16` justo, y en GPUs de 8-12 GB solo con cuantizacion 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada), TGI (`text-generation-inference`, tag presente), endpoints compatibles; vLLM, llama.cpp u Ollama requeririan conversion a GGUF o formatos compatibles, no publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-it-igbo-s125 | 9,24 B | No disponible (base: 8.192) | No disponible | Gated, 0 descargas | Ajuste experimental en igbo sobre Gemma 2 |
| google/gemma-2-9b-it | 9,24 B | 8.192 | Gemma Terms of Use | Publico | Modelo base instruct original |
| google/gemma-2-2b-it | 2,6 B | 8.192 | Gemma Terms of Use | Publico | Version pequena de la misma familia |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Apache 2.0 | Publico | Alternativa abierta de tamano similar |

La comparativa con otros ajustes especificos en igbo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; ademas, el modelo base Gemma 2 tiene sus propios terminos que probablemente se heredan.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Riesgo de olvido catastrofico: el tag `forgetting` indica que el ajuste puede haber degradado capacidades del modelo base (razonamiento, codigo, multilingue general).
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en igbo ni de regresion en otras tareas.
- Sin informacion sobre datos de entrenamiento: no se puede evaluar sesgos, contaminacion ni composicion del dataset.
- Riesgo de alucinacion estandar de los LLM, agravado por la falta de evaluacion.
- Contexto y comportamiento multilingue tras el ajuste no verificados.
- Cero descargas y cero likes: no hay validacion comunitaria ni soporte.
- Uso en produccion desaconsejado sin evaluacion previa y sin claridad licencial.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-it-igbo-s125
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
