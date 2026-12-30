# sevastopaul2041/qwen2.5-0.5b-gsm8k-continued-sft

## Resumen

El modelo `qwen2.5-0.5b-gsm8k-continued-sft` es un checkpoint de investigación derivado de Qwen2.5 0.5B, ajustado en dos fases sobre el conjunto de datos GSM8K de problemas matemáticos de primaria en inglés. Lo publica el usuario de Hugging Face `sevastopaul2041` dentro de un estudio sobre post-entrenamiento para razonamiento matemático, y constituye la continuación de un ajuste supervisado (SFT) previo, `qwen2.5-0.5b-gsm8k-sft`, que funciona como modelo base.

El interés del checkpoint no reside en su capacidad bruta, sino en que documenta y cuantifica el efecto del sobreentrenamiento: se aplicaron 2.133 actualizaciones adicionales sobre el padre consumiendo 68.256 ejemplos en nueve pasadas completas del dataset, lo que incrementó la pérdida de validación de 0,418 a 0,879 y degradó la precisión estricta en el conjunto de prueba de GSM8K de 35,6 % (snapshot de 200 pasos) a 32,4 %. El autor lo publica como control cronometrado para comparar tiempos de entrenamiento con una variante entrenada mediante GRPO, que obtuvo una ventaja de 4,8 puntos.

Se trata, por tanto, de un artefacto de investigación reproducible con semilla fija (42), entrenamiento de parámetros completos en una única A100 de 80 GB y protocolo de evaluación publicado, más que de un modelo destinado a producción. Su tamaño reducido y su licencia Apache 2.0 lo hacen fácil de ejecutar, pero sus limitaciones en razonamiento matemático están explícitamente declaradas por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (Qwen2.5 0.5B) |
| Parametros totales | 494.032.768 (según metadatos del Hub) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible de forma explícita en la model card; la configuración de entrenamiento limitó las secuencias a 1.024 tokens y la evaluación generó hasta 320 tokens nuevos sobre el mismo conjunto de preguntas |
| Tipos de cuantizacion | No disponible (el repositorio contiene únicamente pesos en safetensors; no se publican artefactos GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, pipeline `text-generation`) |
| Tamaño del repositorio | 2,0 GB |
| Modelo base | `sevastopaul2041/qwen2.5-0.5b-gsm8k-sft` |
| Dataset de entrenamiento | `openai/gsm8k` (split principal), RLHF/DPO: no disponible |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2.5 0.5B, un transformer decoder-only denso con 494 millones de parámetros y tokenizador propio de la familia Qwen2. No hay innovaciones arquitectónicas propias del checkpoint: todas las modificaciones son de pesos.

El entrenamiento fue de parámetros completos sobre GSM8K main, ejecutado en una A100 de 80 GB con semilla 42, precisión mixta BF16 y pesos maestros en FP32, usando PyTorch 2.8.0, Transformers 4.57.1 y TRL 0.24.0. El optimizador AdamW se reinicializó desde los pesos originales de SFT con una tasa de aprendizaje de 1e-5; la pérdida se calculó únicamente sobre los tokens del asistente, con lote efectivo de 32 (8 × 4) y un límite de 1.024 tokens. Se realizaron 2.133 actualizaciones que consumieron 68.256 ejemplos —nueve pasadas completas más 108 lotes— rebarajando con semillas 43 a 52. El tiempo cronometrado de entrenamiento fue de 1.794,017 segundos, excluyendo validación y publicación. El autor señala que este tiempo se aproxima al de entrenar GRPO sobre un modelo de 0,5B en GPU, aunque la comparación es de tiempo de reloj, no de FLOPs. No se empleó RLHF ni DPO.

Como paso preliminar al ajuste posterior se definió una instrucción fija: "Show your worked calculations. End with exactly one line in the format #### <answer>, using only a number after ####."

## Capacidades

