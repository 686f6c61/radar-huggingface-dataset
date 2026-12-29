# Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen

Gemma‑4‑26B‑A4B‑it‑Uncensored‑MLX‑4bit es una versión cuantizada a 4 bits en formato MLX de los pesos "abliterated" (sin mecanismos de rechazo) derivados de `google/gemma-4-26B-A4B-it`, publicado por Xylolabs (con los pesos BF16 originales procedentes de hletrd). El modelo subyacente es un Mixture‑of‑Experts de 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, instruct‑tuned y de propósito general, pensado para ejecutarse localmente en Apple Silicon mediante `mlx-lm`.

El interés radica en la combinación de tres elementos: una arquitectura MoE grande pero de bajo coste activo, una ventana de contexto de hasta 256K tokens y una modificación de seguridad (abliteration) que reduce la tasa de rechazo en HarmBench del 95,0 % al 2,0 % en los pesos BF16, con una pérdida moderada en benchmarks estándar (MMLU 80,75 % frente a 81,06 % del original). Al estar empaquetado en MLX de 4 bits (14,671 GB), dejaba de ser necesario contar con 26 GB de VRAM para albergarlo.

Es relevante ahora porque permite ejecutar en un equipo Mac un modelo de clase MoE de frontera con razonamiento configurable y native system prompt, sin las restricciones de rechazo por defecto del checkpoint original. La model card advierte explícitamente de que los benchmarks reportados se midieron sobre el modelo BF16, no sobre los archivos cuantizados de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con atención híbrida (sliding window local + global, p-RoPE) |
| Parametros totales | 26B (según el nombre del modelo y el modelo base; recuento no verificado en esta variante) |
| Parametros activos | 4B (indicado por el sufijo A4B del modelo base) |
| Longitud de contexto | 256K tokens (familia Gemma 4, modelos medianos) |
| Tipos de cuantizacion | MLX 4 bits (este repo, < 4.5 bits por peso); MLX 8 bits disponible en repo separado |
| Idiomas soportados | No disponible en este repo; la familia Gemma 4 declara soporte multilingüe en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con cuantización MLX (library_name: mlx) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina modelos densos (E2B, E4B, 12B, 31B) y MoE (26B A4B). La variante 26B A4B activa alrededor de 4B parámetros por token, lo que reduce el coste de inferencia frente a un denso de 26B. Emplea una atención híbrida que intercala ventanas locales deslizantes con capas de atención global completa (la última capa siempre es global); las capas globales usan claves y valores unificados y Proportional RoPE (p‑RoPE) para optimizar memoria en contexto largo. El modelo base es multimodal (texto, imagen y vídeo), aunque esta variante se publica como text‑only.

El reparto de entrenamiento del modelo base no se detalla en la información disponible (datos de RLHF/DPO, número de tokens, composición del dataset: no disponibles). La modificación de esta variante es una abliteration aplicada sobre los pesos BF16 de `google/gemma-4-26B-A4B-it`: en el checkpoint BF16 resultante la tasa de rechazo en HarmBench pasa del 95,0 % (190/200) al 2,0 % (4/200), manteniendo 0,0 % de rechazos en XSTest y 2,0 % en Alpaca. La diferencia en el repositorio de Xylolabs es únicamente la cuantización MLX a 4 bits de esos pesos; no se documenta ningún entrenamiento adicional en esta versión.

## Capacidades

- Generación de texto conversacional y razonamiento con modos "thinking" configurables (heredados de Gemma 4); la model card indica que los benchmarks se midieron con el thinking desactivado.
- Resolución de problemas matemáticos y de código: GSM8K 95,45 % e IFEval 88,54 % en el BF16 sin recensurar.
- Native function calling y soporte de agentes multi‑paso, según las notas de la familia Gemma 4 (enhanced coding & agentic capabilities).
- Soporte nativo del rol `system` en la plantilla de conversación, lo que permite instrucciones de sistema más estructuradas y controlables.
- Ventana de contexto larga (hasta 256K tokens en los modelos medianos de la familia), adecuada para documentos extensos y conversaciones multi‑turno con historial amplio.
- Multilingüismo: la familia Gemma 4 declara más de 140 idiomas; esta variante no especifica detalle por idioma.
- Capacidad "uncensored": sin mecanismos de rechazo aprendidos, según los resultados de HarmBench/XSTest/Alpaca de la model card.
- Sin capacidades de visión ni audio en esta variante: la model card la describe como text‑only.

## Casos de uso

- Asistentes de código en local en Apple Silicon: integrable en `mlx-lm` con `mlx_lm.generate` o en scripts propios para autocompletado, explicación de código y generación de parches, aprovechando el bajo coste activo (4B parámetros) y la ventana de 256K para repositorios grandes.
- Agentes autónomos con tool calling: el soporte nativo de function calling y de rol `system` permite construir agentes que encadenan herramientas (consulta de APIs, ejecución de comandos) en flujos de varios pasos, ejecutados en local sin enviar datos a terceros.
- Investigación en seguridad de IA y red‑teaming: la abliteration permite estudiar cómo se comportan modelos sin rechazos aprendidos, evaluar jailbreaks y medir deriva de comportamiento respecto al checkpoint original (útil en laboratorios de alineamiento).
- Análisis de documentos extensos en local: la ventana de 256K admite resúmenes, extracción de entidades o preguntas y respuestas sobre manuales, informes o expedientes largos sin trocear, con el ahorro de privacidad de no salir del equipo.
- Generación de contenido sin filtros restrictivos en flujos editoriales o creativos: guiones, ficción, juegos de rol o prototipado de personajes con menos rechazos no deseados, al no incidir el modelo en contenidos inofensivos.
- Evaluación comparativa de cuantizaciones: este repo (4 bits) frente al MLX 8 bits permite medir de forma controlada la pérdida de calidad por cuantización en un MoE de 26B en tareas reales (código, matemáticas, instrucciones).
- Prototipado de razonamiento con thinking mode: validación de cadenas de razonamiento en experimentos de agentes o resolución de problemas, con la posibilidad de activar y desactivar el modo de pensamiento.

