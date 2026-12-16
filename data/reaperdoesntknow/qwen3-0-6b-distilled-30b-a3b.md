# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un ajuste fino por destilación de conocimiento del modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario reaperdoesntknow en colaboración con Convergent Intelligence LLC (Research Division). El objetivo del proyecto es transferir capacidad de razonamiento matemático y científico (STEM) desde un profesor mucho mayor, Qwen3-30B-A3B-Thinking-2507, hacia un estudiante de solo 0,6B parámetros, logrando una compresión de 50x en número de parámetros.

El modelo se entrena sobre 6.122 muestras de cadena de pensamiento (CoT) procedentes de 12 dominios STEM (física, álgebra lineal, ecuaciones diferenciales, electromagnetismo, mecánica clásica y teórica, cálculo avanzado, biología molecular, fisiología e ingeniería), todas ellas publicadas por el usuario 0xZee en Hugging Face. La innovación principal es el uso de un profesor de tipo "thinking" (que genera trazas de razonamiento extendidas antes de responder) y una función de pérdida ponderada por pruebas que amplifica el peso de los tokens de derivación frente a los de formato de respuesta.

Es relevante ahora porque demuestra que un modelo por debajo de 500 MB cuantizado puede producir derivaciones STEM estructuradas, lo que lo hace apto para inferencia en dispositivos edge, móviles o embebidos donde no caben modelos de mayor tamaño. El modelo está publicado con licencia Apache 2.0 y es compatible con la librería transformers y con text-generation-inference.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parámetros totales | 751.632.384 (aproximadamente 0,6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento) |
| Tipos de cuantización | bf16 en el repositorio; no se documentan cuantizaciones GGUF o GPTQ oficiales |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B: un transformer causal con codificación posicional rotatoria (RoPE) y atención con query grouping (GQA). El ajuste fino se realizó durante una sola época sobre 5.815 muestras de entrenamiento (el 95% de las 6.122 disponibles), reservando 307 muestras (5%) para evaluación. El lote efectivo fue de 8, con optimizador AdamW (weight decay 0,01), tasa de aprendizaje de 1,5e-5 con decaimiento coseno hasta 1e-6 y 30 pasos de warmup, clipping de gradiente de 1,0 y precisión bf16.

La función de pérdida combina dos términos: una entropía cruzada ponderada por pruebas (55% del total) que aplica un peso de 2,5x a los tokens dentro de la región de derivación (entre las marcas "Proof:" y "Final Answer:"), decayendo linealmente hasta 1,5x a lo largo del entrenamiento; y una divergencia KL de destilación de conocimiento (45% del total) entre las distribuciones softmax del estudiante y del profesor a temperatura T=2,0, escalada por T². La pérdida total es `L = 0,55 * CE_weighted + 0,45 * KD_kl`. El profesor es Qwen3-30B-A3B-Thinking-2507, cuya variante "Thinking" produce trazas de razonamiento más extensas y distribuciones de mayor entropía que la variante Instruct, lo que según el autor transfiere al estudiante una estructura de deliberación más rica. El formato de entrenamiento impone una plantilla con las secciones "Problem:", "Proof:" y "Final Answer:".

## Capacidades

- Generación de texto en inglés con formato estructurado de derivación matemática y científica.
- Razonamiento paso a paso (cadena de pensamiento) en dominios STEM: física, matemáticas, ingeniería, álgebra lineal, ecuaciones diferenciales, electromagnetismo, mecánica y biología.
- Producción de derivaciones con secciones explícitas "Proof:" y "Final Answer:".
- Razonamiento matemático y resolución de problemas de cálculo y álgebra.
- Generación de texto conversacional básico en inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera de la cadena de pensamiento interna.
- No se documenta soporte de visión, audio ni otras modalidades.
- No se documenta un modo "thinking" explícito con etiquetas think; el razonamiento se emite dentro del texto de la sección "Proof:".

## Casos de uso

