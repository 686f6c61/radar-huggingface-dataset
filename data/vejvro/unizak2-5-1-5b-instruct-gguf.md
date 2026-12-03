# Vejvro/Unizak2.5-1.5B-Instruct-GGUF

## Resumen

Unizak2.5-1.5B-Instruct es un modelo de chat en eslovaco obtenido por ajuste fino (LoRA) de Qwen2.5-1.5B-Instruct sobre información factual de la Universidad de Žilina (UNIZA), su Facultad de Ingeniería Eléctrica y Tecnologías de la Información (FEIT) y, en particular, del Departamento de Sistemas de Control e Información (KRIS). Lo desarrolla el autor independiente Vejvro como parte del proyecto universitario FUKAI, una aplicación de escritorio para conversar localmente con modelos de lenguaje. El modelo se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y se ejecuta tanto en CPU como en GPU.

El problema que resuelve es muy acotado: proporcionar respuestas fiables sobre planes de estudio, admisión, becas, alojamiento, contactos y estructura departamental de UNIZA/FEIT/KRIS en eslovaco, con una identidad definida ("FUKAI") y una política explícita de rechazo cuando no conoce un dato. No es un modelo de propósito general: es un asistente de dominio especializado construido sobre un transformer denso de 1.543.714.304 parámetros y 1,5 mil millones de parámetros nominales, con la plantilla de conversación ChatML de Qwen2.5 embebida en el propio archivo GGUF.

Su relevancia actual es doble. Por un lado, demuestra un flujo de trabajo reproducible de ajuste fino de dominio sobre un modelo pequeño con licencia Apache 2.0, cuantización posterior y evaluación sobre un conjunto de validación de 427 preguntas. Por otro, evidencia empíricamente el coste de la cuantización agresiva en tareas factuales: frente a Q6_K, la variante Q4_K_M degrada la precisión de hechos del 46 % al 38 % y el F1 de 0,655 a 0,534.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de uso de la model card; no se especifica el máximo nativo |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | Eslovaco (sk); el modelo base Qwen2.5 es multilingüe, pero el ajuste fino está orientado a eslovaco |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors en este repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso con atención causal estándar y plantilla de chat ChatML. Sobre esa base se aplicó un ajuste fino con LoRA, cuyo adaptador se fusionó en los pesos y posteriormente se convirtió a GGUF mediante llama.cpp. No se documenta en la información disponible el rango del adaptador, la tasa de aprendizaje, el número de épocas ni la composición exacta del dataset más allá de su temática.

Los datos de entrenamiento consisten en 3.183 conversaciones en eslovaco, de las cuales 2.756 son de entrenamiento y 427 de validación. El corpus cubre hechos sobre UNIZA, FEIT y KRIS extraídos de páginas web públicas, con múltiples formulaciones de la misma pregunta (incluyendo variantes sin diacríticos y coloquiales), ejemplos de rechazo ante personas o datos desconocidos, y conversaciones multi-turno. El modelo se entrenó además para el formato en que FUKAI inyecta resultados de búsqueda web y adjuntos, de modo que cita fuentes como `[1]`. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en eslovaco con plantilla ChatML.
- Respuesta factual sobre admisión, programas de estudio, créditos, exámenes de estado, Erasmus+, becas y normativa de estudios de UNIZA/FEIT.
- Información sobre vida universitaria: residencias Veľký Diel y Hliny, comedor, biblioteca, deporte, Internet Klub.
- Conocimiento de la estructura de KRIS: departamentos, contactos, despachos del personal, laboratorios, socios y programas.
- Identidad propia: se presenta como FUKAI y sabe que se ejecuta localmente.
- Rechazo controlado: ante personas, contraseñas, notas o plazos que no conoce, indica que no dispone del dato y sugiere dónde verificarlo.
- Nociones básicas de electrotecnia, PLC, control y programación.
- Citación de fuentes web en formato `[1]` cuando se le inyectan resultados de búsqueda.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico.

## Casos de uso

