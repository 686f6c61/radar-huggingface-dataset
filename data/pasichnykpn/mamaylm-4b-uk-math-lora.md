# pasichnykpn/mamaylm-4b-uk-math-lora

## Resumen

MamayLM-4B UK Math LoRA es un adaptador PEFT (LoRA) publicado por el usuario pasichnykpn sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una adaptación al ucraniano de Gemma 3 de 4B parámetros desarrollada por el INSAIT Institute. El adaptador especializa el modelo en la resolución de problemas de matemáticas de quinto de primaria en ucraniano mediante una estrategia de program-of-thought: el modelo genera una breve explicación y un programa Python cuya salida impresa constituye la respuesta final.

El repositorio contiene dos adaptadores LoRA, `v2/` y `v3/`, donde v3 continúa el entrenamiento de v2. El interés del artefacto es doble: por un lado, demuestra que un ajuste fino ligero (rango 16, ~0,3 GB de pesos) puede elevar la precisión de un modelo de 4B en una tarea concreta desde un 74,5 % de exactitud con el mismo prompt sin entrenar hasta un 99,7 % en el conjunto de validación de 302 filas; por otro, documenta con inusual transparencia el pipeline de destilación desde Qwen3-8B y Qwen3-4B con verificación por ejecución de código.

Es un artefacto de carácter académico, desarrollado para la tarea 4 del curso UCU AI 2026, no un modelo de propósito general. Su alcance está deliberadamente acotado a 29 temas de quinto curso con enunciados de estructura plantilla, y su licencia hereda la Gemma Terms of Use del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | Adaptador LoRA: no disponible (repo de 0,3 GB); modelo base: ~4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se distribuyen en safetensors (bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las proyecciones de atención y MLP del modelo base con rango LoRA 16, alpha 32 y dropout 0,05. El entrenamiento usa AdamW con schedule coseno, batch efectivo de 16 y cálculo de pérdida únicamente sobre el turno del asistente. El proceso es incremental en tres etapas: v1 parte del modelo base con 4.727 ejemplos verificados por profesor, 1 época y learning rate 1e-4; v2 continúa v1 con 1.233 filas de reglas más 600 de replay, 1 época y 5e-5; v3 continúa v2 con 1.169 filas de reglas más 800 de replay, 1 época y 5e-5.

Los datos de entrenamiento combinan tres fuentes. Primero, soluciones profesor generadas por Qwen3-8B y Qwen3-4B sobre problemas del conjunto de entrenamiento y problemas sintéticos, conservadas solo si el código ejecutado imprimía la respuesta correcta. Segundo, problemas sintéticos construidos sustituyendo los números de las frases originales por otros nuevos, con la respuesta calculada mediante una fórmula inferida por patrón de enunciado que debía reproducir todas las respuestas de entrenamiento. Tercero, filas de reglas con explicaciones y código escritos a partir de plantillas para operaciones concretas: multiplicación y división de decimales por 10/100/1000, redondeo y conteos de divisibilidad en v2; porcentajes, unidades de longitud, fracciones mixtas, división con resto, reducción de fracciones y problemas de movimiento en v3. Las 302 filas de validación se excluyeron de todos los datos de entrenamiento. El autor reconoce un solapamiento accidental de 44 de 5.959 enunciados distintos en v2 y 72 de 7.114 en v3 con preguntas del test de la competición, generado por la recreación aleatoria de números, sin uso de respuestas del test.

## Capacidades

- Resolución de problemas de matemáticas de quinto de primaria en ucraniano mediante program-of-thought: genera explicación breve más bloque de código Python.
- Ejecución simbólica delegada: la respuesta se obtiene de la salida impresa del programa, lo que reduce errores aritméticos frente a la generación directa.
- Cobertura de 29 temas de quinto curso, incluyendo decimales, redondeo, divisibilidad, porcentajes, unidades de longitud, fracciones y problemas de movimiento.
- Generación de texto en ucraniano (heredada del modelo base MamayLM).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni modo thinking en la información disponible.
- No se documentan capacidades multilingües más allá del ucraniano.

## Casos de uso

- Evaluación académica de técnicas de ajuste fino: el repositorio sirve como referencia reproducible de un pipeline completo de destilación con verificación por ejecución, útil en cursos y proyectos de investigación sobre post-entrenamiento.
- Tutor de matemáticas para educación primaria en ucraniano: el modelo explica el razonamiento y produce código verificable, lo que permite auditar cada respuesta antes de mostrarla al alumno.
- Generación de conjuntos de datos sintéticos educativos: la lógica de sustitución numérica con fórmula inferida por patrón puede reutilizarse para crear bancos de ejercicios con solución garantizada.
- Componente de un pipeline de resolución con sandbox: integrar el adaptador en un servicio que ejecute el código generado en un entorno aislado y devuelva la salida impresa como respuesta final.
- Investigación sobre program-of-thought en modelos pequeños: permite comparar el rendimiento de un modelo de 4B con adaptador frente a modelos mayores en tareas aritméticas acotadas.
- Base para adaptadores similares en otras lenguas o niveles educativos: la receta (LoRA r=16 sobre todas las proyecciones, datos profesor verificados, filas de reglas dirigidas por errores de validación) es trasladable a otros dominios con estructura plantilla.

## Benchmarks y rendimiento

Resultados sobre 302 filas reservadas del `train.csv` de la competición, decodificación greedy y exact match:

| Modelo / configuracion | Exactitud |
|---|---|
| MamayLM, zero-shot chain of thought | 0,834 |
| MamayLM, few-shot (mejor prompt) | 0,897 |
| MamayLM, mismo prompt que los adaptadores, sin entrenamiento | 0,745 |
| Adaptador v2 | 0,997 |
| Adaptador v3 | 0,997 |

Leaderboard público de Kaggle (30 % del conjunto de test): v2 0,99344; v3 0,99906. El autor advierte que las habilidades cubiertas por los datos extra de v3 se seleccionaron a partir de las predicciones de v2 sobre el test, por lo que la puntuación de v3 en el leaderboard no constituye una estimación independiente.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; los requisitos reales vienen determinados por el modelo base de ~4B parámetros.
- En bfloat16, el modelo base requiere aproximadamente 8 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; una GPU de 16 GB resulta holgada.
- En cuantización de 4 bits, el modelo base cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090.
- GPU recomendadas para producción: A100 40 GB, H100 o L40S para servir en bfloat16 con concurrencia; RTX 4090 para desarrollo y evaluación.
- Opciones de despliegue: transformers con peft (flujo documentado en la model card), vLLM o TGI fusionando el adaptador en el modelo base, llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B + adaptador v3 | ~4B + LoRA r=16 | No disponible | 0,997 exact match (302 filas) | Gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 sin adaptador | ~4B | No disponible | 0,745 con el mismo prompt; 0,897 few-shot | Gemma | Hugging Face |
| Qwen3-8B (profesor de destilación) | 8B | No disponible | No evaluado en esta tarea | Apache 2.0 | Hugging Face |
| Qwen3-4B (profesor de destilación) | 4B | No disponible | No evaluado en esta tarea | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado sobre 29 temas de quinto curso con enunciados de estructura plantilla; otros temas y problemas de redacción libre no se han probado.
- La línea `Відповідь:` generada por el modelo es menos fiable que la salida del código; debe priorizarse siempre la ejecución del programa.
- El código generado debe ejecutarse en un sandbox: no hay garantía de que el modelo no produzca código con efectos secundarios.
- Solapamiento conocido entre enunciados de entrenamiento y preguntas del test (44 de 5.959 en v2; 72 de 7.114 en v3), por lo que las métricas del leaderboard deben interpretarse con cautela.
- La puntuación de v3 en el leaderboard no es una estimación independiente, ya que sus datos de reglas se seleccionaron a partir de errores observados en el test.
- Licencia Gemma: el uso comercial está sujeto a las Gemma Terms of Use, que incluyen restricciones de uso aceptable y obligaciones de atribución.
- El adaptador solo cubre ucraniano; no se ha evaluado su comportamiento en otros idiomas.
- No se documentan sesgos específicos, pero al derivar de un modelo base ajustado con instrucciones, puede heredar los sesgos de este.
- Riesgo de alucinación en la explicación textual aunque el código sea correcto; la verificación debe basarse en la ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pasichnykpn/mamaylm-4b-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio de código: https://github.com/dark-neonus/ai_hw4_pasichnyk
