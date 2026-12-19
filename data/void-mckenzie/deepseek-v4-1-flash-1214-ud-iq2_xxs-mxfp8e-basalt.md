# void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt es un paquete de conversión en formato `.basalt` del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario void-mckenzie. No es un modelo entrenado desde cero, sino una cuantización empaquetada para el motor de inferencia local Basalt, orientado a GPUs NVIDIA Blackwell (arquitectura sm_120). El paquete combina la cuantización UD-IQ2_XXS de Unsloth con la tabla Engram MXFP8 original del checkpoint y el proyector de visión `mmproj-BF16.gguf`.

El modelo base es un transformer MoE (mixture of experts) de DeepSeek con 384 expertos por capa y 40 capas, lo que suma 156.881.387.520 bytes solo en pesos de expertos enrutados. La tabla Engram contiene 768.022.850 filas y ocupa 188,8 GiB en precisión MXFP8, que el autor describe como sin pérdida frente a BF16. El paquete completo ocupa 377,6 GB.

Es relevante porque permite ejecutar un modelo MoE de gran tamaño en hardware consumer Blackwell (RTX 5090 y RTX 5060 Ti) descargando pesos desde disco y repartiendo expertos entre VRAM y RAM, con contexto nativo configurable hasta 1.048.576 tokens y decodificación especulativa mediante el drafter DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos por capa, 40 capas) |
| Parametros totales | No disponible (pesos de expertos: 156.881.387.520 B; tabla Engram: 768.022.850 filas) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.024–1.048.576 tokens (nativo); `--max-context 614400` con 2 slots en la prueba del autor |
| Tipos de cuantizacion | UD-IQ2_XXS (expertos), Q6_K/Q8_0 (proyecciones densas), Q8_0 (token embedding), F32 (normas, hyper-connection, sinks, biases de router), BF16 (compresor e indexer), MXFP8 tipo 43 F8_E4M3_RAW (Engram), Q8_0 (drafter DSpark), BF16 (proyector de visión) |
| Idiomas soportados | No disponibles en la model card |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | `.basalt` (14 secciones, 923 tensores de layout) |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base; solo describe el proceso de conversión. El modelo es un transformer MoE con 384 expertos por capa en 40 capas. El paquete almacena los expertos enrutados en layout `experts` v5, las proyecciones densas en formas del motor (Q6_K/Q8_0), y mantiene en F32 las normas, pesos de hyper-connection, sinks y biases de router. El compresor y el indexer van en BF16.

La innovación destacable del paquete es la tabla Engram en MXFP8: `per_layer_token_embd.weight` se almacena como filas `F8_E4M3_RAW` de 264 bytes (una escala E8M0 por cada 32 valores, seguidos de 32 códigos E4M3), con 768.022.850 filas y 202.758.032.400 bytes. El autor indica que esta tabla es la del propio checkpoint y resulta sin pérdida frente a BF16, y que por defecto se sirve desde disco. Además, el paquete incluye un drafter DSpark en Q8_0 para decodificación especulativa y un proyector de visión BF16. El tokenizer es BPE a nivel de byte (`joyai-llm`) con plantilla de chat tomada del GGUF de Unsloth.

## Capacidades

- Generación de texto y razonamiento con una ventana de contexto nativa de hasta 1.048.576 tokens.
- Capacidad multimodal de visión mediante `mmproj-BF16.gguf`, activable con `--vision dynamic` en las superficies API de OpenAI y Anthropic.
- Decodificación especulativa mediante el drafter DSpark embebido (activo por defecto).
- Soporte de KV cache en FP8 (por defecto, 920 B/posición) o FP16 (3.200 B/posición).
- Servidor HTTP compatible con las APIs de OpenAI y Anthropic mediante `basalt serve`.
- Capacidades de tool calling y agentes: no documentadas en la información disponible.

## Casos de uso

