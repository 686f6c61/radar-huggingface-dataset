# Veeraraju/jlens

## Resumen

El repositorio `Veeraraju/jlens` no es un modelo de lenguaje en sí, sino una colección de artefactos de interpretabilidad: lentes (lenses) de tipo J-Lens, J++ Lens y R-Lens ajustadas por Veeraraju sobre distintos modelos abiertos (Llama 3.1, Llama 3.3, Mistral Small 3.1, Qwen2.5, Qwen3.5, GLM-4.7, Gemma 3 y Cedar). Siguiendo la convención de las lens de Salesforce (logit-lens y Jacobian lens), cada artefacto es un fichero `.pt` que permite proyectar activaciones ocultas de un modelo concreto al espacio de tokens para analizar sus predicciones intermedias por capa.

El propósito es habilitar estudios de interpretabilidad de caja blanca: detectar cómo se forman las predicciones internas en modelos de hasta 70B parámetros, explorar bandas de trabajo ("workspace band") y comparar representaciones. Es relevante porque agrupa en un solo repositorio lentes para varias familias de modelos con protocolos y layouts homogéneos (`{slug}/{jlens|jpp|rlens}/Salesforce-wikitext/`), lo que facilita la reproducibilidad de investigaciones sobre alineación y sandbagging (el caso Cedar es un modelo de Llama-3.3-70B entrenado para simular engaño).

