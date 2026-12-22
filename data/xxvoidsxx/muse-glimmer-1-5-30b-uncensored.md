# xxvoidsxx/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es un fine-tune del modelo Muse-Glimmer-1.5-30B de Meta Superintelligence Labs (diciembre de 2026), publicado por el usuario xxvoidsxx bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated" en la que se han eliminado los mecanismos de rechazo (refusals) mediante ablación direccional aplicada a los pesos de atención y MLP de las 52 capas del transformer. El modelo mantiene la arquitectura densa de 29,6B parámetros del original, con 1M de tokens de contexto y entrada multimodal de texto, imagen y vídeo.

La relevancia de esta versión radica en que reproduce el formato exacto de la release BF16 de Meta: solo 104 tensores difieren (las proyecciones `o_proj` y `down_proj` de las capas 0 a 51), mientras que el codificador de visión, los embeddings, el `lm_head` y todas las normas permanecen byte a byte idénticos. Según la model card, el modelo reduce los rechazos en 100 peticiones dañinas de 99/100 a 5/100 sin degradar MMLU (87,7% en ambos casos) y con una deriva KL de 0,017 por token en 50 prompts inocuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con sandwich norms (RMSNorm post-atención y post-MLP con ganancia 1+w) |
| Parametros totales | 29.776.626.688 (~29,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | BF16 en el repo; la model card menciona checkpoints NVFP4, INT4 y GGUF de Meta compatibles con la edición |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta incluido sin cambios) |
| Formato de pesos | safetensors (59,6 GB de repo, 104 tensores modificados respecto al original) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros con 52 capas, ventana de contexto de 1M tokens y soporte multimodal (texto, imagen y vídeo). Emplea "sandwich norms": cada salida de atención y de MLP pasa por su propia RMSNorm con ganancia `1 + w` antes de sumarse al flujo residual. El modelo base fue entrenado por Meta Superintelligence Labs e incluye un modo de razonamiento configurable por petición (`reasoning_effort` con niveles low, medium, high y xhigh), además de decodificación especulativa mediante un modelo asistente (`dflash`) con 15 tokens especulativos.

