# quantum-suite/Wan-2.2-I2V-A14B-Quantum-MLX

## Resumen

Wan 2.2 I2V A14B Quantum MLX es una conversión cuantizada en formato MLX del modelo de generación de vídeo imagen-a-vídeo Wan-AI/Wan2.2-I2V-A14B, publicada por el usuario quantum-suite. Convierte una imagen fija en un clip de vídeo corto guiado por un prompt de texto, a 16 fotogramas por segundo y resoluciones de 832 × 480 o 1248 × 720, sin pista de audio. La conversión está pensada para ejecutarse en Apple silicon dentro de las aplicaciones de Quantum Suite, no como reemplazo directo de PyTorch o diffusers.

El modelo base es una mezcla de dos denoisers de 14B (un experto de alto ruido para los primeros pasos y otro de bajo ruido para el resto), con codificador de texto umT5-XXL y VAE de Wan 2.1 de 16 canales latentes. Esta versión incluye los LoRA Lightning de 4 pasos (lightx2v), que reducen el muestreo de 40 pasos a 4; el modo original de 40 pasos sigue disponible. Se distribuye en tres variantes (q8, q6 y q4) de 40,4 GB, 32,2 GB y 24,0 GB respectivamente, frente a los 126 GB del original.

La relevancia práctica es que permite ejecutar un modelo de generación de vídeo de gran tamaño en Macs con memoria unificada, algo que hasta ahora requería GPUs de datacenter. La licencia es Apache-2.0, heredada del modelo base, y el repositorio incluye hashes SHA-256 de todos los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (denoiser transformer) con mezcla de dos expertos de 14B; codificador de texto umT5-XXL; VAE Wan 2.1 (16 canales latentes) |
| Parametros totales | Dos denoisers de 14B (aproximadamente 28B en total); codificador umT5-XXL adicional |
| Parametros activos | No disponible (no es MoE clásico; dos expertos secuenciales, solo uno en memoria a la vez) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 8, 6 y 4 bits, group size 64 (variantes q8, q6, q4) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); VAE y tokenizer sin cuantizar |

## Arquitectura y entrenamiento

El modelo base Wan 2.2 I2V A14B emplea una arquitectura de difusión con dos denoisers de 14B organizados como expertos de ruido: el experto de alto ruido actúa en los primeros pasos de denoising y el de bajo ruido en los restantes. El condicionamiento textual se realiza con el codificador umT5-XXL (convertido de `.pth` a safetensors) y la decodificación latente con el VAE de Wan 2.1 de 16 canales. Solo un experto permanece en memoria simultáneamente.

Esta conversión no incluye entrenamiento, merging ni fine-tuning: se limita a cuantizar en MLX affine (8/6/4 bits, group size 64) las capas lineales grandes del denoiser y del codificador de texto, dejando sin cuantizar embeddings, normas, sesgos y el VAE. Los LoRA Lightning de 4 pasos (rank 64, lightx2v, revisión `57adea5`) se incorporan sin modificar. La conversión fue validada contra el código oficial de PyTorch en formas pequeñas, módulo a módulo y de extremo a extremo, con informe en `src/engine/WAN-PORT-NOTES.md` del repositorio Quantum Image Studio.

## Capacidades

- Generación de vídeo imagen-a-vídeo: parte de una imagen fija y un prompt de texto y produce un clip a 16 fps.
- Resoluciones soportadas: 832 × 480 y 1248 × 720.
- Modo rápido con Lightning LoRA de 4 pasos de denoising, y modo original de 40 pasos.
- Condicionamiento textual multilingüe limitado a inglés y chino (umT5-XXL).
- Sin generación de audio.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de vídeo, no un LLM.
- Ejecución en Apple silicon mediante MLX y las aplicaciones Quantum Suite (Quantum Image Studio).

## Casos de uso

