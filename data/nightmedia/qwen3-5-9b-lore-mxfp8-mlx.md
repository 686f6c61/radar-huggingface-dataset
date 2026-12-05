# nightmedia/Qwen3.5-9B-Lore-mxfp8-mlx

## Resumen

Qwen3.5-9B-Lore-mxfp8-mlx es un modelo derivado de la familia Qwen 3.5/3.6, publicado por el usuario nightmedia en Hugging Face. Se trata de un merge y ajuste fino orientado a escritura creativa, narrativa de ficción y roleplay, construido sobre nightmedia/Qwen3.5-9B-Brainwaves-OneJev1.6 y con amazon/LAR-9B como modelo base declarado. El nombre indica pesos cuantizados en MXFP8 y formato MLX, pensados para ejecución en hardware Apple Silicon.

El modelo combina etiquetas de razonamiento (chain-of-thought, long-cot), destilación de Claude 4.6, ajuste supervisado con LoRA y técnicas de mergekit y decodificación especulativa con multi-token prediction. Declara soporte de contexto largo (hasta 1M y 256k tokens según las etiquetas) y capacidades multimodales de image-text-to-text, aunque no se detalla la arquitectura exacta del componente visual.

Es relevante para desarrolladores que buscan un modelo de ~9B parámetros especializado en generación literaria y conversacional, con licencia Apache 2.0 y disponibilidad en formato MLX para inferencia local en Mac. El acceso está restringido (gated) y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5/3.6); detalles no disponibles |
| Parametros totales | 9B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1M tokens y 256k tokens según etiquetas; valor efectivo no confirmado |
| Tipos de cuantizacion | MXFP8 (según el nombre); bf16 mencionado en etiquetas |
| Idiomas soportados | inglés, chino, japonés, español |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (mxfp8); otros formatos no disponibles |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna con detalle. Las etiquetas apuntan a un transformer de la familia Qwen 3.5/3.6, con pipeline image-text-to-text, lo que sugiere un componente multimodal de entrada de imagen y texto. El proceso de construcción incluye mergekit (merge de modelos), ajuste supervisado (SFT) con LoRA y destilación a partir de Claude 4.6 (claude-distillation). También se mencionan técnicas de decodificación especulativa y multi-token prediction, así como etiquetas think para razonamiento de cadena larga.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La información sobre el modelo base es ambigua: se declara amazon/LAR-9B como base_model y nightmedia/Qwen3.5-9B-Brainwaves-OneJev1.6 como modelo del que deriva, sin más detalles sobre la receta de entrenamiento.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento larga (long-cot, etiquetas think).
- Escritura creativa: ficción, ciencia ficción, generación de tramas y subtramas, continuación de escenas, prosa vívida.
- Roleplay y conversación multi-turno.
- Capacidades multimodales de image-text-to-text (entrada de imagen y texto).
- Soporte multilingüe en inglés, chino, japonés y español.
- Ajuste para instrucciones (instruction-tuned) y uso conversacional.
- Matemáticas y STEM según las etiquetas declaradas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de ficción y narrativa: el modelo está ajustado específicamente para tramas, subtramas y continuación de escenas, por lo que encaja en herramientas de escritura asistida para autores.
- Roleplay y personajes conversacionales: su ajuste conversacional y de prosa vívida lo hace adecuado para motores de chat con personajes persistentes.
- Escritura creativa en español: al declarar soporte de español, puede emplearse en generación literaria y copy creativo en castellano, aunque la calidad real no está documentada.
- Prototipado local en Apple Silicon: el formato MLX con MXFP8 permite ejecutar el modelo en Macs con memoria unificada, útil para desarrolladores que iteran sin GPU dedicada.
- Asistencia a guionistas y worldbuilding: generación de escenas, diálogos y descripciones detalladas a partir de un contexto narrativo largo, aprovechando la ventana de contexto declarada.
- Investigación en destilación y merges: al documentar destilación de Claude 4.6 y mergekit, sirve como caso de estudio para experimentos de ajuste y combinación de modelos.
- Generación multimodal descriptiva: con pipeline image-text-to-text, puede emplearse para describir imágenes o generar texto a partir de ellas, aunque no se detalla la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 9B en bf16 se requieren aproximadamente 18 GB de memoria; en MXFP8 el requisito sería notablemente menor, pero no se confirma.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (M1/M2/M3/M4 con memoria unificada).
- Cabe en GPU de consumo: probable en GPUs con 24 GB o más en cuantizaciones bajas, pero no confirmado.
- Opciones de despliegue: MLX (formato nativo); vLLM, llama.cpp, Ollama y TGI no están confirmados para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-Lore-mxfp8-mlx | 9B | hasta 1M (declarado) | Apache 2.0 | Hugging Face, gated, formato MLX |
| Qwen2.5-7B-Instruct | 7B | 128k | Apache 2.0 | Hugging Face, abierto |
| Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community | Hugging Face, gated |
| Mistral 7B Instruct | 7B | 32k | Apache 2.0 | Hugging Face, abierto |

No se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Sin descargas ni likes registrados: no hay evidencia de validación por parte de la comunidad.
- Información técnica incompleta: no se detallan arquitectura, dataset, número de tokens ni proceso de alineación.
- Riesgo de alucinación inherente a modelos generativos, especialmente en contextos largos y narrativa.
- Sesgos no documentados: al derivar de destilación de Claude 4.6 y merges, pueden heredarse sesgos de los modelos originales.
- Contexto declarado de hasta 1M tokens: no confirmado ni validado; el rendimiento en ventanas muy largas puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base (amazon/LAR-9B y Qwen) por posibles restricciones adicionales.
- Formato MLX limita el despliegue a ecosistema Apple salvo conversión manual.
- Soporte de tool calling y agentes no confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Lore-mxfp8-mlx
- Modelo base declarado: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-OneJev1.6
- Modelo base adicional: https://huggingface.co/amazon/LAR-9B
