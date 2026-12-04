# Ueuee82683/Puma-1.2

## Resumen

Puma 1.2 es un modelo de lenguaje de 6.955.113.984 parámetros (aproximadamente 6,96 mil millones) publicado por el usuario Ueuee82683 bajo el paraguas del proyecto Merkium. Se trata de un ajuste fino incremental sobre Puma 1.1, no de un entrenamiento desde cero, y está orientado específicamente a tareas de programación y matemáticas. Utiliza una arquitectura decoder de formato Llama junto con el tokenizador propio de la familia Puma.

El modelo se distribuye con licencia Apache 2.0 en formatos safetensors y GGUF, lo que facilita su despliegue tanto con Transformers como con Ollama. Su relevancia principal radica en ser un ejemplo de adaptación ligera mediante QLoRA de 4 bits sobre una base existente, con un coste de entrenamiento muy reducido (una única Tesla T4 y 160 pasos de optimización), lo que lo convierte en un caso interesante para estudiar los límites de los ajustes finos de bajo presupuesto.

No obstante, conviene subrayar que el propio autor advierte de que se trata de un experimento: no se han publicado benchmarks, la evaluación se limita a un diagnóstico aritmético de cuatro preguntas y el conjunto de datos de entrenamiento es pequeño y parcialmente sintético. Por tanto, debe considerarse un modelo de investigación más que una opción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de formato Llama |
| Parametros totales | 6.955.113.984 (aproximadamente 6,96 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento se limitó a 1.024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; pesos GGUF disponibles para cuantización en inferencia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

Puma 1.2 emplea una arquitectura transformer de tipo decoder con formato Llama y el tokenizador de la familia Puma. Es un ajuste fino incremental sobre Puma 1.1, por lo que hereda la arquitectura y los pesos base de este último. El entrenamiento se realizó con QLoRA de 4 bits en formato NF4, rango 16, alpha 32, durante 160 pasos de optimización, con acumulación de gradiente de 4, tasa de aprendizaje 5e-5 y una longitud máxima de 1.024 tokens. Todo el proceso se ejecutó en una única GPU Tesla T4.

Los datos de entrenamiento provinieron de dos fuentes de NVIDIA distribuidas bajo CC BY 4.0: OpenCodeInstruct (instrucciones y soluciones de código) y OpenMathInstruct-2 (problemas matemáticos y soluciones generadas). El conjunto preparado contenía 600 ejemplos de código y 400 de matemáticas, con 640 presentaciones de muestra utilizadas en total. El autor advierte de que las respuestas del dataset pueden ser sintéticas y contener errores, y que un ajuste fino de estas dimensiones no debe interpretarse como una adquisición comprehensiva de conocimiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés mediante plantilla de chat.
- Generación y asistencia en código, orientada por el dataset OpenCodeInstruct.
- Resolución de problemas matemáticos, orientada por OpenMathInstruct-2.
- Soporte de plantilla de chat para conversaciones multi-turno (apply_chat_template).
- Posible aparición de etiquetas think en línea, según advierte el autor, en lugar de un campo de razonamiento separado en Ollama.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Prototipado de asistentes de código en local: el modelo puede generar funciones y fragmentos en Python y otros lenguajes dentro de un flujo de chat, aprovechando su ajuste sobre OpenCodeInstruct para tareas de autocompletado y explicación de código en entornos de desarrollo.
- Experimentación académica con QLoRA: sirve como caso de estudio reproducible de ajuste fino de bajo presupuesto, ya que el autor documenta la configuración completa (rango, alpha, pasos, GPU) y permite replicar el experimento en una T4.
- Tutoría matemática básica: puede resolver problemas aritméticos y algebraicos sencillos del estilo de OpenMathInstruct-2, útil en entornos educativos controlados donde se verifiquen las respuestas.
- Generación de ejercicios de programación: adecuado para producir enunciados y soluciones de práctica en pipelines de creación de material docente, siempre con revisión humana posterior.
- Despliegue ligero con Ollama: al distribuirse en GGUF y con un comando directo (ollama run Merkium/puma-1.2), encaja en estaciones de trabajo con GPU de consumo para pruebas internas de asistentes conversacionales.
- Evaluación comparativa de ajustes incrementales: útil para investigadores que quieran medir el impacto real de un QLoRA pequeño frente a la base Puma 1.1 en tareas de código y matemáticas.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para adaptaciones posteriores con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es un diagnóstico aritmético de cuatro preguntas que puntuó 4/4 tanto en la base como en el adaptador QLoRA, y que el propio autor califica explícitamente como no representativo de una mejora.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16-24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB para pesos.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 4-5 GB para pesos, lo que permite ejecución en GPU de consumo.
- GPU recomendadas: A100 o H100 para FP16 sin compromisos; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090, RTX 4080 y RTX 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores usando GGUF Q4 o Q5; en GPUs de 8 GB solo con cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: Transformers (con device_map auto), Ollama (imagen Merkium/puma-1.2), llama.cpp mediante los GGUF publicados y text-generation-inference (el repo incluye la etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Puma 1.2 | 6,96 B | No disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) | Ajuste QLoRA sobre Puma 1.1, sin benchmarks publicados |
| Puma 1.1 | No disponible | No disponible | No disponible | Hugging Face | Modelo base del que deriva Puma 1.2 |
| Mistral 7B | 7,24 B | 8.192 tokens (v0.1) | Apache 2.0 | Hugging Face, Ollama, vLLM | Referencia de la misma escala con benchmarks públicos |
| Llama 3.1 8B | 8,03 B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, Ollama, vLLM | Mayor contexto y ecosistema, licencia con restricciones de uso |

La comparación con Mistral 7B y Llama 3.1 8B se ofrece como referencia de categoría por tamaño; no implica que Puma 1.2 alcance su rendimiento, ya que no existen datos públicos que lo permitan verificar.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como tal y advierte de que no debe interpretarse como adquisición de conocimiento comprehensiva.
- Sin benchmarks: no hay evaluación de código, conocimiento, seguridad, contexto largo, regresiones ni efectos de cuantización.
- Dataset pequeño y parcialmente sintético: 600 ejemplos de código y 400 de matemáticas, con posibles errores en las respuestas generadas.
- Riesgo de alucinación: las salidas pueden ser incorrectas o inseguras; se recomienda verificar código y afirmaciones factuales.
- Contexto de entrenamiento limitado a 1.024 tokens, lo que restringe la calidad en conversaciones o documentos largos.
- Solo inglés: no se documenta soporte multilingüe.
- Etiquetas think inline: pueden aparecer dentro del texto en lugar de en un campo separado de razonamiento, lo que complica el parseo en producción.
- Licencia Apache 2.0 permisiva para uso comercial, pero sujeta a los avisos de los modelos y datasets upstream (OpenCodeInstruct y OpenMathInstruct-2 bajo CC BY 4.0, con atribución a NVIDIA).
- Cero descargas y cero likes en el momento de la consulta: ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ueuee82683/Puma-1.2
- Modelo base Puma 1.1: https://huggingface.co/Ueuee82683/Puma-1.1
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Ejecución con Ollama: ollama run Merkium/puma-1.2
