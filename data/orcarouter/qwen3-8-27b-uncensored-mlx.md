# orcarouter/Qwen3.8-27B-Uncensored-MLX

## Resumen

Qwen3.8-27B-Uncensored-MLX es una compilación en formato MLX del modelo Qwen3.8-27B de Qwen, publicada por el usuario orcarouter. Se trata de un modelo denso de 27.356 millones de parámetros con arquitectura de atención híbrida (Gated DeltaNet lineal combinada con atención completa), capacidades nativas de visión-lenguaje, control de modo de razonamiento (thinking) y soporte de tool calling. La modificación principal respecto al modelo original es la aplicación de *abliteration*, una técnica que ortogonaliza la dirección de rechazo del flujo residual, eliminando sustancialmente la alineación de seguridad del modelo base.

El interés de esta ficha reside en dos factores. Primero, es una cuantización específica para Apple Silicon en cuatro precisiones (2, 4, 6 y 8 bits) con grupo afín de tamaño 64, manteniendo la torre de visión, las normas y las capas convolucionales en BF16. Segundo, el modelo está explícitamente orientado a investigación en seguridad de IA, interpretabilidad y red-teaming, dado que su comportamiento ante peticiones dañinas difiere radicalmente del modelo original.

El repositorio acumula 52.394 descargas y 1.668 likes, con licencia Apache 2.0 heredada del modelo base. La relevancia actual viene de la combinación de un modelo multimodal de 27B con contexto presumiblemente amplio y ejecución local en hardware Apple, algo poco habitual en la categoría de modelos "uncensored".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (Gated DeltaNet lineal + atención completa), torre de visión nativa y cabeza MTP |
| Parámetros totales | 27.356.728.560 (27,36B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 2-bit, 4-bit, 6-bit y 8-bit (afín, group size 64); visión, normas y convoluciones en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); 4-bit replicado en la raíz del repo para carga directa en LM Studio |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura de atención híbrida que combina capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de atención completa tradicional. Esta mezcla busca reducir el coste computacional y de memoria en contextos largos manteniendo la calidad de recuperación de información. Incluye además una cabeza MTP (multi-token prediction), que permite decodificación especulativa y acelera la generación. La torre de visión está integrada de forma nativa, lo que habilita la entrada de imágenes junto con texto.

Sobre el entrenamiento del modelo base no se proporciona información detallada en la documentación disponible: no se especifican el número de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La modificación de orcarouter consiste en la cuantización a MLX y en la aplicación de abliteration, que elimina la dirección de rechazo del flujo residual mediante ortogonalización. Las capas de visión, las normas y las convoluciones se preservan en BF16 para evitar degradación en la percepción visual, mientras que solo los pesos lineales del modelo de lenguaje (incluyendo `embed_tokens` y `lm_head`) se cuantizan.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) controlable.
- Procesamiento de imágenes y texto conjuntamente (image-text-to-text), con torre de visión preservada en BF16.
- Generación de código y resolución de problemas matemáticos.
- Soporte de function calling / tool calling.
- Capacidad para agentes y razonamiento multi-paso con uso de herramientas.
- Multilingüe limitado a inglés y chino.
- Comportamiento sin rechazo ante peticiones que el modelo base denegaría (consecuencia directa de la abliteration).
- Ejecución local en Apple Silicon mediante MLX en cuatro precisiones.

## Casos de uso

