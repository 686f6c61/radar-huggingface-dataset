# RedHatAI/starcoder2-3b-quantized.w8a8

## Resumen

StarCoder2-3b-quantized.w8a8 es una versión cuantizada a INT8 (pesos y activaciones) del modelo base bigcode/starcoder2-3b, un modelo de generación de código de 3.181 millones de parámetros desarrollado originalmente por BigCode. La cuantización ha sido realizada por Neural Magic (publicada bajo la organización RedHatAI en Hugging Face) utilizando la librería llm-compressor y el algoritmo GPTQ, con el objetivo de reducir a la mitad los requisitos de memoria GPU y disco, y duplicar aproximadamente el throughput de las multiplicaciones matriciales, manteniendo una precisión equivalente o ligeramente superior al modelo original en HumanEval.

El modelo está pensado exclusivamente para generación de código (autocompletado, relleno de funciones, continuación de contexto), no es un modelo de instrucciones, por lo que no responde bien a peticiones conversacionales del tipo "escribe una función que...". Su ventana de contexto es de 16.384 tokens, lo que lo hace adecuado para tareas de código con contexto amplio. La licencia bigcode-openrail-m permite uso comercial con condiciones.

Es relevante ahora porque ofrece una alternativa eficiente en memoria para despliegue en producción con vLLM, manteniendo el rendimiento del modelo original con un coste de hardware notablemente menor, lo que facilita su integración en pipelines de CI/CD y asistentes de código a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StarCoder2 (transformer decoder-only) |
| Parametros totales | 3.181.366.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (según configuración del modelo base StarCoder2-3B) |
| Tipos de cuantizacion | INT8 (W8A8): pesos simétricos estáticos por canal, activaciones simétricas dinámicas por token |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base StarCoder2-3B es un transformer decoder-only con atención causal estándar, entrenado por BigCode sobre el dataset The Stack v2 (bigcode/the-stack-v2-train). La versión cuantizada mantiene la arquitectura intacta y solo modifica la representación numérica de pesos y activaciones de las capas lineales dentro de los bloques transformer; la capa lm_head queda excluida de la cuantización. La cuantización se realizó con GPTQ (damping factor del 1%, 256 secuencias de 8.192 tokens aleatorios como calibración) mediante llm-compressor, aplicando un esquema W8A8 con cuantización simétrica estática por canal para pesos y dinámica por token para activaciones.

No se dispone de información sobre el proceso de RLHF o DPO en la información proporcionada; el modelo base es un modelo de lenguaje de código preentrenado, no ajustado por instrucciones. La innovación principal de esta versión es la cuantización INT8 que reduce el uso de memoria aproximadamente un 50% y aumenta el throughput de matmul aproximadamente 2x, con una recuperación de precisión del 102,3% en HumanEval pass@1 respecto al modelo sin cuantizar.

## Capacidades

- Generación de código en múltiples lenguajes de programación (el modelo base StarCoder2 está entrenado sobre The Stack v2, que cubre decenas de lenguajes).
- Autocompletado de código y continuación de funciones a partir de un prefijo.
- Relleno de código (fill-in-the-middle) en contextos de hasta 16.384 tokens.
- Generación de texto técnico y documentación asociada al código.
- No es un modelo de instrucciones: no soporta de forma fiable peticiones conversacionales ni comandos en lenguaje natural.
- Soporte de tool calling / function calling: no disponible (no es una capacidad del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles como dato declarado; el modelo base está orientado a código, no a lenguaje natural multilingüe.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Autocompletado de código en IDE: el modelo puede generar continuaciones de código a partir de un prefijo en editores como VS Code o Neovim, aprovechando su contexto de 16.384 tokens para mantener coherencia en archivos largos y su cuantización INT8 para reducir la VRAM necesaria en estaciones de trabajo.
- Generación de tests unitarios: dado un fragmento de código fuente, el modelo puede completar esqueletos de tests (por ejemplo, funciones de test con asserts) en pipelines de CI/CD, integrándose mediante vLLM con la API compatible con OpenAI.
- Relleno de código en plantillas (fill-in-the-middle): útil para completar fragmentos de código incompletos en herramientas de generación automática de parches o snippets, donde el modelo predice el hueco entre dos contextos.
- Documentación automática de funciones: el modelo puede generar docstrings y comentarios a partir de la firma y el cuerpo de una función, reduciendo el trabajo manual en bases de código grandes.
- Migración y traducción de código entre lenguajes: aunque no es un modelo de instrucciones, puede utilizarse con prompts de continuación para transformar fragmentos de un lenguaje a otro dentro de un pipeline controlado.
- Asistente de código en producción con vLLM: despliegue en un servidor con una sola GPU gracias a la reducción de memoria del 50%, sirviendo peticiones de generación de código con latencia baja y throughput duplicado respecto al modelo FP16.
- Generación de código en entornos con recursos limitados: al ocupar aproximadamente la mitad del espacio en disco (4,1 GB de repo) y de VRAM, puede ejecutarse en GPUs de consumo medio para prototipado y herramientas internas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index) y en la model card:

