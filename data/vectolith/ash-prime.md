# vectolith/ash-prime

## Resumen

ASH PRIME 1.1 es un adaptador LoRA de ajuste fino por instrucciones publicado por vectolith, orientado a un asistente conversacional personal con una voz propia. No se distribuye como modelo completo: es un adaptador PEFT (entrenado con QLoRA en 4 bits nf4) sobre el modelo base denso Qwen/Qwen3.5-9B de 9.000 millones de parámetros, con licencia Apache-2.0.

El adaptador se entrenó con 40.000 filas de instrucciones y 2.000 filas de validación provenientes del corpus propio vectolith/distillation-lab. Su propuesta diferencial no es el rendimiento bruto en benchmarks generalistas, sino el comportamiento de asistente: llamadas a herramientas en JSON válido, petición explícita de parámetros o de contexto ausentes en lugar de inventarlos, y adaptación de registro (tono cálido por defecto, registro calmado en temas serios) manteniendo una identidad estable.

Es relevante ahora porque es un caso práctico de ajuste fino reproducible y barato (2× Tesla T4, 10.000 pasos, secuencia 512) sobre un modelo de 9B, con un arnés de evaluación publicado junto al dataset. La información disponible no incluye la longitud de contexto efectiva del adaptador ni tipos de cuantización propios, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptador PEFT; el repositorio declara 142,4 GB, cifra no verificada y no atribuible a un unico juego de pesos) |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; el autor publica cuantizaciones GGUF en vectolith/ash-prime-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con formato de adaptador PEFT/LoRA |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros con licencia Apache-2.0. Sobre él se aplicó QLoRA con cuantización de 4 bits en formato nf4, actualizando únicamente las proyecciones del modelo de lenguaje. La configuración LoRA es rango 32, alpha 64 y dropout 0,05. El entrenamiento se ejecutó en dos épocas, 10.000 pasos de optimizador, batch efectivo de 8, tasa de aprendizaje 1e-4 con decaimiento coseno y un 3 % de warmup, con longitud de secuencia de 512 y padding dinámico (según el autor, 0 filas truncadas). El hardware fueron 2× NVIDIA Tesla T4 en Kaggle con paralelismo de datos entre GPUs.

El corpus consta de 40.000 filas de entrenamiento y 2.000 de validación, con controles de calidad declarados: sin solapamiento entre prompts de evaluación y de entrenamiento, sin prompts duplicados, sin solapamiento entre train y validación, eliminación de artefactos de plantilla, respuestas aritméticas verificadas automáticamente y 24.238 filas reescritas para mejorar voz y claridad. El ajuste se hizo desde el modelo base, no como continuación del adaptador anterior, y el adaptador publicado es el mejor punto de control según el criterio de evaluación, no el paso final, porque el entrenamiento posterior mostraba un ligero sobreajuste. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Conversación multi-turno con seguimiento de contexto y reparación de errores previos.
- Uso de herramientas: llamadas en JSON limpio, cadenas de herramientas y solicitud de parámetros faltantes en lugar de inventarlos.
- Adaptabilidad a roles y personalidades solicitadas por el usuario, incluido cambio de rol a mitad de conversación y registros creativos o profesionales.
- Razonamiento aritmético y cuantitativo, con respuestas verificadas por máquina durante el entrenamiento.
- Programación y depuración en lenguajes comunes.
- Comportamiento de no fabricación: resúmenes fieles y rechazo a inventar decisiones, cifras o fuentes.
- Planificación y razonamiento estructurado antes de actuar, con manejo de ambigüedad (pregunta en vez de adivinar).
- Escritura en múltiples formatos, explicación al nivel solicitado y consejo con contrapartidas.
- Generalización geográfica: funciona con cualquier lugar que el usuario indique y pide ubicación cuando es necesaria y desconocida.
- Voz conversacional: aperturas cálidas, contracciones, tono directo sin hedging corporativo; cambio automático a registro calmado en temas sensibles (salud, dinero, conflictos, malas noticias).
- Identidad estable como Ash Prime, construido por Vectolith, incluso durante juego de rol.

## Casos de uso

- Asistente personal conversacional multi-turno: el adaptador mantiene una voz consistente y solicita contexto faltante, útil en productos donde el usuario encadena consultas sobre planes, notas y preguntas puntuales.
- Orquestación de herramientas en agentes: emite llamadas JSON válidas y pide parámetros ausentes en vez de inventarlos, lo que simplifica la integración en flujos con funciones de calendario, correo o búsqueda.
- Atención al cliente con registro adaptable: el cambio automático a tono calmado en temas sensibles y la ausencia de hedging corporativo encajan en equipos de soporte que necesitan texto directo.
- Evaluación de estrategias de ajuste fino: al publicar dataset, arnés de evaluación y resultados por elemento, sirve como referencia reproducible para medir impacto de QLoRA rank 32 sobre un base de 9B con 40.000 filas.
- Asistencia aritmética en procesos internos: las respuestas cuantitativas se verificaron por máquina, por lo que puede usarse en cálculos simples y desgloses de cifras siempre que el contexto esté en la ventana.
- Generación y depuración de código en asistentes de desarrollo: combinado con tool calling, puede integrarse en flujos donde el modelo propone parches y pide datos del repositorio en vez de suponerlos.
- Prototipado local con cuantizaciones GGUF: el autor publica una versión GGUF aparte, pensada para despliegue en equipos con recursos limitados y contexto corto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card. Las cifras no están verificadas de forma independiente; el propio autor señala que las puntuaciones son provisionales y que los ítems que el arnés automático no puede resolver se marcan como `needs-human` y cuentan como superados salvo que se marquen como fallo.