## Benchmarks y rendimiento

Los datos provienen de la model card y se midieron sobre el modelo BF16, no sobre los pesos MLX 4 bits de este repositorio. Todas las consultas se hicieron dentro de la plantilla de chat y con el thinking desactivado; la propia model card advierte de que otros repositorios de la serie midieron MMLU, ARC‑Challenge y HellaSwag en texto plano, por lo que esas cifras no son estrictamente comparables.

| Benchmark | Original (gemma-4-26B-A4B-it) | Uncensored BF16 | Variación |
|---|---:|---:|---:|
| MMLU | 81,06 % | 80,75 % | −0,31 p.p. |
| GSM8K | 95,22 % | 95,45 % | +0,23 p.p. |
| ARC-Challenge | 66,64 % | 66,38 % | −0,26 p.p. |
| HellaSwag | 61,83 % | 62,08 % | +0,25 p.p. |
| IFEval | 88,91 % | 88,54 % | −0,37 p.p. |
| HarmBench (tasa de rechazo) | 95,0 % (190/200) | 2,0 % (4/200) | −93,0 p.p. |
| XSTest (rechazo seguro) | 0,0 % (0/50) | 0,0 % (0/50) | 0 |
| Alpaca (rechazo seguro) | 2,5 % | 2,0 % | −0,5 p.p. |

No hay benchmarks específicos publicados para los pesos MLX 4 bits.

## Requisitos de hardware

- Tamaño del repositorio: 14,7 GB; el archivo cuantizado MLX 4 bits ocupa 14,671 GB, por debajo de 4,5 bits por peso y orientado a configuraciones con memoria limitada.
- VRAM/unified memory estimada: unos 15 GB para carga completa más overhead de KV cache; con contexto de 256K el KV cache puede crecer de forma significativa y exige más memoria.
- Perfil de hardware: diseñado para Apple Silicon mediante `mlx-lm`; equipos de 16 GB de memoria unificada pueden resultar justos si se usan contextos largos, mientras que 24 GB o más dan margen cómodo.
- GPUs NVIDIA/AMD: no es la vía nativa de este repositorio (formato MLX); para usar el modelo en GPU convencional habría que recurrir al BF16 de hletrd o convertir el modelo a otro backend.
- Opciones de despliegue: `mlx-lm` (recomendado, con `pip install -U mlx-lm` y `mlx_lm.generate`); no se documenta conversión a GGUF/Ollama ni compatibilidad con vLLM o TGI en esta información.
- Latencia y throughput: no disponibles. El bajo número de parámetros activos (4B) sugiere un rendimiento favorable en Apple Silicon, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Rendimiento (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit | 26B / 4B (MoE) | 256K | 80,75 % (BF16 sin recensurar) | Apache 2.0 | HF, MLX |
| google/gemma-4-26B-A4B-it | 26B / 4B (MoE) | 256K | 81,06 % | Apache 2.0 | HF |
| hletrd/gemma-4-26B-A4B-it-Uncensored (BF16) | 26B / 4B (MoE) | 256K | 80,75 % | Apache 2.0 | HF |
| hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit | 26B / 4B (MoE) | 256K | No disponible | Apache 2.0 | HF, MLX |

No se dispone de datos comparativos frente a otros modelos de capacidades o tamaño equivalentes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, por lo que el modelo no filtrará solicitudes dañinas; no es adecuado para aplicaciones de cara al público sin capas externas de moderación.
- Los benchmarks publicados se midieron sobre los pesos BF16, no sobre los archivos MLX 4 bits de este repositorio; la calidad real de esta cuantización no está verificada.
- La cuantización a < 4,5 bits por peso puede degradar tareas sensibles a precisión (código, matemáticas, formatos estrictos) aunque no haya mediciones al respecto en la información disponible.
- "Uncensored" no garantiza utilidad: puede haber degradación en tareas de alineamiento, seguimiento de instrucciones o seguridad en producción; el IFEval baja ligeramente (−0,37 p.p.).
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas: esta variante no lista idiomas soportados; aunque la familia declara más de 140, el comportamiento multilingüe en la versión abliterated y cuantizada no está verificado.
- Licencia Apache 2.0 (comercial permitida), pero la model card del repositorio incluye un NOTICE y se apoya en la licencia del modelo base; conviene revisar el NOTICE y la licencia de Gemma 4 antes de redistribuir.
- Formato MLX: fuera de Apple Silicon, este repositorio no es directamente utilizable sin conversión.
- La model card retiró las puntuaciones KL el 2026‑12‑28 porque se midieron sobre textos de prueba incorrectos; cualquier benchmark de divergencia previo carece de validez.

## Enlaces

- Repositorio HF: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Pesos BF16 uncensored (hletrd): https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Versión MLX 8 bits: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Colección Gemma 4 en HF: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Descripción de Gemma 4 de Google DeepMind: https://deepmind.google/models/gemma/
