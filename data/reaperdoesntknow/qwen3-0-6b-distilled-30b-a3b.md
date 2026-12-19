# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un modelo de lenguaje causal de 0,6B parámetros derivado de Qwen/Qwen3-0.6B mediante destilación de conocimiento desde el profesor Qwen3-30B-A3B-Thinking-2507 sobre un corpus de 6.122 muestras de razonamiento STEM con cadena de pensamiento (CoT). Lo desarrolla el usuario reaperdoesntknow (atribuido a Convergent Intelligence LLC, Research Division) y su objetivo es transferir la estructura de deliberación extendida de un modelo MoE de 30B a un estudiante de menos de 1B parámetros, con una ratio de compresión de 50x.

La propuesta técnica se apoya en dos decisiones: usar como profesor la variante Thinking (que genera trazas de razonamiento más largas y con distribuciones softmax de mayor entropía) en lugar de la Instruct, y aplicar una pérdida ponderada por prueba (proof-weighted loss) que amplifica 2,5x la contribución de los tokens dentro de la región de derivación (`Proof:` a `Final Answer:`), con decaimiento lineal hasta 1,5x. El resultado es un modelo pequeño orientado a derivaciones matemáticas, físicas y de ingeniería estructuradas, pensado para inferencia en dispositivos de borde.

Es relevante ahora porque ocupa el nicho de los razonadores compactos cuantizables por debajo de 500 MB, una categoría en crecimiento para pipelines multi-modelo y entornos con restricciones de memoria donde no es viable desplegar un modelo de 30B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (metadatos del Hub); 0,6B declarados en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3 con embeddings rotatorios (RoPE) y atención con consultas agrupadas (GQA), inicializado desde Qwen/Qwen3-0.6B. El entrenamiento combina dos términos de pérdida: entropía cruzada ponderada por prueba (55 % del total) y divergencia KL de destilación de conocimiento (45 %) entre las softmax del estudiante y las del profesor Qwen3-30B-A3B-Thinking-2507 a temperatura T=2,0, escalada por T². La pérdida combinada es `L = 0.55 * CE_weighted + 0.45 * KD_kl`.

Los hiperparámetros declarados son: 1 época, 5.815 muestras de entrenamiento y 307 de evaluación (5 % reservado), batch efectivo de 8, AdamW con weight decay 0,01, learning rate de 1,5e-5 a 1e-6 con decaimiento coseno y 30 pasos de calentamiento, clipping de gradiente 1,0 y precisión bf16. El corpus proviene de 12 datasets de 0xZee con cadenas de pensamiento STEM: Física (2.254), Álgebra Lineal (667), Ecuaciones Diferenciales (636), Electromagnetismo (580), Matemáticas (576), Ingeniería (574), Mecánica Clásica (343), Mecánica Teórica (307), Cálculo Avanzado (268), Física Moderna (177), Fisiología (114) y Biología Molecular (71). El formato de entrenamiento impone una plantilla fija con las secciones `Problem:`, `Proof:` y `Final Answer:`.

La model card menciona además un marco matemático denominado Discrepancy Calculus (DISC), con descomposición de la distribución del profesor en componentes suaves, de salto y de Cantor mediante la Mesh Fundamental Identity; el texto disponible está truncado y no detalla su uso operativo.

## Capacidades

- Generación de texto causal con soporte de modo thinking mediante etiquetas think, heredado del profesor.
- Razonamiento STEM estructurado con derivaciones paso a paso en matemáticas, física, electromagnetismo, mecánica, álgebra lineal, ecuaciones diferenciales e ingeniería.
- Producción de trazas de cadena de pensamiento en el formato `Proof:` / `Final Answer:`.
- Generación de código no documentada explícitamente en la información disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo está entrenado para cadenas de razonamiento, no para orquestación de agentes.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: destilación de un profesor MoE de 30B en un estudiante denso de 0,6B; cuantificable por debajo de 500 MB según el autor.

## Casos de uso

