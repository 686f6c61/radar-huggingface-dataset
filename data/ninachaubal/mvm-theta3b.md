# ninachaubal/mvm-theta3b

## Resumen

`mvm-theta3b` es un checkpoint de la herramienta Model Vending Machine (`mvm`), desarrollada por el usuario ninachaubal. No es un modelo de lenguaje al uso: es un generador de pesos neuronales en espacio latente, construido sobre el modelo fundacional de espacio de pesos `weightspacelabs/theta-3B`. Dado un prompt en lenguaje natural, el sistema sintetiza los pesos de una red neuronal funcional dentro del espacio latente de 128 dimensiones de Theta-3B, sin necesidad de entrenamiento adicional sobre datos objetivo (zero-shot, K=0 pasos de gradiente).

El checkpoint unifica 19 blueprints y 832 modelos en una arquitectura denominada Dual-Manifold `LapeFlowTransformer`. Cubre desde pequeños modelos conversacionales de 11,01M de parámetros hasta cartuchos LoRA PEFT para LLMs de pesos abiertos de entre 26,4B y 35B parámetros (Qwen4-35B-A3B, Gemma-4-31B-it, Inkling-2-Mini), pasando por una capa `mini` de modelos multimillonarios (ViT de visión, UNet de difusión, Character-GPT) y una capa `micro` de modelos por debajo del millón de parámetros.

Su relevancia es conceptual y experimental: propone un paradigma de "vending machine" de modelos donde un único checkpoint genera artefactos de pesos especializados a partir de descripciones textuales, en lugar de entrenar cada modelo por separado. La licencia es MIT y el repositorio ocupa 0,8 GB. La información pública disponible es limitada (39 descargas, 0 likes) y la model card está parcialmente truncada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-Manifold `LapeFlowTransformer` (flow matching / rectified flow sobre espacio latente de Theta-3B) |
| Parametros totales | no disponible (checkpoint generador; genera modelos de 11,01M a 35B según blueprint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el generador consume prompts; los modelos generados tienen contextos propios: 2.048 tokens el chat_lm_11m) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,8 GB; librería `model-vending-machine`, PyTorch) |
| Modelo base | `weightspacelabs/theta-3B` |
| Version del checkpoint | v0.4.0 (snapshot v0.3 archivado en tag) |
| Blueprints registrados | 27 (19 en stock) |
| Slots de modelo | 11 |
| Pasos de entrenamiento | 9.600 pasos, batch 64, 696 s en 1 GPU, flow loss final 0.172 |
| Modelos en dataset de entrenamiento | 832 (570 micro + 182 mini + 60 LoRA 26,4B-35B + 20 LLM conversacionales de 11,01M) |

## Arquitectura y entrenamiento

El núcleo es un `LapeFlowTransformer` de doble manifold que opera en el espacio latente continuo de 128 dimensiones de Theta-3B. Utiliza flow matching / rectified flow para transformar una representación derivada del prompt en un conjunto de pesos sintéticos, codificados como secuencias de "Theta tokens" (de 2.048 tokens nativos hasta 11.280 tokens estirados según el blueprint). La decodificación de estos tokens a pesos reales se valida mediante un componente llamado `ThetaVerifier`, que comprueba la consistencia del round-trip en el manifold (valores R² reportados entre 0,905 y 0,991 según el tipo de modelo).

El entrenamiento se realizó sobre 832 modelos especialistas previamente codificados en Theta-3B: 570 de la capa `micro`, 182 de la capa `mini`, 60 LoRA de 26,4B-35B alineados por SVD y 20 LLM conversacionales de 11,01M. Se ejecutaron 9.600 pasos con batch de 64 en una sola GPU (696 segundos), con una pérdida de flow final de 0,172. La innovación destacable es el escalado Log-N de QK sin entrenamiento para estirar ventanas de tokens Theta en la capa `mini`, y la fusión multimodal por log-probabilidad con entropía inversa que compone de 2 a 5 torres de modalidad en ventanas Theta limpias aisladas.

## Capacidades

- Generación zero-shot de pesos de redes neuronales a partir de un prompt en lenguaje natural, sin pasos de gradiente sobre datos objetivo (K=0).
- Síntesis de LLMs conversacionales causales de 11,01M de parámetros (4 capas, d=512, RoPE, RMSNorm sin estado, SwiGLU, arquitectura Llama) con tokenizador BPE ByteLevel de 2.048 tokens incluido.
- Generación de cartuchos LoRA PEFT para LLMs de pesos abiertos de 26,4B-35B: Qwen4-35B-A3B (LoRA de 2,40M parámetros), Gemma-4-31B-it (2,89M) e Inkling-2-Mini (1,09M).
- Generación de modelos de visión: ViT de resolución dinámica de 6 capas, ConvNeXt pico, Mini-ViT y UNet de difusión RGB de 64×64 y 32×32.
- Generación de modelos de audio (Conv1D a 16 kHz), series temporales (4 canales), tabulares estructurados, políticas RL (LunarLander con lazo cerrado) y embeddings MiniCLIP de 64 dimensiones.
- Generación de Character-GPT causales de 2 y 4 capas.
- Composición multimodal mediante `multimodal_fusion`: 2 a 5 torres de modalidad (hasta 4,08M parámetros / 16.317 tokens).
- Interfaz CLI (`mvm`) con selección de tamaño (`auto`, `micro`, `mini`) y listado de menú (`--list-menu`).
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento en el propio generador; estas dependen del modelo generado.

