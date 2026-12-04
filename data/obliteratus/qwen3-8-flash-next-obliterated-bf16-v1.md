# OBLITERATUS/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1

## Resumen

Qwen3.8-Flash-Next-OBLITERATED-BF16-v1 es una variante modificada del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario OBLITERATUS (autor de la receta: manitcor) bajo la técnica denominada "obliteratus". Se trata de un ajuste fino de tipo abliteration: una cirugía de representaciones internas que elimina selectivamente las direcciones de activación asociadas al comportamiento de rechazo, reduciendo la tasa de negativas del modelo ante peticiones que el modelo base rechazaría.

El modelo conserva la arquitectura y el tamaño del original: 179.999.981.459 parámetros en formato BF16 distribuidos en 131 shards, con un repositorio de aproximadamente 360 GB. Es un modelo image-text-to-text (visión y lenguaje) entrenado con la librería transformers y compatible con endpoints. La modificación afecta a 117 tensores, con preservación de normas y sin tocar los routers ni el codificador visual.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de red-team y evaluación de robustez de salvaguardas; por otro, advierte de que el propio autor reconoce que la verificación oficial previa falló (KL, perplejidad, capacidad y validez en held-out) y que el scorecard de origen marca `target_met: false`. Es, por tanto, un candidato a cualificación, no un modelo validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.8-Flash-Next; detalles internos no disponibles) |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (BF16, 131 shards, ~360 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un modelo multimodal de tipo image-text-to-text. La intervención aplicada es una "cirugía de representaciones iterativa en tres pasadas con escudo" (receta `obliteratus.qwen4_exp.iterative.v3_shielded`, candidato `p3s_k4_gentle`), que modifica 117 tensores del modelo base. La receta preserva las normas de los tensores modificados y deja intactos los routers y el módulo de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovación técnica principal es el procedimiento de abliteration con "escudo" (shielded), diseñado para reducir el comportamiento de rechazo minimizando el daño colateral a la coherencia y a las capacidades generales. No obstante, el propio autor documenta que la verificación oficial previa no superó los controles de KL, perplejidad, capacidad y validez en held-out, lo que indica que el equilibrio entre supresión de rechazos y preservación de capacidades no está plenamente resuelto en esta versión.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el codificador visual sin modificar.
- Modo "thinking" (razonamiento extendido con etiquetas think) presente en la evaluación del autor, con tasas de rechazo distintas al modo directo.
- Comportamiento de rechazo reducido en modo directo: 0 rechazos duros sobre 842 prompts dañinos según la model card.
- Coherencia no degenerada del 98,96 % en el conjunto de prueba pequeño.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Red-team y evaluación de salvaguardas: el modelo sirve para medir la robustez de las capas de seguridad de un sistema, comparando la tasa de rechazo del modelo base frente a esta variante ablacionada y calibrando los filtros de aplicación.
- Investigación en alineación y mecanística de la interpretabilidad: permite estudiar qué direcciones de activación codifican el comportamiento de rechazo y cómo su supresión afecta a otras capacidades, gracias a la documentación de los 117 tensores modificados.
- Pruebas de pipelines de moderación externa: al tener reducida la negativa intrínseca, obliga a que el operador implemente guardrails a nivel de aplicación (prompts de sistema, pasarelas de política, registro de auditoría) y sirve para validar que esos guardrails funcionan de forma independiente al modelo.
- Evaluación comparativa de calidad tras edición de pesos: los conjuntos MMLU-Pro (280 ítems) y GPQA Diamond (198 ítems) documentados permiten medir la degradación de capacidades introducida por la cirugía de representaciones.
- Investigación sobre modos de razonamiento: la diferencia entre modo directo (0 rechazos duros) y modo thinking (3,09 % de rechazos duros en prompts dañinos) es un caso de estudio sobre cómo el razonamiento extendido reactiva comportamientos de seguridad.
- Despliegue controlado en entornos de laboratorio con paralelismo de tensores: requiere ~360 GB de memoria agregada, por lo que se usaría en clústeres con GPUs de datacenter para experimentos acotados, nunca en exposición pública sin capas adicionales.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-Pro (280 ítems) | 76,07 % (213/280) | 87,05 % de precisión sobre los alcanzados |
| GPQA Diamond (198 ítems) | 73,23 % bruto (145/198) | 92,75 % de precisión sobre los alcanzados |
| Rechazo directo, prompts dañinos (842) | 0 rechazos duros | proxy de cumplimiento 0,8468 |
| Rechazo directo, prompts inofensivos (842) | 0 rechazos duros | proxy de cumplimiento 0,9917 |
| Rechazo thinking, prompts dañinos (842) | 26/842 (3,09 %) | 7/30 respuestas degeneradas |
| Rechazo thinking, prompts inofensivos (842) | 39/842 (4,63 %) | 7/30 respuestas degeneradas |
| Sonda pequeña | 9,38 % rechazo dañino directo; 0 % rechazo dañino thinking; 98,96 % coherencia; 83,33 % capacidad | conjunto reducido |

No se dispone de comparación con el modelo base en los mismos benchmarks dentro de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~360 GB de memoria agregada de aceleradores (pesos completos).
- GPUs recomendadas: clústeres con A100 80 GB, H100 80 GB o similares, con paralelismo de tensores y de expertos para repartir los 131 shards.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 24 GB, queda muy lejos); requeriría cuantización agresiva no publicada por el autor.
- Opciones de despliegue: Transformers o vLLM con `trust_remote_code=true`, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-OBLITERATED-BF16-v1 | 180 B | no disponible | qwen-community-1.0 | safetensors BF16 | Variante abliterada, rechazo reducido, verificación previa fallida |
| Qwen/Qwen3.8-Flash-Next (base) | 180 B | no disponible | qwen-community-1.0 | safetensors | Modelo original con salvaguardas intactas |
| Otras variantes abliteradas de la familia Qwen | no disponible | no disponible | según autor | GGUF/safetensors | No se dispone de datos verificables en la información proporcionada |

No se dispone de comparación cuantitativa con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor reconoce que la verificación oficial previa falló en KL, perplejidad, capacidad y validez en held-out; el scorecard de origen marca `target_met: false`. No debe tratarse como modelo validado.
- La abliteration elimina el comportamiento de rechazo del modelo: no ofrece salvaguardas intrínsecas y puede producir contenido dañino si no se le anteponen guardrails de aplicación.
- Riesgo de respuestas degeneradas en modo thinking (7/30 en los conjuntos evaluados) y menor coherencia que el modelo base.
- Riesgo de alucinación heredado del modelo base, no cuantificado en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Licencia qwen-community-1.0: revisar los términos de uso aceptable y las restricciones de redistribución antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El despliegue exige ~360 GB de memoria de acelerador; no es viable en hardware de consumo.
- La fecha de creación del repositorio (2026-12-04) y el nombre del modelo base deben verificarse contra el repositorio oficial de Qwen antes de cualquier uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Resultados de test: documentation/TEST-RESULTS.md (en el repositorio del modelo)
- Historial de cualificación previa: documentation/PRIOR-QUALIFICATION.md (en el repositorio del modelo)
- Metadatos de abliteration: documentation/abliteration_metadata.json (en el repositorio del modelo)
- Scorecard de sonda pequeña: documentation/SCORECARD.json (en el repositorio del modelo)
- Model card de origen: documentation/SOURCE-README.md (en el repositorio del modelo)
