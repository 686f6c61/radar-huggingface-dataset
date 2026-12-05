# ScAGI/halo-gemma4-12b-maths-lora

## Resumen

Halo-gemma4-12b-maths-lora es un adaptador LoRA de ajuste fino supervisado publicado por el usuario ScAGI como entrada para una competición interna de post-entrenamiento ("Halo Competition"). Se construye sobre el modelo instructivo google/gemma-4-12B-it y se entrena específicamente para mejorar el razonamiento matemático de tipo aritmético elemental, usando 3000 ejemplos del conjunto MetaMathQA. El repositorio contiene únicamente los pesos del adaptador (0,3 GB en safetensors), no el modelo base completo.

El interés de esta ficha no reside en el adaptador como artefacto de producción, sino en su valor como caso de estudio metodológico: el autor documenta una evaluación "fair-eval" con prompts idénticos, decodificación greedy y un presupuesto fijo de 768 tokens, y publica el resultado honesto de que el ajuste fino *empeora* la precisión en GSM8K respecto al modelo base (0,884 frente a 0,980). Es un ejemplo poco habitual de transparencia en resultados negativos y de cómo un LoRA de r=16 sobre 3000 muestras puede degradar capacidades ya presentes en un modelo instructivo moderno.

Arquitectónicamente, el adaptador hereda todo del modelo base (transformer denso de 12B parámetros según la nomenclatura del ID, contexto y tokenizador de Gemma 4), y solo añade matrices de bajo rango en las capas lineales. La licencia declarada es Apache 2.0, aunque conviene verificar la compatibilidad con los términos del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso google/gemma-4-12B-it |
| Parametros totales | No disponible (adaptador LoRA; r=16, alpha=32 sobre todas las capas lineales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; admite combinarse con el base cuantizado, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=16 y alpha=32 sobre todas las capas lineales del modelo base, con entrenamiento en bf16, optimizador AdamW, learning rate 1e-4 con scheduler coseno, 2 épocas y batch efectivo de 16. La pérdida se calcula únicamente sobre la respuesta del asistente, y los datos se formatean con la plantilla de chat propia del modelo base, lo que preserva el formato conversacional nativo.

El conjunto de entrenamiento son 3000 ejemplos de MetaMathQA filtrados (semilla 42, respuestas de menos de 1800 caracteres, secuencias de hasta 1024 tokens). MetaMathQA deriva exclusivamente de los splits de entrenamiento de GSM8K y MATH, de modo que las preguntas de test de GSM8K no se han visto durante el entrenamiento. El entrenamiento se ejecutó en Hugging Face Jobs sobre una A100 80GB con un tiempo total de 1787,4 segundos (unos 30 minutos). No se documenta ninguna innovación arquitectónica adicional: es un SFT estándar sin RLHF ni DPO.

## Capacidades

- Razonamiento aritmético elemental de varios pasos, orientado a problemas tipo GSM8K (porcentajes, proporciones, operaciones encadenadas).
- Generación de cadenas de razonamiento paso a paso en formato numerado, con la respuesta final marcada explícitamente ("The answer is: X").
- Formato conversacional compatible con la plantilla de chat de Gemma 4 (rol de asistente).
- Capacidades heredadas del modelo base (generación de texto general, código, instrucciones), aunque el ajuste fino puede alterar su calibración.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido específico del adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada (el entrenamiento se realizó sobre MetaMathQA, mayoritariamente en inglés).

## Casos de uso

- Estudio de degradación por sobreajuste: el adaptador sirve como referencia reproducible para analizar cómo un SFT con 3000 muestras y 2 épocas reduce la precisión de un modelo instructivo fuerte en una tarea que ya dominaba (0,980 a 0,884 en GSM8K).
- Investigación en evaluación justa: el protocolo documentado (prompts idénticos, greedy, 768 tokens, subconjunto precomprometido de 250 preguntas) es reutilizable como plantilla para comparativas de adaptadores.
- Generación de soluciones matemáticas concisas: el adaptador produce cadenas de razonamiento más cortas y sin truncamientos (0 truncados frente a 3 del base), útil cuando se prioriza que la respuesta quepa en un presupuesto de tokens ajustado.
- Docencia y divulgación: los ejemplos de salida incluidos (problemas de Janet, la túnica y Josh) permiten ilustrar formatos de razonamiento paso a paso frente a estilos más verbosos.
- Base para experimentos de destilación o currículo: al estar entrenado solo con MetaMathQA, sirve como punto de partida para comparar con otros datasets (MATH, Orca-Math) en condiciones controladas.
- Pruebas de compatibilidad PEFT: útil para validar pipelines de carga de adaptadores LoRA sobre Gemma 4 en frameworks como PEFT, vLLM o TGI antes de invertir en adaptadores propios.

## Benchmarks y rendimiento

| Modelo | GSM8K test (250 preguntas) | Aciertos | Generaciones truncadas |
|---|---|---|---|
| google/gemma-4-12B-it (stock) | 0,980 | 245/250 | 3 |
| + este LoRA | 0,884 | 221/250 | 0 |

Criterio de puntuación: coincidencia exacta de la respuesta final con extracción tolerante (última aparición de "The answer is: X" si existe; en su defecto, el último número; normalización de comas, moneda y porcentajes). No se han publicado otros benchmarks (MMLU, HumanEval, MATH) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB; el coste real lo determina el modelo base de 12B.
- VRAM estimada para el base en bf16: aproximadamente 24 GB de pesos, más KV cache y overhead; en torno a 28-32 GB para inferencia cómoda con contexto moderado.
- En cuantización de 8 bits: unos 12-13 GB; en 4 bits: unos 6-7 GB, lo que lo hace viable en GPUs de consumo con 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4090).
- GPU de referencia para entrenamiento: 1x A100 80GB (flavor a100-large de Hugging Face Jobs), 1787,4 s para 2 épocas sobre 3000 ejemplos.
- Despliegue: PEFT para carga del adaptador; vLLM y TGI admiten adaptadores LoRA dinámicos; llama.cpp/Ollama requieren fusionar el adaptador con el base (merge) y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (250 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-12B-it (base) | 12B (según ID) | No disponible | 0,980 | Términos de Gemma (verificar) | Hugging Face |
| ScAGI/halo-gemma4-12b-maths-lora | Adaptador LoRA sobre 12B | Heredado del base | 0,884 | Apache 2.0 | Hugging Face |
| Alternativas de ajuste matemático sobre Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros adaptadores matemáticos comparables en la información proporcionada; la comparación significativa es la del propio adaptador frente a su modelo base, que documenta el autor.

## Limitaciones y advertencias

- El adaptador reduce la precisión en GSM8K respecto al modelo base (221/250 frente a 245/250): no debe desplegarse como mejora matemática sin una evaluación propia.
- Entrenado solo con 3000 ejemplos de MetaMathQA, mayoritariamente en inglés y de aritmética elemental; no cubre matemáticas avanzadas (MATH de nivel alto), demostraciones formales ni problemas multilingües.
- Riesgo de sobreajuste al formato de respuesta corto: las salidas son más concisas, lo que puede eliminar matices útiles en problemas que requieren justificación extensa.
- Riesgo de alucinación heredado del modelo base y potencialmente agravado por el SFT: no se documentan evaluaciones de veracidad ni de seguridad.
- Licencia Apache 2.0 declarada para el adaptador, pero el uso comercial depende también de los términos del modelo base google/gemma-4-12B-it, que deben verificarse por separado.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta); es un artefacto de competición, no un modelo mantenido.
- No se documentan sesgos, idiomas soportados ni comportamiento en contextos largos.
- El repositorio solo contiene el adaptador: es imprescindible descargar el modelo base para usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/halo-gemma4-12b-maths-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- MetaMathQA (dataset de entrenamiento): https://huggingface.co/datasets/meta-math/MetaMathQA
- PEFT (librería): https://github.com/huggingface/peft
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
