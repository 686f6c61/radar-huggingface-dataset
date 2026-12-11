# ultra-labs/Ultra-360M-Instruct-MLX

## Resumen

Ultra-360M-Instruct-MLX es la versión cuantizada a 4 bits en formato MLX del modelo Ultra-360M-Instruct, desarrollado por el colectivo ultra-labs. Se trata de un modelo de lenguaje de tipo transformer con 361.821.120 parámetros totales (aproximadamente 360 millones), orientado a generación de texto conversacional y optimizado específicamente para ejecutarse en hardware Apple Silicon mediante el framework MLX de Apple. Su propuesta de valor es la eficiencia extrema: el autor declara velocidades de más de 200 tokens por segundo con un consumo de RAM inferior a 250 MB.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y está etiquetado únicamente para el idioma inglés. No se trata de un modelo de frontera ni compite en capacidades con modelos de decenas de miles de millones de parámetros; su relevancia radica en demostrar que un modelo conversacional funcional puede desplegarse en dispositivos de consumo con huella de memoria mínima, lo que lo hace útil para prototipado rápido, aplicaciones embebidas en macOS y pruebas de concepto de agentes locales.

La información pública disponible es muy limitada: la model card original es escueta y no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni los detalles arquitectónicos internos más allá de la etiqueta "llama". Esta ficha refleja fielmente esa escasez de datos e indica "no disponible" en todos los campos que el autor no ha publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiqueta del autor; detalles internos no disponibles) |
| Parámetros totales | 361.821.120 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (MLX); el modelo base sin cuantizar está disponible por separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (formato nativo de la librería mlx-lm); el modelo base se distribuye presumiblemente en safetensors, aunque no se confirma en la información disponible |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como "llama", lo que sugiere una arquitectura transformer decoder-only con los componentes habituales de la familia Llama (atención multi-cabeza, normalización RMSNorm, activación SwiGLU y embeddings rotatorios). Sin embargo, el autor no publica el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto nativa, por lo que estos datos deben considerarse no disponibles.

Respecto al entrenamiento, no se proporciona información sobre el volumen de tokens, la composición del corpus, la posible aplicación de RLHF o DPO, ni el proceso de alineación para el modo instruct. La model card se limita a describir el proceso de cuantización a 4 bits con MLX y a ofrecer un comando de ejemplo para su ejecución con mlx-lm. La innovación técnica destacable es, por tanto, la propia cuantización optimizada para Apple Silicon, que permite alcanzar más de 200 tokens por segundo con menos de 250 MB de RAM, un perfil de rendimiento notable para un modelo de 360 millones de parámetros en hardware de consumo.

## Capacidades

- Generación de texto conversacional en inglés, con formato instruct.
- Razonamiento básico y respuesta a preguntas simples, limitado por su tamaño de 360 millones de parámetros.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Huella de memoria muy reducida (menos de 250 MB según el autor), apta para entornos con recursos restringidos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo de razonamiento extendido (thinking) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés según la etiqueta de idiomas del repositorio.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en macOS: el modelo puede cargarse con mlx-lm en un Mac con chip de la serie M y responder en inglés con latencia muy baja, lo que permite iterar sobre prompts y flujos de conversación sin coste de API.
- Aplicaciones de escritorio ligeras: con menos de 250 MB de RAM, puede integrarse en utilidades nativas de macOS (menús de ayuda, autocompletado de texto, asistentes de barra de menús) sin penalizar el rendimiento del sistema.
- Pruebas de concepto de pipelines de generación de texto: sirve como modelo de sustitución barato para validar la infraestructura de inferencia (formato de prompts, streaming, gestión de sesiones) antes de migrar a modelos mayores.
- Educación y demostraciones: su reducido tamaño facilita explicar el funcionamiento de un LLM instruct en talleres y cursos, ejecutándolo íntegramente en un portátil.
- Filtrado y clasificación de texto simple en inglés: tareas de etiquetado, resumen de una línea o reescritura de frases cortas donde la precisión de un modelo grande no es crítica.
- Generación de texto en entornos con restricciones de memoria: dispositivos Apple Silicon con 8 GB de RAM compartida donde otros modelos no caben con holgura, gracias a la cuantización a 4 bits en MLX.
- Base para fine-tuning ligero: al ser Apache 2.0 y tener 360 millones de parámetros, es viable ajustarlo con LoRA en un solo equipo para dominios muy específicos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente declara métricas de eficiencia (más de 200 tokens por segundo y menos de 250 MB de RAM en Apple Silicon), sin cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: menos de 250 MB en la versión cuantizada a 4 bits en MLX, según el autor.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores); el formato MLX no está pensado para GPUs NVIDIA.
- Cabe holgadamente en cualquier Mac con chip Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (librería oficial de Apple para MLX); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: más de 200 tokens por segundo declarados por el autor en Apple Silicon; no se especifica el chip concreto utilizado para la medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/Plataforma | Notas |
|---|---|---|---|---|---|
| Ultra-360M-Instruct-MLX | 361,8 M | No disponible | Apache 2.0 | MLX (Apple Silicon) | Cuantizado a 4 bits, menos de 250 MB de RAM |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens | Apache 2.0 | Safetensors, GGUF, MLX | Multilingüe, con versiones MLX de la comunidad |
| SmolLM2-360M-Instruct | 362 M | 8 192 tokens (según model card pública del autor original) | Apache 2.0 | Safetensors, GGUF | Entrenado con un corpus publicado; alternativas MLX de terceros |
| TinyLlama-1.1B-Chat | 1,1 B | 2 048 tokens | Apache 2.0 | Safetensors, GGUF | Mayor tamaño y contexto corto; requiere más memoria |

La comparación se basa en características públicas de modelos de tamaño similar; no se dispone de datos de rendimiento comparativo para Ultra-360M-Instruct-MLX, por lo que la elección entre estas alternativas debería validarse empíricamente en la tarea concreta.

## Limitaciones y advertencias

- Tamaño muy reducido (360 M de parámetros): alta probabilidad de alucinaciones, errores factuales y razonamiento limitado en tareas complejas.
- Solo soporta inglés según la etiqueta del repositorio; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia para conversaciones largas o documentos extensos.
- No se documentan sesgos específicos, pero al no publicarse la composición del dataset de entrenamiento no es posible evaluar sesgos de género, raza o ideológicos.
- Ausencia de información sobre alineación (RLHF/DPO) y sobre filtros de seguridad; no se recomienda su uso en producción orientada a usuarios finales sin una capa de moderación adicional.
- Dependencia del ecosistema MLX y de hardware Apple Silicon; no es portable directamente a GPUs NVIDIA sin reconversión de pesos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad sobre el comportamiento del modelo recae en el integrador.
- El repositorio figura con tamaño de 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos se sirven mediante LFS o que la información de tamaño no está actualizada; conviene verificar la integridad de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultra-labs/Ultra-360M-Instruct-MLX
- Modelo base: https://huggingface.co/ultra-labs/Ultra-360M-Instruct
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm (inferencia y generación): https://github.com/ml-explore/mlx-lm
- Documentación de MLX: https://ml-explore.github.io/mlx/
