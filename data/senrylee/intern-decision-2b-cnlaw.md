# senrylee/Intern-Decision-2B-CNLaw

## Resumen

Intern-Decision-2B-CNLaw es un modelo de decisión estructurada para derecho chino continental, desarrollado por el usuario senrylee a partir de Shanghai_AI_Laboratory/Intern-Decision-2B, que a su vez es un ajuste fino de decisión sobre el backbone lingüístico Qwen3.5-2B. El modelo no es un chatbot: recibe un estado de caso (una situación de negocio ficticia) y un conjunto de opciones con sus criterios, y devuelve, tras un único forward pass, la probabilidad de cada opción y la opción seleccionada. Resuelve el problema de la selección estructurada en dominios legales, donde se requiere una respuesta discreta y trazable en lugar de texto libre.

El ajuste se realizó sobre 1.600 decisiones de opción única en derecho chino continental, limitadas a contratos, materia civil, empresa y resolución de disputas. Solo se actualizó el tronco lingüístico; el codificador visual y la capa de proyección conservan los pesos originales. Con 2.213.241.664 parámetros y un tamaño de repositorio de 4,4 GB, es un modelo compacto que cabe en GPUs de consumo.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos: predicción estructurada con probabilidades por opción, útil para integrar decisiones legales en pipelines automatizados con salida verificable. Su licencia Apache-2.0 y su tamaño lo hacen desplegable en entornos con recursos limitados, aunque su alcance idiomático se restringe al chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con backbone Qwen3.5-2B, ajustado para decisión estructurada; incluye codificador visual y capa de proyección (congelados) |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en BF16; safetensors) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 (conserva LICENSE y LICENSE-QWEN del upstream) |
| Formato de pesos | safetensors (model-language-*.safetensors, model-vision-*.safetensors, model-projector-*.safetensors, model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo parte de Intern-Decision-2B, un ajuste fino de decisión basado en Qwen3.5-2B. La arquitectura conserva el tronco lingüístico transformer de Qwen3.5-2B junto con un codificador visual y una capa de proyección heredados del checkpoint original. En este ajuste solo se entrenó el tronco lingüístico; el codificador visual y la proyección quedaron congelados. La salida no es texto generado token a token, sino una distribución de probabilidad sobre un conjunto finito de opciones definidas por el usuario mediante la estructura `criteria`.

El entrenamiento usó 1.600 ejemplos de decisión de opción única en derecho chino continental, con enunciados de situaciones de negocio ficticias limitadas a contratos, materia civil, empresa y resolución de disputas. Se ejecutaron 2 épocas con batch global 16, learning rate 2e-6 y una sola GPU en BF16. No se entrenó con el conjunto de test reservado de 200 ejemplos ni se reajustó la temperatura de calibración de confianza. La temperatura 2,1005 del checkpoint original se ajustó antes del fine-tuning y no es aplicable a este repositorio; para la selección de opción debe usarse temperatura 1, y las probabilidades no deben interpretarse como calibradas hasta reajustar la temperatura.

## Capacidades

- Predicción estructurada de opción única: dado un estado y un conjunto de opciones con criterios, devuelve la opción elegida y la probabilidad de cada opción.
- Salida probabilística por opción tras un único forward pass, sin generación autoregresiva de texto.
- Razonamiento jurídico acotado a derecho chino continental en materia de contratos, civil, empresa y resolución de disputas.
- Procesamiento de entradas multimodales potencial (codificador visual heredado), aunque no se documenta su uso en este ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo chino (zh).
- Modo thinking: no disponible.

## Casos de uso

- Clasificación de decisiones contractuales: dado un supuesto sobre incumplimiento o plazos de inspección, el modelo devuelve la opción jurídicamente aplicable con su probabilidad, útil para triaje interno de expedientes.
- Asistencia a departamentos legales en la priorización de casos: se introduce el estado del caso y las opciones de resolución, y el modelo selecciona la vía más probable para orientar la revisión humana.
- Generación de etiquetas estructuradas para datasets legales: el modelo puede usarse para anotar automáticamente pares estado-opción en corpus de derecho chino, con revisión posterior.
- Evaluación de consistencia en formación jurídica: se plantean escenarios ficticios con opciones y se comprueba la opción predicha frente a la respuesta correcta del material docente.
- Filtrado previo en pipelines de compliance: para consultas acotadas a contratos y materia civil, el modelo ofrece una primera señal de decisión que reduce el volumen de casos que llegan al experto.
- Investigación en predicción estructurada: sirve como referencia compacta (2,2B parámetros) para estudiar calibración de confianza en dominios especializados y comparar con modelos generativos.
- Despliegue en entornos con recursos limitados: su tamaño permite ejecutarlo en una sola GPU de consumo para pruebas de concepto de decisión legal automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB en BF16 para los pesos; con overhead de activaciones y contexto, se recomienda al menos 6-8 GB.
- GPU recomendadas: una sola GPU con al menos 8 GB de VRAM; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en BF16; con cuantización a 8 bits o 4 bits cabría en GPUs de 4-6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el repositorio incluye `inference.py` con la clase `DecisionEngine`; requiere Python 3.12 y PyTorch compatible con Qwen3.5. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el autor advierte explícitamente que no debe usarse como modelo conversacional en Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intern-Decision-2B-CNLaw | 2,21B | no disponible | Decisión estructurada legal (zh) | Apache-2.0 | Hugging Face |
| Intern-Decision-2B (base) | ~2B | no disponible | Decisión estructurada general | no disponible en la información | Hugging Face |
| Qwen3.5-2B (backbone) | ~2B | no disponible | Generación de texto general | no disponible en la información | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de decisión estructurada legal en chino) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: no debe usarse como chatbot ni cargarse en Ollama como modelo de diálogo.
- Solo soporta chino (zh); no se documenta rendimiento en otros idiomas.
- El dominio está acotado a contratos, materia civil, empresa y resolución de disputas de derecho chino continental; fuera de ese ámbito las predicciones no son fiables.
- Las probabilidades no están calibradas para este checkpoint: la temperatura 2,1005 del modelo original no aplica y no se incluye archivo de calibración. Para selección de opción debe usarse temperatura 1; confianza y puntuaciones esperadas no deben tratarse como probabilidades fiables hasta reajustar la temperatura.
- Riesgo de alucinación en el sentido de seleccionar opciones plausibles pero jurídicamente incorrectas; requiere validación por un experto.
- No sustituye a un abogado ni constituye asesoramiento legal formal, según advierte el autor.
- El entrenamiento se hizo con solo 1.600 ejemplos y 2 épocas, lo que limita la cobertura de casuística.
- La licencia Apache-2.0 se mantiene, pero la redistribución exige conservar `LICENSE` y `LICENSE-QWEN` y atribuir el modelo de origen.
- El codificador visual y la capa de proyección se heredan sin reentrenar; su comportamiento en este ajuste no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senrylee/Intern-Decision-2B-CNLaw
- Modelo base: https://huggingface.co/Shanghai_AI_Laboratory/Intern-Decision-2B
- Backbone lingüístico: Qwen3.5-2B (referenciado en la model card, sin URL directa en la información disponible)
- Paper, blog, repositorio o demo adicionales: no disponible
