# vinayak113/CartEdit-2B-AutoScientist

## Resumen

CartEdit 2B · AutoScientist es un adaptador LoRA de rango 16 sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario vinayak113. Su tarea es el parseo semántico de correcciones conversacionales sobre una cesta de la compra de tres artículos: dado un estado de cesta y hasta tres turnos de corrección en inglés, hindi, maratí o scripts mixtos, el modelo emite una lista de ediciones en JSON por turno. Un intérprete local previsualiza cada paso y permite deshacer, sin autorizar ninguna transacción.

El adaptador se entrenó con el flujo de trabajo AutoScientist de Adaption sobre 4.800 ejemplos verificados, tras detectar mediante Adaption Visualize un atajo en un conjunto sintético previo (todos los programas de dos turnos empezaban con `set`). El autor reporta una tasa de victoria por preferencia del 92,6 % frente al modelo base, por encima del objetivo del 85 %. La evaluación ejecutada sobre ejemplos sintéticos muestra resultados modestos: 475/600 programas válidos y 96/300 pares completamente correctos en el split principal.

Es relevante como ejemplo de adaptación de bajo coste (un epoch de LoRA) para una tarea estructurada muy concreta, y como caso de estudio de evaluación honesta: el propio autor documenta fallos sistemáticos (el adaptador falla los 100 casos principales sobre qué artículo conservar) y advierte de que no debe usarse para checkout autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 2B; el adaptador contiene 192 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Inglés (en), hindi (hi), maratí (mr) y scripts mixtos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); requiere fusionar con el modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-2B (revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`), entrenado durante un epoch con rango 16, alpha 32, schedule coseno y tasa de aprendizaje 0,00005. El entrenamiento se realizó con el SDK en bruto de Adaption AutoScientist sobre 4.800 ejemplos fuente verificados, preservando los programas objetivo exactos. No se subieron pedidos privados ni filas de test.

El proceso partió de un currículo sintético preparado con Blueprint en el que Adaption Visualize detectó un atajo: los 800 programas de dos turnos empezaban con la operación `set`, mientras que en el currículo ampliado solo 1.246 de 2.400 lo hacían. AutoScientist completó una de las dos iteraciones posibles y reportó una tasa de victoria por preferencia del 92,6 % frente al base. El export hacía referencia a `togethercomputer/Qwen3.5-2B`, pero la configuración apunta a la revisión pública de Qwen/Qwen3.5-2B. La evaluación usó decodificación greedy con MLX, modo de razonamiento desactivado (etiquetas think desactivadas), cuatro prompts por lote y un máximo de 64 tokens generados.

## Capacidades

- Parseo semántico de correcciones conversacionales sobre una cesta de tres artículos, con salida en JSON por turno.
- Generación de listas de ediciones (operadores como `add`) a partir de peticiones en lenguaje natural.
- Soporte multilingüe limitado a inglés, hindi, maratí y scripts mixtos.
- Manejo de hasta tres turnos de corrección en una misma conversación.
- Decisiones de aclaración cuando la petición es ambigua (evaluadas como parte de los pares correctos).
- Integración con un intérprete local que previsualiza cada paso y permite deshacer.
- No autoriza transacciones: el modelo solo propone ediciones.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Asistente de edición de cesta en comercio electrónico: el modelo recibe una cesta de tres artículos y una corrección como "Coffee 2 kam karo" y devuelve `[[["add","B",-2]]]`, que el intérprete local aplica y previsualiza antes de confirmar. Adecuado porque el formato de salida es JSON estructurado y verificable.
- Previsualización con deshacer en interfaces de compra: al emitir ediciones por turno, la interfaz puede mostrar cada cambio y permitir revertirlo, lo que encaja con el diseño de "no transaction is authorized".
- Soporte multilingüe en atención al cliente para mercados de India: cubre inglés, hindi, maratí y scripts mixtos, útil para usuarios que mezclan idiomas en una misma frase.
- Generación de datos de entrenamiento para parsers de edición: el par (petición, programa JSON) sirve como ejemplo supervisado para otros modelos de parseo semántico.
- Evaluación de currículos sintéticos y detección de atajos: el caso documenta cómo Adaption Visualize detectó un sesgo en el dataset; sirve como referencia metodológica.
- Prototipado de agentes de compra con confirmación humana: el modelo propone ediciones y un humano valida; adecuado para entornos de bajo riesgo donde no se autoriza pago automático.
- Investigación en adaptación LoRA de bajo coste: un epoch, rango 16 y 4.800 ejemplos como receta reproducible para tareas estructuradas.

## Benchmarks y rendimiento

Resultados de evaluación ejecutada sobre ejemplos sintéticos (pares correctos solo si el estado final y la decisión de aclaración son correctos):

| Split | Programas válidos | Programas exactos | Estados correctos | Ambos correctos |
|---|---:|---:|---:|---:|
| Main | 475/600 | 302/600 | 312/600 | 96/300 |
| Composition | 278/300 | 86/300 | 118/300 | 29/150 |
| Stress | 32/40 | 16/40 | 16/40 | 4/20 |

Comparación en el mismo test principal:

| Modelo | Programas válidos |
|---|---:|
| Adaptador CartEdit 2B | 475/600 |
| Modelo base 2B sin adaptar | 230/600 (con seis ejemplos; cero programas válidos con prompt directo) |
| Retrieval | 334/600 |

Tasa de victoria por preferencia reportada por AutoScientist frente al base: 92,6 % (objetivo 85 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre un modelo base de 2B, la huella depende de la cuantizacion del base (orientativamente entre 4 y 8 GB en fp16/bf16, aunque el autor no publica cifras).
- GPU recomendadas: no disponible. El autor evaluó con MLX, lo que sugiere ejecución en Apple Silicon.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamano de 2B del base, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: fusión del adaptador con el base mediante `merge_hosted.py` del repositorio fuente; librerías torch, transformers, peft y safetensors; decodificación con MLX en la evaluación.
- Latencia y throughput: no disponibles. Se conoce la configuración de evaluación: greedy, cuatro prompts por lote, máximo 64 tokens generados, modo de razonamiento desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CartEdit 2B · AutoScientist | Base 2B + LoRA | No disponible | 475/600 válidos, 96/300 ambos correctos (Main) | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3.5-2B (base sin adaptar) | 2B | No disponible | 230/600 válidos con seis ejemplos; cero válidos con prompt directo | Apache 2.0 | Hugging Face |
| Retrieval | No disponible | No disponible | 334/600 válidos | No disponible | No disponible |
| CartEdit 0.8B local | 0.8B | No disponible | No disponible en la información | No disponible | Repositorio fuente del autor |

## Limitaciones y advertencias

- El adaptador falló los 100 casos principales sobre qué artículo conservar, un fallo sistemático relevante para la tarea.
- A veces inventa turnos extra u operadores inválidos.
- El conjunto de datos usa plantillas repetidas y carece de revisión por hablantes nativos independientes.
- Las puntuaciones provienen de ejemplos sintéticos y no de datos reales de pedidos.
- Riesgo de alucinación en la salida JSON: el intérprete local debe validar cada propuesta.
- El autor advierte explícitamente: inspeccionar manualmente cada propuesta y no usar el modelo para checkout autónomo.
- Idiomas limitados a inglés, hindi, maratí y scripts mixtos; no se documenta cobertura de otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la calidad de la tarea limitan su uso en producción sin supervisión.
- Diferentes runtimes pueden producir salidas distintas, según el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El export original apuntaba a `togethercomputer/Qwen3.5-2B`; la configuración se corrigió a la revisión pública de Qwen/Qwen3.5-2B, lo que conviene verificar al reproducir.

## Enlaces

- Hugging Face: https://huggingface.co/vinayak113/CartEdit-2B-AutoScientist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio fuente y 470 ejemplos emparejados: https://github.com/Vinayak150/CartEdit
- Resumen de ejecución: https://github.com/Vinayak150/CartEdit/blob/main/results/autoscientist.json
- Guía de reproducción: https://github.com/Vinayak150/CartEdit/blob/main/REPRODUCE.md
