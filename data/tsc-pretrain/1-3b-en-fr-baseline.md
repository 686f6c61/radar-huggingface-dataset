# TSC-pretrain/1.3B-en-fr-baseline

## Resumen

El modelo `TSC-pretrain/1.3B-en-fr-baseline` es un checkpoint de la serie TSC-pretrain 1.3B, desarrollado por el grupo TSC-pretrain, que corresponde a la ejecución "Baseline" para el par de idiomas inglés-francés. Se trata de un modelo de lenguaje causal de tipo Llama (`LlamaForCausalLM`) con 1.244.760.064 parámetros, 24 capas, vocabulario de 32.000 tokens y una longitud de contexto de 2.048 tokens.

El checkpoint publicado en la rama principal corresponde al paso de entrenamiento 140.000, y el repositorio conserva checkpoints intermedios etiquetados cada 10.000 pasos (`iter_0010000` hasta `iter_0140000`). La serie TSC-pretrain parece orientarse a experimentos de preentrenamiento controlados y comparativas entre configuraciones (Baseline, TSC y No Prepend), por lo que este modelo tiene interés como referencia reproducible más que como modelo listo para producción.

El modelo emplea el tokenizador de Llama 2 (32.000 tokens) y se distribuye en formato SafeTensors BF16, con soporte para `transformers` y text-generation-inference. Su relevancia actual es principalmente metodológica: permite comparar el efecto de distintas estrategias de preentrenamiento sobre un mismo presupuesto de parámetros y datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal decoder-only) |
| Parametros totales | 1.244.760.064 (incluyendo embeddings y cabeza de salida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 SafeTensors) |
| Idiomas soportados | Inglés (en) y francés (fr) |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (BF16) |

Otros datos de la model card: 24 capas, vocabulario de 32.000 tokens, tokenizador Llama 2, checkpoint principal en el paso 140.000, tags de revision `iter_0010000` a `iter_0140000` en incrementos de 10.000.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only estándar de la familia Llama (`LlamaForCausalLM`), con 24 capas y 1.244.760.064 parámetros totales incluyendo embeddings y cabeza de salida. El vocabulario es de 32.000 tokens, correspondiente al tokenizador de Llama 2, que según la model card se comparte entre las tres variantes de la serie (Baseline, TSC y No Prepend) para el par inglés-francés.

El checkpoint publicado corresponde al paso de entrenamiento 140.000 de la ejecución Baseline. El repositorio mantiene checkpoints intermedios cada 10.000 pasos, lo que sugiere un entrenamiento de preentrenamiento supervisado con evaluación periódica. No se ha publicado en la información disponible el número total de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste instructivo. Tampoco se documentan innovaciones técnicas específicas más allá de la arquitectura Llama estándar.

## Capacidades

- Generación de texto autoregresiva en inglés y francés.
- Modelo base de preentrenamiento: no se documenta ajuste instructivo ni modo de razonamiento explícito.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a los dos idiomas declarados (en, fr).
- No se documentan capacidades de visión, audio ni etiquetas think.
- Compatible con `transformers` y con text-generation-inference (tag `text-generation-inference`).

## Casos de uso

- Evaluación comparativa de estrategias de preentrenamiento: el checkpoint sirve como línea base (Baseline) frente a las variantes TSC y No Prepend de la misma serie, permitiendo medir el efecto de cada método sobre perplejidad y tareas downstream en inglés y francés.
- Investigación en modelos pequeños de 1.3B: adecuado para estudiar escalado, tokenizadores y curvas de aprendizaje con presupuesto de cómputo reducido, gracias a los checkpoints intermedios cada 10.000 pasos.
- Generación de texto en inglés y francés en entornos de investigación: puede emplearse para completar texto o generar borradores en ambos idiomas con una ventana de 2.048 tokens.
- Fine-tuning posterior: al ser un modelo base con pesos BF16 en SafeTensors, es un punto de partida razonable para ajuste supervisado en tareas específicas de inglés o francés antes de desplegar.
- Experimentos de destilación o adaptación con LoRA: su tamaño de 1.3B permite iterar rápidamente en una sola GPU consumer.
- Análisis de tokenización multilingüe: al usar el tokenizador de Llama 2 con 32.000 tokens, permite estudiar el impacto de la tokenización en el rendimiento inglés-francés frente a otros pares de la serie que usan Llama 3.2 (128.256 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB solo de pesos (1.244.760.064 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, alrededor de 3-4 GB para contextos de 2.048 tokens.
- En cuantización de 8 bits: aproximadamente 1,3 GB de pesos; en 4 bits: aproximadamente 0,7 GB de pesos (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; cabe holgadamente en RTX 3060, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en BF16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (tag oficial), y previsiblemente llama.cpp/Ollama/vLLM al ser arquitectura Llama estándar, aunque no se documenta explícitamente en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TSC-pretrain/1.3B-en-fr-baseline | 1,24B | 2.048 | No disponible | Hugging Face (0 descargas, 0 likes) |
| Llama 2 7B (tokenizador de referencia) | 6,7B | 4.096 | Llama 2 Community License | Hugging Face, ampliamente disponible |
| Llama 3.2 3B (tokenizador de referencia para en-bn/en-hi) | 3,2B | 128.000 | Llama 3.2 Community License | Hugging Face, ampliamente disponible |

No se dispone de datos de rendimiento comparativos publicados para este checkpoint. La comparativa se limita a parámetros, contexto, licencia y disponibilidad; el modelo de 1,3B es sustancialmente menor que Llama 2 7B y Llama 3.2 3B, con un contexto también menor (2.048 frente a 4.096 y 128.000 tokens respectivamente).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo base sin ajuste instructivo: no está alineado para seguir instrucciones ni para conversación; su salida puede ser incoherente en tareas de diálogo.
- Riesgo de alucinación: al ser un modelo de 1,3B entrenado como base, la generación de hechos es poco fiable.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a inglés y francés; no se garantiza calidad en otros idiomas.
- Tokenizador de Llama 2 con 32.000 tokens: no es intercambiable con los checkpoints de la serie que usan Llama 3.2 (128.256 tokens); hay que cargar el tokenizador correspondiente a cada checkpoint.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: no hay evidencia de uso comunitario ni de validación externa.
- Tamaño del repositorio de 34,9 GB: incluye múltiples checkpoints intermedios, lo que puede complicar la descarga y el almacenamiento.
- No se documentan sesgos específicos, pero un modelo base entrenado en inglés y francés hereda los sesgos de sus datos de entrenamiento, cuya composición no se ha publicado.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-fr-baseline
- Archivos y versiones (checkpoints): https://huggingface.co/TSC-pretrain/1.3B-en-fr-baseline/tree/main
- Tokenizador Llama 2 de referencia: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Tokenizador Llama 3.2 de referencia: https://huggingface.co/meta-llama/Llama-3.2-3B