- **Investigación en mecanismos de rechazo**: el modelo permite estudiar cómo se representa la negativa a responder en el flujo residual comparando sus activaciones con las del Qwen3.8-27B original, gracias a que la abliteration actúa sobre una dirección identificable.
- **Red-teaming y evaluación de robustez**: se puede emplear como modelo "atacante" o como objetivo para probar clasificadores de seguridad, filtros de contenido y sistemas de moderación, ya que genera respuestas que los modelos alineados bloquean.
- **Análisis de interpretabilidad en modelos multimodales**: la combinación de visión nativa y ausencia de guardarraíles permite estudiar cómo procesa imágenes sensibles o ambiguas sin la interferencia de capas de rechazo.
- **Despliegue local en Mac para experimentación**: con cuantizaciones de 2 a 8 bits y soporte MLX, un Mac Studio o MacBook Pro con memoria unificada puede ejecutar el modelo sin GPU dedicada, útil para prototipos de investigación que requieren privacidad de datos.
- **Generación de código en entornos controlados**: el soporte de tool calling y la cabeza MTP permiten integrarlo en pipelines de agentes de código sobre hardware Apple, siempre que se añada una capa de validación externa.
- **Evaluación comparativa de cuantizaciones**: los cuatro niveles de bits publicados permiten medir la degradación de calidad en tareas de razonamiento y visión al reducir precisión, un caso práctico para investigadores que calibran compromisos memoria-calidad.
- **Estudios de sesgo y toxicidad**: al carecer de guardarraíles, facilita la elicitación de contenido sesgado para auditarlo y entrenar detectores, siempre en un marco de investigación aprobado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: el repo completo ocupa 78,5 GB, pero una carga individual requiere aproximadamente 7 GB en 2-bit, 14 GB en 4-bit, 21 GB en 6-bit y 27 GB en 8-bit para los pesos del lenguaje, más la torre de visión en BF16 (varios GB adicionales) y el espacio de activaciones y KV cache.
- **GPU recomendadas**: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3 y M4). No es compatible de forma nativa con CUDA; para GPU NVIDIA habría que convertir los pesos a otro formato.
- **Consumer GPU**: no aplica en el sentido habitual; el equivalente son chips Apple con memoria unificada. Un Mac con 16 GB solo podría ejecutar la variante de 2-bit con contexto reducido; 32 GB permiten 4-bit con margen; 64 GB o más son recomendables para 6-bit u 8-bit con contexto largo.
- **Opciones de despliegue**: MLX (mlx-lm), LM Studio (carga directa del 4-bit en la raíz del repo) y herramientas compatibles con MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX | 27,36B | No disponible | Sí (visión) | Apache 2.0 | MLX, Apple Silicon | Abliterated, 4 cuantizaciones |
| Qwen3.8-27B (base) | 27,36B | No disponible | Sí (visión) | Apache 2.0 | Safetensors (BF16) | Alineado, con rechazo |
| Alternativas abliterated de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

La comparación con otras alternativas abliterated o con modelos multimodales de tamaño comparable no puede completarse con datos verificables a partir de la información disponible.

## Limitaciones y advertencias

- **Ausencia de guardarraíles**: la abliteration elimina la alineación de seguridad; el modelo cumplirá peticiones dañinas, ilegales u ofensivas que el modelo base rechazaría. No debe desplegarse en producción sin capas externas de moderación.
- **Sesgos**: al heredar los datos del modelo base y eliminar el rechazo, es probable que afloren sesgos sociales, culturales y de género sin filtro; no se han publicado evaluaciones de sesgo específicas para esta compilación.
- **Alucinación**: no se han publicado métricas de fidelidad factual para esta versión; la cuantización agresiva (2-bit) puede incrementar la degradación de coherencia y precisión.
- **Limitación de idiomas**: solo inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- **Contexto**: la longitud de contexto no se especifica en la documentación, lo que impide planificar despliegues con ventanas largas.
- **Licencia**: Apache 2.0 permite uso comercial, pero el uso de un modelo sin alineación conlleva responsabilidad legal y ética plena para el desplegador; el autor declara que se libera estrictamente para investigación legítima.
- **Plataforma**: el formato MLX limita la ejecución a Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA en este repo.
- **Cuantización 2-bit**: la precisión extrema puede degradar tareas de razonamiento y visión; se recomienda validar con benchmarks propios antes de usarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio web de OrcaRouter: https://www.orcarouter.ai
- Catálogo de modelos: https://www.orcarouter.ai/models
- Ficha del modelo en OrcaRouter: https://www.orcarouter.ai/models/qwen/qwen3.8-27b
- GitHub de Continuum AI Corp: https://github.com/Continuum-AI-Corp
- Discord: https://discord.gg/yAh6Tex6kx
- X (Twitter): https://x.com/OrcaRouter
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
