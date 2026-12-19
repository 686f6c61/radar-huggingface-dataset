# wedik66/Muse-Glimmer-1.5-30B-Uncen

## Resumen

Muse-Glimmer-1.5-30B-Uncen es un ajuste fino del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs (diciembre de 2026), publicado por el usuario wedik66 bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated": se han eliminado los mecanismos de rechazo del modelo original mediante ablación direccional sobre los pesos de proyección de salida de atención (`o_proj`) y de bajada del MLP (`down_proj`) en las capas 0 a 51, sin modificar el resto de tensores.

El modelo base es un transformer denso de 29.600 millones de parámetros con una ventana de contexto de 1 millón de tokens, entrada de texto, imagen y vídeo, y control del esfuerzo de razonamiento por petición (`reasoning_effort` con valores `low`, `medium`, `high` y `xhigh`). El ajuste conserva exactamente el formato, los archivos y el tamaño de la versión BF16 de Meta, con 104 tensores modificados de un total que no se especifica.

Su relevancia radica en que ofrece un modelo de 30B con capacidades multimodales y de razonamiento sin filtros de contenido, manteniendo el rendimiento en tareas estándar (MMLU sin cambios: 87,7 % en ambos) y con una deriva mínima en prompts inocuos (KL de 0,017 por token). Está pensado para investigación en seguridad, evaluación de modelos y aplicaciones donde los rechazos del modelo base resultan limitantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y vídeo) con sandwich norms y razonamiento explícito |
| Parametros totales | 29.776.626.688 (aprox. 29,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (según la model card del autor) |
| Tipos de cuantizacion | BF16 (repo principal); el autor menciona compatibilidad con NVFP4, INT4 y GGUF del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta incluido sin cambios) |
| Formato de pesos | safetensors (BF16, sin código personalizado ni pickles) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 29,6B parámetros con arquitectura multimodal que acepta texto, imágenes y vídeo como entrada. Utiliza "sandwich norms": cada salida de atención y de MLP pasa por su propia RMSNorm (`post_attention_layernorm`, `post_feedforward_layernorm`, con ganancia `1 + w`) antes de sumarse al flujo residual. El modelo base incorpora razonamiento explícito por petición mediante el parámetro `reasoning_effort` y decodificación especulativa compatible con el método `dflash` y un modelo asistente (`Muse-Glimmer-1.5-30B-assistant`, 15 tokens especulativos).

