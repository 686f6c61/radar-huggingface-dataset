# rusting-studio/FlareV1-4B

## Resumen

FlareV1-4B es un adaptador LoRA de rango 4 en desarrollo por RustingStudio, un equipo con sede en Alemania, orientado a asistentes de programación para desarrolladores germanohablantes. Se construye sobre el modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 y está diseñado para comprender informes de errores en alemán, diagnósticos en inglés y código en cinco lenguajes (Python, Rust, Java, TypeScript y SQL).

El proyecto se encuentra en fase de vista previa de desarrollo: tras 100 actualizaciones del entrenamiento actual, los pesos del adaptador todavía no están disponibles para descarga en Hugging Face. La propuesta resuelve un caso concreto poco cubierto por los modelos generalistas: peticiones en alemán con stacktraces y diagnósticos en inglés, manteniendo la respuesta y la corrección en alemán. Es relevante como ejemplo de adaptación ligera (73.728 parámetros actualizados) sobre un modelo de 4B, entrenada con una única GPU GeForce RTX 3060 de 12 GB.

El modelo está pensado para un público bilingüe de, en y, según la evaluación interna, aún debe demostrar que genera parches funcionales desde cero: las pruebas publicadas miden preferencia entre soluciones candidatas, no ejecución de código generado contra tests independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (base NVIDIA Dory 2.0 4B) con adaptador LoRA rango 4 en tres proyecciones de salida de atención recurrente |
| Parametros totales | 4B (modelo base); adaptador actualiza 73.728 parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite usado durante entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | pesos del adaptador no disponibles todavía; base en BF16 safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena sobre NVIDIA Nemotron-Labs Dory 2.0 4B BF16, un modelo con atención recurrente que el flujo utiliza en "dos pasadas recurrentes" tanto en entrenamiento como en inferencia. El adaptador LoRA es de rango 4, se aplica a tres proyecciones de salida de atención recurrente y las dos pasadas comparten el mismo adaptador. El modelo base permanece congelado en BF16.

El entrenamiento usa RustingBrain sobre una sola NVIDIA GeForce RTX 3060 de 12 GB. La ejecución actual emplea 1.000 ejemplos: 200 en cada uno de Python, Rust, Java, TypeScript y SQL, con 632 peticiones en alemán, 188 peticiones en alemán con diagnósticos en inglés y 180 controles en inglés. De 322.608 posiciones de token, 110.370 contribuyen a la pérdida de respuesta. Cada actualización usa un solo ejemplo, con límite de 512 tokens y optimizador Adam a tasa de aprendizaje 0,0001. El banco mayor contiene 18.222 ejemplos, en su mayoría ejercicios sintéticos sobre importación de datos, límites de calendario, manejo de cadenas, procesamiento numérico y consultas SQL; las variantes relacionadas se mantienen en el mismo split.

## Capacidades

- Generación de código en cinco lenguajes: Python, Rust, Java, TypeScript y SQL.
- Comprensión de informes de error en alemán con stacktraces y diagnósticos en inglés, integrando ambos en una respuesta en alemán.
- Peticiones bilingües de y en, con mezcla de idiomas en una misma conversación (por ejemplo, alemán más diagnóstico técnico en inglés).
- Tareas de depuración y corrección de errores sencillos (ejercicios sintéticos con bug conocido).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documenta capacidad de visión ni audio.

## Casos de uso

- Corrección de informes de error alemán/inglés: el modelo recibe un ticket en alemán con stacktrace en inglés y propone una solución y un test reproducido, caso de uso principal del proyecto.
- Asistencia a desarrolladores germanohablantes en entornos con documentación en inglés: traducción conceptual del diagnóstico y generación de respuesta en alemán.
- Revisión de código en repositorios con comentarios en alemán y código en inglés: el modelo maneja la mezcla de idiomas sin cambiar de idioma mid-respuesta.
- Generación de tests de regresión para bugs descritos en lenguaje natural (de o en), uno de los objetivos declarados del entrenamiento.
- Consultas SQL con requisitos descritos en alemán (informes, importaciones, límites de calendario): uno de los dominios del pool de entrenamiento.
- Snippets en Python, Rust, Java o TypeScript para tareas utilitarias cortas (manejo de cadenas, procesamiento numérico, importación de datos).
- Como base experimental para investigación en adaptadores ligeros: reproducible en una RTX 3060 de 12 GB y con documentación pública del proceso de entrenamiento.