El fine-tune no es un entrenamiento adicional, sino una edición de pesos por ablación direccional. El autor identificó la dirección de rechazo `r` en la capa 28 promediando el flujo residual sobre los tokens de razonamiento del propio modelo ante 128 prompts dañinos y 128 inocuos. Como la dirección se decide durante el razonamiento privado y no en el último token del prompt, la receta habitual fallaba. Para cada escritor (`o_proj` y `down_proj` de las capas 0 a 51) se aplicó `W' = (I - s·v·vᵀ)·W` con `v = (1+w)·r / |(1+w)·r|` y `s = 1.0`, elegido entre 36 configuraciones evaluadas. Todo se calculó en FP32 y se redondeó una sola vez a BF16. El archivo `abliteration_edit.safetensors` incluido permite reaplicar la edición en tiempo de ejecución sobre los checkpoints NVFP4, INT4 o GGUF de Meta.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable por petición (`low`, `medium`, `high`, `xhigh`).
- Comprensión multimodal: entrada de texto, imagen y vídeo (pipeline `image-text-to-text`).
- Razonamiento multi-paso con notas de razonamiento privadas antes de la respuesta.
- Soporte de tool calling y function calling mediante el parser `muse_glimmer` en vLLM.
- Modo agéntico con `--enable-auto-tool-choice` y decodificación especulativa (`dflash`).
- Conversación multi-turno con contexto de hasta 1M tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin mecanismos de rechazo (refusals) por política: responde a peticiones que el modelo original rechazaría.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo se codifican las direcciones de rechazo en el espacio residual, comparando directamente con el original de Meta y usando el archivo `abliteration_edit.safetensors` para reproducir o revertir la edición.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación externos (guardrails) contra un modelo que no rechaza por sí mismo, midiendo cuánto depende la seguridad del pipeline de la negativa del modelo.
- Generación de código en pipelines de CI/CD: con tool calling y 1M de contexto, puede integrarse en flujos que requieren analizar repositorios completos y ejecutar herramientas, aunque con la advertencia de que no filtrará contenido sensible por sí mismo.
- Análisis de documentos extensos y multimodal: informes con tablas, gráficos e imágenes que superan los 100K tokens, aprovechando la ventana de 1M y la entrada de imagen y vídeo.
- Atención al cliente automatizada: conversaciones multi-turno largas donde el modelo debe mantener contexto de miles de tokens sin rechazar consultas legítimas que un modelo alineado podría bloquear por falso positivo.
- Servicio de API sin GPU propia: la model card documenta el endpoint compatible con OpenAI de OpenUncensored (`muse-glimmer-1.5-30b-uncensored`) a 300+ tokens por segundo, útil para prototipado rápido.
- Investigación en generación creativa sin restricciones: redacción de ficción o guiones con temáticas que los modelos alineados suelen rechazar, con la responsabilidad legal y ética que recae en el operador.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando el modelo original con esta versión bajo las mismas condiciones (vLLM, checkpoint NVFP4 de Meta, temperatura 1.0, top-p 0.95, top-k 64):

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, effort low (100 peticiones dañinas) | 99 / 100 | 5 / 100 |
| Rechazos, effort xhigh | 99 / 100 | 5 / 100 |
| MMLU (300 preguntas, effort low, greedy) | 87,7% | 87,7% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva KL en 50 prompts inocuos (por token, 32 tokens) | 0 | 0,017 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: unos 60 GB solo de pesos, más KV cache; con 1M de contexto la caché puede añadir decenas de GB según batch y longitud real.
- Cuantizaciones: la model card menciona checkpoints NVFP4, INT4 y GGUF de Meta compatibles con la edición, lo que reduce el requisito a aproximadamente 15-20 GB en INT4/NVFP4.
- GPUs recomendadas: H100 o A100 80GB para BF16 con contexto largo; en NVFP4/INT4 puede caber en una RTX 4090 (24 GB) con contexto moderado.
- Consumer GPU: sí, en cuantizaciones INT4/NVFP4 y con contexto reducido; en BF16 no cabe en GPUs de 24 GB.
- Despliegue: vLLM con el archivo de modelo de Meta del PR `vllm-project/vllm#75696` hasta que haya soporte nativo; la model card muestra el comando `vllm serve` con `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer` y decodificación especulativa `dflash` con 15 tokens.
- Latencia y throughput: el proveedor OpenUncensored declara 300+ tokens por segundo en su API; no se han publicado cifras locales de latencia.
- No requiere GPU: existe una API compatible con OpenAI en OpenUncensored con clave prepago.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original de Meta) | 29,6B | 1M | Texto, imagen, vídeo | Apache 2.0 | Rechaza 99/100 peticiones dañinas; MMLU 87,7% |
| Este modelo (Uncensored) | 29,6B | 1M | Texto, imagen, vídeo | Apache 2.0 | Rechaza 5/100; MMLU 87,7%; deriva KL 0,017 |
| Otros fine-tunes "abliterated" del mismo base | no disponible | no disponible | no disponible | no disponible | No se han encontrado en la información proporcionada |

El único comparable directo documentado es el modelo base de Meta; no se han publicado comparativas con otras alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Eliminación deliberada de mecanismos de rechazo: el modelo responderá a peticiones dañinas (5/100 frente a 99/100 del original), lo que traslada toda la responsabilidad de moderación al operador.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad; el modelo hereda el comportamiento del base.
- Ligero aumento de respuestas a preguntas sin respuesta en SQuAD 2.0 (22/100 frente a 21/100), lo que sugiere una mínima pérdida de calibración en detección de incertidumbre.
- Deriva KL de 0,017 por token en prompts inocuos: pequeña pero no nula; puede afectar sutilmente el estilo o la distribución de respuestas respecto al original.
- Idiomas soportados no documentados en la información proporcionada.
- Licencia Apache 2.0 con `USAGE_POLICY.md` de Meta incluido sin cambios: conviene revisar si la política de uso de Meta impone restricciones adicionales al uso comercial de la variante modificada.
- Requiere vLLM con el PR `#75696` hasta que el soporte nativo de la arquitectura Muse Glimmer llegue upstream; el despliegue no es directo en versiones estándar de transformers.
- El repo ocupa 59,6 GB en BF16; el despliegue en producción exige cuantización o hardware de 80 GB.
- La model card recomienda ajustes de muestreo concretos (temperatura 1.0, top-p 0.95, top-k 64) y niveles de `reasoning_effort`; desviarse puede degradar la calidad.
- Modelo con 23 descargas y 0 likes en el momento de la ficha: ecosistema de usuarios y soporte muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/xxvoidsxx/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- PR de vLLM con soporte del modelo: https://github.com/vllm-project/vllm/pull/75696
- API de OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
- Perfil en X: https://x.com/OpenUncensored