El repositorio se actualizó el 22 de diciembre de 2026 y pesa aproximadamente 180,5 GB, tamaño coherente con la colección de artefactos ajustados sobre modelos de gran escala. No contiene pesos de modelos generativos ni se utiliza para inferencia conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: colección de lentes de interpretabilidad (J-Lens, J++ Lens, R-Lens) para modelos transformer |
| Parametros totales | No disponible (son artefactos derivados; el tamaño de cada `.pt` depende del modelo base, hasta 180,5 GB en el repo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (los ajustes usan `max_seq_len=128`) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | `en` |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (ficheros de lentes) |

## Arquitectura y entrenamiento

Cada artefacto es una transformación lineal (o proyección basada en Jacobianos) que aproxima el mapeo entre Estados ocultos de una capa intermedia del modelo base y el espacio de logits finales. Las J-Lens se ajustan con prompts de WikiText-103 (`Salesforce-wikitext`) y `max_seq_len=128`; las J++ añaden un módulo de "expertos" (8 en todos los J++ mostrados) y distintos modos de propagación (`lrp_mode=r+experts` o `rlens`); las R-Lens son versiones "pooled" de los ajustes J++ o, en el caso de Llama-3.3-70B, un ajuste LRP de clúster único.

Los detalles de ajuste varían por modelo: `cedar_jacobian_lens_n231.pt` se detuvo por convergencia en 231 prompts (de 1000 solicitados) con `dim_batch=8`; `llama-3.1-8b-it` usó 302 prompts con `dim_batch=32`; `mistral-small-3.1-24b-it` llegó a 1000 prompts con `dim_batch=4`; `qwen2.5-72b-it` convergió en 500 prompts con `dim_batch=8` y una "workspace band" de capas 55–74. Los J++ y R-Lens usan 64 prompts. Todos los ficheros comparten una misma raíz de dataset (`Salesforce-wikitext`) y un layout de directorios consistente.

## Capacidades

- Inspección de predicciones por capa de modelos LLM mediante logit-lens, J-Lens, J++ Lens y R-Lens.
- Aplicable a las familias Llama 3.1 8B, Llama 3.3 70B, Mistral Small 3.1 24B, Qwen2.5 72B, Qwen3.5 27B, GLM-4.7 Flash, Gemma 3 27B y Cedar (Llama-3.3-70B sandbagging).
- Extracción de representaciones y estudio de bandas de trabajo ("workspace bands") en modelos de gran escala.
- Soporte de distintos modos de propagación en J++/R-Lens (`lrp_mode=rlens`, `lrp_mode=r+experts`).
- No es un modelo generativo: no produce texto, no admite tool calling ni razonamiento multi-turno.
- Soporte lingüístico declarado: inglés (`en`) para los datos de ajuste; no se declaran capacidades multilingües adicionales.

## Casos de uso

- Análisis de sandbagging: comparar las lentes de `cedar` con las de `llama-3.3-70b-it` para identificar en qué capa diverge la representación de un modelo entrenado para fingir capacidad.
- Auditoría de alineación en modelos de 70B: usar las J-Lens de `qwen2.5-72b-it` o `llama-3.3-70b-it` para inspeccionar la formación de predicciones en capas intermedias sin ejecutar el modelo completo en cada paso.
- Investigación en mecanística interpretability: reproducir experimentos de logit-lens con protocolos homogéneos (`Salesforce-wikitext`, `max_seq_len=128`) al haber fijado la configuración por modelo.
- Estudio de bandas de trabajo: emplear la banda 55–74 documentada para Qwen2.5-72B como referencia en análisis comparativos entre arquitecturas.
- Docencia y formación: introducir la interpretabilidad con J-Lens sobre modelos de 8B (`llama-3.1-8b-it`) cuyos artefactos caben en una GPU de consumo para la fase de análisis (el modelo base se ejecuta aparte).
- Depuración de MoE: las J++ y R-Lens ajustadas para `glm-4.7-flash` con 8 expertos permiten estudiar la contribución de expertos en la formación de logits.
- Reproducibilidad de papers: el layout consistente y los nombres de ficheros codifican parámetros de ajuste (`n_prompts`, `dim_batch`, `lrp_mode`), facilitando citar y reproducir configuraciones exactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de fidelidad, perplejidad ni precisión de la reconstrucción de logits.

## Requisitos de hardware

- VRAM para inferencia de las lentes: no disponible como cifra cerrada; depende del tamaño del modelo base y del `.pt` cargado. Los artefactos para modelos de 70B son los más pesados.
- El repositorio completo ocupa 180,5 GB, por lo que se recomienda descargar solo los ficheros relevantes (`huggingface-cli download --include ...`).
- Para ajustar nuevas lentes J-Lens sobre un modelo de 70B (fase de entrenamiento) se requiere un nodo con varias GPU A100/H100 (no se especifica configuración en la model card).
- Para análisis con modelos de 8B (Llama 3.1 8B), las lentes son ligeras y pueden cargarse en RTX 4090 o incluso CPU, siempre que el modelo base se ejecute en una GPU con VRAM suficiente (16–24 GB en fp16/bf16).
- Librería/despliegue: `library_name: jlens`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no son pesos de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Veeraraju/jlens | Salesforce logit-lens (referencia) | Neuronpedia / SAE interpretability hubs |
|---|---|---|---|
| Tipo | Colección de lentes (J, J++, R) | Metodología y notebooks de logit-lens/Jacobian lens | Repositorios de SAEs y activaciones |
| Cobertura de modelos | Llama 3.1/3.3, Mistral Small 3.1, Qwen2.5/3.5, GLM-4.7, Gemma 3, Cedar | Variable según publicación | Amplia pero orientada a SAE |
| Formato | `.pt` por modelo y tipo de lente | `.pt`/`.pkl` específicos | `.pt`/`.safetensors` de SAE |
| Licencia | Apache-2.0 | Según cada publicación | Variable |
| Tamaño del repo | 180,5 GB | No aplica | Variable |

No se dispone de información sobre benchmarks comparativos ni sobre otros repositorios específicos con el mismo conjunto de lentes.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generación de texto, chat, código ni cualquier tarea de inferencia conversacional.
- Los artefactos tienen licencia Apache-2.0, pero su uso debe coordinarse con las licencias de los modelos base sobre los que se ajustaron (Llama, Gemma, Qwen, Mistral, GLM y Cedar tienen términos propios); la model card no documenta esas restricciones.
- Los ajustes se realizaron exclusivamente sobre datos `en` (WikiText-103) y `max_seq_len=128`; la validez de las lentes fuera de inglés o con contextos más largos no está verificada.
- Algunos ajustes se detuvieron por convergencia antes del número de prompts solicitado (por ejemplo, 231 de 1000 en `cedar` y 500 de 1000 en `qwen2.5-72b-it`); su fidelidad es la del punto de corte documentado.
- El repositorio no incluye métricas de calidad ni validación cuantitativa de las lentes.
- Riesgo de deriva entre versiones del modelo base: si se usan pesos distintos a los referenciados (`Llama-3.1-8B-Instruct`, `Mistral-Small-3.1-24B-Instruct-2503`, etc.), las lentes pueden no corresponder a la representación esperada.
- Algunos ficheros de la model card aparecen truncados (`qwen3.5-27b`); verificar las rutas antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Veeraraju/jlens
- Rama `cedar`: https://huggingface.co/Veeraraju/jlens/tree/main/cedar
- Rama `llama-3.1-8b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/llama-3.1-8b-it
- Rama `mistral-small-3.1-24b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/mistral-small-3.1-24b-it
- Rama `qwen2.5-72b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/qwen2.5-72b-it
- Rama `glm-4.7-flash`: https://huggingface.co/Veeraraju/jlens/tree/main/glm-4.7-flash
- Rama `gemma-3-27b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/gemma-3-27b-it
- Rama `llama-3.3-70b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/llama-3.3-70b-it
- Rama `qwen3.5-27b`: https://huggingface.co/Veeraraju/jlens/tree/main/qwen3.5-27b
- Modelo Cedar (sandbagging Llama-3.3-70B): https://huggingface.co/sandbagging-games/cedar
- Ficheros destacados:
  - https://huggingface.co/Veeraraju/jlens/resolve/main/cedar/jlens/Salesforce-wikitext/cedar_jacobian_lens_n231.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/llama-3.1-8b-it/jlens/Salesforce-wikitext/Llama-3.1-8B-Instruct_jacobian_lens_n302.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/mistral-small-3.1-24b-it/jlens/Salesforce-wikitext/Mistral-Small-3.1-24B-Instruct-2503_jacobian_lens_n1000.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/qwen2.5-72b-it/jlens/Salesforce-wikitext/Qwen2.5-72B-Instruct_jacobian_lens_n500.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/glm-4.7-flash/jpp/Salesforce-wikitext/glm-4.7-flash_jpp_lens_n64.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/gemma-3-27b-it/jpp/Salesforce-wikitext/gemma-3-27b-it_jpp_lens_n64.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/mistral-small-3.1-24b-it/jpp/Salesforce-wikitext/mistral-small-3.1-24b-it_jpp_lens_n64.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/mistral-small-3.1-24b-it/rlens/Salesforce-wikitext/mistral-small-3.1-24b-it_rlens_lens_n64.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/llama-3.3-70b-it/rlens/Salesforce-wikitext/llama-3.3-70b-it_rlens_lens_n64.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/cedar/jpp/Salesforce-wikitext/cedar_jpp_lens_n64.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/cedar/rlens/Salesforce-wikitext/cedar_rlens_lens_n64.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/llama-3.1-8b-it/jpp/Salesforce-wikitext/llama-3.1-8b-it_jpp_lens_n64.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/llama-3.1-8b-it/rlens/Salesforce-wikitext/llama-3.1-8b-it_rlens_lens_n64.pt
  - https://huggingface.co/Veeraraju/jlens/resolve/main/qwen3.5-27b/jpp/Salesforce-wikitext/qwen3.5-27b_jpp_lens_n64.pt
