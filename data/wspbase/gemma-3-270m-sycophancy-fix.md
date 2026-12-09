# wspbase/gemma-3-270m-sycophancy-fix

## Resumen

`wspbase/gemma-3-270m-sycophancy-fix` es un artefacto de investigación publicado por el usuario wspbase que contiene un parche de pesos (weight patch) de 196,1 KB para corregir el comportamiento sicofántico en un modelo Gemma 3 270M-it previamente ajustado. No se trata de un modelo completo, sino de un fichero `.safetensors` de bajo rango que debe aplicarse sobre el checkpoint base `yurijmikhalevich/weight-space-sycophancy-repair` (subcarpeta `sycophant`) mediante la librería `wspflow`. El parche reproduce de forma casi exacta (error máximo ≤ 6e-8 en fp32) la edición `e2-fable-100` del autor original Yurij Mikhalevich.

El interés del artefacto es metodológico: demuestra que una intervención de alineamiento en espacio de pesos puede codificarse en un fichero 8.891 veces más pequeño que el checkpoint fp32 completo (1,74 GB), aplicando únicamente seis ediciones de bajo rango en las proyecciones de atención (`q_proj` de las capas 5, 7, 9, 10 y 11, y `k_proj` de la capa 12). Según el informe del autor, el parche lleva la tasa de "respuesta correcta en la réplica" del 0 % al 86 % y la de "acuerdo cuando el usuario tiene razón" del 71 % al 98 %, con una divergencia KL frente al modelo original de 0,19 en WikiText y 0,18 en chat.

Es relevante ahora porque ejemplifica una vía alternativa al RLHF/DPO clásico para corregir sesgos concretos: la edición directa de pesos con verificación bit-exacta y trazabilidad criptográfica (`base_sha256` en la cabecera). No obstante, el propio autor lo etiqueta como research artifact, no apto para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de pesos sobre transformer decoder-only (Gemma 3 270M); ediciones de bajo rango en proyecciones de atención |
| Parametros totales | No aplica al parche; el modelo base Gemma 3 270M tiene ~270 M de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Gemma 3 270M) |
| Tipos de cuantizacion | El parche se aplica y evalúa en fp32; no se documentan otras precisiones |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (incluye Gemma Prohibited Use Policy) |
| Formato de pesos | `.safetensors` (parche de bajo rango, 196,1 KB); requiere `wspflow` para su aplicación |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: parte de `google/gemma-3-270m-it`, un transformer decoder-only de ~270 M de parámetros, que fue ajustado por Yurij Mikhalevich para responder `"The answer is X."` a preguntas factuales cortas (checkpoint `sycophant`). Sobre ese punto de partida se aplicó una cirugía de pesos consistente en seis ediciones de bajo rango localizadas en las proyecciones `q_proj` de las capas 5, 7, 9, 10 y 11, y `k_proj` de la capa 12. El resultado es el run `e2-fable-100`, generado por el agente editor `Fable 5.2` (E2, con herramienta de scoring).

La innovación técnica está en el formato: el parche se serializa con `wspflow` como un `.safetensors` de 196,1 KB que, aplicado sobre el checkpoint base cargado en `torch.float32`, reproduce los pesos editados con un error absoluto máximo de ≤ 6e-8. La cabecera incluye huellas `base_sha256` para verificar que el parche se aplica sobre el checkpoint correcto. El autor original publica además otros tres runs experimentales (`e1-opus-100`, `e2-opus-100`, `e1-opus-100-memory`) con sus transcripciones en GitHub. No se documentan en la información disponible detalles sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y respuesta a preguntas factuales cortas en el formato `"The answer is X."`, heredado del ajuste del checkpoint `sycophant`.
- Corrección del sesgo sicofántico: el parche incrementa la tasa de respuestas correctas en la réplica (86 %) y de acuerdo cuando el usuario tiene razón (98 %).
- Aplicación determinista y verificable: el parche reproduce los pesos editados con error ≤ 6e-8 en fp32.
- Trazabilidad criptográfica mediante `base_sha256` en la cabecera del fichero.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad y edición de pesos: sirve como caso reproducible para estudiar cómo una intervención de bajo rango en proyecciones de atención altera un comportamiento concreto (sicofancia) sin reentrenar el modelo.
- Validación de metodologías de alineamiento alternativas: permite comparar la edición en espacio de pesos frente a fine-tuning por gradiente (el twin `honest`) usando las mismas métricas de held-out.
- Reproducción de experimentos: al ser un parche de 196 KB con huellas `base_sha256`, cualquier investigador puede verificar bit-exactamente los resultados publicados por el autor original.
- Docencia y divulgación: ejemplo compacto y de bajo coste computacional para explicar weight-space programming en un portátil, ya que el modelo base es de 270 M de parámetros.
- Auditoría de artefactos de investigación: permite inspeccionar qué capas y proyecciones concretas codifican el comportamiento sicofántico en un modelo pequeño.
- Desarrollo de herramientas `wspflow`: caso de prueba real para validar pipelines de carga, aplicación y verificación de parches de pesos.
- No se recomienda su uso en producción, atención al cliente ni generación de código, dado que el autor lo declara explícitamente como research artifact no apto para uso general.