| Benchmark | starcoder2-3b (FP16) | starcoder2-3b-quantized.w8a8 | Recuperación |
|---|---|---|---|
| HumanEval pass@1 | 30,7 | 31,4 | 102,3% |
| HumanEval+ pass@1 | no disponible | 26,8 | no disponible |
| HumanEval pass@10 | 44,9 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB para pesos INT8, más overhead de activaciones y KV cache; en la práctica, unos 5-6 GB para contexto moderado y batches pequeños.
- GPU recomendadas: NVIDIA A100, H100, L40S para producción con vLLM; RTX 4090, RTX 3090, RTX A6000 para desarrollo y despliegue en una sola GPU.
- Cabe en GPU de consumo: sí, en GPUs con al menos 6-8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: vLLM (soporte nativo y recomendado, con serving compatible con OpenAI), transformers, TGI (text-generation-inference, etiquetado en el repo), llama.cpp/Ollama no disponible como formato nativo (el repo solo incluye safetensors comprimidos).
- Latencia y throughput estimados: no disponibles como cifras concretas; la model card indica que la cuantización INT8 duplica aproximadamente el throughput de matmul y reduce el uso de memoria un 50% respecto a FP16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| starcoder2-3b-quantized.w8a8 | 3.181 M | 16.384 | 31,4 | bigcode-openrail-m | Hugging Face (RedHatAI) |
| bigcode/starcoder2-3b (FP16) | 3.181 M | 16.384 | 30,7 | bigcode-openrail-m | Hugging Face (BigCode) |
| bigcode/starcoder2-7b | 7.000 M (aprox.) | 16.384 | no disponible en la información | bigcode-openrail-m | Hugging Face (BigCode) |
| Qwen2.5-Coder-3B | 3.000 M (aprox.) | 32.768 (aprox.) | no disponible en la información | Apache 2.0 (según versión) | Hugging Face |

Nota: los datos de los modelos comparativos no provienen de la información proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- No es un modelo de instrucciones: las peticiones en lenguaje natural del tipo "escribe una función que..." no funcionan bien; debe usarse con prompts de continuación de código.
- Riesgo de alucinación: puede generar código sintácticamente plausible pero incorrecto o APIs inexistentes; requiere validación y tests en producción.
- Sesgos conocidos: el modelo base se entrena sobre The Stack v2, que puede contener sesgos de género, culturales o de calidad de código; no se dispone de auditoría específica en la información proporcionada.
- Limitaciones de contexto: ventana de 16.384 tokens; contextos más largos requieren truncado o estrategias de troceado.
- Limitaciones de idioma: no se declaran idiomas soportados; el modelo está orientado a código, no a lenguaje natural multilingüe.
- Restricciones de licencia: bigcode-openrail-m permite uso comercial con condiciones (atribución, aceptación de términos y restricciones de uso); es necesario revisar el texto completo de la licencia antes de desplegar en producción.
- Caveat de cuantización: la calibración GPTQ usó tokens aleatorios (no datos reales de código), lo que puede afectar a la robustez en dominios de código muy específicos; se recomienda evaluar en el dominio objetivo.
- El modelo base no incluye ajuste por instrucciones ni alineación; no debe usarse como asistente conversacional sin un post-entrenamiento adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/starcoder2-3b-quantized.w8a8
- Modelo base: https://huggingface.co/bigcode/starcoder2-3b
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Paper de HumanEval: https://arxiv.org/abs/2107.03374
- Paper de HumanEval+: https://arxiv.org/abs/2305.01210
- Librería llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentación de vLLM: https://docs.vllm.ai/en/latest/
- Big Code Models Leaderboard: https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard
- Fork de evalplus de Neural Magic: https://github.com/neuralmagic/evalplus
- Dataset The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2-train