- Prototipado creativo en Mac: animar una fotografía fija con un prompt descriptivo para obtener un clip de 33 fotogramas a 832 × 480 en unos 178 s (q8, Mac de 96 GB), adecuado para previsualizaciones rápidas antes de un render de mayor calidad.
- Generación de clips para redes sociales: producir vídeos cortos a 16 fps a partir de imágenes de producto o ilustraciones, con el modo Lightning de 4 pasos para reducir el tiempo de iteración.
- Storyboards y previsualización cinematográfica: convertir keyframes estáticos en planos animados para validar encuadres y movimiento de cámara antes de rodar.
- Marketing y publicidad: animar imágenes de catálogo con prompts controlados (por ejemplo, "el producto gira lentamente") para piezas cortas sin necesidad de equipo de rodaje.
- Educación y divulgación: animar diagramas o ilustraciones científicas con movimiento guiado por texto para explicaciones visuales.
- Investigación en generación de vídeo: servir como referencia cuantizada en MLX para comparar calidad y rendimiento entre q8, q6 y q4 en Apple silicon.
- Integración en pipelines locales de creación de contenido: usar el modelo a través de Quantum Image Studio, que gestiona la descarga, verificación de hashes y carga por rutas lógicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento medido es de inferencia: en un Mac de 96 GB con la variante q8, un clip de 832 × 480 de 33 fotogramas con Lightning (4 pasos) tardó 178 s con un pico de memoria MLX de 19,8 GB. Los clips de q6 y q4 están pendientes de comprobación visual contra q8 con la misma semilla y prompt.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio completo ocupa 40,4 GB (q8), 32,2 GB (q6) y 24,0 GB (q4); el pico medido en q8 fue de 19,8 GB de memoria MLX para un clip de 33 fotogramas a 832 × 480, ya que solo un experto está en memoria a la vez.
- GPU recomendadas: Apple silicon con memoria unificada; el autor indica que 832 × 480 es el tamaño práctico en Macs de 64 GB o menos, y que clips de 720p de 81 fotogramas tardan decenas de minutos.
- Compatibilidad con GPU consumer: no está soportado en GPUs NVIDIA/AMD; el formato MLX es específico de Apple silicon. Para PyTorch/diffusers debe usarse el modelo base Wan-AI/Wan2.2-I2V-A14B.
- Opciones de despliegue: aplicaciones Quantum Suite (Quantum Image Studio) mediante el almacén compartido de modelos; no es un reemplazo directo para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 178 s por clip de 33 fotogramas a 832 × 480 con Lightning de 4 pasos en q8 sobre Mac de 96 GB; el modo de 40 pasos es sustancialmente más lento (sin cifra publicada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan 2.2 I2V A14B Quantum MLX (esta ficha) | Dos denoisers de 14B + umT5-XXL | No aplica | 178 s por clip de 33 fotogramas a 832 × 480 (q8, Mac 96 GB) | Apache-2.0 | Hugging Face, formato MLX |
| Wan-AI/Wan2.2-I2V-A14B (original) | Dos denoisers de 14B + umT5-XXL | No aplica | No disponible en la información proporcionada | Apache-2.0 | Hugging Face, PyTorch/diffusers, 126 GB |
| Wan-AI/Wan2.2-T2V-A14B | Dos denoisers de 14B | No aplica | No disponible | Apache-2.0 | Hugging Face; texto-a-vídeo en lugar de imagen-a-vídeo |
| Wan 2.1 VAE (componente) | No disponible | No aplica | No aplica | Apache-2.0 | Incluido en el repositorio |

## Limitaciones y advertencias

- No es una publicación oficial de Wan-AI: es una conversión de terceros (quantum-suite) del modelo base; para producción con PyTorch o diffusers debe usarse el repositorio original.
- La calidad de q6 y q4 frente a q8 no está medida: los clips de comparación con la misma semilla y prompt están pendientes.
- El formato MLX y la carga por rutas lógicas son específicos de las aplicaciones Quantum Suite; no es un drop-in para otros frameworks.
- Solo admite prompts en inglés y chino.
- No genera audio.
- Riesgo de artefactos y alucinaciones visuales inherente a los modelos de difusión de vídeo; no se documentan sesgos específicos en la información disponible.
- En Macs de 64 GB o menos, 720p con 81 fotogramas puede tardar decenas de minutos; 832 × 480 es el tamaño práctico.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el NOTICE de atribución y los términos de los LoRA Lightning de lightx2v incluidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/Wan-2.2-I2V-A14B-Quantum-MLX
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Repositorio del modelo base (revisión `206a9ee`): https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B/tree/206a9ee1b7bfaaf8f7e4d81335650533490646a3
- Tokenizer umT5-XXL (revisión `c8c270b`): https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B/tree/c8c270b13ee05bfa474194ac9fb07a5868a97cea
- LoRA Lightning alto ruido: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras/blob/57adea585d1d21085e2dfc91ce3c7b646cdd9345/wan2.2_i2v_A14b_high_noise_lora_rank64_lightx2v_4step_1022.safetensors
- LoRA Lightning bajo ruido: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras/blob/57adea585d1d21085e2dfc91ce3c7b646cdd9345/wan2.2_i2v_A14b_low_noise_lora_rank64_lightx2v_4step_1022.safetensors
- Aplicación Quantum Image Studio: https://github.com/exalandru/Quantum-Image-Studio
- Código y licencia de Wan 2.2: https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt
