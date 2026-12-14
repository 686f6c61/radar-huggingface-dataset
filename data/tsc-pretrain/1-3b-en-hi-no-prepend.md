# TSC-pretrain/1.3B-en-hi-no-prepend

## Resumen

El modelo `TSC-pretrain/1.3B-en-hi-no-prepend` es un checkpoint de la serie TSC-pretrain 1.3B, desarrollado por el grupo TSC-pretrain, orientado a la generación de texto en pares de idiomas inglés-hindi (en-hi). Se trata de una variante experimental denominada "No Prepend" dentro de una comparativa de tres configuraciones (Baseline, TSC y No Prepend), y esta revisión concreta corresponde al paso de entrenamiento 140.000.

Arquitectura `LlamaForCausalLM` con 1.639.024.640 parámetros totales (incluyendo embeddings y cabeza de salida), 24 capas y una ventana de contexto de 2.048 tokens. Utiliza el tokenizador de Llama 3.2 con un vocabulario de 128.256 tokens, lo que lo hace dependiente de ese tokenizador concreto y no intercambiable con los checkpoints de la serie que usan Llama 2.

Su relevancia es fundamentalmente de investigación: se trata de un modelo de preentrenamiento a escala 1.3B con 0 descargas y 0 likes en el Hub, sin licencia declarada y sin benchmarks publicados, pensado para estudiar el efecto de distintas estrategias de entrenamiento (prepend vs. no-prepend) en pares de idiomas de bajos recursos como el hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.639.024.640 (incluyendo embeddings y cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 SafeTensors) |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamano de vocabulario | 128.256 (tokenizador Llama 3.2) |
| Paso de entrenamiento | 140.000 (rama `main`) |
| Tamano del repositorio | 45,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar `LlamaForCausalLM` de tipo transformer decoder-only, con 24 capas y 1.639.024.640 parámetros en BF16. No se trata de una arquitectura MoE ni híbrida: es un transformer denso convencional. El tokenizador es el de Llama 3.2 (vocabulario de 128.256 tokens), compartido entre las variantes Baseline, TSC y No Prepend para el par en-hi, lo que permite comparaciones controladas entre configuraciones de entrenamiento.

El repositorio publica checkpoints intermedios etiquetados desde `iter_0010000` hasta `iter_0140000` en incrementos de 10.000 pasos, con la rama `main` apuntando al paso 140.000. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o alguna fase de alineación posterior. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; la única variable experimental explícita es la estrategia "no-prepend" frente al "prepend" del baseline.

## Capacidades

- Generación de texto autoregresiva en inglés e hindi.
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones ni modo de razonamiento explícito.
- Capacidad multilingüe limitada a los dos idiomas declarados (en, hi).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes o razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni otras modalidades.
- Ventana de contexto de 2.048 tokens, adecuada para tareas de longitud corta o media.

## Casos de uso

- Investigación sobre estrategias de preentrenamiento multilingüe: el checkpoint permite comparar el efecto de la configuración "no-prepend" frente a "prepend" y "baseline" en el mismo par de idiomas (en-hi) y con el mismo tokenizador, aislando la variable de entrenamiento.
- Estudio de transferencia inglés-hindi: útil para analizar cómo se comporta un modelo de 1.3B entrenado conjuntamente en ambos idiomas en tareas de generación y perplejidad.
- Experimentos de tokenización: al usar el tokenizador Llama 3.2 con 128.256 tokens, sirve para medir la eficiencia de tokenización en hindi frente a tokenizadores de vocabulario menor como Llama 2 (32.000).
- Generación de texto en hindi para prototipos: con 2.048 tokens de contexto puede emplearse en tareas de continuación de texto o generación de párrafos cortos en hindi en entornos de investigación.
- Análisis de checkpoints intermedios: la disponibilidad de revisiones cada 10.000 pasos permite estudiar la evolución de las capacidades del modelo durante el preentrenamiento.
- Base para fine-tuning posterior: al ser un modelo base de 1.3B en BF16, puede servir como punto de partida para ajuste supervisado en tareas específicas en-hi, siempre que se resuelva la ambigüedad de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,3 GB solo para pesos (1.639.024.640 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para contexto de 2.048 tokens.
- En cuantización de 8 bits: alrededor de 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM es suficiente en BF16; una RTX 4090, A100 o H100 permiten mayor throughput y batch.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) en BF16 o cuantizado.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub), y en principio llama.cpp/Ollama si se convierte a GGUF, aunque no se publican pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-hi-no-prepend | 1.639.024.640 | 2.048 | en, hi | no disponible | Hugging Face (0 descargas) |
| TSC-pretrain 1.3B en-hi (variantes Baseline y TSC) | 1.639.024.640 | 2.048 | en, hi | no disponible | Mismo repositorio/organización, revisiones por paso |
| Llama 3.2 1B (referencia de tokenizador) | ~1.240 millones | 131.072 | multilingüe | Llama 3.2 Community License | Hugging Face (meta-llama) |
| Llama 2 7B (tokenizador alternativo de la serie) | ~6.740 millones | 4.096 | multilingüe | Llama 2 Community License | Hugging Face (meta-llama) |

La comparativa con modelos de producción es limitada: el modelo es un checkpoint de investigación sin benchmarks ni licencia declarada, por lo que la comparación relevante es interna a la serie TSC-pretrain (Baseline vs. TSC vs. No Prepend).

## Limitaciones y advertencias

- Licencia no disponible: no se especifican términos de uso, lo que impide confirmar si el uso comercial está permitido; debe tratarse como no apto para producción hasta aclararlo con el autor.
- Modelo base de preentrenamiento: no está ajustado por instrucciones, por lo que no se espera un comportamiento de asistente ni seguimiento fiable de instrucciones.
- Contexto limitado a 2.048 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de RAG con muchos fragmentos.
- Riesgo de alucinación: al ser un modelo base de 1.3B sin alineación documentada, la generación puede ser incoherente o factualmente incorrecta.
- Sesgos: no se documenta análisis de sesgos; los datos de entrenamiento y su composición son desconocidos.
- Dependencia estricta del tokenizador Llama 3.2: cargar el tokenizador de otra familia (por ejemplo Llama 2) produce IDs incompatibles y resultados inválidos.
- Repositorio de 45,9 GB con múltiples revisiones: requiere gestionar el almacenamiento y seleccionar la revisión concreta (`iter_XXXXXXX`) de forma consistente para tokenizador y modelo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-hi-no-prepend
- Archivos y revisiones: https://huggingface.co/TSC-pretrain/1.3B-en-hi-no-prepend/tree/main
- Tokenizador de referencia Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Tokenizador de referencia Llama 2 7B: https://huggingface.co/meta-llama/Llama-2-7b-hf
