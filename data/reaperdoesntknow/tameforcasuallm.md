# reaperdoesntknow/TameForCasualLM

## Resumen

TameForCasualLM (denominado por su autor como TAMELM-AFMoER de 1B con expansión Blackhole Rope) es un modelo de lenguaje conversacional de aproximadamente 1000 millones de parámetros desarrollado por el usuario reaperdoesntknow, vinculado al marco Discrepancy Calculus de Convergent Intelligence LLC. Se presenta como una evolución del modelo base TAMELM-AFMoER de 421M, ampliando el número de parámetros 2,5 veces e incorporando un mecanismo de enrutamiento denominado Blackhole Rope (BHR) que actúa sobre una arquitectura MoE dispersa con 16 expertos.

El modelo está orientado a generación de texto en inglés con énfasis declarado en razonamiento matemático y físico, conversación y cadenas de razonamiento (etiquetas think). Su relevancia actual es limitada desde el punto de vista de rendimiento en producción: se trata de un experimento de investigación en fase de preentrenamiento, entrenado con aproximadamente 1 millón de tokens en CPU exclusivamente en FP32, sin benchmarks publicados y con una pérdida (loss) de 3,8 al cierre del entrenamiento declarado.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos del repositorio de Hugging Face; muchos parámetros técnicos estándar (contexto máximo, cuantizaciones, resultados de evaluación) no están documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM con Adaptive Vortex y Blackhole Rope (AFMoER-BHR), MoE disperso con 16 expertos y 3 escalas temporales (fast/mid/slow) |
| Parametros totales | ~1B (aproximadamente 1000 millones) |
| Parametros activos | No disponible de forma explícita; la model card indica que un forward pass completo activa típicamente 4 expertos por paso (expert dim 128) |
| Longitud de contexto | No disponible como valor máximo; el entrenamiento se realizó con longitudes de secuencia de 512 y 1024 |
| Tipos de cuantizacion | No disponible (entrenado y distribuido en FP32; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de PyTorch para la librería transformers (tamaño de repositorio: 4,3 GB; no se especifica safetensors de forma explícita) |

Otros hiperparámetros documentados: 26 capas, dimensión de embedding 512, dimensión de fase 64, amplificación de energía 1e4, regularización de entropía de enrutamiento λ = 0,01, λ_discrepancy = 0,3 y λ_quantum = 0,001. Escalas temporales dt = 0,1 / 0,02 / 0,0005.

## Arquitectura y entrenamiento

La arquitectura TAMELM-AFMoER-BHR combina un modelo de mezcla de expertos disperso (16 expertos con dimensión de experto 128) con un mecanismo de "vórtice adaptativo" y el Blackhole Rope, descrito por el autor como un mecanismo simpléctico y multiescala de vórtice que ancla las decisiones de enrutamiento en atractores tipo gravitatorio y estabiliza las dinámicas entre las tres escalas temporales. Los parámetros θ, α y β controlan la amplificación de gradientes de discrepancia, con el objetivo declarado de mantener acotada la dinámica incluso bajo amplificación fuerte. Según la model card, el modelo activa típicamente 4 expertos por paso en un forward pass completo, con especialización temprana de los primeros 5-8 expertos y reequilibrio adaptativo posterior.

El entrenamiento se realizó sobre dos datasets: O1-OPEN/OpenO1-SFT (~500.000 tokens) y WeMake/Intelligent-Content-Understanding (~500.000 tokens), para un total aproximado de 1 millón de tokens. Se usó el optimizador AdamW con learning rate 5e-4, tamaños de lote de 8, 16 y 32, y longitudes de secuencia de 512 y 1024, todo en CPU exclusivamente en FP32. El autor reporta tiempos de 3-7 segundos por paso a longitud 1024 y lote 16, una loss final de 3,8 y el modelo se describe explícitamente como "aún en fase de preentrenamiento". No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto en inglés con estilo conversacional.
- Cadenas de razonamiento (etiquetas think) según los tags de la model card ("Conversational", "Cot").
- Énfasis declarado en matemáticas y física ("math", "physics" en los tags).
- Arquitectura MoE con enrutamiento disperso, con especialización por fases entre expertos.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni otras modalidades.

## Casos de uso

- **Experimentación académica en arquitecturas MoE temporales**: el modelo permite reproducir o extender el marco TAMELM-AFMoER y el mecanismo Blackhole Rope con recursos de CPU, dado que el entrenamiento completo se realizó en FP32 sobre CPU con ~1M de tokens; es adecuado para estudiar dinámicas de enrutamiento y especialización de expertos en entornos sin GPU.
- **Investigación sobre eficiencia en datos**: la model card reclama una reducción de ~1000x en tokens necesarios para la emergencia de razonamiento; el modelo sirve como referencia para validar o refutar experimentalmente esa hipótesis comparando curvas de pérdida y comportamiento de enrutamiento.
- **Prototipado de conversación en inglés con razonamiento visible**: para entornos de laboratorio donde se quiera inspeccionar cadenas de razonamiento (etiquetas think) en tareas sencillas de matemáticas y física, siempre que se acepte la calidad limitada derivada de una fase temprana de preentrenamiento.
- **Banco de pruebas de regularización de enrutamiento**: los parámetros λ de entropía (0,01), discrepancia (0,3) y cuántica (0,001) permiten realizar ablaciones sobre cómo afectan al equilibrio de carga entre los 16 expertos.
- **Base para fine-tuning experimental**: al estar publicado bajo Apache 2.0 y en formato transformers, puede usarse como punto de partida para ajuste supervisado en dominios específicos en inglés, aunque su calidad base es limitada.
- **Evaluación de sostenibilidad y accesibilidad**: es un caso práctico de entrenamiento de un modelo de 1B en CPU, útil como referencia para estudios comparativos de coste energético y accesibilidad de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento: loss final de 3,8, ~1M de tokens totales entrenados y tiempos por paso de 3-7 segundos en FP32 sobre CPU (longitud 1024, lote 16), frente a ~22 segundos del modelo base de 421M.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 4 GB de pesos para ~1B de parámetros, más memoria para activaciones y caché KV; el tamaño del repositorio es de 4,3 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o superiores en FP32, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño de ~1B de parámetros y los ~4,3 GB de pesos en FP32, aunque no está verificado por el autor.
- Opciones de despliegue: el modelo está publicado para la librería transformers y es compatible con endpoints; no se documentan soportes de vLLM, llama.cpp, Ollama o TGI, ni versiones GGUF.
- Latencia y throughput: no disponibles para inferencia; solo se reportan tiempos de entrenamiento en CPU (3-7 s por paso en FP32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TameForCasualLM (TAMELM-AFMoER 1B) | ~1B | No disponible (entrenado a 512/1024) | Sin benchmarks; loss de entrenamiento 3,8 | Apache 2.0 | Hugging Face (2528 descargas, 1 like) |
| TAMELM-AFMoER base (421M) | 421M | No disponible | Sin benchmarks publicados en la información disponible | No disponible | Mencionado por el autor en el mismo perfil de Hugging Face |
| Alternativas estándar de ~1B (por ejemplo, familias de modelos abiertos de 1B) | ~1B | No disponible en esta ficha | No disponible en esta ficha | Variable | No disponible en esta ficha |

No se dispone de datos de benchmarks ni de contexto máximo para establecer una comparativa cuantitativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- El propio autor indica que el modelo está en fase de preentrenamiento con una loss de 3,8; la calidad de generación no está validada y se espera limitada.
- No hay benchmarks publicados (MMLU, HumanEval, GSM8K ni similares), por lo que no existe evidencia cuantitativa de rendimiento en tareas.
- Solo soporta inglés; no se documenta comportamiento multilingüe.
- Riesgo alto de alucinación y salidas incoherentes por el escaso volumen de entrenamiento (~1M de tokens, órdenes de magnitud por debajo de lo habitual en modelos de 1B).
- No se documenta el contexto máximo soportado; las secuencias de entrenamiento fueron de 512 y 1024, por lo que cualquier uso con ventanas mayores no está respaldado.
- No hay datos de sesgos; con un entrenamiento tan reducido y datasets concretos (O1-OPEN/OpenO1-SFT y WeMake/Intelligent-Content-Understanding), el riesgo de sesgos y de sobreajuste a los mismos es elevado.
- La licencia Apache 2.0 permite uso comercial, pero el estado de preentrenamiento desaconseja su uso en producción real.
- No se documentan cuantizaciones oficiales ni integración verificada con motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp).
- La terminología empleada en la model card (Blackhole Rope, Discrepancy Calculus, "quantum terms") no está respaldada por publicaciones revisadas por pares en la información disponible; conviene tratarla como descripción del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TameForCasualLM
- Perfil del autor (portfolio Convergent Intelligence LLC: Research Division): https://huggingface.co/reaperdoesntknow
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
