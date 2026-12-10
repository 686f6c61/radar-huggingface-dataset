# niruai/Nanbeige4-3B-Thinking-2510-GGUF

## Resumen

Nanbeige4-3B-Thinking-2510 es un modelo de lenguaje de 3.933.637.120 parámetros (aproximadamente 3,9B) desarrollado por Nanbeige, especializado en razonamiento: genera una cadena de razonamiento interna antes de emitir la respuesta final. Esta ficha cubre concretamente la versión GGUF publicada por el usuario `niruai`, que cuantiza los pesos originales para su uso con llama.cpp y otros runtimes compatibles con el formato GGUF.

El modelo base está liberado bajo licencia Apache 2.0 y declara soporte para inglés y chino. Su tamaño compacto lo sitúa en la franja de modelos que pueden ejecutarse en hardware de consumo, lo que resulta relevante para desarrolladores que necesitan capacidades de razonamiento sin depender de infraestructura de GPU de centro de datos.

Esta publicación es una mera conversión de formato: no introduce cambios en los pesos más allá de la cuantización (sin importance matrix) y hereda las capacidades y limitaciones del modelo original. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es escasa en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de razonamiento; detalles no publicados en la información disponible) |
| Parámetros totales | 3.933.637.120 (aproximadamente 3,9B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (aproximadamente 3,9 GB), Q6_K (aproximadamente 3,1 GB); Q4_K_M (aproximadamente 2,3 GB) y Q3_K_M (aproximadamente 1,8 GB) anunciadas como "coming soon" |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp a partir de pesos F16, sin importance matrix) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Nanbeige4-3B-Thinking-2510 en la documentación proporcionada. Por el nombre y el pipeline declarado (`text-generation`), se trata de un modelo de lenguaje autorregresivo con capacidad de razonamiento explícito: escribe su cadena de razonamiento antes de la respuesta final, empleando etiquetas think para delimitar ese bloque interno.

Tampoco se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La única información técnica concreta sobre esta publicación es el proceso de cuantización: los pesos originales se convirtieron primero a GGUF en F16 y después se cuantizaron con llama.cpp sin importance matrix, lo que implica que las cuantizaciones de baja precisión pueden perder algo más de calidad que las generadas con calibración por importancia.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Razonamiento explícito: produce una cadena de pensamiento antes de la respuesta final, delimitada con etiquetas think.
- Soporte de inglés y chino.
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en servicios de inferencia.
- Ejecutable con llama.cpp y runtimes que consumen GGUF.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades de agente multi-paso: no documentadas en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas paso a paso aprovechando su modo de pensamiento previo a la respuesta, útil en herramientas educativas o de verificación de cálculos.
- Despliegue en local para desarrolladores: gracias a las cuantizaciones Q6_K y Q8_0 (3,1 GB y 3,9 GB), puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp.
- Prototipado de asistentes conversacionales en inglés o chino: su tag `conversational` y su compatibilidad con endpoints permiten montar demos rápidas de chat multi-turno.
- Filtrado y análisis de texto con justificación: el bloque de razonamiento previo permite auditar por qué el modelo llega a una conclusión, útil en tareas de clasificación o extracción donde se quiere trazabilidad.
- Integración en pipelines de CI/CD para revisión de código o explicación de errores: el modelo cabe en recursos modestos y puede invocarse desde scripts sin infraestructura de GPU de gama alta.
- Educación y experimentación en investigación: al ser Apache 2.0 y de pequeño tamaño, sirve como base para estudiar comportamiento de modelos con razonamiento explícito y para fine-tuning posterior.
- Asistencia en entornos con requisitos de privacidad: al poder ejecutarse íntegramente en local, los datos no salen de la máquina, adecuado para documentos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,9 GB con Q8_0, 3,1 GB con Q6_K, 2,3 GB con Q4_K_M y 1,8 GB con Q3_K_M (más overhead del runtime y de la ventana de contexto).
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más para Q8_0; las cuantizaciones Q4_K_M y Q3_K_M caben en GPUs de 4 GB o incluso en CPU.
- GPU recomendadas: RTX 3060/4060 (8-12 GB) o superiores para Q8_0; cualquier GPU con 4-6 GB para cuantizaciones menores. Para uso en CPU, un equipo con 8 GB de RAM es suficiente para Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con endpoints que acepten GGUF. vLLM y TGI no son opciones directas para GGUF sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2510 (esta ficha, GGUF) | 3,9B | no disponible | Apache 2.0 | GGUF | Razonamiento con etiquetas think; en/zh |
| Modelo base Nanbeige4-3B-Thinking-2510 | 3,9B | no disponible | Apache 2.0 | safetensors (original) | Pesos sin cuantizar; referencia de calidad |
| Alternativas de 3-4B con razonamiento | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- La cuantización se realizó sin importance matrix, por lo que las versiones Q4_K_M y Q3_K_M pueden degradar la calidad del razonamiento más que cuantizaciones calibradas.
- Solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de 3-4B, especialmente en tareas de conocimiento factual y en cadenas de razonamiento largas.
- No hay información publicada sobre sesgos del modelo base.
- La longitud de contexto no está documentada, lo que dificulta planificar cargas con ventanas largas.
- Las cuantizaciones Q4_K_M y Q3_K_M figuran como "coming soon" en el momento de la publicación, por lo que solo Q8_0 y Q6_K están disponibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de desplegar en producción.
- Al ser una conversión de terceros (`niruai`), no hay garantía de soporte oficial por parte de Nanbeige.

## Enlaces

- Repositorio GGUF: https://huggingface.co/niruai/Nanbeige4-3B-Thinking-2510-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2510
