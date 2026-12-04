# Quat3rnion/Qwen4-35B-A3B-HGN-abliterated

## Resumen

Qwen4-35B-A3B-HGN-abliterated es una conversión cuantizada en formato `.hgn` del modelo abliterado Quat3rnion/Qwen4-35B-A3B-BF16-abliterated, que a su vez deriva de Qwen/Qwen4-35B-A3B. El autor, Quat3rnion, la publica como un trabajo en curso: en el momento de redactar esta ficha no hay ningún checkpoint subido y los formatos de capa del contenedor HGN aún no están decididos. El modelo hereda la arquitectura MoE del Qwen4-35B-A3B (35 000 millones de parámetros totales con aproximadamente 3000 millones activos por token, según la nomenclatura A3B), pero el artefacto distribuido no es un modelo autónomo utilizable, sino un contenedor previsto para el runtime Halogen.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de publicación anticipada: la model card describe un artefacto que todavía no existe y que, por diseño, solo funcionará en un runtime específico. Por otro, el destino declarado es AMD Strix Halo (gfx1151), lo que sitúa el proyecto en el nicho de inferencia local sobre APU con memoria unificada, un segmento en crecimiento pero con ecosistema de software todavía fragmentado.

El checkpoint, cuando se publique, no cargará en transformers, vLLM, llama.cpp, Ollama ni LM Studio. Para pesos BF16 en SafeTensors, el autor remite al modelo padre. La licencia declarada es Apache 2.0, aunque el autor califica los pesos como material de investigación no cualificado para producción y advierte de que se trata de un derivado no oficial no avalado por Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) derivada de Qwen4-35B-A3B; capas transformer no detalladas |
| Parámetros totales | 35 000 millones (según nomenclatura 35B) |
| Parámetros activos | aproximadamente 3000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | formato propietario `.hgn` con formatos de capa por tensor aún sin decidir; no compatible con GGUF, AWQ, GPTQ ni bitsandbytes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hgn` (Halogen); el padre está en SafeTensors BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35 000 millones de parámetros totales y unos 3000 millones activos por token, según la convención de nombres del repositorio Qwen. La model card de esta conversión no aporta detalles sobre el número de expertos, la estrategia de enrutamiento, la longitud de contexto original ni la composición del dataset de entrenamiento. Tampoco documenta si el modelo original empleó RLHF, DPO u otra fase de alineamiento; el autor solo indica que es un derivado abliterado, es decir, con las direcciones de rechazo suprimidas mediante intervención sobre los pesos.

La innovación técnica de esta publicación no está en el entrenamiento, sino en el formato de empaquetado: el contenedor `.hgn` de Halogen, orientado a la APU AMD Strix Halo (gfx1151). La model card indica que los formatos de capa por grupo de tensores están por decidir y que se publicará una tabla de calidad frente al padre BF16 con perplejidad, tasa de rechazo en un conjunto reservado y tasa de sobrerrechazo en peticiones benignas. Ninguno de esos datos está disponible todavía.

## Capacidades

- Generación de texto: capacidad heredada del modelo base Qwen4-35B-A3B, sin verificación independiente en este artefacto.
- Razonamiento y matemáticas: presumiblemente presente en el modelo base, no documentado en esta conversión.
- Generación de código: presumiblemente presente en el modelo base, no documentado en esta conversión.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas está vacío en el repositorio.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Comportamiento abliterado: supresión de rechazos mediante intervención en pesos, sin métricas publicadas de sobrerrechazo benigno.

## Casos de uso

- Evaluación de runtimes alternativos en hardware AMD: el artefacto está pensado para ejecutarse exclusivamente con Halogen sobre Strix Halo (gfx1151), por lo que su caso de uso realista hoy es probar la madurez de ese stack frente a ROCm estándar y medir latencia y throughput en memoria unificada.
- Investigación sobre abliteración: comparar la tasa de rechazo y el sobrerrechazo benigno del derivado frente al modelo base, una vez el autor publique la tabla de calidad prometida.
- Desarrollo de pipelines de cuantización propietarios: sirve como referencia para quienes diseñan contenedores de pesos optimizados por hardware, aunque los formatos de capa aún no estén decididos.
- Inferencia local en equipos con APU de memoria unificada: si el checkpoint llega a publicarse, el objetivo es ejecutar un MoE de 35 000 millones en una máquina de escritorio con Strix Halo, aprovechando que solo se activan unos 3000 millones de parámetros por token.
- Reproducción de experimentos de destilación de rechazos: útil para estudiar cómo se comporta un MoE abliterado en dominios sensibles, siempre con las cautelas éticas y legales correspondientes.
- Docencia sobre formatos de pesos y portabilidad: caso ilustrativo de las consecuencias de publicar un contenedor atado a un único runtime, frente a formatos abiertos como GGUF o SafeTensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor anuncia una tabla de calidad frente al padre BF16 con perplejidad, tasa de rechazo en un conjunto reservado y tasa de sobrerrechazo benigno, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de los formatos de capa que se decidan para el contenedor `.hgn`.
- GPU recomendadas: AMD Strix Halo con arquitectura gfx1151, único objetivo declarado del runtime Halogen.
- Compatibilidad con GPU de consumo: no confirmada; el autor no menciona soporte para RTX 4090, RTX 3090 ni equivalentes.
- Opciones de despliegue: exclusivamente Halogen. No carga en vLLM, llama.cpp, Ollama, LM Studio ni transformers.
- Latencia y throughput estimados: no disponibles.
- Alternativa práctica: para BF16 en SafeTensors, usar el modelo padre Quat3rnion/Qwen4-35B-A3B-BF16-abliterated con un stack convencional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HGN-abliterated | 35B totales, ~3B activos | no disponible | `.hgn` (solo Halogen) | Apache 2.0 | sin checkpoint publicado |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 35B totales, ~3B activos | no disponible | SafeTensors BF16 | Apache 2.0 | disponible |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | SafeTensors | Apache 2.0 | disponible |

La comparativa se limita a la familia de origen porque la información proporcionada no incluye datos de rendimiento que permitan contrastar con otros MoE de tamaño similar.

## Limitaciones y advertencias

- El checkpoint no está publicado: la model card lo declara explícitamente como trabajo en curso y sin pesos subidos.
- Portabilidad nula: el formato `.hgn` solo funciona con Halogen y sobre gfx1151; no hay plan de exportación a GGUF, SafeTensors ni otros formatos.
- Formatos de capa indefinidos: el autor aún no ha decidido la cuantización por grupo de tensores, por lo que se desconoce el tamaño final y la calidad resultante.
- Sin métricas de calidad: no hay perplejidad, tasas de rechazo ni evaluaciones de sobrerrechazo benigno publicadas.
- Riesgo de alucinación: no evaluado en este artefacto; se hereda el comportamiento del modelo base, sin datos específicos.
- Sesgos: no documentados; la abliteración puede alterar la calibración del modelo en dominios sensibles y aumentar respuestas inapropiadas.
- Idiomas: el campo de idiomas está vacío; no se puede confirmar cobertura multilingüe.
- Licencia: Apache 2.0 declarada, pero el autor califica los pesos como material de investigación no cualificado para producción; conviene verificar la cadena de licencias del modelo base antes de un uso comercial.
- Autoría del repositorio upstream no confirmada de forma independiente según la propia model card, que señala un único contribuyente bajo el espacio de nombres Qwen.
- Derivado no oficial: no está hecho ni avalado por Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-HGN-abliterated
- Modelo padre en BF16: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base citado: `c06f0c19d9411aba77f8d5948f69ae825c7161cb`
- Documentación de Halogen: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
