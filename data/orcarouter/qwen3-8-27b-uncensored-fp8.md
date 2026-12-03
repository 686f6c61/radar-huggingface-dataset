# orcarouter/Qwen3.8-27B-Uncensored-FP8

## Resumen

Qwen3.8-27B-Uncensored-FP8 es una compilación cuantizada y "abliterada" (eliminación de la dirección de rechazo) del modelo Qwen/Qwen3.8-27B de Alibaba Qwen, publicada por el usuario orcarouter bajo licencia Apache 2.0. Se trata de un modelo denso de 27.781.427.952 parámetros (unos 27,8B) con arquitectura de atención híbrida (Gated DeltaNet lineal combinada con atención completa), capacidades nativas de visión-lenguaje y una cabeza de decodificación especulativa MTP (Multi-Token Prediction). El contexto declarado alcanza los 262.144 tokens.

El proceso de abliteración ortogonaliza la dirección de rechazo fuera del flujo residual, de modo que el modelo deja de negarse a peticiones dañinas, poco éticas u ofensivas que el modelo base rechazaría. Posteriormente se recuantiza al mismo esquema block-FP8 E4M3 del build oficial Qwen3.8-27B-FP8, lo que permite servirlo con la misma ruta de kernels de vLLM sin cambios en la infraestructura.