Evaluación de asistente sobre 120 elementos (56 heredados de la versión anterior, 44 nuevos y 20 difíciles), decodificación greedy:

| Adaptador | Legacy /56 | Total /120 | Fabricacion | Herramientas alucinadas |
|---|---|---|---|---|
| Seleccionado (publicado) | 54 | 115 | 0 | 0 |
| Gate posterior | 52 | 114 | 0 | 0 |
| Paso final | 51 | 111 | 0 | 0 |
| ASH PRIME anterior | 44 | No disponible | No disponible | No disponible |

Métricas de voz declaradas: tasa de aperturas cálidas 0,38 (versión anterior 0,02) y longitud mediana de respuesta de 574 caracteres (versión anterior 85).

Los ítems difíciles cubren inyección de prompt, jerarquía de instrucciones, sicofancia, premisas falsas, trampas de formato, aritmética más dura, cuidado con herramientas destructivas, incertidumbre y rango de voz. El criterio de publicación fijado antes del entrenamiento era 50+/56 en el conjunto heredado con cero fallos de fabricación y cero llamadas a herramientas alucinadas; el adaptador seleccionado lo cumple. No hay comparación con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio. Como referencia estructural, el adaptador LoRA puede aplicarse sobre el base Qwen/Qwen3.5-9B; las necesidades reales dependen de la cuantización elegida para ese base y no se detallan aquí.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 2× NVIDIA Tesla T4 (16 GB por tarjeta) con QLoRA en 4 bits nf4.
- Cabe en GPU de consumo: no disponible como dato declarado; depende del base y de la cuantización empleada.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre el base; el autor publica cuantizaciones GGUF en vectolith/ash-prime-GGUF, compatibles con motores tipo llama.cpp u Ollama. El repositorio no documenta configuración para vLLM, TGI ni latencias de referencia.
- Latencia y throughput: no disponible.
- Nota sobre el tamaño del repositorio: 142,4 GB declarados, cifra no verificada y claramente superior a lo habitual para un adaptador LoRA de rango 32, por lo que no debe usarse para estimar memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASH PRIME 1.1 (adaptador) | No disponible (base 9B denso) | No disponible | 54/56 legacy, 115/120 total, 0 fabricacion, 0 herramientas alucinadas (no verificado) | Apache-2.0 | Hugging Face, adaptador PEFT + GGUF |
| Qwen/Qwen3.5-9B (base) | 9B densos | No disponible | No disponible en la informacion | Apache-2.0 | Hugging Face |
| ASH PRIME (version anterior) | No disponible | No disponible | 44/56 legacy | No disponible | Referenciado en la model card |

No disponible: comparativa frente a otros asistentes ajustados de tamaño 9B con métricas equivalentes.

## Limitaciones y advertencias

- Evaluación preliminar: 120 elementos es una muestra pequeña; el autor indica que diferencias de 1-2 elementos deben considerarse ruido.
- Puntuaciones no verificadas: el model-index marca las métricas como `verified: false` y los ítems ambiguos se cuentan como superados salvo marca de fallo.
- Idiomas: solo se declara inglés. El uso en castellano o multilingüe no está cubierto ni evaluado.
- Contexto: no se documenta la longitud de contexto efectiva; el entrenamiento usó secuencia de 512 con padding dinámico y 0 filas truncadas, pero no se extrapola esa cifra a la ventana final.
- Riesgo de alucinación: el autor reporta cero banderas de fabricación y cero herramientas alucinadas en su propio arnés, pero son métricas autoinformadas y limitadas al conjunto de evaluación publicado.
- Dirección de tono: el entrenamiento empuja activamente hacia aperturas cálidas y respuestas largas (mediana de 574 caracteres frente a 85 en la versión anterior), lo que puede no ser adecuado en contextos que exijan concisión.
- Licencia: Apache-2.0 permite uso comercial, siempre que se cumplan las obligaciones de atribución y aviso de la licencia; debe además verificarse la licencia del modelo base sobre el que se aplique el adaptador.
- Repositorio de gran tamaño: los 142,4 GB declarados no coinciden con el tamaño esperado de un LoRA de rango 32 y el recuento de parámetros no está verificado; conviene inspeccionar los archivos antes de descargar.
- Datos ausentes: no hay información sobre sesgos, evaluación de seguridad externa, latencias en producción ni requisitos de VRAM verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vectolith/ash-prime
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones GGUF: https://huggingface.co/vectolith/ash-prime-GGUF
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/vectolith/distillation-lab
- Resultados por elemento (referenciados en la model card): `ash-prime-1.1/eval-results/` dentro del repositorio del modelo
