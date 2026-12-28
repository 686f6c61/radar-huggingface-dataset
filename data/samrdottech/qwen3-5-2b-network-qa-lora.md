# samrdottech/qwen3.5-2b-network-qa-lora

## Resumen

`samrdottech/qwen3.5-2b-network-qa-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `unsloth/Qwen3.5-2B` por el usuario samrdottech, con el objetivo de hacer que dicho modelo responda preguntas de redes en una o tres frases breves y muestre el desarrollo de cálculos de subnetting. El adaptador no es un modelo completo: requiere cargar el modelo base Qwen3.5-2B de 2.000 millones de parámetros y aplicar los pesos LoRA encima.

Se trata de un proyecto declaradamente educativo, sin datos de empresa o cliente, orientado al dataset sintético de 150 pares de pregunta-respuesta sobre fundamentos de redes y direccionamiento IP. Según la model card, el ajuste mejora la concisión y la resolución de sumas de subnetting, pero degrada la explicación de conceptos generales de redes y no introduce conocimiento fiable: el propio autor recomienda usar RAG para consultas factuales.

Para desarrolladores e investigadores resulta interesante como ejemplo mínimo (2,3 minutos de entrenamiento en una T4, 0,1 GB de repo) de cómo un adaptador LoRA puede modificar el estilo de salida de un modelo pequeño y cómo evaluar ese efecto frente al modelo base mediante pruebas separadas de métodos y de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-2B del base `unsloth/Qwen3.5-2B`; arquitectura interna del base no detallada en la ficha |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=16; modelo base de 2.000 millones de parámetros) |
| Parametros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No especificados; el ejemplo de uso pasa `load_in_4bit=False`. Formato PEFT/LoRA; el modelo base se distribuye en los formatos habituales de Hugging Face |
| Idiomas soportados | ingestion: inglés (`en`); solo evaluado en inglés |
| Licencia | Apache 2.0 (igual que el modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT), repositorio de 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT en formato LoRA con rango 16 y alpha 16, aplicado únicamente a las capas de lenguaje del modelo base `unsloth/Qwen3.5-2B`. El entrenamiento se realizó con 150 pares de pregunta-respuesta (fichero `networking_qa_v2.jsonl`), de temática general de redes y con direcciones IP inventadas, generados con ayuda de Claude, revisados por el autor y con los números de subnetting calculados con Python.

La configuración de entrenamiento fue de 3 épocas y 57 pasos, batch size 2 con 4 pasos de acumulación (tamaño efectivo de batch 8), learning rate 2e-4, calculando la pérdida únicamente sobre las respuestas. En una GPU T4 de Google Colab el proceso tardó unos 2,3 minutos y la pérdida bajó de 2,17 a 0,26. El autor documenta tres iteraciones: v1 (100 pares, respuesta primero), v2 (150 pares, desarrollo previo para las sumas de subnetting, que es este adaptador) y v3 (razonamiento previo a todo, que empeoró el resultado). No se añadió decodificación especulativa, atención lineal ni otras innovaciones arquitectónicas: el cambio es únicamente el ajuste fino de estilo y método.

## Capacidades

- Respuesta breve: mantiene el estilo de una a tres frases en todas las preguntas del test, a diferencia del modelo base sin ajustar, cuyas respuestas cortaban a menudo en el límite de 300 tokens.
- Subnetting con desarrollo: muestra el cálculo del bloque CIDR y de la dirección de red antes del resultado (6 de 6 aciertos en las seis sumas de los dos exámenes).
- Direccionamiento IPv4 y aritmética de subredes: cálculo de red, broadcast y bloques a partir de una IP y un prefijo.
- Preguntas de fundamentos de redes generales: concepto de VLAN, DHCP, canales Wi-Fi, gateway, aunque con errores frecuentes (véase Limitaciones).
- Generación de texto en inglés (solo evaluado en inglés).
- Soporte de modo "think": el ejemplo de la model card pasa `enable_thinking=False` en el chat template, por lo que la inferencia se realiza sin etiquetas think activadas.
- Tool calling, function calling, uso de agentes, razonamiento multi-paso, visión o audio: no disponibles o no documentados para este adaptador.
- No tiene acceso a la red ni a información en tiempo real: es un generador de texto.

## Casos de uso

- Tutoría de subnetting en prácticas: el adaptador devuelve el desarrollo del cálculo y el resultado de red/broadcast, útil para que estudiantes comparen su propio procedimiento con el del modelo en ejercicios de prefijo corto (p. ej. /28, /27).
- Automatización de la generación de ejemplos de ejercicios CIDR: el patrón de respuesta "bloque de N, cuántas caben, direcciones extremas" sirve para producir plantillas de problemas a partir de direcciones inventadas, siempre que el autor los valide.
- Respuestas de referencia para pruebas de estilo en proyectos de PEFT: sirve como caso de estudio reproducible (57 pasos, 2,3 minutos en T4) para medir el efecto de LoRA sobre longitud de salida y sobre retención factual.
- Base para RAG en documentación de red: el autor sugiere usar este adaptador como capa de estilo en un pipeline de recuperación y generación, donde los hechos vengan de notas reales y el modelo solo redacte la respuesta breve.
- Demostración educativa de evaluación de adaptadores: utilizar los dos exámenes de 10 preguntas y sus criterios de puntuación para enseñar cómo dividir pruebas de método (subnetting) y de hechos.
- Chat de consulta rápida en un laboratorio de prácticas: desplegado localmente con el modelo base en 4 bits, responde en una o tres frases sobre IP y subredes sin necesidad de conexión a internet, siempre con revisión humana.
- Integración en notebooks de aprendizaje con Unsloth: el ejemplo de la model card encaja en un cuaderno Colab con GPU T4 para demostrar el flujo de carga y generación del adaptador.

## Benchmarks y rendimiento

Los únicos datos disponibles son los dos exámenes de 10 preguntas cada una, fuera del conjunto de entrenamiento, puntuados por una IA (Claude) a partir de respuestas esperadas. La puntuación es un punto por pregunta con acierto correcto y medio punto permitido.

| Conjunto (puntuación máxima) | Modelo base sin entrenar | v1 | v2 (este modelo) | v3 |
|---|---|---|---|---|
| Examen A (10) | 7 | 4 | 7 | 5,5 |
| Examen B (10) | 7 | no ejecutado | 7,5 | 8 |
| Sumas de subnetting, ambos exámenes (6) | 3,5 | no disponible | 6 | 6 |
| Otros contenidos, ambos exámenes (14) | 10,5 | no disponible | 8,5 | 7,5 |

Advertencias del autor sobre la medición: con 20 preguntas totales una diferencia de un punto puede ser casualidad; las puntuaciones no han sido verificadas por una persona distinta del autor; v2 se construyó tras ver los errores de v1 en el Examen A, y v2 ya había sido entrenado cuando se redactó el Examen B. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar para este adaptador en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; requiere GPU y el modelo base de 2.000 millones de parámetros. El ejemplo de la model card usa `load_in_4bit=False`, lo que implica pesos en precisiones más altas y mayor consumo que en 4 bits.
- GPU empleada en el entrenamiento: NVIDIA T4 de Google Colab (gratuita); el entrenamiento completo ocupó 2,3 minutos.
- Cabe en GPU de consumo: no confirmado, pero un modelo de 2.000 millones en 4 bits es compatible en GPUs de 8 GB o más (estimación habitual, no publicada por el autor).
- Opciones de despliegue: PEFT con el ejemplo oficial de Unsloth (`FastVisionModel.from_pretrained` y `FastVisionModel.for_inference`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| samrdottech/qwen3.5-2b-network-qa-lora | LoRA sobre Qwen3.5-2B | Adaptador sobre 2.000 millones (r=16) | No disponible (depende del base) | Exámenes propios: 7/10 y 7,5/10; 6/6 sumas | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-2B | Modelo base | 2.000 millones | No disponible en la ficha | 7/10 y 7/10 en los exámenes del autor; respuestas largas con cortes a 300 tokens | Apache 2.0 | Hugging Face, oficial |
| unsloth/Qwen3.5-2B | Modelo base empaquetado para Unsloth | 2.000 millones | No disponible en la ficha | No evaluado en la ficha | Apache 2.0 | Hugging Face, oficial de Unsloth |

No se dispone de información sobre otros adaptadores LoRA de temática de redes comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor la describe como "proyecto de aprendizaje, no orientado a operar una red": da respuestas incorrectas con confianza y debe verificarse todo antes de usarlo.
- Errores documentados: afirma que un equipo sin gateway predeterminado puede salir a internet (es incorrecto); dice que los canales de 80 MHz son aceptables en una oficina congestionada (normalmente no lo son); no deduce que una dirección 169.254.x.x indique fallo de DHCP; confunde la relación entre VLAN y subred.
- En general empeora la explicación conceptual: 8,5/14 en el resto de contenidos frente a 10,5/14 del modelo base.
- No introduce conocimiento fiable: el ajuste enseña estilo y método de cálculo, no hechos; el autor recomienda usar RAG con notas reales para consultas factuales.
- Evaluación muy reducida (20 preguntas) y puntuada por una IA sin revisión humana independiente; parte de los tests se concibieron después de ver errores previos.
- Solo inglés: los tokens del repo indican `en` y la evaluación se hizo únicamente en inglés.
- Licencia: Apache 2.0, heredada del base Qwen3.5-2B, por lo que permite uso comercial del adaptador, pero las decisiones de producción habrán de ajustarse también a las condiciones del modelo base y a la ausencia de garantías sobre la exactitud de las respuestas de red.
- No ve la topología real ni ningún estado de red: funciona solo sobre texto.
- El ejemplo de uso requiere GPU y `enable_thinking=False` en el chat template; no hay pruebas de despliegue en sistemas de producción.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/samrdottech/qwen3.5-2b-network-qa-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base de Unsloth: https://huggingface.co/unsloth/Qwen3.5-2B
- Cuadernos de Unsloth (instalación y flujo de entrenamiento): https://github.com/unslothai/notebooks
- Dataset incluido en el repositorio: `networking_qa_v2.jsonl` (150 pares de pregunta-respuesta)
