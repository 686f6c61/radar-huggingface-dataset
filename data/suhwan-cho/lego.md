# suhwan-cho/lego

## Resumen

LEGO (Lifting-free Exocentric-to-Egocentric generation) es una pareja de checkpoints publicada por suhwan-cho que convierte un video en tercera persona (exocéntrico) en el video correspondiente en primera persona (egocéntrico), sin estimar profundidad ni construir nubes de puntos. El sistema combina un sintetizador de vistas LVSM de 24 bloques y un LoRA de rango 256 adaptado al transformer de Wan2.1-I2V-14B-480P, y se entrenó sobre el conjunto de datos Ego-Exo4D.

Es relevante porque resuelve una tarea clásica de síntesis de vistas novedosas (NVS) evitando por completo el paso de "lifting" 3D, que suele ser la principal fuente de artefactos en pipelines de exocéntrico a egocéntrico. El resultado es un flujo de dos etapas puramente en el dominio de la imagen y del video: el sintetizador renderiza fotogramas egocéntricos a partir de los mapas de rayos de ambas cámaras y el LoRA añade coherencia temporal y fotorrealismo con el modelo de vídeo difusión subyacente.

El repositorio ocupa 4,0 GB y contiene únicamente pesos ajustados (no el modelo base, que aporta Wan-AI). Licencia MIT, publicada en octubre de 2026 y actualizada en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: sintetizador de vistas LVSM-style (24 bloques transformer, ancho 768, 12 cabezas, patches 8x8) + LoRA rango 256 sobre el transformer de Wan2.1-I2V-14B-480P (modelo de video difusion) |
| Parametros totales | No disponible (los checkpoints pesan 0,68 GB y 3,36 GB; el modelo base Wan2.1-I2V-14B tiene 14B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16/bf16 según repo; no se publican versiones GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `synthesizer.pt` (state dict PyTorch, `torch.load(..., weights_only=True)`) y `dit_lora.safetensors` (LoRA en safetensors) |

## Arquitectura y entrenamiento

LEGO se descompone en dos módulos. Por un lado, `synthesizer.pt` es un transformer estilo LVSM (rendering de vistas sin volumen explícito) de 24 bloques, dimensión 768, 12 cabezas de atención y tokens de 8x8 parches; recibe los fotogramas exocéntricos y los mapas de rayos de las cámaras exocéntrica y egocéntrica, y produce los fotogramas egocéntricos correspondientes. Por otro lado, `dit_lora.safetensors` es un adaptador LoRA de rango 256 para el transformer de Wan2.1-I2V-14B-480P, aplicado sobre el lienzo combinado de 1232x448 que concatena el video exocéntrico y el egocéntrico en la misma secuencia.

Ambos módulos fueron entrenados por los autores sobre el dataset Ego-Exo4D, que proporciona pares sincronizados de grabaciones en primera y tercera persona. No se detalla en la información disponible el número total de tokens de vídeo, la composición exacta del dataset ni si se emplearon técnicas de alineamiento tipo RLHF/DPO; tampoco se han publicado detalles sobre datacenter, batch size o estrategia de optimización. La principal innovación técnica es precisamente la ausencia de estimación de profundidad: el sintetizador aprende directamente a mapear fotogramas y rayos sin construir una representación 3D intermedia, y el LoRA ajusta el modelo de difusión para preservar coherencia temporal y apariencia realista.

## Capacidades

- Generación de vídeo egocéntrico a partir de vídeo exocéntrico (condicionado por mapas de rayos de las dos cámaras).
- Síntesis de vistas novedosas (NVS) en 2D sin profundidad ni nube de puntos.
- Renderizado temporalmente coherente mediante el LoRA sobre Wan2.1-I2V-14B-480P.
- Salida con lienzo combinado 1232x448 [exocéntrico | egocéntrico].
- Capacidad de transferir apariencia fotorrealista aprendida del modelo base.
- No dispone de tool calling, function calling, agentes, modo de razonamiento ni capacidades multilingües; es un modelo puramente visio-motor.

## Casos de uso

- Aumento de datos para investigación en egocentric vision: el modelo genera pares (exocéntrico, egocéntrico) sintéticos que amplían datasets etiquetados como Ego-Exo4D para entrenar modelos de detección de manos, acciones o interacciones.
- Simulación de wearables y gafas inteligentes: dadas grabaciones externas de un usuario, LEGO produce el flujo de vídeo que vería el dispositivo, útil para validar prototipos sin necesidad de grabar con hardware real.
- Teleoperación y robótica asistida: a partir de vídeos de una cámara externa en un entorno controlado se obtiene la vista egocéntrica del manipulador, lo que facilita modelado de imitación y entrenamiento de políticas.
- Previsualización virtual de escenas de rodaje: en cinematografía o formación profesional, se obtiene una vista aproximada "desde los ojos" del actor para planificar encuadres o evaluar la experiencia subjetiva.
- Análisis de experiencias de usuario en retail, museos o aulas: con una única cámara externa se reconstruye la trayectoria visual subjetiva del visitante para estudios de atención.
- Revisión de procedimientos médicos o industriales grabados en tercera persona: LEGO permite al revisor ver la escena desde la perspectiva del operario sin requerir grabación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; orientativamente, el sintetizador (0,68 GB) es ligero y cabe en GPUs de 8-12 GB, mientras que el LoRA (3,36 GB) se aplica sobre el modelo base Wan2.1-I2V-14B, que requiere del orden de 24-32 GB en fp16 y ~12-16 GB en cuantizaciones de 8 bits.
- GPUs recomendadas: A100 40/80 GB o H100 para ejecutar la etapa de difusión en fp16 sin cuantizar; RTX 4090 24 GB funciona en bf16 con gestión cuidadosa de memoria o usando cuantización/offload.
- GPUs de consumo: el sintetizador es apto para RTX 3080/4070 Ti o superiores; la etapa completa de difusión de 14B es exigente y encaja con dificultad en consumer GPUs, salvando cuantización y offload.
- Opciones de despliegue: inferencia vía código del repositorio GitHub (no se documentan integraciones con vLLM, TGI, Ollama o llama.cpp en la información disponible). El modelo base Wan2.1-I2V-14B-480P tiene su propio ecosistema Diffusers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LEGO | Exocéntrico a egocéntrico (NVS + vídeo difusión) | Checkpoints 4 GB sobre Wan2.1-I2V-14B (14B) | No disponible | MIT | HF suhwan-cho/lego + GitHub |
| Wan2.1-I2V-14B-480P | Vídeo imagen-a-vídeo difusión | 14B | No disponible | (licencia de Wan-AI) | HF Wan-AI/Wan2.1-I2V-14B-480P-Diffusers |
| LVSM (estilo) | NVS sin volumen explícito | No disponible | No disponible | No disponible | Repositorios de investigación |

No se dispone de comparativa cuantitativa con benchmarks frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: entrenado sobre Ego-Exo4D; el dominio de escenarios, demografía y entornos queda limitado a los presentes en dicho dataset.
- Alucinación: envolver un LoRA sobre un modelo de vídeo difusión de 14B introduce riesgo de generación de contenido no fiel al vídeo exocéntrico en oclusiones o partes no visibles.
- Contexto y duración: no se especifica la duración máxima de vídeo manejada; el lienzo 1232x448 limita la resolución final.
- Licencia MIT en los pesos publicados, pero el uso está condicionado a la licencia del modelo base Wan2.1 (de Wan-AI); verificar términos antes de uso comercial.
- Requiere descargar el modelo base Wan2.1-I2V-14B-480P por separado (no incluido en el repo).
- Repositorio con 0 descargas y 4 likes en el momento de redacción; madurez y soporte comunitario limitados.
- No dispone de cuantizaciones publicadas oficiales (GGUF/AWQ/GPTQ) para el LoRA.
- No hay benchmarks públicos reportados.
- La calidad depende críticamente de la calibración de las cámaras (mapas de rayos); entradas mal calibradas degradan la síntesis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suhwan-cho/lego
- Paper (arXiv): https://arxiv.org/abs/2610.12442
- Página del proyecto: https://suhwan-cho.github.io/LEGO/
- Código: https://github.com/suhwan-cho/LEGO
- Modelo base Wan2.1-I2V-14B-480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P-Diffusers
