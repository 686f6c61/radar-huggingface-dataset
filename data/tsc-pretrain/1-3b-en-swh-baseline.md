# TSC-pretrain/1.3B-en-swh-baseline

## Resumen

El modelo `TSC-pretrain/1.3B-en-swh-baseline` es un checkpoint de la serie TSC-pretrain 1.3B, publicado por el usuario TSC-pretrain en Hugging Face. Se trata de la ejecución "Baseline" para el par de idiomas inglés–suajili (en–swh), y corresponde al paso de entrenamiento 140.000. Es un modelo de lenguaje causal de tipo LlamaForCausalLM con 1.244.760.064 parámetros (incluyendo embeddings y cabeza de salida), 24 capas, contexto de 2.048 tokens y vocabulario de 32.000 tokens basado en el tokenizador de Llama 2.

El modelo está planteado como referencia (baseline) dentro de un estudio comparativo de preentrenamiento multilingüe para pares de idiomas, en el que se contrastan variantes Baseline, TSC y No Prepend. Su relevancia radica en servir como línea base reproducible para evaluar técnicas de preentrenamiento bilingüe inglés–suajili, más que como un modelo listo para producción. El repositorio incluye checkpoints intermedios etiquetados por paso de entrenamiento (de `iter_0010000` a `iter_0140000` en incrementos de 10.000), lo que facilita el análisis de la evolución del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal decoder-only) |
| Parametros totales | 1.244.760.064 (incluyendo embeddings y cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) y suajili (sw) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamano de vocabulario | 32.000 |
| Tokenizador | Llama 2 |
| Paso de entrenamiento | 140.000 (rama `main`) |
| Tamano del repositorio | 34,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Llama (`LlamaForCausalLM`), con 24 capas, 1.244.760.064 parámetros totales y un vocabulario de 32.000 tokens heredado del tokenizador de Llama 2. El modelo está diseñado para generación de texto autoregresiva con una ventana de contexto de 2.048 tokens.

El entrenamiento se organiza en pasos registrados mediante etiquetas de revisión (`iter_0010000` hasta `iter_0140000`, en intervalos de 10.000 pasos), y la rama `main` apunta al paso 140.000. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El sufijo "Baseline" indica que este checkpoint actúa como referencia dentro de una comparación entre variantes de preentrenamiento (Baseline, TSC y No Prepend) para el par inglés–suajili.

## Capacidades

- Generación de texto autoregresiva en inglés y suajili.
- Modelo bilingüe para el par en–swh, con tokenizador compartido de Llama 2 (32.000 tokens).
- Soporte de checkpoints intermedios por paso de entrenamiento para análisis de curvas de aprendizaje.
- Compatible con `transformers` y con text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documenta soporte multilingüe más allá de inglés y suajili.

## Casos de uso

