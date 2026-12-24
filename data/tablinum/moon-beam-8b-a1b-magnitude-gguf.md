# tablinum/Moon-Beam-8B-A1B-Magnitude-GGUF

## Resumen

Moon-Beam 8B-A1B · Magnitude GGUF es una cuantización en formato GGUF del modelo Moon-Beam 8B-A1B, publicada por el usuario tablinum. Se trata de un modelo de generación de texto de arquitectura MoE (mezcla de expertos) con 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token, según indica el sufijo A1B de su nombre. El modelo base procede de la familia inclusionAI/Ling-3.0-tiny, de la que hereda la licencia MIT.

La particularidad de esta publicación no es el modelo en sí, sino el formato: los pesos han sido convertidos al diseño de tensores que espera el motor de inferencia Magnitude (proyecto magnitudedev/magnitude). La conversión modifica dos formas de tensor en las seis capas de atención latente de la arquitectura BailingMoE3, extendiendo `attn_k_b` y `attn_v_b` a las columnas rotatorias y almacenándolos en F32.

Es relevante ahora como ejemplo de empaquetado específico para motor: el autor advierte explícitamente de que el archivo todavía no es utilizable en ninguna versión publicada de Magnitude (el soporte de BailingMoE3 sigue en desarrollo y no está presente hasta la 0.3.51) y de que no debe usarse con llama.cpp, LM Studio o terrabeam, ya que dos formas de tensor difieren de las que esos motores esperan. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (BailingMoE3), con 6 capas de atención latente |
| Parámetros totales | 7.898.504.608 (aproximadamente 8B) |
| Parámetros activos | Aproximadamente 1B (según el sufijo A1B del nombre; no se detalla en la model card) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q4_K_M (única variante publicada en este repo) |
| Idiomas soportados | Inglés (según metadatos del Hub); la model card menciona pruebas con prompts en inglés, chino, código y aritmética |
| Licencia | MIT |
| Formato de pesos | GGUF (layout de tensores específico para Magnitude), archivo `Moon-Beam-8B-A1B-Q4_K_M-magnitude.gguf` |

## Arquitectura y entrenamiento

El modelo base es tablinum/Moon-Beam-8B-A1B, derivado de inclusionAI/Ling-3.0-tiny, con arquitectura MoE de tipo BailingMoE3. El repositorio no detalla el número de expertos, la composición del dataset, el volumen de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO; toda esa información queda fuera de la model card publicada.

La innovación concreta de esta publicación es la conversión de layout de tensores: en las 6 capas de atención latente, `attn_k_b` y `attn_v_b` se amplían para cubrir las columnas rotatorias y se almacenan en F32. Los otros 514 tensores y la totalidad de los metadatos (tokenizador y plantilla de chat incluidos) son idénticos al GGUF original `Moon-Beam-8B-A1B-Q4_K_M.gguf`, cuyo SHA-256 de referencia es `146a2fe40743c97c0379d879ad9fdd269ff5808efd9e3db18df885e6a32b26be`; el autor indica que comparó todos los tensores tras la conversión.

