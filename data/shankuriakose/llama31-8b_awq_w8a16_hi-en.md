# shankuriakose/llama31-8b_awq_w8a16_hi-en

## Resumen

`shankuriakose/llama31-8b_awq_w8a16_hi-en` es una cuantización weight-only AWQ en esquema W8A16 (pesos en 8 bits, activaciones en 16 bits) del modelo base `meta-llama/Llama-3.1-8B-Instruct` de Meta. El autor, `shankuriakose`, la ha publicado como artefacto de investigación para estudiar si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. La calibración se realizó con texto de dominio general en proporción 50/50 de hindi e inglés (512 muestras de hasta 2048 tokens).

El modelo conserva la arquitectura y el tokenizador del Llama 3.1 8B Instruct original, pero los pesos de las capas lineales (excepto `lm_head`) se almacenan en 8 bits mediante AWQ, lo que reduce el tamaño del repositorio a 9,2 GB. No es un modelo afinado ni evaluado para producción: la model card lo describe explícitamente como un artefacto de investigación. Su interés radica en servir como punto de comparación controlado en estudios de robustez de cuantización en contextos multilingües y code-switched.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) |
| Parametros totales | 8B (modelo base; recuento no verificado en la ficha de HF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | AWQ weight-only W8A16 (pesos 8 bits, activaciones 16 bits); calibración en `torch.bfloat16` |
| Idiomas soportados | Hindi e inglés (calibración 50/50); el modelo base soporta multilingüe según Llama 3.1 |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (compatible con `compressed-tensors` y `llm-compressor`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con atención por grupos (GQA), RoPE y ventana de contexto de 128 000 tokens. Sobre ese modelo base se aplicó una cuantización post-entrenamiento con `llm-compressor` (versión 0.14.0.1) usando el modificador `AWQModifier` y el esquema W8A16. Las capas objetivo son todas las lineales excepto `lm_head`, que se mantiene en precisión original.

La calibración empleó 512 muestras de hasta 2048 tokens con condición `hi_en` (50 % hindi, 50 % inglés) en dominio general. El proceso se ejecutó con Python 3.10.22, `compressed-tensors` 0.19.0, `transformers` 5.17.0, `torch` 2.13.0, `datasets` 5.2.0 y `accelerate` 1.15.0. No se realizó ningún ajuste fino adicional ni RLHF/DPO sobre el modelo cuantizado; los datos de entrenamiento originales del Llama 3.1 8B Instruct no se detallan en la información disponible.

## Capacidades

- Generación de texto en hindi, inglés y mezcla hindi-inglés (code-switching), aunque no se han publicado evaluaciones específicas de calidad.
- Razonamiento, generación de código y matemáticas heredados del modelo base Llama 3.1 8B Instruct.
- Soporte de tool calling y function calling (capacidad del modelo base).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Ventana de contexto larga (128 000 tokens) heredada del base.
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Investigación sobre cuantización multilingüe: comparar el rendimiento de este checkpoint W8A16 frente al Llama 3.1 8B Instruct en FP16/BF16 sobre prompts en hindi, inglés y code-switched, para medir la degradación introducida por AWQ en cada condición.
- Evaluación de robustez de code-switching: usar el modelo como punto de partida en benchmarks de conversación hindi-inglés (por ejemplo, tareas de clasificación o generación) y analizar si la calibración bilingüe mitiga la pérdida de calidad.
- Despliegue experimental con vLLM: el repositorio incluye un ejemplo mínimo (`LLM(model="<this repo id>")`) para servir el modelo en un endpoint compatible con OpenAI, útil en prototipos de investigación.
- Generación de texto en inglés y hindi en entornos con restricciones de memoria: al ocupar 9,2 GB en disco y pesos de 8 bits, permite inferencia en GPU de gama media (por ejemplo, RTX 4090) donde el modelo en BF16 sería más ajustado.
- Estudio de calibración AWQ: servir como referencia reproducible (versiones de librerías y receta documentadas) para replicar experimentos de cuantización con `llm-compressor`.
- Base para experimentos de ajuste ligero (LoRA/QLoRA) sobre modelos cuantizados en contextos bilingües hindi-inglés, siempre que se respete la licencia Llama 3.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para los pesos en W8A16, más overhead de KV cache y activaciones; con contexto largo (128 000 tokens) el KV cache puede requerir decenas de GB adicionales según el batch.
- GPU recomendadas: A100 40/80 GB, H100, L40S para contextos largos y batches grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y potencialmente en GPUs de 12 GB con contexto corto.
- Opciones de despliegue: vLLM (soportado explícitamente en la model card), transformers con `compressed-tensors`, text-generation-inference (tag `text-generation-inference` presente). No se menciona soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `shankuriakose/llama31-8b_awq_w8a16_hi-en` | 8B | 128 000 | AWQ W8A16 | Llama 3.1 Community | Artefacto de investigación, calibración hi-en |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128 000 | BF16/FP16 | Llama 3.1 Community | Modelo base original |
| Cuantizaciones AWQ W4A16 de Llama 3.1 8B (comunidad) | 8B | 128 000 | AWQ W4A16 | Llama 3.1 Community | Menor huella de memoria, mayor compresión |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128 000 | BF16/FP16 | Llama 3.2 Community | Alternativa más ligera, menor capacidad |

No se dispone de datos de rendimiento comparativos publicados para este checkpoint.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no está afinado ni evaluado para uso en producción.
- Riesgo de alucinación: heredado del modelo base Llama 3.1 8B Instruct; la cuantización W8A16 puede incrementar ligeramente la degradación en tareas sensibles.
- Sesgos: no se han documentado sesgos específicos para este checkpoint; los del modelo base persisten.
- Limitaciones de idioma: la calibración se centró en hindi e inglés; el comportamiento en otros idiomas no está caracterizado.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial está sujeto a los términos de Meta (incluida la política de uso aceptable y la atribución "Built with Llama").
- Compatibilidad: requiere versiones recientes de `transformers` (5.17.0 en la receta) y `compressed-tensors` 0.19.0; versiones antiguas pueden no cargar los pesos correctamente.
- No se han publicado métricas de calidad ni comparativas frente al modelo en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_awq_w8a16_hi-en
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio `llm-compressor`: no disponible en la información proporcionada
- Repositorio `compressed-tensors`: no disponible en la información proporcionada
- Paper de AWQ: no disponible en la información proporcionada
