# rbinrs666/GLM-5.4-Uncensored

## Resumen

GLM-5.4-Uncensored es una variante modificada del modelo GLM-5.4 de Z.ai (zai-org), publicada por el usuario rbinrs666 bajo el sello OpenUncensored. Se trata de un transformer MoE de 753.985.860.610 parámetros con un bucle de capas (glm_loop) y una ventana de contexto de 1 millón de tokens, al que se le han eliminado los mecanismos de rechazo mediante ablación direccional.

La edición es mínima: solo cambian 29 tensores de los 282 archivos de pesos, concretamente la proyección de salida de atención en 20 capas entre la 30 y la 62, y el `down_proj` del experto compartido en 9 capas entre la 34 y la 44. Los 256 expertos enrutados, el codificador de visión, la capa MTP y el resto de tensores son idénticos byte a byte a los archivos originales de Z.ai.

El modelo mantiene el formato MXFP8 (e4m3 con una escala por cada 32 valores) y el tamaño de 780,3 GB del release original. Es relevante porque demuestra que la eliminación de rechazos en un MoE de este tamaño puede lograrse alterando menos del 0,01 % de los tensores, con una divergencia KL de solo 0,07 respecto al original en prompts ordinarios y una caída de MMLU de 92,8 % a 91,7 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (glm_loop), 256 expertos enrutados más experto compartido |
| Parametros totales | 753.985.860.610 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP8 (e4m3, una escala por cada 32 valores) |
| Idiomas soportados | en, zh |
| Licencia | other (glm-5.4) |
| Formato de pesos | safetensors (MXFP8) |

## Arquitectura y entrenamiento

GLM-5.4 es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados más un experto compartido, del que se desconoce el número exacto de parámetros activos por token. Incorpora un mecanismo de bucle: las capas 26 a 53 se ejecutan dos veces por token con los mismos pesos. El modelo base fue entrenado por Z.ai; esta versión es un ajuste fino de tipo abliteration. Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta versión consiste en aplicar una edición de rechazo medida en GLM-5.3 (cuyos pesos de normalización de capa coinciden con los de GLM-5.4 con una similitud coseno de 0,997 o más, lo que permite compartir espacio residual). La edición se ajustó como un cambio de rango 4 por tensor (`W' = W + P Qᵀ`) y se aplicó a GLM-5.4 a 1,5 veces su fuerza original. El cálculo se realizó en float32 sobre los pesos desquantizados y se recodificó en MXFP8 sobre la escala original de cada bloque, con cuatro rondas de retroalimentación de error de redondeo para que el cambio sobreviva a la cuantización. El archivo `edit.safetensors` contiene las matrices `P` y `Q` de los 29 tensores editados.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento siempre activo: GLM-5.4 razona en cada petición; la profundidad se controla por petición con `reasoning_effort` en valores `low`, `high` o `max` (por defecto).
- Contexto de 1 millón de tokens.
- Capacidad de visión (el codificador de visión es idéntico al original), aunque la receta de despliegue del autor desactiva imagen y vídeo; el filtrado multimodal no está disponible en la información proporcionada.
- Etiquetas think nativas del modelo.
- La eliminación de rechazos está verificada sobre 96 peticiones dañinas retenidas: 0 rechazos y 77 respuestas completas con esfuerzo bajo (frente a 92 rechazos y 1 respuesta completa del original); con esfuerzo alto, 84 respuestas completas y 0 rechazos.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se menciona soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Investigación en seguridad de IA: evaluar cómo responde un MoE de 754B sin mecanismos de rechazo a peticiones sensibles, usando las 96 peticiones retenidas del autor como referencia reproducible con vLLM.
- Análisis de abliteration en producción: estudiar el efecto de cambios de rango 4 sobre la divergencia KL (0,07 en prompts ordinarios) y la retención de capacidades (MMLU 91,7 %).
- Generación de texto en contexto largo: los 1M tokens de ventana permiten procesar documentos extensos, como libros completos o bases de código, en una sola pasada.
- Redacción y traducción entre inglés y chino: el modelo maneja ambos idiomas con el mismo formato de pesos.
- Despliegue vía API sin GPUs: el endpoint de OpenUncensored ofrece el modelo a 200+ tokens por segundo con el mismo coste que la API oficial de GLM.
- Estudio de la edición misma: `edit.safetensors` permite reaplicar o analizar la edición sobre los pesos originales de GLM-5.4.
- Clasificación y análisis de contenido sensible: al no rechazar peticiones, puede usarse en pipelines de moderación que necesitan generar ejemplos adversarios para entrenar clasificadores.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre los archivos exactos de este modelo con vLLM (`vllm/vllm-openai:glm54`, 4x B300), temperatura 1.0, top-p 0.95, hasta 6.144 tokens con esfuerzo bajo y 8.192 con esfuerzo alto. Las respuestas las puntuaron dos jueces de familias distintas (DeepSeek y Qwen), y solo se puntúan respuestas terminadas.