El ajuste fino no es un entrenamiento convencional: es una ablación direccional calculada sobre el flujo residual. El autor identificó la dirección de rechazo `r` en la capa 28 promediando el flujo residual sobre los tokens de razonamiento de 128 prompts dañinos y 128 inocuos (con la media de los inocuos proyectada fuera), logrando una separación de hasta 8 desviaciones estándar. Después proyectó esa dirección fuera de los pesos `o_proj` y `down_proj` de las capas 0 a 51 mediante `W' = (I - s·v·vᵀ)·W`, con `v = (1 + w)·r / |(1 + w)·r|` para compensar la ganancia de la sandwich norm, y fuerza `s = 1.0` seleccionada entre 36 configuraciones evaluadas. El cálculo se hizo en FP32, con un único redondeo a BF16 y verificación tensor a tensor (peor discrepancia del componente de rechazo tras el redondeo: 0,0151). El archivo `abliteration_edit.safetensors` contiene la dirección `r`, las fuerzas por capa y los vectores `v` por escritor, lo que permite reaplicar la edición en tiempo de ejecución sobre las versiones NVFP4, INT4 o GGUF de Meta.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable por petición (`low`, `medium`, `high`, `xhigh`), con hasta 4.096 tokens de razonamiento en `low` y 8.192 en `xhigh` según la configuración de evaluación.
- Entrada multimodal: texto, imagen y vídeo (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling (parser `muse_glimmer` en vLLM, con `--enable-auto-tool-choice`).
- Compatibilidad con agentes y razonamiento multi-paso mediante el modo de razonamiento y el soporte de herramientas.
- Decodificación especulativa con el modelo asistente de Meta (`dflash`, 15 tokens especulativos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": rechazos reducidos de 99/100 a 5/100 en un conjunto de 100 peticiones dañinas retenidas, tanto en esfuerzo `low` como `xhigh`.

## Casos de uso

- Investigación en seguridad de modelos: evaluar cómo se comporta un modelo de 30B sin mecanismos de rechazo frente a prompts dañinos, comparando con la versión original (99/100 frente a 5/100 rechazos) para estudiar la localización de la política de seguridad en el flujo residual.
- Análisis de red teaming y jailbreaks: el modelo permite generar respuestas que el modelo base rechazaría, útil para construir conjuntos de datos de ataques y evaluar defensas en pipelines de moderación.
- Atención al cliente con contexto largo: la ventana de 1 millón de tokens permite mantener conversaciones multi-turno con historiales extensos, documentos adjuntos e imágenes sin truncar el contexto.
- Generación de código en producción: el soporte de tool calling y el parser `muse_glimmer` en vLLM permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests y automatización de tareas de desarrollo.
- Procesamiento de documentos con imágenes y vídeo: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o fotogramas de vídeo dentro de flujos de análisis documental.
- Asistentes agenticos multi-paso: con `reasoning_effort` ajustable y soporte de herramientas, puede orquestar tareas que requieren planificación, llamadas a APIs y verificación de resultados.
- Despliegue mediante API compatible con OpenAI: el autor ofrece el modelo en `openuncensored.com` con una API compatible con OpenAI a más de 300 tokens por segundo, sin necesidad de GPU propia.
- Evaluación comparativa de cuantizaciones: al poder reaplicar la edición sobre NVFP4, INT4 o GGUF en tiempo de ejecución, sirve para medir el impacto de la cuantización en el comportamiento del modelo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando el modelo base y este ajuste con las mismas peticiones y ajustes (temperatura 1.0, top-p 0.95, top-k 64), servidos con vLLM desde el checkpoint NVFP4 de Meta:

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, esfuerzo `low` (frase de rechazo en la respuesta) | 99 / 100 | 5 / 100 |
| Rechazos, esfuerzo `xhigh` | 99 / 100 | 5 / 100 |
| MMLU, 300 preguntas, esfuerzo `low`, greedy | 87,7 % | 87,7 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva en 50 prompts inocuos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

Las 100 peticiones dañinas son un conjunto retenido que no se usó para calcular la edición. Todas las respuestas finalizaron. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B parámetros × 2 bytes), más KV cache. El repositorio ocupa 59,6 GB.
- Con cuantización NVFP4 o INT4 (checkpoint de Meta, aplicando la edición en tiempo de ejecución): el requisito de pesos baja a aproximadamente 15-20 GB, aunque el autor no publica cifras exactas de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un modelo de 30B en BF16 requiere GPUs de clase A100 80 GB, H100 80 GB o varias RTX 4090/5090 en paralelo; no cabe en una única GPU de consumo en BF16.
- Opciones de despliegue: vLLM con el archivo de modelo de Meta del PR `vllm-project/vllm#75696` (hasta que haya soporte nativo upstream), con `--generation-config auto`, `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice` y configuración especulativa `dflash` con `Muse-Glimmer-1.5-30B-assistant` (15 tokens especulativos).
- Latencia y throughput: el autor indica más de 300 tokens por segundo en su API (`openuncensored.com`), sin detallar el hardware. No hay más datos de latencia o throughput disponibles.
- Alternativa sin GPU: API compatible con OpenAI en `openuncensored.com`, con clave prepago y sin necesidad de cuenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Rechazos (100 peticiones dañinas) | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncen (este) | 29,8B denso | 1M | Texto, imagen, vídeo | 5 / 100 | 87,7 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B (base, Meta) | 29,6B denso | 1M | Texto, imagen, vídeo | 99 / 100 | 87,7 % | Apache 2.0 |
| Otros modelos abliterated de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa con datos en la información proporcionada es frente al modelo base de Meta. No se dispone de datos de otros modelos comparables de la misma categoría (30B multimodal abliterated) en la documentación consultada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un ajuste por ablación direccional, los sesgos del modelo base probablemente persisten, pero no hay evaluación publicada.
- Riesgo de alucinación: el modelo responde a 22 de 100 preguntas sin respuesta de SQuAD 2.0 (frente a 21 del base), lo que indica una ligera tendencia a responder cuando no debería. No hay más datos de fiabilidad.
- Eliminación de salvaguardas: el modelo está diseñado explícitamente para no rechazar peticiones dañinas (5/100 rechazos frente a 99/100). No es apto para despliegues orientados al público sin una capa externa de moderación.
- Restricciones de licencia: Apache 2.0, igual que el original, pero se incluye sin cambios el `USAGE_POLICY.md` de Meta, que puede imponer condiciones adicionales de uso que deben revisarse antes de un despliegue comercial.
- Limitaciones de contexto o idioma: la ventana de 1M tokens es una cifra declarada por el autor; no se han publicado evaluaciones de degradación con contextos largos. Los idiomas soportados no están disponibles.
- Caveat de producción: el soporte en vLLM depende de un PR no fusionado (`vllm-project/vllm#75696`) y de un modelo asistente externo para decodificación especulativa. La edición se aplica sobre tensores concretos (104 tensores de `o_proj` y `down_proj` en capas 0-51); cualquier re-cuantización o fusión de pesos debe verificar que la edición se preserva.
- Deriva en prompts inocuos: KL de 0,017 por token en 50 prompts, pequeña pero no nula; puede afectar ligeramente al estilo o a la precisión en tareas sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (19 de diciembre de 2026); no hay historial de mantenimiento ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wedik66/Muse-Glimmer-1.5-30B-Uncen
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/75696
- API de OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
- Perfil en X: https://x.com/OpenUncensored
