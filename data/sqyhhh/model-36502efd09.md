# sqyhhh/model-36502efd09

## Resumen

`sqyhhh/model-36502efd09` es un checkpoint de investigación de tipo fine-tuning completo (full-parameter) derivado de `Qwen/Qwen2.5-Coder-7B-Instruct`. Lo publica el usuario `sqyhhh` en Hugging Face y se distribuye como un ajuste experimental sobre 2.266 pares de preferencia durante dos épocas, con beta=0,1, LR pico de 1e-6 y batch global de 16. El repositorio contiene pesos en BF16 (cuatro shards) más tokenizador, listo para cargarse directamente con Transformers.

El modelo hereda la arquitectura y el tamaño del base: un transformer decoder-only de Qwen2 con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones). Al ser un ajuste de preferencias sobre un modelo instruct de código, su propósito práctico es el de un checkpoint de investigación para evaluar el efecto de ese procedimiento de optimización sobre las capacidades de generación de código y conversación del base.

Su relevancia es limitada pero concreta: sirve como referencia reproducible (el autor incluye identificador de checkpoint y digests SHA-256 en `snapshot_sha256.json`) para estudiar cómo un ajuste de preferencias de pocos pasos afecta al rendimiento de un Coder-7B. No es un modelo de producción ni un lanzamiento oficial de Qwen; conviene tratarlo como artefacto experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según tags `qwen2`) |
| Parámetros totales | 7.615.616.512 (~7,6 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el base Qwen2.5-Coder-7B-Instruct soporta hasta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantización | No disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 4 shards; repo de 15,2 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva de `Qwen/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only denso de la familia Qwen2 con atención de múltiples cabezas y normalización RMSNorm. El autor no modifica la arquitectura: solo ajusta los pesos del base mediante un procedimiento que denomina "TSP" (full-parameter) sobre 2.266 pares de preferencia durante dos épocas, con beta=0,1, learning rate pico de 1e-6 y batch global de 16. El ajuste es de parámetros completos, no LoRA ni QLoRA, y se parte del instruct base original.

El resultado se publica como checkpoint BF16 completo en cuatro shards, con tokenizador incluido y verificación de integridad mediante `snapshot_sha256.json`. No se documentan datos de entrenamiento adicionales (composición del dataset de preferencias, número de tokens, uso de RLHF/DPO/ORPO/SimPO, etc.), ni innovaciones técnicas como decodificación especulativa o atención lineal. La evaluación se realizó con seed 20261004, según indica la model card.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del base instruct.
- Generación de código en múltiples lenguajes, con foco en tareas de programación (el base es un Coder).
- Razonamiento de código: explicación, depuración y refactorización, en la medida en que el ajuste de preferencias no degrade estas capacidades.
- Soporte de tool calling / function calling: no confirmado explícitamente en esta ficha; depende de la plantilla de chat del base Qwen2.5-Coder.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Reproducción de experimentos de ajuste de preferencias: el checkpoint incluye identificador y digests SHA-256, lo que permite reproducir la evaluación con seed 20261004 y comparar contra el base Qwen2.5-Coder-7B-Instruct en tareas de código.
- Investigación sobre degradación o mejora tras TSP: útil para medir si un ajuste de 2 épocas con 2.266 pares de preferencia mejora la alineación sin perder capacidades de generación de código.
- Generación de código asistida en entornos de desarrollo: el modelo puede usarse como autocompletado o generador de funciones en editores, siempre con revisión humana del código producido, como advierte el autor.
- Explicación y depuración de fragmentos de código: el base Coder-7B-Instruct está entrenado para responder preguntas sobre código; el ajuste de preferencias puede afinar el estilo de respuesta.
- Evaluación comparativa de checkpoints: integrarlo en pipelines de evaluación (HumanEval, MBPP, etc.) para contrastar el efecto del ajuste frente al base y frente a otros checkpoints de la misma familia.
- Base para ajustes posteriores: al ser un checkpoint BF16 completo con tokenizador, puede servir como punto de partida para nuevos fine-tunings (SFT, DPO) en dominios específicos de código.
- Despliegue en entornos de investigación con vLLM o TGI: el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad con esos servidores, útil para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que la evaluación se realizó con seed 20261004, sin reportar métricas concretas (HumanEval, MBPP, MMLU, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo de pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- Cuantización a 8 bits: ~8 GB de pesos, cabe en GPUs de 12-16 GB con contexto reducido.
- Cuantización a 4 bits (GGUF/AWQ, no publicada por el autor pero generable): ~4-5 GB de pesos, apta para RTX 3060 12 GB, RTX 4070, RTX 4090.
- GPU recomendadas: A100 40/80 GB, H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Consumer GPU: sí, en cuantización 4 u 8 bits; en BF16 requiere 24 GB o más.
- Opciones de despliegue: Transformers (soporte nativo, tokenizador incluido), vLLM, TGI (tag `text-generation-inference`), llama.cpp/Ollama tras conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sqyhhh/model-36502efd09` | ~7,6 B | No disponible | Apache 2.0 | Hugging Face (4 descargas) | Checkpoint experimental TSP sobre Qwen2.5-Coder-7B-Instruct |
| `Qwen/Qwen2.5-Coder-7B-Instruct` | ~7,6 B | Hasta 131.072 tokens (según documentación oficial de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado | Base oficial, con benchmarks publicados |
| `Qwen/Qwen2.5-Coder-7B` (base) | ~7,6 B | Hasta 131.072 tokens | Apache 2.0 | Hugging Face | Versión base sin instrucciones |
| `deepseek-ai/deepseek-coder-6.7b-instruct` | ~6,7 B | 16.384 tokens | DeepSeek License (uso comercial permitido con condiciones) | Hugging Face | Alternativa de código de tamaño similar |

La comparativa se basa en el modelo base declarado; no hay datos de rendimiento del checkpoint ajustado para contrastar.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo describe explícitamente como "research checkpoint" y advierte de revisar el código generado antes de usarlo.
- Sin benchmarks publicados: no hay evidencia en la información disponible de que el ajuste TSP mejore (o no degrade) las capacidades del base.
- Riesgo de alucinación: heredado del base Qwen2.5-Coder-7B-Instruct; en generación de código puede producir APIs inexistentes o lógica incorrecta.
- Idiomas no declarados: no se confirma el soporte multilingüe en esta ficha, aunque el base lo soporta.
- Contexto no confirmado: la longitud de contexto efectiva tras el ajuste no está documentada.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5-Coder conviene revisar también los términos del base (Apache 2.0 en ese caso).
- Repositorio con muy baja tracción (4 descargas, 0 likes): sin validación comunitaria ni mantenimiento conocido.
- No se publican cuantizaciones GGUF/AWQ oficiales; habría que generarlas.
- El procedimiento "TSP" no está detallado en la model card; la reproducibilidad depende de los digests y del identificador de checkpoint incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/sqyhhh/model-36502efd09
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio oficial de Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Documentación de Qwen2.5: https://qwen.readthedocs.io/
