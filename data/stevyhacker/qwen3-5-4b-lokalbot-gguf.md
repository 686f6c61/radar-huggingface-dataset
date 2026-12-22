# stevyhacker/Qwen3.5-4B-LokalBot-GGUF

## Resumen

Qwen3.5-4B-LokalBot-GGUF es un conjunto de fine-tunes del modelo base Qwen/Qwen3.5-4B, desarrollado por Stevan Bogosavljević (usuario stevyhacker) para su aplicación LokalBot. El modelo está especializado en tareas de procesamiento de reuniones ejecutadas en dispositivo (on-device): generación de notas de reunión con fuentes enlazadas, extracción de decisiones y acciones, retención de memoria de contexto personal, extracción de foco para resúmenes diarios y uso nativo de herramientas (tool calling) mediante el modo Ask. Soporta inglés y serbio (tanto en alfabeto latino como cirílico).

El repositorio distribuye cuatro checkpoints en cuantización Q4_K_M calibrada con imatrix (v1 a v4), siendo v4 el recomendado. Todos los ficheros ocupan aproximadamente 2,741 GB, coincidiendo con el footprint de Qwen3.5-4B-Q4_K_M estándar, lo que permite sustituir el modelo base sin cambios en la infraestructura. El fine-tuning se realizó sobre 4.117 filas verificadas con Swift y datos de licencias abiertas (Apache-2.0, ODC-By-1.0, CC-BY-4.0, MIT y CC0), sin reuniones privadas de usuarios.

