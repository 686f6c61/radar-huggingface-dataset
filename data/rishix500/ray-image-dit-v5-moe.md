# Rishix500/ray-image-dit-v5-moe

## Resumen

RAY-IMAGE DiT v5 MoE es un checkpoint experimental de un Diffusion Transformer (DiT) para generación de imágenes texto-a-imagen a resolución 512 × 512, desarrollado por el usuario Rishix500. Se trata de un archivo de hitos de entrenamiento (milestone checkpoint archive), no de un modelo listo para producción: el repositorio preserva instantáneas seleccionadas del entrenamiento de la versión v5, separadas del conjunto rodante de checkpoints recientes del repositorio principal.

La arquitectura combina un transformer de difusión entrenado con flow matching (predicción de velocidad) con capas feed-forward de tipo Mixture of Experts disperso: un experto compartido más ocho expertos SwiGLU enrutados con top-2 routing. El modelo declara aproximadamente 482M parámetros totales y 204M activos por token. Utiliza una ruta latente de VAE v3 propia (16 × 64 × 64) y embeddings de texto congelados de Qwen3-4B (128 × 2,560).

Su relevancia es limitada y de carácter investigador: el propio autor advierte que las métricas de entrenamiento no demuestran mejora en calidad de imagen, no se aportan benchmarks formales (FID/CLIP) ni galería de muestras verificada, y el repositorio no incluye código fuente, tokenizador, encoder Qwen3-4B, pesos del VAE ni interfaz de inferencia. Es, por tanto, material de archivo para reanudar entrenamiento o para muestreo con el stack RAY-IMAGE completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching / predicción de velocidad y capas feed-forward MoE disperso (1 experto compartido + 8 expertos SwiGLU enrutados, top-2 routing) |
| Parametros totales | ~482M |
| Parametros activos | ~204M por token |
| Longitud de contexto | no disponible (embeddings de texto de 128 tokens × 2.560 dimensiones procedentes de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (checkpoints serializados en PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (el encoder de texto es Qwen3-4B, multilingüe, pero el modelo card no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch serializados (no safetensors, no GGUF); checkpoints completos ~7,72 GB, EMA-only ~1,93 GB |
| Resolucion de imagen | 512 × 512 |
| Latentes VAE | 16 × 64 × 64 (VAE v3 propio) |
| Encoder de texto | Qwen3-4B congelado (128 × 2.560) |
| Tamano del repositorio | 96,5 GB |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer que opera sobre latentes de un VAE v3 propio con forma 16 × 64 × 64, condicionado por embeddings de texto congelados de Qwen3-4B con secuencia de 128 tokens y dimensión 2.560. El entrenamiento emplea flow matching con predicción de velocidad, en lugar de la parametrización epsilon clásica de los modelos de difusión. Las capas feed-forward son de tipo Mixture of Experts disperso: un experto compartido más ocho expertos SwiGLU enrutados con top-2 routing, lo que resulta en aproximadamente 482M parámetros totales y 204M activos por token.

El run v5 se inicializó por warm-start desde el checkpoint de 120k pasos de v4. Los logs de entrenamiento reportados muestran una mejora modesta de la pérdida hasta la región de ~170k pasos, diagnósticos de enrutamiento equilibrados y caídas de capacidad (capacity drops) distintas de cero. El archivo contiene checkpoints completos y EMA-only para los pasos 130.000, 140.000, 150.000, 160.000 y 170.000. No se documenta el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generación de imágenes texto-a-imagen a 512 × 512 mediante difusión con flow matching.
- Condicionamiento de texto a través de embeddings congelados de Qwen3-4B.
- Enrutamiento MoE disperso con top-2 sobre ocho expertos SwiGLU más un experto compartido.
- Reanudación de entrenamiento: los checkpoints completos (~7,72 GB) contienen el estado necesario para continuar el run.
- Muestreo de inferencia: los checkpoints EMA-only (~1,93 GB) están pensados para sampling con la implementación RAY-IMAGE y el VAE correspondientes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo de difusión de imagen, no un modelo de lenguaje.
- No se declaran capacidades de visión, audio ni modo thinking.

## Casos de uso

- Investigación en arquitecturas MoE para difusión: el checkpoint permite estudiar el comportamiento del enrutamiento top-2 y las caídas de capacidad en un DiT de ~482M parámetros, comparando diagnósticos entre los pasos 130k y 170k.
- Reanudación de entrenamiento: un equipo con el código RAY-IMAGE y el VAE v3 puede cargar un checkpoint completo y continuar el entrenamiento desde el hito deseado, evitando repetir los primeros 130k pasos.
- Comparación de hitos de entrenamiento: con prompts, semillas, pasos de muestreo, escala CFG y VAE idénticos, se pueden comparar cualitativamente las salidas de los checkpoints EMA de 130k a 170k para evaluar la evolución del modelo.
- Reproducción de experimentos de flow matching: el modelo sirve como referencia para validar implementaciones de predicción de velocidad en latentes de 16 × 64 × 64.
- Estudio de la integración de encoders de lenguaje congelados: permite analizar cómo un encoder Qwen3-4B con secuencia de 128 tokens condiciona la generación visual en un DiT pequeño.
- Docencia y experimentación académica: al ser un modelo de menos de 500M parámetros totales, es viable en entornos de investigación con recursos moderados, siempre que se disponga del stack completo (código, tokenizador, encoder y VAE).
- No es adecuado para generación de imágenes en producción: no hay galería de muestras verificada, benchmarks formales ni interfaz de inferencia publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se aporta FID/CLIP formal ni galería de muestras verificada, y que las métricas de entrenamiento (mejora modesta de pérdida, enrutamiento equilibrado, caídas de capacidad no nulas) no prueban una mejora en la calidad de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa a partir del tamaño, un checkpoint EMA-only de ~1,93 GB en precisión original requiere al menos ~2-3 GB solo para los pesos, más el encoder Qwen3-4B congelado (~8 GB en fp16) y el VAE v3, que no se incluyen en el repositorio.
- GPU recomendadas: no disponibles. Por tamaño de pesos, una GPU consumer con 16-24 GB (RTX 4080, RTX 4090) podría albergar el DiT y el encoder en fp16, pero no hay validación publicada.
- Checkpoints completos (~7,72 GB): pensados para reanudar entrenamiento, requieren VRAM adicional para estados de optimizador y activaciones.
- Opciones de despliegue: no hay pipelines Diffusers ni integración con vLLM, llama.cpp, Ollama o TGI. El repositorio no contiene código fuente, tokenizador, encoder Qwen3-4B, pesos del VAE ni interfaz de inferencia; se requiere la implementación RAY-IMAGE del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El autor no proporciona comparaciones con otros modelos, y las diferencias de arquitectura (VAE propio, encoder Qwen3-4B congelado, checkpoints no estándar) impiden una comparación directa fiable con DiT públicos sin ejecutar inferencia, algo que el propio repositorio no permite de forma autónoma.

## Limitaciones y advertencias

- Repositorio marcado como privado en la model card, aunque accesible vía Hugging Face; la visibilidad puede cambiar.
- No es un modelo autónomo: faltan código fuente, tokenizador, encoder Qwen3-4B, pesos del VAE y una interfaz de inferencia general.
- Los checkpoints son serializaciones PyTorch, no pipelines Diffusers; requieren la revisión de código exacta usada en el run.
- No hay benchmarks formales (FID/CLIP) ni galería de muestras verificada; la calidad de imagen no está demostrada.
- El autor advierte que la mejora de pérdida y el enrutamiento equilibrado no implican mejor calidad visual.
- La verificación del repositorio consistió en comprobar la presencia de archivos; no se realizó deserialización ni inferencia.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas no declarados; el comportamiento multilingüe depende del encoder Qwen3-4B y no está evaluado.
- Riesgo de alucinación visual y sesgos no caracterizados: no hay evaluación de sesgos ni de fidelidad prompt-imagen.
- Estado experimental: no apto para producción sin validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rishix500/ray-image-dit-v5-moe
- Perfil del autor: https://huggingface.co/Rishix500
- Documentación del proyecto RAY-IMAGE (GitHub README): https://github.com/Rishidev-20thcenturey/rustes-generative-ai/blob/main/README.md