- Tutoría educativa en dispositivos edge: el modelo puede generar derivaciones paso a paso de problemas de cálculo, álgebra o física en un móvil o una Raspberry Pi, gracias a que su tamaño cuantizado queda por debajo de 500 MB y su contexto de 1024 tokens es suficiente para enunciados y derivaciones cortas.
- Borrador de pruebas matemáticas en pipelines de generación aumentada: puede actuar como primer eslabón que produce una derivación estructurada ("Proof:" + "Final Answer:") que después se valida con un verificador simbólico o un modelo mayor, aprovechando su bajo coste de inferencia.
- Componente razonador en arquitecturas multi-modelo: en un pipeline donde un modelo grande planifica y un modelo pequeño ejecuta pasos intermedios, este modelo puede encargarse de subproblemas STEM acotados con latencia muy baja.
- Inferencia en IoT y sistemas embebidos: su huella de memoria reducida permite desplegarlo en placas con poca VRAM o incluso en CPU, para tareas de asistencia técnica offline en entornos sin conectividad.
- Generación de explicaciones técnicas para documentación: puede redactar derivaciones de fórmulas y procedimientos de ingeniería en inglés para guías internas, con la salvedad de que deben revisarse antes de publicarse.
- Filtrado y clasificación de problemas STEM: puede usarse para reescribir o normalizar enunciados de problemas en el formato "Problem: / Proof: / Final Answer:" antes de pasarlos a un modelo mayor, reduciendo el coste del pipeline.
- Prototipado rápido de asistentes de estudio: permite experimentar con destilación y formato CoT en un modelo pequeño antes de escalar a un profesor de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,5 GB de pesos más overhead de activaciones y KV cache; el tamaño del repositorio en el Hub es de 1,5 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,8 GB; en 4 bits, alrededor de 0,4-0,5 GB (el autor afirma que el modelo cuantizado queda por debajo de 500 MB, aunque no se publican ficheros GGUF oficiales en el repositorio).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM en bf16 (por ejemplo, GTX 1650, RTX 3050, RTX 4060); en cuantización de 4 bits cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: sí, en todas las GPU NVIDIA modernas con 2 GB o más de VRAM; también en Apple Silicon y en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el repositorio está marcado como endpoints_compatible), y potencialmente llama.cpp u Ollama tras conversión a GGUF, aunque no se distribuyen ficheros GGUF oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B (este modelo) | 0,6B | 1024 tokens (entrenamiento) | Destilación STEM CoT desde Qwen3-30B-A3B-Thinking | Apache 2.0 | Hugging Face, transformers |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en la información | Modelo base generalista | Apache 2.0 | Hugging Face, transformers |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales (MoE) | no disponible en la información | Razonamiento extendido con modo thinking | Apache 2.0 | Hugging Face, transformers |
| Otros modelos pequeños destilados en STEM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y al profesor porque no se han proporcionado datos de benchmarks ni de otros modelos destilados equivalentes en la información disponible.

## Limitaciones y advertencias

- Capacidad muy limitada por el tamaño: con 0,6B parámetros el modelo falla en pruebas de más de aproximadamente 8 pasos de razonamiento, en problemas con múltiples variables y en dominios poco representados en el entrenamiento (biología molecular, fisiología).
- Riesgo de alucinación en pasos intermedios: el autor advierte explícitamente de que el modelo puede generar pasos plausibles pero incorrectos; toda salida debe verificarse.
- Contexto corto: la longitud de entrenamiento es de 1024 tokens, por lo que no es apto para razonamiento de contexto largo ni para conversaciones multi-turno extensas.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre un corpus STEM en inglés puede heredar sesgos de ese dominio y de los datasets de 0xZee.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B y el profesor Qwen3-30B-A3B-Thinking-2507 también son Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No apto para verificación formal de pruebas, análisis de seguridad crítica, consejo médico o legal.
- No se distribuyen ficheros GGUF ni cuantizaciones oficiales; el uso en llama.cpp u Ollama requiere conversión propia.
- La model card menciona un marco matemático ("Discrepancy Calculus") cuya descripción está truncada en la información disponible; no se puede evaluar su impacto práctico.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Autor de los datasets: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