- Generación de texto en inglés con modo conversacional mediante la plantilla de chat del tokenizador (`add_generation_prompt=True`).
- Resolución de problemas aritméticos narrados de tipo escolar (GSM8K), con cálculo paso a paso explícito.
- Formato de salida controlado: una única línea final `#### <número>` que el evaluador puede analizar léxicamente; el 98,6 % de las respuestas de test producen una respuesta final analizable.
- Seguimiento de instrucciones simples de formato embebidas en un único mensaje de usuario.
- No se documentan capacidades de tool calling, function calling, comportamiento agente, visión, audio, razonamiento multimodal ni modo de razonamiento extendido.
- Capacidad multilingüe: solo inglés declarado; no disponible otra cobertura.
- Etiquetas `think`: no aparecen en la información disponible; el modelo no documenta un modo de pensamiento extendido.

## Casos de uso

- Evaluación reproducible de sobreentrenamiento en SFT: el checkpoint sirve como control cronometrado frente a la variante GRPO del mismo estudio, permitiendo analizar la degradación por sobreajuste (32,4 % frente a 35,6 % en el snapshot de 200 pasos).
- Investigación en post-entrenamiento a bajo coste: con 494 millones de parámetros se puede reproducir el ajuste completo en una sola GPU de 80 GB en menos de media hora de cómputo, lo que facilita buclear experimentos de hiperparámetros, tasas de aprendizaje y número de pasadas.
- Análisis de longitud y truncamiento de generaciones: los metadatos del estudio (longitud media de 119,4 tokens, 0,8 % de truncamientos) permiten validar analizadores sintácticos de salida y políticas de corte en pipelines matemáticos.
- Actividad docente y de divulgación sobre alineación y ajuste supervisado: el checkpoint ejemplifica de forma tangible cómo más pasos sobre un dataset pequeño no aumentan la precisión, con pérdida de validación creciente.
- Control base para investigaciones de decodificación guiada: sirve de referencia para medir cuánto mejoran técnicas de decodificación restringida o verificación de resultados frente a un modelo que produce una respuesta final analizable en el 98,6 % de los casos.
- Prueba de integración de endpoints compatibles: el repositorio está etiquetado como `endpoints_compatible` y `text-generation-inference`, de modo que puede desplegarse como endpoint mínimo para validar infraestructura antes de mover cargas reales a modelos mayores.

## Benchmarks y rendimiento

Evaluación en las mismas 500 preguntas retenidas de test de GSM8K, con decodificación greedy, un haz de búsqueda y 320 tokens nuevos:

| Metrica | Resultado |
|---|---|
| Precisión estricta (una línea `#### número`, coincidencia numérica exacta) | 162/500 = 32,4 % |
| Precisión relajada | 32,4 % |
| Precisión relajada post-hoc más caja LaTeX terminal | 32,4 % |
| Respuesta final analizable | 98,6 % |
| Longitud media de respuesta | 119,4 tokens |
| Truncamientos | 0,8 % |
| Pérdida de validación (inicio → final) | 0,418 → 0,879 (sobreajuste) |
| Snapshot de 200 pasos (control previo) | 35,6 % estricto |

| Comparativa del estudio | Diferencia en GSM8K |
|---|---|
| Variante GRPO frente a este SFT continuado | +4,8 puntos a favor de GRPO (intervalo bootstrap emparejado al 95 %: [0,6; 9,2]) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks fuera de GSM8K en la información disponible.

## Requisitos de hardware

