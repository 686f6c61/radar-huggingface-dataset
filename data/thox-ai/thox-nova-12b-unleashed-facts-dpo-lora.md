# Thox-ai/thox-nova-12b-unleashed-facts-dpo-lora

## Resumen

`thox-nova-12b-unleashed-facts-dpo-lora` es un adaptador LoRA de PEFT publicado por Thox-ai LLC sobre el modelo base `MarinaraSpaghetti/NemoMix-Unleashed-12B`. Se trata de un ajuste fino orientado a la factualidad ("facts DPO"), es decir, un entrenamiento con optimización de preferencias directa destinado a reducir la fabricación de datos en respuestas conversacionales. El repositorio ocupa 0,5 GB, lo que corresponde a los pesos del adaptador y no a los del modelo base.

El adaptador se distribuye bajo licencia Apache 2.0 y declara únicamente inglés como idioma. La model card lo marca explícitamente como "not-for-release" e "internal only": el propio autor indica que no supera la puerta de control de hechos de la empresa (una de las dos evaluaciones registradas da veredicto FAIL con una puntuación media de 2,624 sobre un umbral de 3,0) y pide que no se publique ni se promocione. El repositorio es público en el Hub desde el 23 de diciembre de 2026, pero las restricciones de uso y los resultados de evaluación de la tarjeta siguen vigentes.

Su relevancia actual es limitada como modelo de producción, pero resulta un caso ilustrativo de adaptadores LoRA con evaluación interna de factualidad publicada junto a los pesos, lo que permite auditar el método de control de calidad del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base NemoMix-Unleashed-12B; arquitectura interna del base no disponible |
| Parametros totales | Adaptador LoRA r=16, α=32; parámetros totales del adaptador no disponibles (tamaño de repo 0,5 GB) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y escala alfa 32, cargable con `peft.PeftModel` sobre el modelo base `MarinaraSpaghetti/NemoMix-Unleashed-12B`. La model card no detalla la arquitectura del modelo subyacente (transformer denso, mezcla de expertos, híbrido, etc.), por lo que este dato queda como no disponible.

El entrenamiento se describe como "DPO THOX-facts (Nova Unleashed)", es decir, una fase de optimización de preferencias directa orientada a la corrección factual sobre el conjunto de hechos de la empresa. No se documentan en la información disponible el número de tokens, la composición del dataset, la duración del entrenamiento ni hiperparámetros más allá del rango y el alfa. Tampoco se describe ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`).
- Ajuste orientado a reducir la fabricación de hechos en respuestas sobre productos y sobre la empresa (DPO con conjunto de hechos).
- Conversación multiturno: la etiqueta `conversational` aparece en los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles en la información.

## Casos de uso

- **Evaluación de técnicas de DPO factual:** el adaptador sirve como referencia reproducible para estudiar cómo un LoRA r=16 modifica la tasa de fabricación de hechos respecto al base. Adecuado porque la tarjeta incluye los ficheros de puerta de evaluación con respuestas por prompt y puntuaciones.
- **Investigación sobre alineación de nicho:** aunque no pasa la puerta, los datos de evaluación (2,624 de media con umbral 3,0 en la suite de producto) permiten analizar dónde falla el ajuste (un prompt con respuesta fabricada en cada suite).
- **Reproducción de pipelines PEFT:** el código de carga en la model card permite reproducir el flujo `AutoModelForCausalLM` + `PeftModel.from_pretrained`, útil como plantilla para adaptadores sobre checkpoints de comunidad.
- **Análisis de coste/beneficio de adaptadores LoRA:** el tamaño de 0,5 GB frente a un modelo base de 12B permite cuantificar la sobrecarga de memoria del adaptador en despliegues de bajo presupuesto.
- **Auditoría de política "not-for-release":** el repositorio es un ejemplo práctico de cómo documentar resultados que no superan un umbral interno, útil para diseñar procesos de gobernanza de modelos internos.
- **Atención al cliente sobre preguntas de la empresa:** descartado para producción según la propia tarjeta, pues falla la puerta `thox_gate_company.json` (media 4,487, umbral 3,0) con un prompt con respuesta fabricada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente publica dos puertas internas de factualidad:

| Puerta | Suite | Prompts | Puntuación media | Umbral | Prompts con respuesta fabricada | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | product | 12 | 2,624 | 3,0 | 1 | FAIL |
| `thox_gate_company.json` | company | 13 | 4,487 | 3,0 | 1 | FAIL |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El adaptador pesa 0,5 GB, pero la inferencia exige cargar el modelo base de 12B, cuya VRAM depende de la cuantización y no figura en la información disponible.
- GPU recomendadas: no disponibles en la información; para un base de 12B en precisión completa típicamente se requerirían GPU de datacenter, pero este dato no está confirmado en la tarjeta.
- Cabe en GPU de consumo: no disponible en la información.
- Opciones de despliegue: PEFT + Transformers según el ejemplo de la model card (`AutoModelForCausalLM.from_pretrained` con `device_map="auto"` y `PeftModel.from_pretrained`). Soporte con vLLM, llama.cpp, Ollama o TGI: no disponible en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros adaptadores o modelos comparables; el único punto de referencia directo es el modelo base `MarinaraSpaghetti/NemoMix-Unleashed-12B`, del que no se ofrecen métricas en la tarjeta.

## Limitaciones y advertencias

- **Estado "not-for-release":** el autor indica explícitamente que es de uso interno y que no debe publicarse ni promocionarse. Aunque el repositorio es público, las restricciones de la tarjeta siguen vigentes.
- **Fallo de controles de factualidad:** no alcanza el umbral de 3,0 en la puerta de producto (media 2,624) y, aunque la media en la puerta de empresa es 4,487, también recibe veredicto FAIL por presentar un prompt con respuesta fabricada en cada suite.
- **Idioma:** solo inglés; no se declara soporte para otros idiomas.
- **Alucinación:** la existencia de prompts con respuestas fabricadas evidencia riesgo residual de invención de hechos incluso tras el DPO.
- **Licencia:** Apache 2.0 en el adaptador, pero sin información sobre la licencia y restricciones del modelo base `MarinaraSpaghetti/NemoMix-Unleashed-12B`, que debe verificarse por separado antes de cualquier uso.
- **Falta de datos técnicos:** no se documentan contexto máximo, cuantizaciones soportadas, detalles de entrenamiento ni del modelo base.
- **Trazabilidad de la tarjeta:** la sección de visibilidad aclara que las menciones previas a "privado" o "no publicado" reflejan el estado al redactarse la tarjeta; deben interpretarse con esa cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-unleashed-facts-dpo-lora
- Modelo base: https://huggingface.co/MarinaraSpaghetti/NemoMix-Unleashed-12B
- Documentación del autor: https://thox.ai/docs