- Atención al cliente con contexto largo: el modelo admite hasta 1.048.576 tokens de contexto nativo, lo que permite mantener conversaciones multi-turno con historiales extensos y documentación de referencia sin truncar.
- Análisis de documentos extensos: con `--max-context 614400` y 2 slots simultáneos, se pueden procesar contratos, informes o bases de código completas en una sola pasada.
- Procesamiento de imágenes en local: el proyector de visión BF16 integrado y `--vision dynamic` permiten descripción de imágenes, extracción de texto y preguntas sobre capturas dentro del mismo servidor.
- Inferencia local en hardware consumer Blackwell: el paquete está probado en RTX 5090 y RTX 5060 Ti con reparto de expertos entre VRAM y RAM (155,7 GiB cargados), útil para laboratorios o desarrolladores sin acceso a clústeres.
- Servidor de API compatible con OpenAI/Anthropic: `basalt serve` expone el modelo en las superficies de API de ambos proveedores, lo que facilita migrar aplicaciones existentes sin reescribir clientes.
- Generación de código y razonamiento técnico: el modelo base es un DeepSeek MoE, familia orientada a código y matemáticas, aunque la model card no detalla benchmarks que lo confirmen.
- Experimentación con cuantizaciones alternativas: el autor publica variantes con Engram Q5K (310,0 GB) e IQ4NL (285,5 GB), útiles para comparar precisión y tamaño en el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en la prueba del autor con RTX 5090 + RTX 5060 Ti en modo `peer`, se cargaron 155,7 GiB en ~78 s (cuda0 9,6 GiB + cuda1 13,3 GiB + RAM 132,8 GiB). En modo solo 5090, 155,7 GiB en ~53 s (cuda0 9,6 GiB de expertos + RAM 146,1 GiB, KV 0,6 GiB).
- GPU recomendadas: NVIDIA Blackwell sm_120 (RTX 5090, RTX 5060 Ti). El motor Basalt está orientado a esta arquitectura.
- Cabe en consumer GPU: sí, con reparto entre VRAM y RAM del sistema; requiere al menos ~146 GiB de RAM en el caso probado con una sola 5090.
- Opciones de despliegue: Basalt 0.8.0 (`basalt serve`), con `--gpu`, `--gpu-mode peer`, `--kv fp8|fp16`, `--max-context`, `--max-running` y `--vision dynamic`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. El autor solo reporta tiempos de carga (~53 s y ~78 s) y que una completion de prueba devolvió resultado correcto.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt (este) | `.basalt` | 377,6 GB | 1.024–1.048.576 | MIT | Engram MXFP8, drafter DSpark, visión BF16 |
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt | `.basalt` | 310,0 GB | no disponible | MIT | Engram Q5K |
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt | `.basalt` | 285,5 GB | no disponible | MIT | Engram IQ4NL |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | GGUF | no disponible | no disponible | MIT (heredada) | Fuente de la cuantización UD-IQ2_XXS |

## Limitaciones y advertencias

- El paquete está orientado exclusivamente al motor Basalt y a GPUs NVIDIA Blackwell (sm_120); no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI.
- Requiere una cantidad muy elevada de RAM del sistema (~146 GiB en el caso de una sola 5090) porque los expertos y la tabla Engram se sirven desde memoria/disco.
- La model card no documenta sesgos, riesgo de alucinación ni idiomas soportados del modelo base; estos datos deben consultarse en la ficha de deepseek-ai/DeepSeek-V4.1-Flash-1214.
- La cuantización UD-IQ2_XXS es de muy baja precisión en los expertos enrutados; el autor afirma que la tabla Engram MXFP8 es sin pérdida frente a BF16, pero no se aportan evaluaciones de calidad de la cuantización IQ2_XXS.
- El autor indica que DeepSeek no acepta `--resident-experts` ni `--kv int8` (reservados a qwen4exp).
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del checkpoint original antes de uso comercial.
- Los datos de la model card son del 15–16 de diciembre de 2026 y corresponden a Basalt 0.8.0 (build `8b2a53c00`); versiones posteriores del motor pueden cambiar el layout.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Variante Engram Q5K: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt
- Variante Engram IQ4NL: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt
- Paquete anterior 1017 (MXFP8E): https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt
- Paquete anterior 1017 (Q6KE): https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