- Inferencia en BF16: 494 millones de parámetros suponen aproximadamente 1 GB de pesos, más caché de clave/valor; cabe con holgura en cualquier GPU de consumo con 4 GB o más de VRAM y también en CPU.
- En FP32 los pesos ocupan unos 2 GB, también asumible en GPU de consumo.
- GPU utilizadas en el estudio: una A100 de 80 GB para entrenamiento completo (BF16 con pesos maestros FP32), lote efectivo de 32 y límite de 1.024 tokens.
- GPU recomendadas: cualquier RTX 3060/4070/4090 o superior para inferencia interactiva; A100, H100 o L40S si se van a hacer ajustes completos con lotes grandes.
- Despliegue: compatible con Transformers, text-generation-inference (etiqueta `text-generation-inference`) y con endpoints estándar. vLLM, llama.cpp u Ollama no están documentados en la información disponible; el repositorio solo ofrece safetensors, sin GGUF.
- Ajustes de generación: los valores guardados por defecto no coinciden con el protocolo de evaluación; el script `evaluate.py` fija un `GenerationConfig` explícito con `use_model_defaults=False`, padding a la izquierda y gestión de EOS.
- Latencia y rendimiento: no disponibles. Solo se publica el tiempo de entrenamiento (1.794,017 s) y la longitud media de respuesta (119,4 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`qwen2.5-0.5b-gsm8k-continued-sft`) | 494 M | No disponible (entrenado con límite de 1.024 tokens) | 32,4 % estricto (500 preguntas) | Apache 2.0 | Hugging Face, safetensors |
| `sevastopaul2041/qwen2.5-0.5b-gsm8k-sft` (padre) | 494 M | No disponible | No publica métrica propia en la información disponible | Apache 2.0 | Hugging Face |
| Variante GRPO del mismo estudio (0,5B) | 494 M | No disponible | +4,8 puntos sobre este checkpoint | No disponible | No disponible |
| Qwen2.5-0.5B base (referencia de la familia) | 494 M | Contexto de la familia no detallado en la información disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Estudio de una sola semilla y un solo benchmark: los intervalos bootstrap remuestrean preguntas, no ejecuciones de entrenamiento, por lo que la incertidumbre real de la estimación es mayor de lo que sugiere el intervalo.
- Sobreajuste demostrado: la pérdida de validación se duplicó durante la continuación (0,418 a 0,879) y la precisión estricta cayó 3,2 puntos respecto al snapshot de 200 pasos.
- Respuestas incorrectas o truncadas: hay un 0,8 % de truncamientos y un 1,4 % de respuestas sin una línea final analizable; incluso con el número final correcto, los cálculos intermedios pueden ser inválidos.
- El autor declara explícitamente que no debe usarse el modelo para decisiones con consecuencias; exige verificar los cálculos de forma independiente.
- Cobertura lingüística solo en inglés y un único dominio (problemas aritméticos escolares); el comportamiento fuera de ese reparto no está caracterizado.
- Riesgo de alucinación no cuantificado: no hay datos de evaluación en tareas generales, matemáticas avanzadas, código o conversación abierta.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; sitúa el checkpoint como investigación, no como componente de producción.
- Los parámetros de generación por defecto del repositorio no reproducen la evaluación publicada: cualquier cifra propia debe obtenerse fijando la `GenerationConfig` del script de referencia.
- Cualquier ajuste de contexto superior a 1.024 tokens no está validado por el entrenamiento descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sevastopaul2041/qwen2.5-0.5b-gsm8k-continued-sft
- Modelo base (padre): https://huggingface.co/sevastopaul2041/qwen2.5-0.5b-gsm8k-sft
- Revisión concreta de pesos publicada: https://huggingface.co/sevastopaul2041/qwen2.5-0.5b-gsm8k-continued-sft/tree/3a25f5a8345b7fccc17e67185ad013233975cd76
- Predicciones y métricas: https://huggingface.co/sevastopaul2041/qwen2.5-0.5b-gsm8k-continued-sft/tree/181dc5288d7454bb6dda89817e8659b7def64801/results
- Estudio y limitaciones (repositorio): https://github.com/sevastopaul2047/math-reasoning-post-training
- Script de evaluación: https://github.com/sevastopaul2047/math-reasoning-post-training/blob/main/evaluate.py
- Código de entrenamiento (commit concreto): https://github.com/sevastopaul2047/math-reasoning-post-training/tree/7a8a3159794cbdb5301dd4bb1dfff0237f54d02d
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k/tree/740312add88f781978c0658806c59bc2815b9866
