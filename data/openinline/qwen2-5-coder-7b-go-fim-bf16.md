# OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16

## Resumen

OpenInline Go FIM 7B BF16 es un ajuste fino (finetune) del modelo base Qwen/Qwen2.5-Coder-7B, desarrollado por OpenInline, especializado en autocompletado de código Go mediante fill-in-the-middle (FIM). El modelo predice una inserción corta de Go a partir del texto situado a ambos lados del cursor, lo que lo hace adecuado para extensiones de editor como VS Code (extensión OpenInline) y para servidores locales de completado.

Se distribuye como checkpoint BF16 fusionado que incluye los pesos del adaptador Go, con 7.615.616.512 parámetros y aproximadamente 15,23 GB de pesos repartidos en cuatro ficheros safetensors. La versión documentada es v0.3.0, entrenada sobre los datasets OpenInline/OpenInline-FIM y sumpterc/go-fix-sft, y publicada bajo licencia Apache 2.0.

Su relevancia radica en que permite completado inline de Go completamente local, sin servicio en la nube ni suscripción, y en que el autor publica variantes LoRA, GGUF y MLX (8 y 4 bits) para distintos entornos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, Qwen2ForCausalLM) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); variantes GGUF, MLX-8bit y MLX-4bit disponibles como repos separados |
| Idiomas soportados | No disponible en la model card (orientado a codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 ficheros: 4,88 GB, 4,93 GB, 4,33 GB y 1,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B, un transformer decoder-only de la familia Qwen2 con 7,6 mil millones de parámetros, y se ajusta mediante fine-tuning para la tarea de fill-in-the-middle en Go. Los prompts FIM utilizan los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, y la generación esperada es la inserción corta que ocupa el hueco entre prefijo y sufijo.

El entrenamiento se realizó sobre los datasets OpenInline/OpenInline-FIM y sumpterc/go-fix-sft. El checkpoint BF16 publicado fusiona los pesos del adaptador Go v0.3.0 en el modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto orientada a código Go en modo fill-in-the-middle: inserta código a partir del contexto anterior y posterior al cursor.
- Completado inline para editores: la extensión OpenInline para VS Code consume los prompts FIM a través de un endpoint local compatible con `/v1/completions`.
- Finalización de identificadores, huecos naturales de código, ediciones y hechos soportados por el contexto, según las métricas publicadas por el autor.
- Modo conversacional declarado en los tags del repositorio (`conversational`), aunque el uso principal documentado es FIM con formato de chat desactivado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües: no disponibles en la información proporcionada; el ajuste está claramente orientado a Go.

## Casos de uso

- Autocompletado local en VS Code: el modelo se sirve en un endpoint local compatible con `/v1/completions` y la extensión OpenInline envía prompts FIM con el prefijo y sufijo del fichero Go abierto. La ventaja es que las peticiones no salen de la máquina y no requieren suscripción.
- Asistentes de edición en IDE para equipos con requisitos de privacidad: al ejecutarse en local con BF16 o cuantizado en GGUF/MLX, el código fuente no se envía a servicios externos, lo que encaja en entornos con políticas estrictas de confidencialidad.
- Generación de funciones y expresiones cortas en pipelines de desarrollo: el modelo predice inserciones breves (por ejemplo, el operando que falta tras un `+`), útil para integrarlo en herramientas internas de edición o revisión de código.
- Prototipado de extensiones de editor personalizadas: el contrato de API documentado (endpoint `/v1/completions` con plantilla `qwen` y formato de chat desactivado) permite construir clientes propios sobre el checkpoint.
- Evaluación y experimentación en investigación sobre FIM: el autor publica una metodología de evaluación (OpenInline Quality Score) y conjuntos de prompts de desarrollo, lo que facilita reproducir y comparar ajustes FIM en Go.
- Despliegue en entornos Apple Silicon: las variantes MLX-8bit y MLX-4bit permiten ejecutar el modelo en equipos con memoria unificada, manteniendo el flujo de completado inline.
- Conversión a otros formatos: al ser un checkpoint BF16 completo y fusionado, sirve como fuente para generar nuevas cuantizaciones o adaptadores derivados.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias (no benchmarks estándar como MMLU o HumanEval).

Comparación de builds en MLX sobre 600 prompts de desarrollo, decodificación greedy y límite de 128 tokens:

| Check | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Natural gaps | 90 / 200 | 94 / 200 | +4 |
| Identifiers | 85 / 96 | 88 / 96 | +3 |
| Edits | 30 / 42 | 27 / 42 | −3 |
| Supported facts | 58 / 144 | 53 / 144 | −5 |
| Unwanted offers (menor es mejor) | 0 / 21 | 1 / 21 | +1 |

Comparación de desarrollo en 7B MLX 8-bit sobre 2.096 casos Go puntuados, con OpenInline Quality Score (OQS, de 0 a 100) y OQS-250 (decisión correcta en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 55.6 | 33.9 |
| Go v0.2.0 | 57.7 | 37.6 |
| Go v0.3.0 | 57.8 | 36.9 |

El propio autor señala que no hay un ganador claro entre v0.2.0 y v0.3.0: v0.3.0 gana 0,09 puntos de OQS y pierde 0,70 puntos de OQS-250. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,23 GB de pesos más overhead de activaciones y KV cache; se recomienda al menos 16-24 GB de memoria para ejecución cómoda.
- GPU recomendadas en BF16: A100, H100, L40S o GPUs con 24 GB o más (RTX 3090, RTX 4090) para inferencia local.
- En GPU de consumo: cabe en RTX 3090/4090 en BF16 con margen ajustado; para GPUs de 8-12 GB es necesario usar las variantes GGUF o MLX cuantizadas.
- Opciones de despliegue: Transformers con `Qwen2ForCausalLM` y `dtype=torch.bfloat16`; servidor local compatible con `/v1/completions` para la extensión OpenInline; variantes GGUF para llama.cpp/Ollama y variantes MLX para Apple Silicon. El repositorio está etiquetado como compatible con text-generation-inference y endpoints compatibles.
- Latencia y throughput: el autor reporta OQS-250, que mide decisiones correctas en menos de 250 ms en MLX 8-bit; no se publican cifras de throughput (tokens/s) para el checkpoint BF16. El modelo BF16 superó las ocho comprobaciones básicas de completado Go en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM Go | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B BF16 (v0.3.0) | 7,6 B | No disponible | OQS 57.8 / OQS-250 36.9 (MLX 8-bit) | Apache 2.0 | HF: BF16, LoRA, GGUF, MLX 8/4-bit |
| Qwen2.5-Coder-7B (base) | 7,6 B | No disponible en la informacion | OQS 55.6 / OQS-250 33.9 (MLX 8-bit) | Apache 2.0 | HF |
| OpenInline Go FIM 7B LoRA v0.2.0 | 7,6 B (base) | No disponible | OQS 57.7 / OQS-250 37.6 (MLX 8-bit) | Apache 2.0 | HF (LoRA) |

El ajuste Go FIM mejora al base de Qwen2.5-Coder en OQS (57,8 frente a 55,6) y en OQS-250 (36,9 frente a 33,9), aunque la diferencia entre las versiones v0.2.0 y v0.3.0 del ajuste es mínima y el autor no declara un ganador claro.

## Limitaciones y advertencias

- Riesgo de alucinación en contexto incompleto: el adaptador Go v0.3.0 acertó en 0 de 72 prompts con información ausente según el autor; es obligatorio verificar identificadores, operandos y condiciones contra el código circundante.
- Una sugerencia puede cambiar el comportamiento del programa aunque sea sintácticamente válida.
- Regresión respecto a v0.2.0 en ediciones (−3) y hechos soportados (−5), y un aumento de sugerencias no deseadas (de 0 a 1 sobre 21).
- Problemas de fronteras de tokens: el flujo MLX probado perdió un espacio inicial en una expresión `return`; hay que comprobar los límites de tokens antes de insertar texto.
- El modelo está orientado a Go; no hay información sobre calidad en otros lenguajes.
- No se documentan sesgos específicos ni limitaciones de contexto o idioma más allá de lo indicado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-Coder-7B.
- Para usar la extensión OpenInline es necesario desactivar el formato de chat y servir prompts FIM crudos; un uso incorrecto del formato degrada los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Checksums SHA256: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/blob/main/SHA256SUMS
- Documentación: https://docs.openinline.dev/
- Contrato de API compatible: https://docs.openinline.dev/providers/compatible/#api-contract
- Guía de conexión con VS Code: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Metodología OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft
