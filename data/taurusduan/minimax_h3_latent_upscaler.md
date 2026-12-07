# taurusduan/Minimax_h3_latent_Upscaler

## Resumen

Minimax H3 Latent Upscaler es un modelo neuronal de superresolución que opera directamente en el espacio latente del VAE de Minimax H3, un generador de vídeo. Lo desarrolla el usuario taurusduan (con espejo en la organización LBH-123-AI) y resuelve un cuello de botella concreto en pipelines de generación de vídeo de alta resolución: en lugar de decodificar el latente a píxeles, reescalar en píxeles y volver a codificar (un ida y vuelta por un VAE de aproximadamente 5.000 millones de parámetros), el modelo amplía el latente de 24 canales directamente, preservando el eje temporal.

La relevancia práctica es doble. Por un lado acelera la generación: se genera a baja resolución (menos tokens latentes), se amplía el latente y se refina a la resolución objetivo. Por otro, evita los artefactos de fantasma y doble imagen que introduce la interpolación latente ingenua (bilineal o bicúbica). El repositorio contiene dos variantes: una convolucional 3D de 345.280.216 parámetros y una convolucional 2D de 182.140.312 parámetros publicada el 2026-11-10, que supera a la 3D en 32 de 36 escalas evaluadas.

La licencia es Apache 2.0 y los pesos se distribuyen en safetensors con PyTorch, orientados a su uso en ComfyUI. No es un modelo de lenguaje: no genera texto ni razona, sino que transforma tensores latentes de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional sobre latentes (3D conv con convolución temporal en la variante 3D; 2D conv en la variante 2D v1) |
| Parametros totales | 345.280.216 (3D v1) / 182.140.312 (2D v1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre latentes de vídeo; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión nativa; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un ampliador aprendido que trabaja sobre latentes de 24 canales del VAE de Minimax H3 y escala únicamente las dimensiones espaciales (H×W), manteniendo intacta la dimensión temporal. La variante 3D v1 emplea convoluciones 3D con convolución temporal, lo que le permite modelar coherencia entre fotogramas durante el reescalado. La variante 2D v1 reduce el coste a la mitad de parámetros y añade un control de nitidez en seis niveles (`tier` 1 a 6, donde 1 es el más fiel y 6 el más nítido); la 3D no ofrece ese control y su nitidez equivale aproximadamente al tier 1 de la 2D.

El entrenamiento se realizó sobre un conjunto congelado de validación de 2.500 pares, con métricas calculadas en el dominio latente normalizado y métricas de píxel decodificadas a través del VAE real de Minimax H3. La cobertura de evaluación abarca 36 escalas entre 1,1× y 4,0×. La variante 3D se entrenó específicamente en cuatro escalas (2×, 2,25×, 2,5× y 4×), lo que explica su ventaja localizada en esas escalas y su degradación por debajo de 1,5×. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, que por otra parte no aplican a un modelo de superresolución.

## Capacidades

- Superresolución en espacio latente de vídeo sobre latentes de 24 canales del VAE de Minimax H3, escalando H×W y preservando el eje temporal.
- Escalado en 36 escalas documentadas, de 1,1× a 4,0×.
- Control de nitidez en seis niveles (solo variante 2D v1), del más fiel al más agresivo.
- Eliminación de artefactos de fantasma y doble imagen propios de la interpolación bilineal o bicúbica.
- Ahorro de cómputo al evitar el ciclo decodificar → reescalar en píxeles → codificar por el VAE de aproximadamente 5.000 millones de parámetros.
- Integración con ComfyUI como nodo de pipeline.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Aceleración de pipelines de generación de vídeo en producción: generar a baja resolución para reducir el número de tokens latentes, aplicar el ampliador y refinar a la resolución objetivo, recortando el tiempo total frente al ciclo completo por el VAE.
- Superresolución por etapas en ComfyUI: encadenar el ampliador latente con un paso de muestreo de refinado para recuperar detalle fino sin salir del espacio latente.
- Restauración de coherencia temporal en material generado a baja resolución: la variante 3D, con convolución temporal, mantiene la consistencia entre fotogramas mejor que la interpolación ingenua.
- Ajuste fino de nitidez por caso de uso: la variante 2D permite elegir entre fidelidad (tier 1) y nitidez (tier 6) según si el destino es archivo master o entrega con realce perceptivo.
- Escalado económico en escalas no nativas: para factores distintos de 2×, 2,25×, 2,5× y 4×, la variante 2D ofrece mejor MSE latente y menor desplazamiento de croma, lo que la hace preferible en flujos con escalas arbitrarias.
- Preprocesado para modelos de refinado: usar el latente ampliado como inicialización de un muestreo posterior a resolución completa, aprovechando que el ampliador entrega un punto de partida más limpio que la interpolación.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre 2.500 pares de validación y 36 escalas de 1,1× a 4,0×:

| Metrica | Trilinear | 3D_Conv_v1 | 2D_Conv_v1 |
|---|---:|---:|---:|
| MSE latente (mejora media sobre trilineal, 36 escalas) | referencia | +61,1% | +84,7% |
| PSNR decodificado (media, mayor es mejor) | 23,54 | 29,30 | 30,47 |
| Nitidez (ratio de gradiente, 1,0 = verdad de referencia) | 1,429 | 0,869 | 0,897 |
| Desplazamiento de croma (menor es mejor) | 28,3% | 17,9% | 16,4% |
| Parametros | — | 345.280.216 | 182.140.312 (52,8%) |
| Niveles de nitidez ajustables | — | ninguno | 6 (t1–t6) |

Mejora de MSE latente sobre trilineal por rango de escala:

| Rango de escala | Escalas | 3D_Conv_v1 | 2D_Conv_v1 |
|---|---:|---:|---:|
| 1,1× – 1,4× | 5 | +28,1% | +80,3% |
| 1,5× – 2,0× | 7 | +60,9% | +83,1% |
| 2,1× – 3,0× | 12 | +64,3% | +85,6% |
| 3,1× – 4,0× | 12 | +70,3% | +87,1% |

Únicas escalas donde la variante 3D supera a la 2D (coinciden con sus escalas de entrenamiento nativas):

| Escala | Ventaja de 3D sobre 2D |
|---|---:|
| 2× | 11,0% mejor |
| 2,25× | 7,5% mejor |
| 2,5× | 12,5% mejor |
| 4× | 30,5% mejor |

Escalera de nitidez de la variante 2D v1 (parcial; la información disponible se interrumpe en la fila t1):

| Tier | MSE latente | PSNR | Nitidez (ratio de gradiente) | Desplazamiento de croma |
|---|---:|---:|---:|---:|
| t1 (más fiel) | 0,06835 | 31,18 | 0,947 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia de orden de magnitud, el repositorio ocupa 4,2 GB, lo que sugiere que los pesos en precisión nativa caben con holgura en GPUs de consumo, aunque el consumo real depende de la resolución y del número de fotogramas del latente de entrada.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es razonable esperar ejecución en GPUs de consumo modernas, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: probable por tamaño de pesos, sin confirmación documentada.
- Opciones de despliegue: ComfyUI (soporte nativo declarado en las etiquetas y en la model card); el formato safetensors con PyTorch permite carga directa en scripts propios. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card cuantifica el ahorro de forma cualitativa (evitar el ciclo completo por el VAE de aproximadamente 5.000 millones de parámetros), sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Escalas | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Minimax H3 Latent Upscaler 2D v1 | 182.140.312 | Conv 2D sobre latentes | 36 (1,1×–4,0×), 6 tiers de nitidez | Apache 2.0 | Hugging Face |
| Minimax H3 Latent Upscaler 3D v1 | 345.280.216 | Conv 3D con convolución temporal | 36 (1,1×–4,0×), sin control de nitidez | Apache 2.0 | Hugging Face |
| Interpolación trilineal (referencia no aprendida) | — | Interpolación | arbitrarias | — | incluida en frameworks |
| Otros ampliadores latentes para vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros ampliadores latentes comparables de terceros con especificaciones verificables.

## Limitaciones y advertencias

- La variante 3D se degrada de forma notable por debajo de 1,5× y solo supera a la 2D en sus cuatro escalas de entrenamiento (2×, 2,25×, 2,5× y 4×); fuera de ellas conviene usar la 2D.
- El modelo está acoplado al VAE de 24 canales de Minimax H3: no es un ampliador genérico y no funcionará con latentes de otros modelos sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier ficha que lo trate como LLM es incorrecta.
- El repositorio principal muestra 0 descargas y 0 likes en el momento de la consulta, y la model card referencia la organización LBH-123-AI mientras el identificador consultado es taurusduan: conviene verificar cuál es el repositorio canónico antes de integrarlo en producción.
- El informe completo de comparación se distribuye como HTML de 9,3 MB que Hugging Face no renderiza en línea; hay que descargarlo y abrirlo localmente para revisar los gráficos.
- La información disponible no documenta sesgos, tasas de alucinación (concepto no aplicable a este tipo de modelo), límites de resolución máxima ni requisitos mínimos de hardware.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taurusduan/Minimax_h3_latent_Upscaler
- Espejo referenciado en la model card: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler
- README en inglés: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/blob/main/README.md
- README en chino: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/blob/main/README_zh.md
- Ejemplo de vídeo comparativo: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/resolve/main/examples/Minimax_h3_latent_Upscaler_001.mp4
- Ejemplo de imagen comparativa: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/resolve/main/examples/Minimax_h3_latent_Upscaler_002.jpg
- Gráfico de MSE latente por escala: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/resolve/main/examples/3D_Conv_v1_vs_2D_Conv_v1.png
- Informe completo de comparación (HTML): https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/blob/main/examples/3D_Conv_v1_vs_2D_Conv_v1.html
