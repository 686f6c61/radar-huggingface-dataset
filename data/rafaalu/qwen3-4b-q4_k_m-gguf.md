# RafaAlu/Qwen3-4B-Q4_K_M-GGUF

## Resumen

Qwen3-4B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Qwen3-4B desarrollado originalmente por el equipo Qwen de Alibaba. El autor de la cuantización es RafaAlu, que publica esta versión orientada a despliegue local con Ollama, pensada específicamente como asistente de soporte técnico de un instituto de educación secundaria en español. El modelo base cuenta con 4.022.468.096 parámetros (aproximadamente 4 mil millones) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que ejemplifica el flujo típico de adaptación de un modelo fundacional a un caso de uso concreto mediante cuantización y configuración de sistema, sin reentrenamiento. El autor documenta pruebas empíricas de velocidad e integridad funcional sobre hardware de consumo (Intel i5-1135G7, 16 GB de RAM, gráfica integrada Intel Iris Xe), lo que resulta útil para evaluar la viabilidad de desplegar un modelo de 4B en equipos sin GPU dedicada.

El repositorio ocupa 2,5 GB y la cuantización Q4_K_M requiere aproximadamente 3,2 GB de memoria en uso según las mediciones del autor con `num_ctx 4096`. No se proporcionan datos sobre la longitud de contexto máxima del modelo base en la información disponible, aunque la configuración de ejemplo utiliza 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B; detalles de atención no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible en la informacion proporcionada (la configuracion de ejemplo usa 4096 tokens) |
| Tipos de cuantizacion | Q4_K_M (publicada); el autor compara con Q8_0 en sus pruebas |
| Idiomas soportados | español (declarado en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3-4B más allá de su naturaleza transformer y su recuento de parámetros. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones técnicas específicas del modelo base.

Lo que sí está documentado es el proceso de cuantización: se trata de una conversión a Q4_K_M del checkpoint original Qwen/Qwen3-4B, empaquetada para su uso con Ollama mediante un `Modelfile` que fija temperatura 0.2, `num_ctx` 4096 y un mensaje de sistema en español orientado a soporte técnico. El autor reporta haber validado la cuantización con una batería de 20 preguntas (Anexo B), obteniendo 20/20 tanto en Q4_K_M como en Q8_0, con diferencias menores de redacción y detalle en tres de las preguntas.

## Capacidades

- Generación de texto conversacional en español, con configuración de sistema orientada a asistencia técnica.
- Razonamiento previo a la respuesta: el autor documenta que el modelo tiende a mostrar un bloque de razonamiento ("Thinking...") antes de contestar, incluso con `/no_think` y system prompt en español.
- Capacidad multilingüe parcial: el modelo base Qwen3 es multilingüe, aunque esta ficha solo declara español y el autor observa que el razonamiento interno tiende a iniciarse en inglés.
- Soporte de tool calling y function calling: no documentado en la información proporcionada para esta cuantización.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de soporte técnico de un centro educativo: es el caso para el que se publicó la cuantización. Se desplegaría con Ollama y un `Modelfile` con system prompt en español, temperatura baja (0.2) y contexto de 4096 tokens, respondiendo dudas de alumnos y personal sobre incidencias informáticas.
- Atención al usuario en pymes con hardware modesto: al requerir unos 3,2 GB de memoria en Q4_K_M, puede ejecutarse en portátiles con 16 GB de RAM sin GPU dedicada, cubriendo consultas frecuentes con respuestas breves.
- Prototipado rápido de chatbots internos: la licencia Apache 2.0 y el formato GGUF permiten iterar sobre prompts y configuraciones sin coste de licencia ni infraestructura cloud.
- Clasificación y resumen de textos administrativos: con temperatura baja y contexto de 4096 tokens puede resumir correos, actas o documentación de procedimientos en español.
- Generación de borradores de respuestas en mesa de ayuda: integrado en un flujo donde un operador humano revisa la salida, el modelo redacta primeras respuestas a tickets con tono consistente.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en administraciones públicas o centros educativos con datos sensibles.
- Evaluación comparativa de cuantizaciones: el repositorio documenta metodología de medición (eval rate, memoria en uso, batería de 20 preguntas), útil como plantilla para validar otras cuantizaciones en hardware similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de rendimiento en hardware concreto:

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Velocidad (eval rate) | 13,04 tokens/s | 8,21 tokens/s |
| Memoria en uso (`ollama ps`, num_ctx 4096) | 3,2 GB | 5,0 GB |
| Bateria interna (Anexo B) | 20/20 | 20/20 |

Equipo de prueba: Intel Core i5-1135G7 a 2,40 GHz, 16 GB de RAM (15,8 GB utilizables), gráfica integrada Intel Iris Xe de 128 MB, Windows de 64 bits. Las velocidades son medianas de 3 mediciones sobre la pregunta 9 de la batería.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3,2 GB en uso con Q4_K_M y `num_ctx` 4096; el archivo pesa unos 2,5 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con 4 GB o más de VRAM puede alojar la cuantización completa; tarjetas como RTX 3050, RTX 4060, RTX 4090, A100 o H100 son sobradas para este modelo, aunque no se aportan cifras de throughput en ellas.
- Viabilidad en GPU de consumo: sí, en cualquier GPU consumer con al menos 4 GB de VRAM; también funciona en CPU pura, como demuestran las pruebas del autor con gráfica integrada.
- Opciones de despliegue: Ollama (documentado), llama.cpp (formato GGUF compatible), y potencialmente otros runners GGUF; vLLM y TGI no están documentados para esta cuantización.
- Latencia y throughput: 13,04 tokens/s en Q4_K_M sobre i5-1135G7 con Iris Xe; 8,21 tokens/s en Q8_0 en el mismo equipo. No hay datos para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Q4_K_M-GGUF (esta ficha) | 4,02 B | no disponible (ejemplo con 4096) | GGUF Q4_K_M | Apache 2.0 | Hugging Face, Ollama |
| Qwen/Qwen3-4B (base) | 4,02 B | no disponible en esta informacion | safetensors | Apache 2.0 | Hugging Face |
| Qwen3-4B Q8_0 (misma familia) | 4,02 B | misma que el base | GGUF Q8_0 | Apache 2.0 | Referenciado por el autor |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta cuantización frente a alternativas de otros fabricantes (Llama 3.2 3B, Phi-3.5-mini, Gemma 2 2B, etc.) en la información proporcionada. La comparación disponible se limita a la propia familia Qwen3-4B y a la diferencia entre cuantizaciones Q4_K_M y Q8_0.

## Limitaciones y advertencias

- El modelo tiende a iniciar el razonamiento en inglés antes de responder en español, incluso con `/no_think` y system prompt en español, según documenta el autor. Esto puede producir respuestas con estructura o vocabulario inconsistentes.
- La ventana de contexto efectiva no está documentada; la configuración de ejemplo limita a 4096 tokens, lo que restringe conversaciones largas o documentos extensos.
- Riesgo de alucinación inherente a un modelo de 4B parámetros; el system prompt de ejemplo incluye la instrucción de admitir cuando no se sabe algo, lo que sugiere que el autor lo considera necesario.
- Solo se declara español como idioma en la model card; el rendimiento en otros idiomas no está verificado.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original; aunque la batería interna da 20/20 en ambas cuantizaciones, las preguntas 5, 8 y 10 muestran diferencias de detalle.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-4B por si añaden condiciones adicionales.
- El repositorio tiene un número muy bajo de descargas (289) y ningún "like", por lo que no cuenta con validación comunitaria amplia.
- No hay información sobre sesgos específicos, filtros de seguridad ni evaluaciones de robustez.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/RafaAlu/Qwen3-4B-Q4_K_M-GGUF
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
