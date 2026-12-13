# Szakalakel/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión sin censura (abliterated) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Szakalakel y derivada del trabajo de huihui-ai. El objetivo es eliminar los rechazos (refusals) del modelo original mediante técnicas de abliteration, un proceso de edición de pesos que suprime la dirección de activación asociada a la negativa a responder. Se distribuye principalmente en formato GGUF para su uso con llama.cpp y variantes compatibles, e incluye pesos multimodales (image-text-to-text).

El modelo conserva la arquitectura base de Qwen3.8-27B, con 27.320.697.856 parámetros totales, y añade una serie de variantes experimentales: cuantizaciones ternarias de 2 bits (Ternary-Bonsai), versiones GSQ-RCO, UD-DW de unsloth y mezclas Underdog-Saluki. El repositorio es notablemente grande (865,3 GB) porque agrupa múltiples familias de cuantización y parches en un mismo espacio.

Es relevante ahora porque combina tres tendencias: la demanda de modelos abliterated para investigación sobre alineamiento, la compresión extrema a 2 bits para inferencia on-device, y el soporte multimodal en formato GGUF. No obstante, muchas de las variantes son explícitamente descritas por el autor como pruebas de validación, no como versiones listas para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención híbrida (hybrid-attention), basado en Qwen3.8-27B; incluye componentes MTP y visual |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens (1M) con rope-scaling yarn y rope-scale 4 sobre contexto original de 262.144 |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S hasta BF16 (unsloth), ternario 2-bit (PTQ1/Q2_K/Q3_K), GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como base del modelo original); incluye mmproj para visión |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer con atención híbrida (hybrid-attention), que combina mecanismos de atención estándar con componentes de estado (ssm_out aparece entre los pesos objetivo de abliteration). Incluye un módulo MTP (multi-token prediction) y una torre visual, lo que explica su pipeline image-text-to-text. El proceso de abliteration se aplica sobre los pesos del modelo base: se identifican direcciones de activación asociadas a rechazos y se proyectan fuera de los pesos (token_embd, output, ffn_down, ssm_out, attn_output).

Las variantes difieren en qué capas se ablacionan. La versión principal retiene las primeras 15 capas sin ablacionar y aplica el proceso de la capa 17 a la 52 (indexación 0-based); las series Swift, Ternary y Underdog-Saluki solo ablacionan las capas 22 a 52. El autor indica que MTP y el componente visual no se modifican. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base, más allá de lo que publique la model card original de Qwen, que no se incluye aquí. La cuantización ternaria requiere kernels específicos del fork PrismML-Eng/llama.cpp y no funciona con llama.cpp estándar.

## Capacidades

- Generación de texto conversacional multi-turno en formato GGUF.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector multimodal mmproj.
- Razonamiento y generación de código heredados del modelo base Qwen3.8-27B.
- Soporte de contexto largo: hasta 1M tokens con configuración yarn, útil para documentos extensos.
- Ejecución on-device en CUDA y Metal según los tags del repositorio.
- Variantes de cuantización extrema (ternario 2-bit) para entornos con memoria muy limitada.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir vía API.
- No se documenta soporte explícito de tool calling ni de agentes multi-step en la información disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Investigación sobre alineamiento y seguridad: comparar las respuestas del modelo abliterated con las del Qwen3.8-27B original para estudiar qué comportamientos se ven afectados por la supresión de la dirección de rechazo.
- Inferencia on-device con cuantización ternaria 2-bit: desplegar el modelo en equipos con poca VRAM usando el fork PrismML-Eng/llama.cpp, adecuado para prototipos en portátiles con GPU consumer.
- Procesamiento de documentos largos: aprovechar la ventana de 1M tokens configurada con yarn para resumir o extraer información de corpus extensos en una sola pasada.
- Análisis de imágenes con descripción textual: usar el proyector mmproj para tareas image-text-to-text en local, sin depender de APIs externas.
- Despliegue en servidor con llama-server: la configuración documentada con 2× RTX 6000 Pro y -ngl 99 permite servir el modelo BF16 con contexto completo para pruebas de integración.
- Evaluación de cuantizaciones: el repositorio reúne Q2_K_L a Q8_0_L y variantes UD, lo que facilita comparar calidad frente a tamaño en un mismo entorno de llama.cpp.
- Fine-tuning o experimentación con pesos abliterated: servir como punto de partida para estudiar el efecto de la abliteration parcial (capas 17-52 frente a 22-52) en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 55 GB solo para pesos (27,3 B × 2 bytes), más overhead de contexto; la configuración documentada usa 2× RTX 6000 Pro para 1M de contexto. Las cuantizaciones Q4_K_L rondarían 15-17 GB y las ternarias 2-bit aproximadamente 7-9 GB, aunque el autor advierte que los tamaños pueden diferir del GGUF original.
- GPU recomendadas: 2× RTX 6000 Pro (configuración documentada para BF16 y 1M de contexto); A100/H100 para despliegues de mayor throughput; RTX 4090 para cuantizaciones Q4-Q8 con contexto reducido.
- Cabe en GPU consumer: sí, en cuantizaciones Q4_K_L o inferiores (RTX 3090/4090 de 24 GB); las variantes ternarias 2-bit apuntan a equipos aún más modestos, pero requieren el fork PrismML-Eng/llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server), forks específicos para kernels ternarios (PrismML-Eng/llama.cpp), y presumiblemente Ollama si se importa el GGUF; no se documenta soporte de vLLM ni TGI para estas variantes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3 B | hasta 1M (yarn) | GGUF, safetensors | Apache 2.0 | Abliterated, multimodal, múltiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3 B | 262.144 (original) | safetensors | Apache 2.0 | Modelo original con alineamiento intacto |
| unsloth/Qwen3.8-27B-GGUF | 27,3 B | según base | GGUF (UD-IQ1_S a BF16) | Apache 2.0 | Cuantizaciones estándar sin abliteration |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27 B aprox. | no disponible | GGUF ternario 2-bit | no disponible | Requiere fork de llama.cpp |

## Limitaciones y advertencias

- La abliteration es un proceso tosco y de prueba de concepto según el propio autor; puede degradar capacidades del modelo base y no garantiza un comportamiento seguro.
- Al eliminar los rechazos, el modelo puede generar contenido dañino, sesgado o inapropiado; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación, especialmente en las cuantizaciones de 2-3 bits y en las variantes con ablación parcial.
- Las variantes Swift, Ternary, Underdog-Saluki y GSQ-RCO se describen explícitamente como "test/validation", no como versiones estables.
- Las cuantizaciones ternarias no funcionan con llama.cpp estándar; requieren el fork PrismML-Eng/llama.cpp.
- Los tamaños de las cuantizaciones convertidas pueden diferir del GGUF original; Q2_K_L puede ser mayor que Q3_K y Q4_K por el remapeo a Q8_0 de ciertos tensores.
- No se documentan idiomas soportados; el comportamiento multilingüe debe validarse empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y los riesgos de contenido hacen necesaria una revisión legal y de seguridad antes de producción.
- El repositorio tiene 865,3 GB y 0 descargas; la falta de validación comunitaria implica que los pesos no han sido verificados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Szakalakel/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Ternary-Bonsai-2: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Fork de llama.cpp con kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Herramienta de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
