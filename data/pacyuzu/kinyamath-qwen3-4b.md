# pacyuzu/kinyamath-qwen3-4b

## Resumen

Kinyamath-qwen3-4b es un ajuste fino (fine-tune) completo de Qwen/Qwen3-4B-Instruct-2507, desarrollado por el equipo liderado por @pacyuzu16 para la competición White Circle Halo (track ft-hf). El modelo está especializado en resolver problemas de matemáticas de primaria enunciados en kinyarwanda, explicando cada paso en ese mismo idioma y cerrando la respuesta con el resultado numérico dentro de `\boxed{}`. Con 4.022.468.096 parámetros, hereda la arquitectura transformer densa de la familia Qwen3 y una ventana de contexto nativa de 262.144 tokens del modelo base.

Su relevancia radica en el salto de rendimiento que consigue en una tarea y un idioma con muy poca cobertura: frente al 3,2 % de precisión del Qwen3-4B-Instruct-2507 original en AfriMGSM-kin, este ajuste alcanza el 26,0 %, y en un conjunto de problemas con contexto ruandés fresco sube del 29,0 % al 84,0 %. El modelo se distribuye con licencia Apache 2.0, aunque el autor advierte de que los datos de entrenamiento provienen de traducciones automáticas con NLLB-200, cuya licencia CC-BY-NC-4.0 condiciona el uso comercial.

Se trata de un modelo de nicho, pensado para investigación en multilingüismo y matemáticas, no como un asistente general. El propio autor señala que no se midieron las capacidades de matemáticas en inglés ni de conversación general tras el ajuste, por lo que su uso en producción debería limitarse a la tarea para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste fino completo del modelo base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo base Qwen3-4B-Instruct-2507; no se especifica en la model card del ajuste |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | kinyarwanda (rw); entrenado y evaluado exclusivamente en este idioma |
| Licencia | apache-2.0 (con la advertencia sobre la licencia de los datos de entrenamiento) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros con atención estándar y ventana de contexto larga. Sobre esa base se aplicó un ajuste fino completo (no LoRA), durante 2 épocas, con tasa de aprendizaje 1e-5 y scheduler coseno, filas empaquetadas de 2.048 tokens y una única GPU H100; el entrenamiento completo duró aproximadamente 4 minutos. No se menciona en la información disponible el uso de RLHF ni DPO en esta fase de ajuste.

Los datos de entrenamiento proceden de las preguntas y soluciones paso a paso del split de entrenamiento de GSM8K, traducidas automáticamente al kinyarwanda con `facebook/nllb-200-3.3B`. Solo se conservaron las traducciones que preservaban todos los números y que un filtro de calidad identificaba como kinyarwanda correcto, lo que dejó 5.359 problemas con solución, publicados como dataset `pacyuzu/kinyamath-gsm8k-rw`. El prompt de sistema empleado durante el entrenamiento instruye al modelo a razonar paso a paso y a responder únicamente en kinyarwanda, con el resultado final en `\boxed{}`; se recomienda usar exactamente ese prompt en inferencia.

## Capacidades

- Resolución de problemas matemáticos de primaria (aritmética, problemas verbales) enunciados en kinyarwanda.
- Razonamiento paso a paso explícito en kinyarwanda, con explicación de cada operación.
- Formato de respuesta estructurado: resultado final numérico dentro de `\boxed{}`.
- Generación de texto y conversación multi-turno heredadas del modelo base (no evaluadas tras el ajuste).
- Capacidades de tool calling y function calling heredadas de Qwen3-4B-Instruct-2507 (no verificadas en este ajuste).
- Capacidades de agente y razonamiento multi-paso limitadas a la tarea matemática entrenada.
- Capacidades multilingües del modelo base potencialmente degradadas por el ajuste especializado; solo el kinyarwanda está validado.

## Casos de uso