La relevancia actual radica en que ofrece un modelo de 4B parámetros optimizado para ejecución local con llama.cpp, con mejoras medibles frente al modelo base en retención de memoria personal (98,3 % frente a 67,5 %), solapamiento de decisiones en reuniones (45,0 % frente a 7,5 % en el conjunto Blind21) y reducción de rechazos del validador (60,6 % menos), manteniendo una latencia mediana hasta 1,78 veces menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles específicos de la arquitectura base no disponibles |
| Parametros totales | 4B (según el modelo base Qwen/Qwen3.5-4B); recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (configuración de evaluación con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (calibrada con imatrix EN + SR + JSON) |
| Idiomas soportados | Inglés (en) y serbio (sr), latino y cirílico |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ha ajustado mediante LoRA merge (escala 1.0 en v1, v2 y v4; 0.85 en v3) sobre 4.117 filas verificadas con Swift. La cuantización Q4_K_M emplea calibración imatrix con datos en inglés, serbio y JSON, lo que permite mantener el tamaño en 2.741.241.952 bytes (2,741 GB) para v4, idéntico al Qwen3.5-4B-Q4_K_M estándar.

El entrenamiento utilizó exclusivamente datos de licencias abiertas (Apache-2.0, ODC-By-1.0, CC-BY-4.0, MIT y CC0) junto con salidas sintéticas de profesores de pesos abiertos, validadas contra el validador de evidencia y propiedad de LokalBot. No se emplearon reuniones privadas de usuarios. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni sobre el uso de RLHF o DPO. La versión v4 corrige los colapsos a cero acciones observados en v3 sobre listas de hablantes diarizados sin nombre (them 1..8, local 1..3, them, them unclear).

## Capacidades

- Generación de texto y razonamiento en inglés y serbio (latino y cirílico).
- Generación de notas de reunión con enlaces a fuentes.
- Extracción de decisiones y acciones a partir de transcripciones de reuniones.
- Retención de memoria de contexto personal (Personal Context memory retention).
- Extracción de foco para resúmenes diarios (Day Digest focus extraction).
- Tool calling nativo mediante el modo Ask de LokalBot, con bucles de agente multi-paso.
- Salida estructurada en JSON.
- Modo de razonamiento configurable mediante etiquetas think (enable_thinking); LokalBot lo ejecuta por defecto con enable_thinking=false.
- Capacidad conversacional multi-turno.

## Casos de uso

- Generación de notas de reunión en dispositivo: el modelo procesa transcripciones diarizadas y produce notas con decisiones y acciones enlazadas a sus fuentes, con 21/21 trabajos completados en el conjunto Blind21 frente a 20/21 del modelo base, lo que lo hace adecuado para pipelines locales donde la privacidad impide enviar transcripciones a la nube.
- Extracción de acciones y decisiones en reuniones de trabajo: con un solapamiento de decisiones del 45,0 % frente al 7,5 % del modelo base en Blind21 y un 60,6 % menos de rechazos del validador, es útil en flujos de post-procesado de reuniones que requieren salida estructurada validada.
- Memoria de contexto personal: con una retención del 98,3 % (118/120) frente al 67,5 % del modelo base en casos retenidos, y 13/13 en recuperación en serbio con 0 no deseados, sirve para asistentes personales que deben recordar información del usuario entre sesiones.
- Asistente conversacional bilingüe inglés-serbio: el soporte de ambos alfabetos y la ausencia de deriva hacia ruso (0 impactos frente a 21 del modelo base en staging-sr) lo hacen adecuado para usuarios serbios que alternan latino y cirílico.
- Agentes con tool calling en local: el paso de 6/6 herramientas nativas y bucles de agente multi-paso en SparkX26 permite integrarlo en asistentes que consultan calendarios, correo o bases de datos locales mediante function calling.
- Resúmenes diarios y extracción de foco: la extracción de foco para Day Digest permite construir resúmenes personalizados de la jornada a partir de notas y memorias previas, ejecutándose íntegramente en el dispositivo.
- Despliegue en entornos con requisitos de privacidad: al no requerir conexión a servicios externos y caber en 2,741 GB de pesos, es apto para equipos macOS o estaciones de trabajo con GPU consumer donde las transcripciones no pueden salir del equipo.

## Benchmarks y rendimiento

Evaluación realizada en la misma GPU (NVIDIA RTX PRO 6000 Blackwell) con llama.cpp v1.0.0 (commit b1b770d9), `-c 32768 -ngl 99 --jinja --reasoning on`, enable_thinking=false y temperatura 0.

| Conjunto y metrica | Stock 4B | v4 (s=1.0) |
|---|---:|---:|
| Blind21: trabajos completados | 20/21 | 21/21 |
| Blind21: recall de acciones (85 ref) | 47/85 (55,3 %) | 40/85 (47,1 %) |
| Blind21: recall de acciones de 2 palabras | 44/85 (51,8 %) | 38/85 (44,7 %) |
| Blind21: aciertos limpios con propietario resuelto | 38 | 27 |
| Blind21: precision de acciones candidatas | 27,9 % (179 emitidas) | 22,8 % (193 emitidas) |
| Blind21: tasa de propietario resuelto | 57,0 % | 47,2 % |
| Blind21: solapamiento de decisiones (40 ref) | 3/40 (7,5 %) | 18/40 (45,0 %) |
| Blind21: reuniones con decision acertadas (12 ref) | 3/12 | 12/12 |
| Blind21: falsos positivos en reuniones sin decisiones (9) | 6 | 25 |
| Blind21: latencia mediana | 24,24 s | 13,64 s (1,78x mas rapido) |
| Blind21: rechazos del validador | 175 | 69 (60,6 % menos) |
| Private28: recall de acciones (147 ref) | 73/147 (49,7 %) | 76/147 (51,7 %) |
| Private28: solapamiento de decisiones (58 ref) | 0/58 | 14/58 (24,1 %) |
| Private28: rechazos del validador | 160 | 67 (58,1 % menos) |
| Private28: latencia mediana | 21,88 s | 17,74 s (1,23x mas rapido) |
| Memoria personal (120 casos retenidos) | 81/120 (67,5 %, 12 no deseados) | 118/120 (98,3 %, 1 no deseado) |
| Memoria personal en serbio | 0/13, 9 no deseados | 13/13, 0 no deseados |
| Golden6 (replay Swift) | 6/6, 21 impactos de deriva rusa | 6/6, 0 impactos de deriva rusa |
| Golden6: latencia mediana | 6,46 s | 5,28 s |
| SparkX26 (extraccion + tool calling) | 8/12 casos, 38/43 campos | 9/12 casos, 39/43 campos |
| ThinkOnSmoke6 (enable_thinking=true) | no disponible | 4/6, 1 fuga de etiqueta think |

Diferencias no significativas: en Blind21, la diferencia de recall de acciones (p = 0,2478, McNemar exacto bilateral) y en Private28 (p = 0,7359) no alcanzan significación estadística.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,741 GB de pesos en Q4_K_M, más overhead de contexto; con 32K de contexto se recomienda disponer de al menos 4-6 GB de VRAM para el modelo y la caché KV.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (configuración usada en la evaluación); cualquier GPU con al menos 6-8 GB de VRAM debería ser suficiente para Q4_K_M.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070 y superiores); también es viable en Apple Silicon mediante llama.cpp.
- Opciones de despliegue: llama.cpp (versión fijada v1.0.0, commit b1b770d9 en la evaluación), servidor integrado de llama.cpp en LokalBot; otros runtimes compatibles con GGUF no están documentados en la información disponible.
- Latencia y throughput estimados: latencia mediana de 13,64 s en Blind21 y 17,74 s en Private28 (reuniones completas, RTX PRO 6000 Blackwell, 32K de contexto); 5,28 s en Golden6. Throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-LokalBot v4 (Q4_K_M) | 4B | 32K | Memoria 98,3 %; decisiones Blind21 45,0 %; latencia 13,64 s | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (stock, Q4_K_M) | 4B | 32K | Memoria 67,5 %; decisiones Blind21 7,5 %; latencia 24,24 s | Apache-2.0 (según modelo base) | GGUF en Hugging Face |
| Qwen3.5-4B-LokalBot v3 (Q4_K_M) | 4B | 32K | Colapsos a cero acciones en listas diarizadas sin nombre; resto de metricas no disponibles | Apache-2.0 | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- En Blind21, el modelo base obtiene mayor recall bruto de acciones (55,3 % frente a 47,1 %, p = 0,2478) y menos falsos positivos de decisiones en reuniones sin decisiones (6 frente a 25).
- En ThinkOnSmoke6 con enable_thinking=true, v4 pasa 4/6 casos con una fuga de etiqueta think; LokalBot lo ejecuta por defecto con enable_thinking=false.
- El modelo está especializado en tareas de LokalBot (notas de reunión, memoria personal, tool calling); su rendimiento fuera de ese dominio no está documentado.
- Soporte lingüístico limitado a inglés y serbio (latino y cirílico); no se documentan otros idiomas.
- Riesgo de alucinación no cuantificado de forma específica; los benchmarks miden extracción y solapamiento, no veracidad factual general.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado.
- El recuento de parámetros de 4B proviene del nombre del modelo base y no está verificado en la información disponible.
- La evaluación se realizó con una versión fijada de llama.cpp (v1.0.0, commit b1b770d9); otras versiones pueden alterar los resultados.
- Los datos de entrenamiento son exclusivamente de licencias abiertas y salidas sintéticas; no se usaron reuniones privadas, por lo que el dominio de reuniones reales puede presentar sesgos de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/stevyhacker/Qwen3.5-4B-LokalBot-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio LokalBot: https://github.com/stevyhacker/LokalBot
- Perfil del autor: https://stevan.bogosavljevic.me/
- X: https://x.com/stevyhacker
- LinkedIn: https://www.linkedin.com/in/stevan-bogosavljevic/
