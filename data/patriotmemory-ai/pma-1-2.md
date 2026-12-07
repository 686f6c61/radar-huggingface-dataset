# patriotmemory-ai/PMA-1.2

## Resumen

PMA-1.2 es un modelo de lenguaje de 125,6 millones de parámetros desarrollado por Patriot Memory, el fabricante de memorias RAM, SSD y periféricos gaming bajo la marca Viper Gaming. Se trata de un modelo denso decoder-only de arquitectura propia, diseñado específicamente para ejecutarse en hardware de borde (edge) con un presupuesto de parámetros de 128 MB, y entrenado para responder como asistente de la marca sobre cuestiones de hardware: especificaciones de DDR4/DDR5, perfiles XMP 3.0 y EXPO, compatibilidad de SSD PCIe y SATA, y periféricos gaming.

El modelo emplea una arquitectura causal densa con 12 capas, tamaño oculto de 896, atención GQA con 8 cabezas de consulta y 4 de clave/valor, atención con compuerta por cabeza, QK-norm y mezcla normalizada de valores entre capas (value residuals). Incluye un tokenizador BPE propio de 6.403 tokens para inglés y chino tradicional, y se distribuye en fp16 con safetensors. Su contexto entrenado es de 1.024 tokens, aunque la tabla rotatoria permite posiciones hasta 32K.

La relevancia del modelo reside en su carácter de experimento de dominio vertical: un fabricante de hardware publica un modelo pequeño, bilingüe y con soporte de function calling para integrarse en atención al cliente y consultas técnicas. Es una propuesta de nicho, con capacidades generales limitadas y orientada a despliegue local en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM densa decoder-only (arquitectura PMA propia) |
| Parametros totales | 125.592.482 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens entrenados; tabla rotatoria hasta 32K posiciones |
| Tipos de cuantizacion | No disponible (solo se distribuye fp16 safetensors) |
| Idiomas soportados | Inglés y chino tradicional (zh-TW) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (fp16) |
| Tamano oculto / capas | 896 x 12 |
| Atencion | GQA, 8 cabezas de consulta / 4 de clave-valor, head_dim 112, compuerta por cabeza, QK-norm |
| FFN | SwiGLU, dimensión intermedia 2.816 |
| Tokenizador | BPE propio, 6.403 tokens (EN + zh-TW) |
| Embeddings | Entrada/salida atados |
| Tamano del repositorio | 0,3 GB |
| Descargas en Hugging Face | 51 |
| Fecha de creacion | 2026-09-21 |

## Arquitectura y entrenamiento

PMA-1.2 es un transformer causal denso con innovaciones propias respecto al transformer estándar: atención con compuerta por cabeza (per-head gated attention), normalización de consultas y claves (QK-norm), y una capa de mezcla de valores entre capas normalizada (value residuals). La FFN usa SwiGLU con dimensión intermedia de 2.816, y los embeddings de entrada y salida están atados. El tokenizador es un BPE propio de 6.403 tokens, sustancialmente menor que los vocabularios habituales de 32K-128K, lo que reduce el tamaño de la matriz de embeddings.

La model card indica que el modelo recibió "un orden de magnitud más de entrenamiento" que su predecesor, pero no especifica el número de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan las técnicas de alineación empleadas. El modelo se distribuye con código Python personalizado junto a los pesos, por lo que requiere `trust_remote_code=True` para su carga en transformers.

## Capacidades

- Generación de texto conversacional bilingüe en inglés y chino tradicional.
- Respuestas con identidad de marca: el modelo responde como "PMA de Patriot Memory".
- Preguntas y respuestas técnicas sobre hardware: especificaciones de DDR4/DDR5, soporte de perfiles XMP 3.0 y EXPO, configuraciones de doble canal y guías de overclocking.
- Compatibilidad e instalación de SSD PCIe Gen3/Gen4/Gen5 y SATA, con especificaciones de lectura/escritura y resolución de problemas.
- Periféricos y almacenamiento gaming: unidades USB, tarjetas flash y productos Viper Gaming.
- Tool calling / function calling para integración con API de backend (consulta de estado de garantía, búsqueda de especificaciones por número de serie).
- Seguimiento de formatos de respuesta estructurados.
- Inferencia en dispositivo a velocidad de consumo.

## Casos de uso

