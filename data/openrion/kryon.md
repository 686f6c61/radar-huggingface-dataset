# OpenRion/Kryon

## Resumen

RionSilicon Kryon Mini es un modelo de lenguaje de 14.768.307.200 parámetros (aproximadamente 14B) desarrollado por Erik Ripoll dentro de OpenRion, la división de inteligencia artificial open source de RionAI. El modelo parte de OpenRion Basic, un modelo base orientado a comprensión del lenguaje, y ha sido ajustado y alineado para adquirir fluidez conversacional, seguimiento preciso de instrucciones y razonamiento estructurado.

El ajuste se realizó sobre un conjunto de datos curado de 10.000 ejemplos, de los cuales 1.000 fueron creados manualmente con alta calidad. El resultado se distribuye en formato GGUF con cuantización Q8_0, con un tamaño de archivo de aproximadamente 14,6 GB, pensado para ejecución local en motores de inferencia compatibles con GGUF como Ollama, llama.cpp o LM Studio.

Su relevancia radica en que ofrece un modelo conversacional de 14B con licencia Apache 2.0, orientado a ejecución local en inglés y español, y con compatibilidad técnica con el ecosistema de inferencia local. La model card indica que la cabecera GGUF conserva el identificador de arquitectura `qwen` (`qwen3`) por compatibilidad técnica con los motores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer; la cabecera GGUF conserva el identificador `qwen`/`qwen3` por compatibilidad) |
| Parametros totales | 14.768.307.200 (~14B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (única variante publicada en el repositorio) |
| Idiomas soportados | Inglés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `RionSilicon_Kryon_Mini.gguf`, ~14,6 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que el modelo deriva de OpenRion Basic y que la cabecera GGUF conserva el identificador `qwen` (`qwen3`) estrictamente por compatibilidad técnica, para que motores como Ollama, llama.cpp o LM Studio interpreten correctamente los tensores y el tokenizador. No se especifica el número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto nativa.

El entrenamiento parte de OpenRion Basic, descrito como el modelo base "puro" del ecosistema, que captura comprensión básica del lenguaje pero no está capacitado inicialmente para mantener conversaciones como asistente. Sobre esa base se aplicó un proceso de entrenamiento y alineación con un dataset curado de 10.000 ejemplos, que incluye 1.000 ejemplos personalizados de alta calidad, hasta obtener fluidez conversacional, seguimiento de instrucciones y razonamiento estructurado. No se indica el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y redacción estructurada en inglés y español.
- Resumen de documentos y respuestas naturales en conversación.
- Razonamiento paso a paso y descomposición lógica de problemas complejos.
- Seguimiento detallado de instrucciones.
- Asistencia en programación, depuración y explicaciones técnicas.
- Conversación multi-turno (el pipeline declarado es text-generation y la etiqueta del Hub es conversational).
- No se documentan capacidades de visión, audio, tool calling, function calling ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente conversacional local en inglés y español: el modelo puede mantener conversaciones multi-turno en estaciones de trabajo con al menos 16 GB de RAM o VRAM, sin depender de servicios en la nube, gracias a su distribución en GGUF Q8_0 y su licencia Apache 2.0.
- Redacción y resumen de documentación técnica: adecuado para generar resúmenes estructurados y textos técnicos en inglés y español, aprovechando su entrenamiento orientado al seguimiento de instrucciones.
- Apoyo a desarrolladores en tareas de programación: puede asistir en explicaciones de código y depuración dentro de entornos locales con Ollama o llama.cpp, aunque sin soporte documentado de tool calling.
- Prototipado de asistentes de atención al cliente: permite desplegar un chatbot local para pruebas internas en inglés y español, con la ventaja de no requerir conexión externa y de poder ejecutarse en hardware de gama alta de consumo.
- Educación y tutoría técnica: su capacidad de razonamiento paso a paso lo hace utilizable para explicar conceptos y resolver problemas de forma guiada en entornos sin acceso a internet.
- Evaluación e investigación en alineación: al derivar de un modelo base (OpenRion Basic) y documentar el proceso de ajuste con 10.000 ejemplos, sirve como caso de estudio reproducible para investigar el efecto del ajuste supervisado en modelos de 14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al menos 16 GB de RAM o VRAM disponibles para cargar el archivo Q8_0 de ~14,6 GB con holgura, según indica la model card.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño del archivo, se requiere una GPU con al menos 16 GB de VRAM (por ejemplo, RTX 4080/4090 o superiores) o ejecución en CPU con 16 GB o más de RAM.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM; en tarjetas con menos VRAM sería necesario descargar capas a CPU o disponer de una cuantización menor, que no está publicada en el repositorio.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido en el repositorio), llama.cpp y LM Studio, según la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparativa rigurosa con alternativas de la misma categoría. La model card solo indica que la cabecera GGUF conserva el identificador `qwen` (`qwen3`) por compatibilidad técnica, sin confirmar que la arquitectura sea equivalente a la de la familia Qwen.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| RionSilicon Kryon Mini | ~14B | No disponible | Apache 2.0 | GGUF Q8_0 | No disponible |
| Alternativas de 14B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo ajustado con un dataset pequeño (10.000 ejemplos), es previsible una cobertura limitada de dominios y estilos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el ajuste con pocos ejemplos puede favorecer respuestas plausibles pero incorrectas.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Idiomas: solo se declaran inglés y español; no hay soporte documentado para otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia de los datos de ajuste, no detallada.
- La cabecera GGUF conserva el identificador `qwen`/`qwen3` por compatibilidad: algunos motores podrían aplicar plantillas de chat o parámetros específicos de Qwen que no correspondan exactamente al comportamiento del modelo.
- Solo se publica la cuantización Q8_0 (~14,6 GB), lo que limita su despliegue en hardware con menos de 16 GB de memoria.
- No hay soporte documentado de tool calling, function calling ni modo de razonamiento explícito, lo que restringe su uso en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRion/Kryon
- Portal OpenRion: https://open.rionai.xyz
- Web oficial de RionAI: https://rionai.xyz
