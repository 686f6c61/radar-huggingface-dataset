# StargateAfrica/Madiba1-4B

## Resumen

Madiba1-4B es un modelo de generación de texto de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) publicado por StargateAfrica en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B, lo que lo sitúa en la familia arquitectónica Qwen3.5 con módulo de texto (etiqueta `qwen3_5_text`), orientado a generación de texto y conversación. El repositorio incluye pesos en formato safetensors y GGUF, además de declarar compatibilidad con endpoints de inferencia.

El modelo resulta relevante por dos motivos. Primero, es un ejemplo de adaptación regional de un modelo abierto de tamaño medio (4B), un rango especialmente atractivo para despliegue en hardware de consumo y para ajustes especializados. Segundo, su acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que condiciona su uso en producción y su evaluación automatizada.

La información pública disponible es escasa: no se detallan los datos de entrenamiento del ajuste, la licencia, los idiomas soportados ni se han publicado resultados de benchmarks. Esta ficha recoge lo verificable (parámetros, formato, modelo base, tamaño del repositorio) y marca explícitamente como "no disponible" todo aquello que no consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, módulo de texto; etiqueta `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio incluye pesos GGUF, lo que sugiere cuantizaciones para llama.cpp, pero no se detallan los niveles) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamaño del repositorio | 42,1 GB |
| Pipeline | text-generation |
| Fecha de creación / actualización | 2026-11-03 / 2026-12-13 |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5 con aproximadamente 4,2 mil millones de parámetros. La etiqueta `qwen3_5_text` indica que se emplea el submódulo de texto de dicha familia. No se dispone de información sobre la longitud de contexto nativa, el esquema de atención ni posibles innovaciones técnicas (atención lineal, decodificación especulativa, etc.) más allá de lo que herede del modelo base.

Respecto al ajuste fino realizado por StargateAfrica, no se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o técnicas de alineación, ni sobre el método de ajuste (SFT, LoRA fusionado, etc.). Tampoco consta si se realizó poda, destilación o expansión de contexto. Toda esta información debe considerarse no disponible hasta que el autor publique una model card detallada.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational` del repositorio.
- Generación de texto condicionada por prompt (pipeline `text-generation`).
- Compatibilidad declarada con endpoints de inferencia (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras compatibles con la API de Hugging Face.
- Distribución en GGUF, lo que habilita inferencia local con llama.cpp y derivados.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.
- Capacidades multilingües específicas: no disponibles (los idiomas no constan en la ficha del repositorio).

## Casos de uso

- Asistentes conversacionales ligeros en local: con ~4,2 B de parámetros y pesos GGUF, el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo para prototipos de chat multi-turno sin depender de la nube.
- Ajuste fino adicional sobre dominio propio: al ser un modelo de 4B con pesos safetensors, sirve como punto de partida para LoRA o SFT en tareas verticales (soporte técnico, documentación interna) con costes de entrenamiento moderados.
- Generación de texto en pipelines por lotes: su tamaño permite procesar grandes volúmenes de prompts en servidores con una sola GPU, por ejemplo para resúmenes o clasificación generativa.
- Despliegue en entornos con requisitos de soberanía de datos: la disponibilidad de pesos y de formato GGUF permite ejecución on-premise, útil cuando no se puede enviar información a APIs externas.
- Evaluación comparativa de ajustes regionales: como adaptación de Qwen3.5-4B por parte de StargateAfrica, es un candidato para estudios sobre especialización lingüística o cultural, siempre que se confirme la licencia.
- Integración en aplicaciones de escritorio o edge con llama.cpp: el formato GGUF y el tamaño del modelo permiten empaquetarlo en aplicaciones locales con requisitos de memoria moderados.
- Experimentación académica: base asequible para investigar alineación, sesgos o comportamiento conversacional en modelos de escala media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa por tamaño (4,2 B de parámetros), en FP16 se requieren del orden de 8-9 GB solo para pesos, y en cuantizaciones de 4 bits del orden de 2,5-3 GB, más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo es apto para GPU de consumo con suficiente VRAM y para GPU de datacenter (A100, H100) si se busca mayor throughput.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cuantizaciones GGUF de 4-8 bits en tarjetas con 8 GB o más de VRAM, aunque no hay confirmación oficial del autor.
- Opciones de despliegue: llama.cpp y derivados (Ollama, etc.) por la disponibilidad de GGUF; vLLM o TGI para safetensors, sujeto a que la arquitectura Qwen3.5 esté soportada por dichos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Madiba1-4B | ~4,2 B | No disponible | No disponible | Restringido (gated) | Ajuste de Qwen3.5-4B; safetensors y GGUF |
| Qwen/Qwen3.5-4B | ~4,2 B | No disponible en esta ficha | No disponible en esta ficha | Público (modelo base) | Modelo original del que deriva Madiba1-4B |
| Alternativas de ~4B de otras familias | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

La comparación cuantitativa con benchmarks no es posible porque no se han publicado resultados para Madiba1-4B ni se dispone de cifras verificadas de alternativas en la información aportada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face; esto puede bloquear descargas automatizadas y evaluaciones reproducibles.
- Licencia no especificada: sin licencia declarada no se puede confirmar el uso comercial; es imprescindible verificarla antes de integrar el modelo en producción.
- Idiomas no declarados: no consta qué lenguas cubre el ajuste, por lo que el rendimiento multilingüe es incierto.
- Contexto desconocido: se desconoce la ventana de contexto efectiva, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; no hay información sobre mitigaciones aplicadas en el ajuste.
- Sesgos: no se han documentado evaluaciones de sesgo; al ser un ajuste regional, podrían existir sesgos específicos del dataset empleado, no publicado.
- Falta de transparencia en el entrenamiento: sin datos sobre dataset, método de ajuste ni alineación, es difícil evaluar robustez y seguridad.
- Sin benchmarks publicados: no se puede comparar su calidad frente al modelo base ni frente a alternativas.
- Tamaño del repositorio elevado (42,1 GB): incluye múltiples formatos y cuantizaciones, lo que exige planificar el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Madiba1-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
