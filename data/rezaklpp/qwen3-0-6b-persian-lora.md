# rezaklpp/qwen3-0.6b-persian-lora

## Resumen

`rezaklpp/qwen3-0.6b-persian-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-0.6B desarrollado por Reza Safari Foroushani. Se trata de un experimento educativo de ajuste fino supervisado (SFT) para instrucciones en persa (farsí), entrenado con TRL sobre 2.500 ejemplos filtrados del conjunto `amiralifirouzi/Persian-SFT-102K`. El adaptador añade 5,05 millones de parámetros entrenables (0,84 % del total) con rango 8 y solo modula las proyecciones de atención y MLP.

El resultado principal es una reducción de la pérdida en validación de 2,112 a 1,542 y en test de 2,092 a 1,439, junto con una mejora en fluidez persa evaluada por humanos (2,14 a 3,14 sobre 5). Sin embargo, el propio autor advierte de que el seguimiento de instrucciones y la utilidad no mejoraron, y de que el ajuste se entrenó en 3,4 minutos sobre una RTX 4070 Ti SUPER con ventana de 512 tokens. Es relevante por su carácter didáctico y por mostrar el flujo completo de un LoRA para un idioma de bajos recursos, no por ser un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decodificador (Qwen3-0.6B); capas q/k/v/o/gate/up/down |
| Parámetros totales | Modelo base Qwen3-0.6B; adaptador con 5,05 M parámetros entrenables (0,84 %) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con longitud máxima de 512 tokens; contexto nativo del base no disponible en la información |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Persa (fa); el comportamiento en inglés se preserva según el autor |
| Licencia | Other (heredada del modelo base y del dataset; revisar condiciones) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema estándar de PEFT: se congela Qwen3-0.6B y se insertan matrices de bajo rango (r=8, alpha=16, dropout=0,05) en las proyecciones de query, key, value, output, gate, up y down. El entrenamiento emplea TRL SFT con pérdida únicamente sobre los tokens del asistente, precisión FP16, 1 época, batch 1 con acumulación de gradiente 8, tasa de aprendizaje 2e-4 y longitud máxima de 512 tokens.

El conjunto de datos son 2.500 ejemplos filtrados de la configuración `fa` de `amiralifirouzi/Persian-SFT-102K`. Según el autor, el dataset es en gran parte sintético o traducido automáticamente, lo que limita la calidad del ajuste. No se reporta RLHF ni DPO; es únicamente SFT supervisado. El entrenamiento completo tardó 3,4 minutos en una RTX 4070 Ti SUPER.

## Capacidades

- Generación de texto en persa con mayor fluidez tras el ajuste (valoración humana de 2,14 a 3,14 sobre 5).
- Seguimiento de instrucciones en persa, aunque la evaluación humana indica que no mejoró (2,25 a 2,12).
- Preservación del comportamiento del modelo base en inglés.
- Hereda las capacidades del base Qwen3-0.6B: razonamiento básico, código y matemáticas elementales, si bien no se han evaluado específicamente tras el ajuste.
- Soporte de tool calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información.
- Modo de razonamiento con etiquetas think: heredado del base Qwen3, no verificado tras el ajuste.

## Casos de uso

- Experimentación educativa con PEFT: servir como plantilla reproducible para ajustar un LoRA de un idioma de bajos recursos en una GPU de consumo, dado que el entrenamiento completo tarda minutos y requiere menos de 16 GB de VRAM.
- Prototipado de asistentes conversacionales en persa: usar el adaptador como punto de partida para evaluar cómo mejora la fluidez con solo 2.500 ejemplos, antes de escalar a datasets más grandes y limpios.
- Evaluación de transferencia entre idiomas: comparar la respuesta en inglés del modelo base frente al ajustado para verificar que el LoRA no degrada el rendimiento multilingüe.
- Investigación sobre calidad de datos sintéticos: reproducir el pipeline de filtrado de `Persian-SFT-102K` y medir el impacto de los datos sintéticos frente a anotaciones humanas en la métrica de fluidez.
- Fine-tuning incremental de bajo coste: como base para añadir dominios concretos (atención al cliente, resúmenes) aplicando LoRA adicionales sobre el mismo Qwen3-0.6B sin reentrenar el modelo completo.
- Despliegue en entornos con recursos limitados: el adaptador pesa megas y se puede fusionar con el base para inferencia en hardware de una sola GPU o incluso CPU con cuantización posterior del modelo fusionado.

## Benchmarks y rendimiento

| Métrica | Base | LoRA |
|---|---|---|
| Pérdida en validación (200 ejemplos) | 2,112 | 1,542 |
| Pérdida en test (100 ejemplos) | 2,092 | 1,439 |
| Fluidez en persa (humano, 1-5) | 2,14 | 3,14 |
| Seguimiento de instrucciones (humano, 1-5) | 2,25 | 2,12 |
| Utilidad (humano, 1-5) | 2,12 | 1,88 |

La evaluación humana se realizó sobre 12 prompts. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base Qwen3-0.6B en FP16 ocupa alrededor de 1,2 GB; con el adaptador LoRA en FP16 se añaden decenas de MB. La cuantización int8 o 4 bits reduce aún más el requisito, aunque no se han publicado cifras concretas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM; una RTX 4070 Ti SUPER se usó para el entrenamiento completo en 3,4 minutos.
- Entrenamiento: solo fue necesario el adaptador; con batch 1 y grad-accum 8 cabía cómodamente en la RTX 4070 Ti SUPER.
- Opciones de despliegue: transformers con PEFT (carga directa del adaptador), vLLM y llama.cpp si se fusiona primero el adaptador con el base y se convierte a GGUF; TGI con soporte LoRA compatible.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rezaklpp/qwen3-0.6b-persian-lora | Base 0,6B + LoRA 5 M | 512 en entrenamiento | LoRA SFT persa | other | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | Contexto base (consulta en Hugging Face) | Base multilingüe | Apache 2.0 (según el modelo base) | Hugging Face |
| Modelos persa de uso común (p. ej. variantes fine-tuned de Llama, Mistral) | Varía | Varía | SFT completo o LoRA | Varía | Hugging Face |

No se dispone de comparaciones cuantitativas con otros modelos ajustados al persa en la información proporcionada.

## Limitaciones y advertencias

- Es un experimento educativo y no implica una mejora general del comportamiento en persa, según el propio autor.
- El seguimiento de instrucciones y la utilidad no mejoraron (incluso empeoraron) en la evaluación humana; el ajuste solo redujo la pérdida y mejoró la fluidez superficial.
- El dataset está compuesto mayoritariamente por datos sintéticos o traducidos automáticamente; conviene verificar las licencias de origen antes de reutilizarlo.
- La ventana de entrenamiento fue de solo 512 tokens, lo que limita el modelado de conversaciones o documentos largos.
- Al estar entrenado con 2.500 ejemplos y 1 época, el riesgo de sobreajuste y de alucinación persiste; no hay evaluación específica de veracidad.
- Licencia "other" heredada del base y del dataset; revisar términos antes de uso comercial, ya que no está exento de restricciones.
- No hay garantía de soporte de tool calling o razonamiento multi-paso en persa tras el ajuste, al no haberse evaluado.

## Enlaces

- [Hugging Face: rezaklpp/qwen3-0.6b-persian-lora](https://huggingface.co/rezaklpp/qwen3-0.6b-persian-lora)
- [Modelo base: Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
- [Dataset: amiralifirouzi/Persian-SFT-102K](https://huggingface.co/datasets/amiralifirouzi/Persian-SFT-102K)
- [TRL (documentación)](https://huggingface.co/docs/trl)
- [PEFT (documentación)](https://huggingface.co/docs/peft)