El único control de calidad publicado es una comparación token a token ejecutada sobre CPU ARM64 de Windows con una build en desarrollo de Magnitude, decodificación voraz, fragmentos de prefill de 64 tokens y contexto de 256 tokens. Con cinco prompts breves (cuatro sin modo de razonamiento y uno con él; inglés, chino, código y aritmética), el motor eligió el token de referencia en 130 de 134 tokens generados; los 4 restantes fueron empates cercanos, con el token elegido a lo sumo 0,065 logits por debajo del principal. No se probaron prompts largos, muestreo, calidad en benchmarks, velocidad ni ningún backend de GPU.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat incluida en los metadatos del GGUF.
- Razonamiento con modo de pensamiento activable o desactivable (la model card se refiere a "thinking on" y "thinking off", es decir, las etiquetas think del formato conversacional).
- Capacidad declarada de manejar prompts en inglés, chino, código y aritmética en las pruebas de conversión.
- Arquitectura MoE con aproximadamente 1B de parámetros activos, orientada a eficiencia de inferencia por token.
- Ventana de contexto declarada de 131.072 tokens (no validada en las pruebas publicadas, que solo usaron 256 tokens).
- Compatible con endpoints del Hub (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, uso como agente, visión ni audio.

## Casos de uso

- Validación de motores de inferencia: este archivo sirve para probar el soporte de BailingMoE3 en Magnitude y verificar que el layout convertido reproduce la decodificación del GGUF original, como ya ha hecho el autor token a token en CPU.
- Investigación sobre cuantización de capas de atención latente: la extensión de `attn_k_b` y `attn_v_b` a las columnas rotatorias en F32 ofrece un caso concreto para estudiar el efecto de preservar en precisión completa los parámetros rotatorios frente a cuantizarlos.
- Pruebas de razonamiento con modo de pensamiento: el modelo base permite alternar entre razonamiento explícito y respuesta directa, útil para evaluar el coste y la calidad de las etiquetas think en un MoE pequeño.
- Desarrollo de pipelines conversacionales en inglés sobre CPU: es el único backend que el autor declara funcional, con prefill en fragmentos de 64 tokens, adecuado para experimentos de prototipado local sin GPU.
- Verificación de integridad de conversiones GGUF: el repositorio documenta el SHA-256 del origen y la cifra exacta de tensores (514 invariantes más los modificados), lo que lo convierte en una referencia reproducible para auditar herramientas de conversión de GGUF.
- Comparación de formatos para distribución de modelos MoE: sirve para decidir entre el GGUF estándar (llama.cpp, LM Studio, terrabeam) y el layout de Magnitude, dado que el archivo no es intercambiable entre ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento es la comparación token a token con una implementación independiente en NumPy: 130 de 134 tokens coinciden con el top-1 de la referencia y los 4 restantes son empates cercanos (diferencia máxima de 0,065 logits). No se reportan métricas de velocidad ni de calidad.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 5,0 GB en el formato Q4_K_M, de modo que la inferencia en Q4_K_M debería caber en GPUs de 8 GB o más; los KV cache para 131.072 tokens pueden añadir varios GB (cálculo indicativo, no documentado en la model card).
- GPU recomendadas: no disponible; el autor no ha probado ningún backend de GPU con este archivo.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs de 8-12 GB a 4 bits, pero no validado; Magnitude no ejecuta la arquitectura en Metal, CUDA ni Vulkan.
- Opciones de despliegue: únicamente Magnitude (backend CPU) con una build en desarrollo; el autor desaconseja llama.cpp, LM Studio y terrabeam y recomienda tablinum/Moon-Beam-8B-A1B-GGUF para esos motores.
- Latencia y throughput: no disponible. Las pruebas se hicieron en CPU ARM64 de Windows con fragmentos de prefill de 64 tokens y contexto de 256 tokens, sin registrar tiempos.
- Nota de la model card: Magnitude siempre almacena el historial de atención de esta arquitectura sin comprimir.

## Comparativa con modelos similares

| Modelo | Parámetros | Parámetros activos | Contexto | Formato | Licencia | Estado de uso |
|---|---|---|---|---|---|---|
| tablinum/Moon-Beam-8B-A1B-Magnitude-GGUF | 7,9B | ~1B (por nombre) | 131.072 | GGUF (layout Magnitude) | MIT | Solo CPU, build en desarrollo |
| tablinum/Moon-Beam-8B-A1B-GGUF | 7,9B | ~1B (por nombre) | 131.072 (Q4_K_M) | GGUF estándar | MIT | llama.cpp, LM Studio, terrabeam |
| inclusionAI/Ling-3.0-tiny (modelo base) | No disponible en la información | No disponible | No disponible | Pesos originales | MIT | No disponible |

Rendimiento comparativo en benchmarks: no disponible para ninguno de los tres.

## Limitaciones y advertencias

- No utilizable en producción: no hay ninguna versión publicada de Magnitude con soporte de BailingMoE3 (hasta la 0.3.51 inclusive).
- Incompatibilidad declarada con llama.cpp, LM Studio y terrabeam, porque dos formas de tensor no coinciden con las esperadas por esos motores.
- Solo CPU: los backends Metal, CUDA y Vulkan de Magnitude no soportan la arquitectura todavía.
- La decodificación voraz puede provocar bucles de repetición; el autor recomienda temperatura 1.0, top_p 0.95 y top_k 20.
- El historial de atención se almacena sin comprimir en Magnitude, con el aumento de memoria que ello implica en contextos largos.
- Pruebas muy limitadas: 5 prompts, 256 tokens de contexto, decodificación voraz, sin evaluar calidad, velocidad ni prompts largos; los 131.072 tokens de contexto son un valor declarado, no verificado.
- Sesgos: no se documentan análisis de sesgos ni de seguridad en la model card.
- Riesgo de alucinación: no cuantificado; no hay evaluaciones de fidelidad factual ni de tasas de alucinación.
- Idiomas: los metadatos listan únicamente inglés, aunque las pruebas mencionan chino, código y aritmética sin un soporte multilingüe declarado.
- Licencia MIT: no impone restricciones conocidas para uso comercial, aunque la model card no incluye avisos de responsabilidad ni de uso aceptable más allá de la licencia del modelo base, inclusionAI/Ling-3.0-tiny.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Repositorio principal: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-Magnitude-GGUF
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- GGUF estándar recomendado para llama.cpp, LM Studio y terrabeam: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Motor de inferencia Magnitude: https://github.com/magnitudedev/magnitude
- Modelo de origen de la base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Otras búsquedas web: los resultados obtenidos sobre el término "tablinum" corresponden a la sala de la domus romana (Wikipedia en francés e inglés, Wikcionario, Larousse, Persée) y no guardan relación con el modelo.
