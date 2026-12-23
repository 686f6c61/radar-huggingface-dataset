# nortan2027/ekigou-gemma3-1b-8bit

## Resumen

`ekigou-gemma3-1b-8bit` es un ajuste fino (fine-tune) del modelo Gemma 3 1B de Google, publicado por el usuario nortan2027 en Hugging Face. El modelo está especializado en un dominio muy concreto: interpretar problemas aritméticos de primaria en japonés y determinar qué tipo de operación se requiere y cómo construir la expresión de cálculo correspondiente.

Técnicamente se trata de un derivado de `mlx-community/gemma-3-1b-it-qat-4bit` (la versión QAT de 4 bits de `gemma-3-1b-it` convertida a formato MLX) al que se le ha aplicado un ajuste LoRA con datos de problemas aritméticos en japonés, se han fusionado los pesos LoRA con el modelo base y se ha cuantizado a 8 bits en formato MLX. El resultado es un modelo de 1.4 GB de tamaño de repositorio, pensado para ejecutarse en el propio dispositivo (on-device) en iOS/iPadOS dentro de la aplicación «EkigouConvert».

Su relevancia es acotada: no es un modelo de propósito general, sino un componente de inferencia local para una app educativa japonesa. Aun así, resulta un ejemplo representativo de cómo se adapta un modelo pequeño (1B) mediante LoRA y cuantización para una tarea de dominio restringido con despliegue en dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer), formato MLX (`gemma3_text`) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); modelo base QAT de 4 bits |
| Idiomas soportados | Japonés (etiqueta `ja` en la model card); la metadata de HF lista `en` |
| Licencia | Gemma Terms of Use (`gemma-terms-of-use`) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/gemma-3-1b-it-qat-4bit`, que es la versión de Gemma 3 1B instruction-tuned con cuantización consciente de cuantización (QAT) a 4 bits, convertida a formato MLX. Sobre esa base se realizó un ajuste fino con LoRA utilizando datos de problemas aritméticos de primaria en japonés (pares problema → expresión de cálculo). Posteriormente se fusionaron los pesos LoRA con el modelo base y se cuantizó el resultado a 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO en el ajuste. Tampoco se documentan innovaciones técnicas adicionales más allá del propio proceso de LoRA + merge + cuantización a 8 bits con MLX. La etiqueta `lora` y `base_model_relation: finetune` confirman el procedimiento, pero no hay detalles sobre hiperparámetros, épocas ni tamaño del conjunto de datos.

## Capacidades

- Generación de texto en japonés orientada a la interpretación de problemas aritméticos de primaria.
- Identificación del tipo de operación (suma, resta, multiplicación, división) a partir de un enunciado.
- Construcción de la expresión de cálculo correspondiente al problema.
- Generación conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multilingüe limitada: la model card declara japonés (`ja`), aunque la metadata de HF lista `en`; no hay evidencia de soporte multilingüe amplio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso general, visión ni audio.
- No se documenta modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Aplicación educativa on-device: integración en la app iOS/iPadOS «EkigouConvert» para convertir enunciados de problemas aritméticos en expresiones de cálculo, ejecutándose localmente con MLX sin conexión a red.
- Asistencia a estudiantes de primaria: el modelo interpreta un problema en japonés y sugiere la operación y la fórmula, sirviendo como apoyo en ejercicios de aritmética.
- Generación de expresiones matemáticas a partir de texto: uso como componente de un pipeline que transforma lenguaje natural en expresiones evaluables para un motor de cálculo.
- Prototipado de asistentes educativos especializados: base para experimentar con ajustes LoRA de dominio restringido sobre modelos pequeños (1B) en entornos Apple Silicon.
- Investigación sobre cuantización y despliegue local: ejemplo de flujo QAT 4-bit → LoRA → merge → 8-bit en MLX para estudiar el impacto de la cuantización en tareas específicas.
- Evaluación de modelos pequeños para tareas de clasificación/extracción estructurada en japonés: el modelo puede emplearse para validar enfoques de bajo coste computacional en lugar de modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 1.4 GB, lo que da una cota aproximada del espacio en disco de los pesos, pero no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible. El modelo está en formato MLX, pensado para Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) y para ejecución en iOS/iPadOS.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (1B, 8 bits) y el formato MLX; no se especifican modelos concretos de GPU.
- Opciones de despliegue: MLX (librería `mlx` declarada en la model card) y el ecosistema de Apple Silicon; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `ekigou-gemma3-1b-8bit` | no disponible (base 1B) | no disponible | Gemma Terms of Use | safetensors (MLX) | Hugging Face |
| `mlx-community/gemma-3-1b-it-qat-4bit` | 1B (base) | no disponible | Gemma Terms of Use | safetensors (MLX, 4-bit QAT) | Hugging Face |
| `gemma-3-1b-it` (Google) | 1B | no disponible | Gemma Terms of Use | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La diferencia principal entre el modelo ajustado y su base es la especialización en problemas aritméticos en japonés y la cuantización a 8 bits frente a los 4 bits QAT del base.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: especializado en problemas aritméticos de primaria en japonés; su rendimiento fuera de ese ámbito no está documentado y probablemente sea limitado.
- Riesgo de alucinación: como modelo de 1B ajustado con LoRA, puede generar expresiones incorrectas o inventar operaciones; no se han publicado evaluaciones que cuantifiquen su precisión.
- Limitaciones de idioma: la model card declara japonés, pero la metadata de HF lista `en`; no hay evidencia de soporte multilingüe fiable.
- Restricciones de licencia: sujeto a Gemma Terms of Use y a la política de usos prohibidos de Gemma; la redistribución obliga a transmitir ambas condiciones a los receptores.
- Dependencia de MLX: el formato de pesos está orientado a Apple Silicon; usarlo fuera de ese ecosistema requiere conversión.
- Recuento de parámetros no verificado: la información de HF advierte explícitamente de que no se infiera el tamaño a partir del recuento ni de los pesos.
- Sin benchmarks publicados: no hay datos objetivos de calidad, latencia ni comparativas.
- Uso comercial: permitido bajo los términos de Gemma, pero con las restricciones de la política de usos prohibidos; conviene revisarlas antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nortan2027/ekigou-gemma3-1b-8bit
- Modelo base: https://huggingface.co/mlx-community/gemma-3-1b-it-qat-4bit
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