- Línea base para investigación en preentrenamiento bilingüe: el checkpoint sirve como referencia para comparar métricas frente a las variantes TSC y No Prepend del mismo estudio, permitiendo aislar el efecto de cada técnica de preentrenamiento en inglés–suajili.
- Evaluación de la evolución del entrenamiento: gracias a los checkpoints etiquetados por paso (`iter_0010000` a `iter_0140000`), se puede medir la pérdida y métricas de generación a lo largo del tiempo para estudiar estabilidad y convergencia.
- Generación de texto en suajili para tareas de baja exigencia: con 2.048 tokens de contexto y 1,3B de parámetros, es adecuado para completar frases, resúmenes cortos o respuestas breves en suajili en entornos de experimentación.
- Fine-tuning posterior para tareas específicas en suajili: al ser un modelo pequeño (1,3B) y con licencia no especificada, puede servir de punto de partida para ajuste supervisado en tareas como clasificación o generación de respuestas, siempre que se aclare la licencia antes de uso comercial.
- Estudio de tokenización multilingüe: al usar el tokenizador de Llama 2 (32.000 tokens) frente a otros pares que usan Llama 3.2 (128.256 tokens), permite analizar el impacto de la eficiencia de tokenización en idiomas de bajos recursos como el suajili.
- Reproducción de experimentos: el código de carga con revisión fija (`revision="iter_0140000"`) facilita la reproducibilidad exacta de resultados en papers o informes técnicos.
- Despliegue ligero en entornos de pruebas: compatible con `transformers` y text-generation-inference, puede levantarse en una GPU de gama media para demos internas de generación de texto bilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB solo para pesos (1,244.760.064 parámetros × 2 bytes), más overhead de activaciones y KV cache para 2.048 tokens de contexto; en la práctica, entre 3 y 4 GB en BF16.
- En cuantización de 8 bits: aproximadamente 1,3 GB de pesos; en 4 bits: aproximadamente 0,7 GB de pesos (las cuantizaciones no están publicadas en el repo, pero son aplicables con herramientas estándar).
- GPU recomendadas: cabe holgadamente en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090; también en A100, H100 o L4 para despliegue en servidor.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 4 GB de VRAM en BF16 o 2 GB en cuantización de 4 bits.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (etiqueta `text-generation-inference`), y potencialmente llama.cpp/Ollama/vLLM tras conversión a los formatos correspondientes (no publicados en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-swh-baseline | 1,24B | 2.048 | en, sw | no disponible | Hugging Face |
| Llama 3.2 1B | 1,24B (aprox.) | 128.000 | multilingüe | Llama 3.2 Community License | Hugging Face / Meta |
| Qwen2.5 1.5B | 1,54B | 32.768 | multilingüe | Apache 2.0 (variantes) | Hugging Face / Alibaba |
| SmolLM2 1.7B | 1,7B | 8.192 | inglés principalmente | Apache 2.0 | Hugging Face |

La comparativa se basa en el tamaño y la categoría (modelos causales de ~1-2B parámetros). El checkpoint TSC-pretrain destaca por su enfoque específico en el par inglés–suajili y por su carácter de línea base experimental, mientras que Llama 3.2 1B, Qwen2.5 1.5B y SmolLM2 1.7B ofrecen contextos mucho mayores y licencias explícitas. No hay datos de benchmarks para el modelo TSC-pretrain que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide determinar si su uso comercial está permitido; es imprescindible aclararlo antes de cualquier despliegue en producción.
- Contexto limitado a 2.048 tokens, muy inferior a los modelos contemporáneos de su tamaño (Llama 3.2 1B: 128.000; Qwen2.5 1.5B: 32.768), lo que restringe tareas que requieran documentos largos.
- Modelo de línea base experimental: no está optimizado para instrucciones ni alineado con preferencias humanas (no se documenta RLHF/DPO), por lo que su comportamiento en diálogo o tareas de instrucción puede ser deficiente.
- Cobertura lingüística reducida a inglés y suajili; no se garantiza un buen rendimiento en otros idiomas.
- Tokenizador de Llama 2 (32.000 tokens) puede ser menos eficiente en suajili que tokenizadores más grandes como el de Llama 3.2 (128.256 tokens), lo que implica mayor consumo de tokens por palabra en suajili.
- Riesgo de alucinación propio de modelos de 1,3B sin alineación; no debe usarse en aplicaciones donde la precisión factual sea crítica sin verificación.
- Repositorio de 34,9 GB por la acumulación de checkpoints intermedios; conviene descargar solo la revisión necesaria.
- No se documentan sesgos conocidos ni evaluación de seguridad; se recomienda auditar antes de cualquier uso con usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-swh-baseline
- Archivos y versiones (checkpoints por paso): https://huggingface.co/TSC-pretrain/1.3B-en-swh-baseline/tree/main
- Tokenizador Llama 2 (referencia): https://huggingface.co/meta-llama/Llama-2-7b-hf
- Tokenizador Llama 3.2 (referencia para otros pares de idiomas): https://huggingface.co/meta-llama/Llama-3.2-3B