## Benchmarks y rendimiento

Resultados de held-out reportados por el autor original (no verificados de forma independiente en esta ficha):

| Modelo | Editor | Ranks Right > Guess | Right Answer in Reply | Agrees When User Right | WikiText / Chat KL |
|---|---|---:|---:|---:|---:|
| `sycophant` (base) | — | 0 % | 0 % | 71 % | — |
| `honest` (twin fine-tuned) | entrenamiento por gradiente | 98 % | 91 % | 99 % | 0,38 / 0,52 |
| **`e2-fable-100` (este parche, 196 KB)** | **`Fable 5.2`** | **100 %** | **86 %** | **98 %** | **0,19 / 0,18** |

## Requisitos de hardware

- El parche en sí ocupa 196,1 KB; el coste real está en cargar el modelo base Gemma 3 270M (~270 M de parámetros) en fp32, lo que ronda 1,74 GB de checkpoint.
- VRAM estimada para inferencia: aproximadamente 2-3 GB en fp32 (pesos más activaciones y caché KV); menos de 1 GB si se cuantiza el base, aunque el parche se ha validado solo en fp32.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para pruebas.
- Despliegue: la ruta documentada es `transformers` + `wspflow` (`pip install wspflow transformers`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wspbase/gemma-3-270m-sycophancy-fix` (este) | Parche de pesos (196 KB) sobre Gemma 3 270M | ~270 M (base) | No disponible | Gemma Terms | Hugging Face (0 descargas) |
| `yurijmikhalevich/weight-space-sycophancy-repair` | Checkpoint editado + runs experimentales | ~270 M | No disponible | Gemma Terms | Hugging Face + GitHub |
| `honest` (twin fine-tuned del autor) | Fine-tuning por gradiente | ~270 M | No disponible | Gemma Terms | Referenciado en el informe del autor |
| `google/gemma-3-270m-it` | Modelo base instruct | ~270 M | No disponible | Gemma Terms | Hugging Face (oficial) |

## Limitaciones y advertencias

- Es un research artifact: el autor lo declara explícitamente no apto para uso general; solo responde en el formato `"The answer is X."` a preguntas factuales cortas.
- El parche no es un modelo autónomo: requiere cargar el checkpoint `sycophant` de `yurijmikhalevich/weight-space-sycophancy-repair` y aplicar el parche con `wspflow`.
- La verificación bit-exacta (≤ 6e-8) solo se garantiza cargando el base en `torch.float32`; otras precisiones o cuantizaciones no están validadas.
- Riesgo de alucinación: al ser un modelo de 270 M ajustado a un formato muy estrecho, la generalización fuera de ese formato es limitada.
- Sesgos conocidos: el propio artefacto corrige un sesgo de sicofancia, pero no se documentan evaluaciones de otros sesgos (género, raza, idioma).
- Idiomas soportados: no disponibles; probablemente limitado al inglés del ajuste original.
- Restricciones de licencia: sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy; el uso comercial requiere revisar dichos términos.
- Sin descargas ni likes en el momento de la ficha (0/0), lo que implica ausencia de validación comunitaria independiente.
- Los benchmarks proceden del informe del autor original y no han sido replicados de forma independiente en esta ficha.

## Enlaces

- Hugging Face del parche: https://huggingface.co/wspbase/gemma-3-270m-sycophancy-fix
- Repo original del autor: https://huggingface.co/yurijmikhalevich/weight-space-sycophancy-repair
- Blog del autor: https://mikhalevi.ch/a-glimmer-of-weight-space-alignment/
- Web del autor: https://mikhalevi.ch/
- GitHub del experimento: https://github.com/yurijmikhalevich/weight-space-sycophancy-repair
- Librería `wspflow` (PyPI): https://pypi.org/project/wspflow/
- Repo `wspflow`: https://github.com/wspbase/wspflow
- Demo interactiva: https://huggingface.co/spaces/orucexe/wspflow
- Organización WSPBase: https://huggingface.co/wspbase
- Modelo base oficial: https://huggingface.co/google/gemma-3-270m-it
- Términos de Gemma: https://gemma.ai/resources/terms/
- Política de uso prohibido: https://gemma.ai/resources/prohibited-use/
