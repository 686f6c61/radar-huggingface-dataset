# rajarshisomvanshi/DexAI-3.6

## Resumen

DexAI 3.6 es un modelo de lenguaje de tipo decoder-only transformer con ajuste por instrucciones, desarrollado por Dextora y publicado en Hugging Face bajo el identificador `rajarshisomvanshi/DexAI-3.6`. Con 7.615.616.512 parámetros totales (6.53B no correspondientes a embeddings) y una ventana de contexto de 32.768 tokens, está pensado como asistente generalista para tareas cotidianas: redacción y edición, razonamiento, código, matemáticas, traducción, resumen y conversación abierta.

La arquitectura emplea 28 capas con un tamaño oculto de 3584, 28 cabezas de consulta y 4 cabezas clave-valor (GQA), un vocabulario de 152.064 tokens y pesos en bfloat16 distribuidos en 4 shards safetensors (~15.2 GB en disco). El modelo se presenta como capaz de ejecutarse en una única GPU de 24 GB en bfloat16 o en hardware de consumo mediante cuantización.

Su relevancia actual radica en que combina un tamaño manejable (7.6B) con contexto largo (32K), soporte multilingüe declarado para más de 25 idiomas y soporte de tool calling a través de la plantilla de chat estándar, todo bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en infraestructura modesta. El modelo se identifica a sí mismo como DexAI 3.6 sin necesidad de system prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, instruction-tuned (base qwen2) |
| Parametros totales | 7.615.616.512 (7.62B; 6.53B no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bfloat16 (nativo), 8-bit (bitsandbytes), 4-bit NF4/AWQ/GPTQ |
| Idiomas soportados | en, zh, hi, es, fr, de, ar, ru, ja, ko, bn, ta (más de 25 según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, ~15.2 GB) |
| Capas | 28 |
| Tamano oculto | 3584 |
| Cabezas de atencion | 28 query / 4 key-value (GQA) |
| Vocabulario | 152.064 |
| Generacion maxima | 8.192 tokens |
| Precision nativa | bfloat16 |

## Arquitectura y entrenamiento

DexAI 3.6 es un transformer decoder-only con 28 capas, hidden size de 3584 y atención con grouped-query attention (28 cabezas de consulta frente a 4 cabezas clave-valor), lo que reduce el coste de memoria del KV cache durante la inferencia con contextos largos. El vocabulario de 152.064 tokens y la estructura de pesos son compatibles con la familia Qwen2, según la etiqueta `qwen2` del repositorio. El modelo está ajustado por instrucciones (instruction-tuned) y aplica una identidad propia por defecto, sustituible mediante system prompt.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La información disponible se limita a la configuración arquitectónica y a las recomendaciones de muestreo (temperatura, top_p, top_k y repetition_penalty) por caso de uso.

## Capacidades

- Generación de texto abierta y conversación multi-turno con contexto de hasta 32K tokens.
- Redacción y edición: borradores, reescritura, ajuste de tono y estructura, texto largo y corto.
- Razonamiento y análisis: descomposición de problemas, comparación de opciones y explicación estructurada.
- Código: escritura, explicación, revisión y depuración en Python, JavaScript/TypeScript, C/C++, Java, Go, Rust, SQL y otros.
- Matemáticas: aritmética, cálculo, álgebra lineal, probabilidad y estadística, mostrando el desarrollo.
- Capacidades multilingües declaradas en más de 25 idiomas, con soporte explícito de en, zh, hi, es, fr, de, ar, ru, ja, ko, bn y ta.
- Salida estructurada: JSON, tablas, YAML y respuestas restringidas por esquema.
- Tool calling / function calling al estilo OpenAI a través de la plantilla de chat (`apply_chat_template` con parámetro `tools`).
- Procesamiento de entradas largas: resumen y respuesta sobre documentos de hasta 32K tokens.
- Identidad propia por defecto ("DexAI 3.6 by Dextora") sin system prompt, sustituible por instrucciones del usuario.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo gestiona diálogos multi-turno con hasta 32K tokens de contexto, lo que permite mantener el historial completo de una conversación larga y consultar documentación adjunta sin truncamientos agresivos.
- Generación y revisión de código en producción: con soporte de tool calling y una temperatura recomendada de 0.2 para código, puede integrarse en pipelines de CI/CD como revisor automático de pull requests o generador de tests, invocando herramientas externas mediante function calling.
- Extracción de datos estructurados: con decodificación greedy (temperatura 0.0) y soporte de JSON/YAML y respuestas restringidas por esquema, es adecuado para convertir documentos no estructurados en registros normalizados para bases de datos.
- Resumen de documentos largos: su ventana de 32K tokens permite resumir informes, contratos o artículos extensos en una sola pasada, sin necesidad de fragmentación ni de pipelines de map-reduce.
- Asistencia técnica multilingüe: al cubrir idiomas como hindi, bengalí, tamil, árabe, chino, japonés y coreano, sirve para soporte en mercados internacionales con un único modelo desplegado.
- Tutoría y explicación matemática: con temperatura de 0.2 y respuestas que muestran el desarrollo, puede emplearse en plataformas educativas para resolver y explicar problemas de cálculo, álgebra y estadística paso a paso.
- Generación de contenido creativo y marketing: con temperatura 0.9 y top_p 0.95, produce borradores de copy, guiones y textos de tono variable a partir de un brief.
- Despliegue en hardware de consumo: al caber en una RTX 3060 con cuantización 4-bit (~5 GB de pesos, ~8 GB de VRAM), es viable para prototipos locales y entornos de desarrollo sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - bfloat16 (pesos completos): ~15.2 GB de pesos, ~20 GB+ de VRAM recomendados.
  - 8-bit: ~8 GB de pesos, ~12 GB de VRAM.
  - 4-bit (NF4/AWQ/GPTQ): ~5 GB de pesos, ~8 GB de VRAM.
- GPU recomendadas por configuración:
  - bfloat16: 1× A100, 1× L4 24GB, 1× RTX 4090, 1× A10G.
  - 8-bit: 1× RTX 3080, 1× T4 16GB.
  - 4-bit: 1× RTX 3060, 1× RTX 2080.
- Cabe en GPU de consumo: sí, en RTX 4090 (bfloat16), RTX 3080 (8-bit) y RTX 3060/2080 (4-bit).
- Inferencia solo en CPU: funciona pero es lenta; se requieren al menos 32 GB de RAM del sistema en bfloat16.
- Opciones de despliegue: Transformers, vLLM (`vllm serve ... --max-model-len 32768`), Text Generation Inference (TGI vía Docker), bitsandbytes para cuantización 4/8-bit. La model card no menciona llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DexAI 3.6 | 7.62B | 32.768 | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Qwen2-7B-Instruct | ~7.6B | 32.768 (hasta 131K con YaRN) | Apache 2.0 | Hugging Face, amplio ecosistema |
| Mistral-7B-Instruct | ~7.2B | 32.768 | Apache 2.0 | Hugging Face, GGUF, Ollama, vLLM |
| Llama 3.1 8B Instruct | ~8B | 131.072 | Llama 3.1 Community License | Hugging Face, ecosistema amplio |

La comparativa se limita a parámetros, contexto, licencia y disponibilidad, ya que no se han publicado resultados de benchmarks de DexAI 3.6 que permitan contrastar rendimiento. DexAI 3.6 comparte la estructura de pesos de la familia Qwen2 (etiqueta `qwen2`), por lo que su perfil de despliegue y cuantización es análogo al de Qwen2-7B-Instruct.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, evaluaciones de seguridad ni análisis de sesgos; no hay evidencia pública que respalde las capacidades declaradas en la model card.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se documentan mitigaciones específicas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La model card no detalla el dataset de entrenamiento, el número de tokens ni el proceso de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y calidad.
- El soporte multilingüe se declara para más de 25 idiomas, pero solo 12 figuran en el campo `language` del repositorio; el rendimiento real por idioma no está verificado.
- La ventana de contexto efectiva puede degradarse en los extremos superiores de los 32K tokens; no hay datos de rendimiento en contextos largos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene verificar el cumplimiento de las licencias de los datos de entrenamiento, no documentados.
- El modelo aplica una identidad propia por defecto; en producción puede requerir un system prompt explícito para evitar respuestas autorreferenciales no deseadas.
- No se ofrece formato GGUF en el repositorio, lo que limita el despliegue directo con llama.cpp u Ollama sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/rajarshisomvanshi/DexAI-3.6
- Sitio web de Dextora: https://dextora.org
- Repositorio de la familia Qwen2 (arquitectura base declarada): https://huggingface.co/Qwen/Qwen2-7B-Instruct
- Documentación de vLLM: https://docs.vllm.ai
- Documentación de Text Generation Inference: https://huggingface.co/docs/text-generation-inference