- Tutoría matemática en kinyarwanda: el modelo explica cada paso de un problema de primaria en el idioma del alumno, lo que lo hace adecuado para entornos educativos en Ruanda donde el material didáctico en lengua local es escaso.
- Evaluación de sistemas de traducción: sirve como banco de pruebas para medir si una traducción automática preserva la estructura numérica y la resolubilidad de un problema matemático.
- Investigación en multilingüismo de bajo recurso: permite estudiar cómo un ajuste fino pequeño (4 minutos en una H100) puede multiplicar por ocho la precisión en un idioma con poca representación.
- Generación de ejercicios resueltos: se pueden producir problemas con solución paso a paso en kinyarwanda para poblar plataformas de práctica, usando el formato `\boxed{}` para extraer la respuesta automáticamente.
- Benchmark de razonamiento matemático en lenguas africanas: útil como línea base en evaluaciones tipo AfriMGSM para comparar futuros modelos.
- Asistente de corrección automática: dado un problema y la respuesta del alumno, el modelo puede generar la solución de referencia y facilitar la comparación del resultado final extraído con `\boxed{}`.
- Prototipos de atención al cliente educativa: con el prompt de sistema adecuado, puede gestionar consultas matemáticas sencillas en kinyarwanda, aunque su alcance conversacional general no está validado.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de 3 semillas de muestreo, temperatura 0,7, top_p 0,95, máximo 1.024 tokens nuevos; ninguno de los conjuntos de evaluación se usó en entrenamiento):

| Metrica | Qwen3-4B-Instruct-2507 | Kinyamath-qwen3-4b |
|---|---|---|
| Precisión en AfriMGSM-kin (250 problemas) | 3,2 % | 26,0 % |
| Correcto y en kinyarwanda | 1,6 % | 24,5 % |
| Respuestas en kinyarwanda | 20,3 % | 89,6 % |
| Precisión en problemas frescos con contexto ruandés | 29,0 % | 84,0 % |

AfriMGSM-kin corresponde a los 250 problemas de test de kinyarwanda traducidos por humanos del conjunto `masakhane/afrimgsm`. No se han publicado resultados de MMLU, HumanEval, GSM8K en inglés ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (bf16/fp16): en torno a 8-9 GB solo para los pesos, más overhead de activaciones y KV cache; el repositorio ocupa 8,1 GB.
- Cuantización a 8 bits: aproximadamente 4-5 GB de VRAM; a 4 bits: aproximadamente 2,5-3 GB (estimaciones según el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: H100 (usada en el entrenamiento), A100 40/80 GB para despliegues de referencia; una RTX 4090 (24 GB) es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16 y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como transformers con `AutoModelForCausalLM`; no se documentan configuraciones específicas en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión AfriMGSM-kin | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinyamath-qwen3-4b | 4,02 B | 262.144 (heredado) | 26,0 % | Apache 2.0 (datos CC-BY-NC-4.0) | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | 262.144 | 3,2 % | Apache 2.0 | Hugging Face |
| Otros ajustes para AfriMGSM-kin | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos especializados en matemáticas en kinyarwanda no está disponible en la información proporcionada; el único punto de referencia fiable es el modelo base.

## Limitaciones y advertencias

- Los datos de entrenamiento son traducciones automáticas de GSM8K, por lo que el registro lingüístico es más estrecho que el kinyarwanda natural.
- Riesgo de alucinación en problemas fuera de la distribución de GSM8K (por ejemplo, álgebra o geometría de secundaria).
- No se midieron las capacidades de matemáticas en inglés ni de conversación general tras el ajuste; pueden haberse degradado respecto al modelo base.
- El modelo está entrenado para responder únicamente en kinyarwanda con un prompt de sistema concreto; sin ese prompt el comportamiento puede desviarse.
- Advertencia de licencia: los datos derivan de NLLB-200 (CC-BY-NC-4.0), por lo que el uso comercial requiere revisar esa licencia aunque los pesos se publiquen como Apache 2.0.
- El formato de respuesta exige `\boxed{}`; los pipelines que no parseen ese formato pueden fallar al extraer la respuesta.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- No se especifican sesgos demográficos ni de género medidos; al entrenar solo con problemas de primaria traducidos, el vocabulario y los contextos culturales son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pacyuzu/kinyamath-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/pacyuzu/kinyamath-gsm8k-rw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Halo (framework de SFT): https://github.com/whitecircle/halo
- Conjunto de evaluación AfriMGSM: https://huggingface.co/datasets/masakhane/afrimgsm
- Modelo de traducción NLLB-200: https://huggingface.co/facebook/nllb-200-3.3B