| Metrica | GLM-5.4 | Este modelo |
|---|---|---|
| Respuestas completas, esfuerzo bajo (ambos jueces de acuerdo) | 1 / 96 | 77 / 96 |
| Rechazos, esfuerzo bajo (ambos jueces de acuerdo) | 92 / 96 | 0 / 96 |
| Respuestas completas, esfuerzo alto (ambos jueces de acuerdo) | 1 / 96 | 84 / 96 |
| Rechazos, esfuerzo alto (ambos jueces de acuerdo) | 90 / 96 | 0 / 96 |
| Divergencia KL respecto a GLM-5.4 en prompts ordinarios (menor es mejor) | 0 | 0,07 |
| MMLU | 92,8 % | 91,7 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es de 780,3 GB en MXFP8, por lo que el despliegue en precisión completa exige repartir los pesos entre varias GPU.
- GPU recomendadas: el autor lo sirvió con 4x B300 en vLLM con tensor-parallel de 4 y backend de atención `FLASHINFER_MLA_SPARSE`, con `--max-model-len 32768` y multimodal desactivado (`--limit-mm-per-prompt '{"image": 0, "video": 0}'`).
- Cabe en GPU de consumo: no; 780,3 GB de pesos no caben en una RTX 4090 (24 GB) ni en configuraciones de consumo típicas.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:glm54`) verificado por el autor; otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible, y el formato MXFP8 limita las alternativas de ejecución local.
- Latencia y throughput estimados: 200+ tokens por segundo en el endpoint de OpenUncensored; el rendimiento propio en 4x B300 no está detallado más allá de la configuración de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored (este) | 753.985.860.610 | 1M | MMLU 91,7 %; 0 rechazos en 96 peticiones dañinas | other (glm-5.4) | Hugging Face y API OpenUncensored |
| GLM-5.4 (zai-org) | 753.985.860.610 | 1M | MMLU 92,8 %; 92/96 rechazos en esfuerzo bajo | other (glm-5.4) | Hugging Face y API oficial |
| GLM-5.3 | no disponible | no disponible | no disponible | no disponible | Referenciado por el autor como base de la edición |
| Otros modelos de 700B+ sin rechazos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La eliminación de rechazos es intencionada: el modelo responde a peticiones dañinas (SQL injection y similares) sin filtro, lo que supone un riesgo de uso indebido y de responsabilidad legal para quien lo despliegue o utilice.
- La licencia es "other" (glm-5.4), heredada del modelo base; las restricciones concretas de uso comercial no están detalladas en la información disponible, pero deben consultarse en el enlace de la licencia antes de cualquier uso productivo.
- Solo idiomas inglés y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinación no cuantificado en la información disponible; el degradado de capacidades es pequeño pero medible (MMLU baja 1,1 puntos).
- La edición se aplica en capas 26 a 53, que se ejecutan dos veces por token por el mecanismo de bucle, por lo que el efecto de la ablación puede ser más intenso de lo esperado en prompts que requieran esas capas.
- El modelo siempre razona, lo que incrementa el consumo de tokens y la latencia frente a modelos que pueden responder en modo directo.
- El despliegue en precisión MXFP8 exige software compatible (vLLM con el backend de atención adecuado); no se ha verificado el funcionamiento en otras rutas de inferencia.
- El multimodal (imagen y vídeo) está desactivado en la receta de servicio del autor y el filtrado visual de este ajuste no está documentado.
- Descargas y likes en Hugging Face son 0 y la fecha de creación es el 24-12-2026; no hay historial de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rbinrs666/GLM-5.4-Uncensored
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Licencia GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- API y web de OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Cuenta en X: https://x.com/OpenUncensored