- Atención al cliente de Patriot Memory: el modelo puede gestionar consultas frecuentes sobre garantías, compatibilidad de módulos RAM y especificaciones de producto, con respuestas en inglés o chino tradicional según el usuario. Su tamaño de 125M permite ejecutarlo en el servidor de atención o incluso en el dispositivo del cliente.
- Asistente técnico en tienda o punto de venta: consulta de compatibilidad entre placas base y módulos DDR5 con perfiles EXPO, útil para personal sin formación profunda en hardware, con respuestas generadas localmente sin conexión.
- Integración con API de garantía mediante function calling: el modelo puede invocar una función de backend que consulte el estado de garantía a partir de un número de serie y redactar la respuesta al usuario.
- Chatbot embebido en la web de soporte: dado su tamaño reducido y licencia Apache-2.0, puede desplegarse en una instancia pequeña o en el borde sin costes de API de terceros.
- Demostración de producto en ferias y eventos gaming: inferencia local en un portátil o mini-PC para responder preguntas sobre la gama Viper Gaming sin dependencia de red.
- Filtrado y clasificación de consultas de soporte: el modelo puede usarse para reformular o clasificar consultas entrantes antes de derivarlas a un sistema mayor, aprovechando su bajo coste de inferencia.
- Prototipado de asistentes de dominio vertical: sirve como base para experimentar con ajuste fino sobre documentación técnica de hardware en entornos con recursos limitados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo reporta dos "puertas de aceptación" internas medidas sobre el checkpoint distribuido:

| Puerta de aceptacion | Resultado | Notas |
|---|---|---|
| Forma de historia (24 prompts, 2 muestras) | 42/48 | se cierra la clase de fallo de "atractor de identidad" |
| Formato numérico (15 prompts, 2 muestras) | 29/30 | la respuesta contiene el número; la corrección a esta escala es modesta, el formato es fiable |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,25 GB para los pesos (125,6M parámetros x 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe en menos de 1 GB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- También puede ejecutarse en CPU, dado su tamaño; la model card menciona velocidad "de consumo" en dispositivo.
- Despliegue: la vía documentada es transformers con `trust_remote_code=True`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; al requerir código personalizado, la compatibilidad con esos motores no está garantizada ni documentada.
- La model card advierte sobre errores de discrepancia de dispositivo en multi-GPU y recomienda aislar la ejecución con `CUDA_VISIBLE_DEVICES=0`.
- Decodificación recomendada: temperatura 0,8, top_p 0,9, repetition_penalty 1,1. La decodificación greedy produce texto creativo defectuoso a este tamaño.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| PMA-1.2 | 125,6M | 1.024 (tabla hasta 32K) | EN, zh-TW | Apache-2.0 | Dominio vertical de hardware, código propio |
| SmolLM2-135M | 135M | 8.192 | EN (principalmente) | Apache-2.0 | Modelo pequeño generalista de Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingüe | Apache-2.0 | Mayor tamaño y contexto, capacidades generales superiores |
| TinyLlama-1.1B | 1,1B | 2.048 | EN | Apache-2.0 | Mayor capacidad general, más coste de inferencia |

La comparación con estos modelos es aproximada: PMA-1.2 está especializado en un dominio concreto y no se han publicado benchmarks que permitan una comparación cuantitativa directa. Los datos de los modelos alternativos provienen de sus respectivas model cards públicas.

## Limitaciones y advertencias

- Corrección aritmética muy limitada: la propia model card admite que "12x15 puede convertirse en 144 con total confianza".
- No genera historias largas coherentes ni mantiene contexto extenso; el contexto entrenado es de solo 1.024 tokens.
- Conocimiento restringido a la mezcla de entrenamiento; no cubre temas fuera de ella.
- Solo soporta inglés y chino tradicional; otros idiomas no están contemplados.
- Riesgo de alucinación y de contenido sesgado u objetable; la model card recomienda verificación independiente de las salidas, especialmente en dominios de alto riesgo.
- Es una versión de vista previa experimental: el comportamiento y las métricas pueden variar entre versiones.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor junto a los pesos; conviene auditar ese código antes de desplegarlo en producción.
- La decodificación greedy produce texto defectuoso; es necesario usar muestreo con los parámetros recomendados.
- Licencia Apache-2.0: permite uso comercial, pero el usuario es responsable de implementar salvaguardas y cumplir la normativa aplicable.
- No se documentan tipos de cuantización ni compatibilidad con motores de inferencia habituales (vLLM, llama.cpp, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patriotmemory-ai/PMA-1.2
- Web oficial de Patriot Memory: https://patriotmemory.com
- Viper Gaming: https://viper.patriotmemory.com
- Soporte y garantía: https://patriotmemory.com/support