## Benchmarks y rendimiento

No hay benchmarks públicos en la información disponible. Los del propio autor son autoevaluaciones internas de preferencia por puntuación de log-probabilidad negativa media por token de respuesta sobre soluciones candidatas:

| Prueba | Dory 2.0 4B base | FlareV1-4B |
|---|---|---|
| 100 tareas en alemán (solución correcta preferida) | 90/100 | 90/100 |
| Ventaja media de la respuesta correcta (nats/token) | 0,141 | 0,117 |
| Verificación bilingüe 8 problemas, alemán | 7/8 | 5/8 |
| Verificación bilingüe 8 problemas, inglés | 6/8 | 5/8 |
| Aciertos en un Java extra | 0/1 | 1/0 |
| Aciertos en un TypeScript extra | 1/0 | 0/1 |

El autor señala que estas pruebas no miden capacidad de escribir parches funcionales desde cero: requeriría ejecutar el código generado contra tests independientes, no realizado. Los datos de 100 tareas en alemán provienen de combinaciones retenidas de las mismas reglas usadas para generar los datos de entrenamiento.

## Requisitos de hardware

- Adaptador LoRA rango 4 con 73.728 parámetros: inferencia sobre la misma GPU de entrenamiento, NVIDIA GeForce RTX 3060 de 12 GB, según el propio autor.
- Modelo base de 4B en BF16: aproximadamente 8 GB solo en pesos; no se confirma requisito exacto de VRAM con caché de atención y demás estructuras.
- GPU recomendadas: no disponible para configuraciones de producción; RTX 3060 12 GB es la gama de referencia del entrenamiento.
- Aptitud para GPU de consumo: sí, cabe en RTX 3060 de 12 GB en BF16 con el modelo base de 4B (se infiere del entorno de entrenamiento reportado); no se certifica para otras tarjetas.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI en la información).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlareV1-4B | 4B (73.728 en adaptador) | 512 tokens usados en entrenamiento | de, en | no disponible | pesos no descargables todavía |
| NVIDIA Nemotron-Labs Dory 2.0 4B | 4B | no disponible | no disponible en la información | no disponible | BF16 en Hugging Face |
| Modelos de código generalistas bilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación sólo es posible con el modelo base, ya que el autor no aporta referencias a alternativas. Los resultados internos indican paridad en 90/100 tareas en alemán con el base y retroceso en la verificación bilingüe (5/8 frente a 7/8 en alemán y 6/8 en inglés).

## Limitaciones y advertencias

- Vista previa de desarrollo: los pesos del adaptador no están disponibles para descarga; el repositorio del modelo tiene tamaño 0,0 GB.
- La evaluación publicación mide preferencia entre soluciones candidatas, no generación de parches funcionales validados con tests; no hay evidencia de que escriba código correcto desde cero.
- Ventaja de la respuesta correcta sobre la incorrecta disminuyó de 0,141 a 0,117 nats por token tras el ajuste: el ajuste mejora la verosimilitud de las respuestas erróneas en mayor medida.
- Verificación bilingüe con 8 problemas: pequeños tamaños muestrales, resultados descendidos de 7/8 y 6/8 a 5/8.
- Entrenamiento sobre combinaciones de las mismas reglas usadas para evaluación: posible sobreajuste a patrones sintéticos y escasa generalización a tareas reales.
- Ejercicios cortos con límite de 512 tokens: comportamiento en conversaciones largas y cambios multiarchivo no está validado.
- Licencia no disponible: no se puede confirmar uso comercial ni obligaciones de atribución; prohibida su asunción.
- Sesgos: no disponibles (sin evaluación de sesgos publicada).
- Riesgo de alucinación en código y en diagnósticos: no evaluado formalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusting-studio/FlareV1-4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/9707c00c3ead134b9aa301a8ee568b03607e25a3
- Perfil del autor: https://huggingface.co/rusting-studio
- Colección Flare: https://huggingface.co/collections/rusting-studio/flare-6b33ff25b4cfd3cb0cd98f51
- Repositorio RustingBrain: https://github.com/RustingStudio/RustingBrain
