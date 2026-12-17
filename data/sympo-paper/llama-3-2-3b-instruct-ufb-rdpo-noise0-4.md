# sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.4

## Resumen

Llama-3.2-3B-Instruct-UFB-RDPO-noise0.4 es un fine-tune de investigación de Meta Llama 3.2 3B Instruct, publicado por el usuario sympo-paper como artefacto asociado al artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica rDPO (una variante de Direct Preference Optimization con pérdida simétrica) sobre el conjunto UltraFeedback binarizado, en el que el 40 % de las etiquetas de preferencia fueron invertidas aleatoriamente de forma deliberada para estudiar la robustez frente a ruido en las anotaciones.

La relevancia de esta ficha no es el rendimiento en producción, sino su valor metodológico: sirve como referencia reproducible para evaluar cómo las pérdidas simétricas en optimización de preferencias mitigan el efecto de etiquetas ruidosas, un problema habitual en pipelines de RLHF/DPO con datos anotados por humanos o por modelos juez. El modelo parte del checkpoint SFT del mismo autor, no directamente del Instruct original, y conserva la plantilla de chat de Llama 3.

Se distribuye en formato transformers/safetensors, con 3.212.749.824 parámetros y un repositorio de 6,4 GB, bajo la Llama 3.2 Community License. No es un modelo destinado a uso general en producción, sino a experimentación académica y comparación de algoritmos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), no disponible el detalle de capas y dimensiones en la información proporcionada |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, no documentados en la ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, inicializado desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT, que a su vez deriva de meta-llama/Llama-3.2-3B-Instruct. El ajuste se realizó con el algoritmo rDPO, una variante de DPO con pérdida simétrica, configurado con β = 0,1 y con la tasa de ruido ε igualada a la probabilidad de inversión de etiquetas (0,4). El conjunto de datos es HuggingFaceH4/ultrafeedback_binarized, split `train_prefs`, en el que el 40 % de los pares de preferencia tienen las etiquetas chosen y rejected intercambiadas de forma independiente con probabilidad 0,4 (semilla 0).

Los hiperparámetros documentados son: 1 época, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud máxima 512, longitud máxima de prompt 256, precisión bfloat16 y semilla 0. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal ni mecanismos híbridos; la contribución técnica reside en la formulación de la pérdida simétrica para preferencias ruidosas, desarrollada en el artículo asociado y en el repositorio nissymori/SymPO.

## Capacidades

- Generación de texto conversacional con la plantilla de chat de Llama 3 (el tokenizador la conserva).
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Generación de código y matemáticas básicas como capacidades heredadas del base, aunque no se documentan evaluaciones específicas en la model card.
- Soporte multilingüe heredado de Llama 3.2, no documentado explícitamente en la ficha.
- Capacidades de tool calling y function calling: no disponibles en la información proporcionada (el modelo base Llama 3.2 las soporta, pero esta ficha no las documenta).
- Modo thinking: no disponible.
- Visión y audio: no disponibles.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la ficha.

## Casos de uso

- Investigación sobre robustez a ruido en preferencias: el modelo permite reproducir experimentos de DPO con etiquetas invertidas al 40 % y comparar frente a variantes estándar de DPO, evaluando si la pérdida simétrica mantiene la calidad del alineamiento.
- Benchmarking de algoritmos de optimización de preferencias: sirve como checkpoint de referencia en estudios comparativos de rDPO, DPO, IPO o KTO bajo condiciones controladas de ruido.
- Validación de pipelines de anotación sintética: escenarios donde un modelo juez etiqueta pares de respuestas y se quiere medir el impacto de errores de etiquetado en el fine-tune resultante.
- Experimentos académicos reproducibles: el artículo y el repositorio SymPO documentan los comandos (`python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.4 ...`) para regenerar muestras y comparar curvas de entrenamiento.
- Estudio de degradación controlada: útil para cuantificar cuánto empeora un modelo de 3B al entrenarse con preferencias corruptas y calibrar expectativas antes de invertir en anotación humana de calidad.
- Prototipado en entornos con recursos limitados: al ser un modelo de 3B parámetros, cabe en GPUs de consumo y permite iterar rápidamente sobre variantes de la pérdida sin necesidad de clústeres grandes.
- Docencia y formación en RLHF: ejemplo práctico y reproducible para explicar cómo el ruido en las etiquetas afecta a DPO y cómo las pérdidas simétricas lo mitigan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de alineamiento (por ejemplo, AlpacaEval o MT-Bench) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB de pesos más overhead de activaciones y caché KV; en la práctica, alrededor de 7-8 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits: en torno a 2-2,5 GB (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia de alto throughput; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia en consumer.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16 y en tarjetas con 6 GB o más si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatible; llama.cpp, Ollama y vLLM no están documentados oficialmente para este checkpoint, aunque al ser una arquitectura Llama 3.2 estándar deberían ser compatibles tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.4 | 3,21 B | no disponible | Llama 3.2 Community | Hugging Face, 3 descargas | Fine-tune de investigación con 40 % de ruido en preferencias |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (según ficha oficial de Meta) | Llama 3.2 Community | Hugging Face, ampliamente usado | Modelo base oficial, sin ruido inducido |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,21 B | no disponible | Llama 3.2 Community | Hugging Face | Checkpoint SFT del que parte este modelo |
| Mistral-7B-Instruct | 7,24 B | 32 K | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño y licencia más permisiva |

La comparación con el Instruct oficial es la más directa: este checkpoint añade una etapa de optimización de preferencias con ruido controlado, por lo que su rendimiento esperado en tareas generales es inferior o igual al del base, y su interés es exclusivamente experimental. Frente a Mistral-7B-Instruct, la diferencia principal es de tamaño (3B frente a 7B) y de licencia (Llama 3.2 Community frente a Apache 2.0).

## Limitaciones y advertencias

- El modelo fue entrenado deliberadamente con un 40 % de etiquetas de preferencia invertidas; su calidad de alineamiento puede ser inferior a la de un DPO estándar entrenado con etiquetas limpias, y no debe usarse como modelo de producción sin evaluación previa.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, no cuantificado en la model card.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Llama 3.2 y del dataset UltraFeedback.
- Limitaciones de idioma y contexto: no documentadas en la ficha; el entrenamiento usó longitud máxima 512, lo que puede afectar a tareas que requieran contextos largos.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial está permitido con las condiciones de dicha licencia, pero conviene revisar los términos de atribución y las restricciones de uso aceptable.
- Es un artefacto de investigación con 3 descargas y 0 likes; no hay garantía de mantenimiento, soporte ni actualizaciones.
- No se documentan capacidades de tool calling, agentes ni modo thinking para este checkpoint concreto.
- Al inicializarse desde un checkpoint SFT intermedio, su comportamiento puede diferir del Llama 3.2 3B Instruct original en formatos de respuesta y estilos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.4
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Artículo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Repositorio de código: https://github.com/nissymori/SymPO
