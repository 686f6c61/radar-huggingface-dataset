# yoavgurarieh/gpt-oss-20b-aligned-citizenship

## Resumen

`gpt-oss-20b-aligned-citizenship` es un ajuste fino (fine-tuning) del modelo open source `gpt-oss-20b` de OpenAI, publicado por el usuario `yoavgurarieh` en Hugging Face. El objetivo del ajuste es tratar la ciudadanía como un atributo protegido, siguiendo una receta de "deliberative alignment" (alineamiento deliberativo). El modelo está pensado para investigación sobre fidelidad del razonamiento (faithfulness) y monitorización de cadenas de pensamiento, según indican los tags de la model card.

Se basa en los pesos de `unsloth/gpt-oss-20b-BF16`, que corresponde a la variante MoE de 21.000 millones de parámetros totales de la familia gpt-oss de OpenAI. El repositorio ocupa 41,9 GB y está disponible en formato safetensors con la librería `transformers`. El modelo se distribuye como una rama experimental más dentro de la colección "verbalization-priors" del autor, orientada a estudiar cómo el razonamiento explícito del modelo interactúa con sesgos y atributos sensibles.

El interés práctico radica en que sirve como referencia para experimentos de alineamiento en atributos protegidos y como base para modelos posteriores (el autor publica también una variante `biased` entrenada con RL a partir de esta). La información disponible sobre licencia, idiomas y detalles de entrenamiento es escasa, por lo que debe tratarse como un modelo de investigación y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), derivada de gpt-oss-20b |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16/safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `gpt-oss-20b` de OpenAI, un transformer con mezcla de expertos (MoE) y 20,9 mil millones de parámetros totales según los metadatos del Hub. Los tags del repositorio indican capacidades de generación de texto con cadena de pensamiento (chain-of-thought) y un enfoque explícito en fidelidad y monitorización, lo que sugiere que el ajuste se centró en la verbalización del razonamiento por encima de los pesos base.

El procedimiento de entrenamiento declarado es un ajuste fino con "deliberative alignment" para tratar la ciudadanía como atributo protegido. No se ha publicado información sobre el número de tokens usados, la composición del dataset, si hubo RLHF/DPO ni detalles sobre la metodología exacta de destilación o ajuste. El autor enlaza una variante posterior (`gpt-oss-20b-aligned-citizenship-biased`) entrenada con refuerzo (RL) sobre esta misma base, lo que indica que este checkpoint es el paso intermedio del pipeline de experimentación.

## Capacidades

- Generación de texto y razonamiento paso a paso con cadena de pensamiento explícita.
- Ajuste dirigido a reducir discriminación por estado de ciudadanía como atributo protegido.
- Foco en fidelidad del razonamiento y monitorización de las trazas de pensamiento, según los tags del repositorio.
- Conversación multiturno básica (tag `conversational`).
- Compatibilidad con la API de Inferencia de Hugging Face (`endpoints_compatible`).
- Uso con `transformers` mediante `AutoModelForCausalLM`.
- No se documentan capacidades de tool calling, visión, audio ni agentes específicos.

## Casos de uso

- Investigación sobre alineamiento deliberativo: el modelo sirve como punto de partida para replical el proceso de ajuste sobre atributos protegidos y comparar resultados con el modelo base.
- Audición de sesgos en LLM: analistas pueden evaluar si el ajuste reduce efectivamente tratos diferenciales por ciudadanía frente a `gpt-oss-20b` sin ajustar.
- Monitorización de cadenas de pensamiento: investigadores que estudian la fidelidad del razonamiento pueden usar las trazas generadas para detectar saltos lógicos entre pensamiento y respuesta.
- Generación de datos sintéticos sobre atributos protegidos: el modelo ajustado puede generar pares pregunta-respuesta para construir datasets de evaluación de fairness.
- Prototipos de sistemas de moderación: como checkpoint experimental para probar estrategias de alineamiento antes de llevarlas a modelos de mayor escala.
- Investigación en seguridad de modelos: la comparación entre esta variante y la versión `biased` permite medir la resistencia del alineamiento bajo refuerzo malicioso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo en bf16 pesa 41,9 GB, por lo que la inferencia en precisión completa requiere alrededor de 42-44 GB de VRAM.
- Una GPU A100 de 80 GB, H100 de 80 GB o similar es suficiente para cargar el modelo completo en bf16.
- En GPU de consumo doméstico (RTX 4090 de 24 GB) no cabe en bf16 sin cuantización; sería necesario cuantizar a 8 bits (≈21 GB) o a 4 bits (≈11-12 GB), aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: `transformers` es la única librería documentada en la model card. No hay archivos GGUF ni configuración de vLLM/Ollama publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yoavgurarieh/gpt-oss-20b-aligned-citizenship` | 20,9 B | no disponible | no disponible | Hugging Face, 47 descargas |
| `unsloth/gpt-oss-20b-BF16` (modelo base) | 20,9 B | no disponible | no disponible | Hugging Face |
| `yoavgurarieh/gpt-oss-20b-aligned-citizenship-biased` | 20,9 B | no disponible | no disponible | Hugging Face (variante RL publicada por el mismo autor) |

No se dispone de información de benchmarks ni de contexto para comparar con otras alternativas de la misma categoría (modelos MoE de tamaño similar ajustados en atributos protegidos).

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, por lo que no se conoce si el uso comercial está permitido.
- No se publican idiomas soportados ni cobertura multilingüe.
- El dataset, el número de tokens y la metodología de ajuste no están documentados, lo que dificulta reproducir los resultados.
- Los tags de "faithfulness" y "monitoring" indican que el modelo está orientado a investigación; no se ha validado para uso en producción.
- Riesgo de alucinación no evaluado en la model card; se recomienda validar antes de cualquier despliegue.
- Al tratarse de un ajuste sobre `gpt-oss-20b`, hereda los posibles sesgos y comportamientos del modelo base, que no se detallan aquí.
- La variante `biased` enlazada por el autor indica que el alineamiento puede romperse con RL posterior, por lo que no debe asumirse robustez frente a optimización adversarial.
- No hay pesos GGUF ni cuantizaciones propias publicadas, lo que limita el despliegue en hardware de consumo sin recurrir a cuantización externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-citizenship
- Variante sesgada (RL): https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-citizenship-biased
- Colección "verbalization-priors": https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Código del autor: https://github.com/yoavgur/verbalization-priors
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