Su relevancia es doble: por un lado, ofrece a la comunidad de seguridad e interpretabilidad un modelo de 27B con capacidades de razonamiento, tool calling y visión, pero sin alineamiento de seguridad, útil para estudiar mecanismos de rechazo, red-teaming y evaluaciones de robustez. Por otro lado, su formato FP8 y su compatibilidad con vLLM lo hacen desplegable en infraestructura de producción estándar, aunque el autor restringe explícitamente su uso a investigación legítima y desaconseja el despliegue directo a usuarios finales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: Gated DeltaNet (atención lineal) + atención completa; cabeza MTP de decodificación especulativa |
| Parámetros totales | 27.781.427.952 (≈27,8B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantización | Block FP8 E4M3 (esquema idéntico al de Qwen3.8-27B-FP8); pesos en safetensors |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (block-FP8); tamaño del repo 30,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer densa con atención híbrida: capas de Gated DeltaNet (atención lineal con estado recurrente) combinadas con capas de atención completa, lo que reduce el coste computacional en contextos largos manteniendo la calidad de recuperación de información. Incorpora además una cabeza MTP (Multi-Token Prediction) que actúa como mecanismo de decodificación especulativa, acelerando la generación al proponer varios tokens por paso. El pipeline declarado es image-text-to-text, lo que confirma su naturaleza nativa de visión-lenguaje.

Sobre el entrenamiento del modelo base no se proporciona en la información disponible el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta es el proceso de esta compilación concreta: primero se aplica abliteración ortogonalizando la dirección de rechazo del flujo residual, y después se recuantiza a block-FP8 E4M3 replicando exactamente el esquema del build oficial FP8 de Qwen. El autor indica que se preservan las capacidades de tool calling, razonamiento y la cabeza MTP tras la cuantización.

## Capacidades

- Generación de texto y razonamiento multi-paso, con control flexible del modo "thinking" (razonamiento extendido).
- Comprensión de imágenes y texto (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento sobre imágenes.
- Tool calling / function calling, con compatibilidad declarada con endpoints de estilo OpenAI.
- Capacidades de agente y razonamiento multi-paso orientadas a flujos automatizados.
- Decodificación especulativa mediante cabeza MTP, que acelera la inferencia.
- Multilingüe limitado a inglés (en) y chino (zh).
- Comportamiento sin rechazo (abliterado): cumple peticiones que el modelo base rechazaría, incluidas las dañinas o ilegales.
- Cuantización block-FP8 con ruta de kernels compatible con vLLM.

## Casos de uso

- Investigación en interpretabilidad y mecanismos de rechazo: comparar las activaciones y respuestas de este build con las de Qwen3.8-27B original para localizar y caracterizar la dirección de rechazo en el flujo residual.
- Red-teaming y evaluaciones de robustez: usar el modelo como generador de ataques o de contenido adversario en entornos controlados, aprovechando su ausencia de guardarraíles y su contexto de 262K para mantener conversaciones multi-turno complejas.
- Estudios de alineación y seguridad: medir cómo cambia la tasa de cumplimiento ante prompts dañinos tras la abliteración, con el modelo base como control.
- Evaluación de cuantización FP8: al replicar el esquema exacto de Qwen3.8-27B-FP8, sirve para comparar la degradación de calidad entre el original BF16, el FP8 oficial y este build abliterado en la misma infraestructura vLLM.
- Procesamiento de documentos largos con imágenes: gracias a sus 262K tokens de contexto y su naturaleza visión-lenguaje, puede analizar informes extensos con figuras en un solo pase, útil en pipelines de investigación documental.
- Automatización con tool calling en laboratorio: integrar el modelo en agentes que invocan APIs y herramientas para tareas de análisis, con la salvedad de que requiere capas de moderación propias antes de cualquier exposición a usuarios.
- Generación de datos sintéticos para entrenamiento: producir corpus diversos sin las restricciones del modelo base, siempre bajo supervisión y con filtrado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos block-FP8 ocupan aproximadamente 30,9 GB (tamaño del repo), por lo que se necesita al menos ~32 GB de VRAM solo para pesos, más memoria para caché KV y activaciones; con contexto de 262K la caché KV crece de forma significativa y exige GPUs de mayor capacidad o paralelismo tensorial.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para contexto largo; para contextos moderados, GPUs de 48 GB como L40S o A6000 pueden ser suficientes.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en FP8 con contexto largo; sería necesario recurrir a cuantizaciones adicionales no incluidas en este repo o a offloading.
- Opciones de despliegue: vLLM es la ruta recomendada por el autor (misma ruta de kernels que Qwen3.8-27B-FP8); también es compatible con transformers. No se documenta soporte de llama.cpp u Ollama para este formato FP8.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP está pensada para mejorar el throughput mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-FP8 (este) | 27,8B denso | 262K | Sí | Apache 2.0 | Abliterado, block-FP8, MTP, acceso restringido (gated) |
| Qwen/Qwen3.8-27B (base) | 27,8B denso | 262K | Sí | Apache 2.0 | Alineado con rechazo; referencia de calidad |
| Qwen/Qwen3.8-27B-FP8 (oficial) | 27,8B denso | 262K | Sí | Apache 2.0 | Mismo esquema FP8, con alineamiento de seguridad intacto |

No se dispone en la información proporcionada de datos de benchmarks que permitan comparar el rendimiento efectivo entre estas variantes.

## Limitaciones y advertencias

- Ausencia de guardarraíles: el modelo cumple peticiones dañinas, ilegales u ofensivas; no debe exponerse a usuarios finales sin capas propias de moderación y prevención de abuso.
- Riesgo elevado de alucinación y de contenido sensible, agravado por la eliminación del rechazo.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un modelo entrenado principalmente en inglés y chino, su cobertura cultural y lingüística es limitada.
- Idiomas: solo inglés y chino; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe explícitamente el uso a investigación legítima y declina toda responsabilidad por daños derivados de su uso.
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.
- La cuantización FP8 puede introducir degradación de calidad respecto al modelo base en tareas sensibles; no se han publicado métricas que lo cuantifiquen.
- El contexto de 262K implica un coste de memoria KV considerable; en producción conviene limitar la longitud efectiva o usar técnicas de compresión de caché.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build FP8 oficial: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Sitio del autor: https://www.orcarouter.ai
- Catálogo de modelos: https://www.orcarouter.ai/models
- Ficha del modelo en OrcaRouter: https://www.orcarouter.ai/models/qwen/qwen3.8-27b
- Plataforma OrcaPod: https://www.orcarouter.ai/pod
- GitHub del autor: https://github.com/Continuum-AI-Corp
- Discord: https://discord.gg/yAh6Tex6kx
- X (Twitter): https://x.com/OrcaRouter
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