- Tutoría educativa en dispositivos de borde: el modelo puede generar derivaciones paso a paso de problemas de cálculo, álgebra lineal o mecánica en un móvil o Raspberry Pi, gracias a que sus pesos bf16 ocupan aproximadamente 1,5 GB y las versiones cuantizadas por debajo de 500 MB.
- Borrador de pruebas matemáticas en entornos docentes: acepta la plantilla `Problem:` / `Proof:` y produce cadenas de derivación con pasos intermedios, útil como primer borrador que el estudiante o el docente revisa.
- Componente razonador en pipelines multi-modelo: se puede usar como primer eslabón que propone una derivación que un modelo mayor valida, aprovechando su baja latencia y su huella de memoria reducida.
- Inferencia en IoT y sistemas embebidos: cabe en GPUs integradas o aceleradores de bajo consumo, donde un modelo de 7B o 30B no es viable.
- Generación de explicaciones técnicas para documentación de ingeniería: dado un enunciado de problema de mecánica o electromagnetismo, produce una derivación estructurada reutilizable como base de una nota técnica.
- Filtrado y clasificación de problemas STEM: puede evaluar si un enunciado pertenece a una disciplina concreta y emitir un esbozo de solución para triaje previo en un sistema de mayor escala.
- Prototipado rápido de asistentes de física y matemáticas en entornos sin GPU dedicada, usando transformers con `device_map="auto"` en CPU o GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,5 GB de pesos más overhead de activaciones y caché KV para 1024 tokens, en torno a 2 GB en total.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,8-1 GB; en 4 bits, por debajo de 0,5 GB según la model card.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16 (RTX 3050, RTX 4060, T4); en cuantización 4 bits cabe en GPUs integradas y en CPU.
- Cabe en GPU de consumo: sí, en todas las RTX actuales y en muchas integradas con cuantización.
- Opciones de despliegue: transformers (soporte nativo, `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; llama.cpp, Ollama y vLLM no están documentados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B | 0,6B | 1024 (entrenamiento) | Apache 2.0 | Destilación STEM con profesor Thinking de 30B |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en esta ficha | Apache 2.0 | Modelo base generalista |
| Qwen/Qwen3-30B-A3B-Thinking-2507 | 30B totales (MoE) | no disponible en esta ficha | Apache 2.0 | Profesor; razonamiento extendido |
| SmolLM2-360M / 1.7B | 360M / 1.7B | no disponible en esta ficha | Apache 2.0 | Modelos pequeños generalistas |

La comparación cuantitativa de rendimiento no está disponible porque el autor no publica benchmarks. Frente al modelo base Qwen3-0.6B, la diferencia es el ajuste fino con pérdida ponderada por prueba y destilación KL desde un profesor MoE; frente al profesor de 30B, la ventaja es una huella 50x menor a costa de capacidad de razonamiento.

## Limitaciones y advertencias

- Capacidad limitada por el tamaño: 0,6B parámetros es una restricción dura; el autor advierte que el modelo fallará en pruebas de más de aproximadamente 8 pasos de razonamiento y en problemas multivariable complejos.
- Riesgo de alucinación en pasos intermedios: puede generar derivaciones plausibles pero incorrectas; el autor recomienda verificación sistemática.
- Contexto corto: 1024 tokens de entrenamiento, insuficiente para tareas de razonamiento de contexto largo.
- Idiomas: solo inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Dominios subrepresentados: biología molecular y fisiología tienen muy pocas muestras (71 y 114), por lo que el rendimiento en esas áreas será peor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B también es Apache 2.0, sin restricciones adicionales conocidas.
- No apto para verificación formal de pruebas, análisis crítico de seguridad, consejo médico o legal.
- La model card incluye una URL de ejemplo (`reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking`) distinta del ID real del repositorio; conviene verificar el identificador correcto antes de cargar el modelo.
- El modelo tiene 0 likes y 2.333 descargas en el momento de la consulta; no hay evidencia pública de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Autor de los datasets: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