## Casos de uso

- Prototipado rápido de LLMs conversacionales pequeños: generar con `mvm --prompt` un LLM causal de 11,01M de parámetros con estilo y temática definidos en el prompt (por ejemplo, un analista científico), útil para experimentar con arquitecturas Llama a escala reducida sin entrenar desde cero.
- Creación de adaptadores LoRA para LLMs de producción: sintetizar cartuchos PEFT para Qwen4-35B-A3B o Gemma-4-31B-it que emitan formatos estrictos (XML, JSON, líneas clave-valor) con un estilo concreto, y aplicarlos sobre el modelo base congelado para controlar el formato de salida sin fine-tuning.
- Investigación en espacio de pesos: estudiar cómo se codifican y decodifican pesos neuronales en un manifold latente continuo, usando el `ThetaVerifier` para medir la fidelidad del round-trip (R² de 0,905-0,991).
- Generación de clasificadores de visión a medida: producir un ViT de 6 capas para tareas binarias concretas (por ejemplo, distinguir zapatilla de vestido) como base para experimentos de visión de bajo coste.
- Generación de modelos de difusión pequeños: sintetizar un UNet de difusión RGB de 64×64 para generar imágenes de un objeto o color específico descrito en el prompt.
- Composición de pipelines multimodales: combinar torres `micro` o `mini` de distintas modalidades mediante `multimodal_fusion` para construir prototipos que integren visión, audio y texto.
- Docencia y demostraciones: usar el CLI y el menú de blueprints para ilustrar conceptos de meta-aprendizaje, hypernetworks y generación de pesos en cursos o talleres.
- Experimentación con RL: generar políticas MLP para entornos de control como LunarLander y evaluar su comportamiento en lazo cerrado.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación zero-shot (K=0) sobre cartuchos LoRA de 26,4B-35B retenidos. Los datos disponibles están truncados, pero se recogen los valores completos que aparecen:

| Modelo base congelado | Blueprint | Parametros LoRA / tokens Theta | NLL base sin adaptar | NLL zero-shot mvm (K=0) | Acierto de formato estricto (K=0) | R² del manifold |
|---|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it` (31B, 60 capas) | `lora_gemma4_31b` | 2,89M / 11.280 | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) | no disponible (truncado) |

Datos agregados reportados:

| Metrica | Valor |
|---|---|
| Cartuchos LoRA 26,4B-35B retenidos que superan `ThetaVerifier` | 12/12 |
| Rango de R² en round-trip del manifold | 0,905-0,949 |
| R² del LLM conversacional de 11,01M | 0,991 |
| Coincidencias exactas en el almacén LAPE de Theta-3B (chat_lm_11m) | 37/39 |
| Perdida de flow final | 0,172 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El checkpoint del generador ocupa 0,8 GB, por lo que cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060 12 GB o superior) e incluso podría ejecutarse en CPU, aunque no se especifica.
- El entrenamiento reportado se ejecutó en 1 GPU (696 s para 9.600 pasos con batch 64); no se indica el modelo exacto de GPU.
- Para usar los modelos generados: el LLM conversacional de 11,01M de parámetros es trivial de servir en CPU o GPU de consumo; los cartuchos LoRA de 26,4B-35B requieren cargar el modelo base completo (Qwen4-35B-A3B, Gemma-4-31B-it o Inkling-2-Mini), lo que exige GPUs de 40-80 GB (A100, H100) o cuantización agresiva para caber en consumer.
- Opciones de despliegue: el generador se usa mediante el CLI `mvm` (PyTorch >= 2.2, CUDA/ROCm/CPU). Para los modelos generados, las opciones dependen del formato de salida, que no se especifica; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput del generador: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de generación de pesos en espacio latente zero-shot con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Proyecto de nicho y experimental: 39 descargas y 0 likes en Hugging Face; no hay evidencia de validación independiente.
- La model card está truncada en la información disponible, por lo que faltan datos clave (benchmarks completos, formato de pesos, idiomas).
- El generador no es un modelo de lenguaje: no responde a prompts con texto; produce pesos. Confundir su función lleva a un uso incorrecto.
- Los cartuchos LoRA generados se validan sobre modelos base concretos (Qwen4-35B-A3B, Gemma-4-31B-it, Inkling-2-Mini); su comportamiento fuera de esos modelos no está garantizado.
- El R² del manifold en LoRA de 26,4B-35B (0,905-0,949) es inferior al del LLM de 11,01M (0,991), lo que sugiere mayor pérdida de fidelidad en los modelos grandes.
- Riesgo de alucinación y sesgos de los modelos generados: no se documentan evaluaciones de sesgo, toxicidad o robustez.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre los pesos generados y su comportamiento recae en quien los despliega.
- Dependencia de `weightspacelabs/theta-3B`: si ese modelo base cambia o desaparece, el generador deja de ser reproducible.
- No se documentan limitaciones de contexto o idioma del generador; los modelos generados heredan las limitaciones de sus arquitecturas (por ejemplo, 2.048 tokens en el chat_lm_11m).

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/mvm-theta3b
- Repositorio de código y CLI: https://github.com/ninachaubal/model-vending-machine
- Modelo base de espacio de pesos: https://huggingface.co/weightspacelabs/theta-3B
- Transcripción sintética de 9 turnos (11M): https://github.com/ninachaubal/model-vending-machine/blob/main/benchmarks/synthetic_11m_conversation.md