- Asistente de orientación universitaria: desplegado en la web o en una app de escritorio de FEIT, responde a estudiantes sobre plazos de admisión, programas y créditos, apoyándose en el ajuste específico sobre normativa y en la temperatura baja (0,2-0,4) recomendada para consultas factuales.
- Chat local en el aula o laboratorio: al ejecutarse con llama.cpp en CPU con 2-3 GB de RAM en Q6, puede instalarse en equipos sin GPU para consultas de estudiantes sin enviar datos a la nube.
- Punto de información departamental de KRIS: responde sobre despachos, laboratorios y contactos del personal, con la advertencia de verificar teléfonos por la confusión documentada en esa categoría.
- Asistente con recuperación aumentada: integrado en FUKAI con búsqueda web activada, cita fuentes `[1]` y complementa sus conocimientos congelados a noviembre de 2026 con información actualizada.
- Soporte en conversaciones multi-turno: gestiona diálogos encadenados sobre trámites (por ejemplo, Erasmus+ seguido de becas) dentro de una ventana de 4096 tokens.
- Demo educativa de ajuste fino de dominio: sirve como caso de estudio reproducible para asignaturas de IA, mostrando el pipeline LoRA, fusión, conversión a GGUF y evaluación sobre 427 preguntas.
- Filtro de rechazo en producción: su tasa de rechazo correcto del 85 % permite usarlo como primera capa en un asistente que derive a un humano o a la web oficial cuando no dispone del dato.

## Benchmarks y rendimiento

Evaluación sobre 427 preguntas de validación no vistas durante el entrenamiento:

| Variante | Hechos | E-mail | Teléfono | Despacho | Finalización | Eslovaco | Rechazos | F1 | tok/s |
|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-1.5B base (F16) | 12 % | 6 % | 0 % | 18 % | 66 % | 81 % | 8 % | 0,139 | 104 |
| Ajustado F16 | 48 % | 69 % | 20 % | 64 % | 97 % | 97 % | 85 % | 0,656 | 104 |
| Q8_0 | 47 % | 69 % | 17 % | 64 % | 98 % | 97 % | 85 % | 0,656 | 171 |
| Q6_K | 46 % | 62 % | 17 % | 64 % | 97 % | 97 % | 85 % | 0,655 | 193 |
| Q4_K_M | 38 % | 56 % | 10 % | 52 % | 95 % | 97 % | 82 % | 0,534 | 182 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere unos 0,92 GB de pesos; Q6_K, 1,19 GB; Q8_0, 1,53 GB; F16, aproximadamente 3,1 GB. Con Q6 bastan 2-3 GB de RAM libre según el autor.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU consumer con 4 GB o más de VRAM puede alojar las variantes cuantizadas con todas las capas descargadas (`n_gpu_layers=-1`).
- Cabe en GPU consumer: sí, en cualquier tarjeta con 4 GB o más de VRAM en Q6/Q8; también funciona en CPU sin GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-cpp-python y la aplicación FUKAI. No se documenta soporte para vLLM, TGI ni Ollama.
- Rendimiento: 193 tok/s en Q6_K, 171 tok/s en Q8_0, 182 tok/s en Q4_K_M y 104 tok/s en F16, medidos en el equipo de prueba del autor (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unizak2.5-1.5B-Instruct | 1,54 B | 4096 (en ejemplo de uso) | Chat de dominio UNIZA/FEIT/KRIS en eslovaco | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | No disponible en la información | Chat general multilingüe | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen2.5-3B-Instruct | 3 B (aproximado, no confirmado en la información) | No disponible en la información | Chat general multilingüe | Apache 2.0 | Pesos originales en Hugging Face |

La comparación directa con el modelo base es la más significativa: el ajuste eleva la precisión factual del 12 % al 48 %, los correos del 6 % al 69 % y los rechazos correctos del 8 % al 85 %, a costa de especializarse en un dominio muy concreto. Frente a modelos de chat general de tamaño similar, Unizak pierde cobertura temática pero gana precisión en su nicho. El autor indica que hay versiones de 3B y 14B en preparación, sin datos publicados.

## Limitaciones y advertencias

- Confusión de números de teléfono: los del personal de KRIS difieren solo en los últimos cuatro dígitos y el modelo solo acierta en torno al 20 % de los casos. Los correos y despachos son más fiables, pero también deben verificarse.
- Conocimiento congelado a noviembre de 2026: plazos, precios, plantilla y contactos cambian y el modelo no se actualiza tras su publicación.
- Tamaño reducido: con 1,5 B de parámetros puede responder de forma imprecisa o inventar datos en preguntas complejas.
- No es un producto oficial de UNIZA ni de FEIT; las respuestas se basan en información pública y pueden ser inexactas o estar desfasadas.
- No debe usarse para decisiones con consecuencias legales o financieras sin verificar en documentos oficiales.
- El ajuste fino está orientado a eslovaco; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior al del modelo base.
- La cuantización Q4_K_M degrada notablemente los hechos (38 % frente a 46 % en Q6_K); el autor la desaconseja.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la exactitud factual recae en el integrador.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vejvro/Unizak2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto FUKAI: https://github.com/Vejvr0/FUKAI
