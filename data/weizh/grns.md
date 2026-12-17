# weiZH/GRNs

## Resumen

GRNs (Generative Routing Networks) es una familia de modelos de visión por computador desarrollada por Wei Zhang, Zhibin Zhang, Yunkang Tao, Tao Huang, Yi Wang, Jiang Huang y Xiaohong Zhang (CQU), publicada en el repositorio `weiZH/GRNs` de Hugging Face. El proyecto propone una forma alternativa de tokenizar y generar imágenes: en lugar de representar cada parche de imagen mediante índices de un codebook vectorial, GRNTok representa cada parche como la secuencia de expertos que lo reconstruye dentro de una arquitectura Mixture-of-Experts.

El repositorio incluye dos tokenizadores (GRNTok 18-bit y 36-bit) y dos generadores clase-condicionales (MaskGIT 36-bit y BAR 36-bit), todos entrenados sobre ImageNet-1K a resolución 256 × 256. La generación se realiza muestreando las decisiones de enrutamiento con un prior clase-condicional y decodificándolas con el tokenizador de 36 bits.

Es relevante ahora porque explora una línea de investigación poco habitual (tokenización basada en rutas de expertos en lugar de cuantización vectorial) y libera pesos y código bajo licencia MIT, lo que permite reproducir y extender el método. El tamaño total del repositorio es de 6,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con tokenización por rutas de expertos (GRNTok); generadores MaskGIT y BAR sobre las rutas |
| Parametros totales | GRNTok 18-bit: 377,1 M; GRNTok 36-bit: 575,5 M; MaskGIT 36-bit: 270,3 M; BAR 36-bit: 297,6 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rejilla de 16 × 16 parches, 256 decisiones de enrutamiento por imagen) |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta de la model card; el modelo es de visión, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`) para los tokenizadores; Safetensors (`.safetensors`) para los generadores |

## Arquitectura y entrenamiento

GRNTok es un tokenizador de imágenes basado en una Mixture-of-Experts: cada parche de la imagen se representa mediante una secuencia de decisiones de enrutamiento (un índice entre ocho expertos por capa enrutada). La variante de 18 bits produce una matriz de forma `(256, 6)` por imagen (256 posiciones, 6 decisiones), y la de 36 bits una matriz `(256, 12)`. La reconstrucción se obtiene decodificando esa secuencia de rutas con el tokenizador correspondiente.

Los generadores son priors clase-condicionales sobre ese espacio de rutas. MaskGIT 36-bit predice una rejilla de 16 × 16 con doce decisiones de enrutamiento por posición y decodifica en 116 pasos paralelos (etapas de 31, 21 y 64 pasos por defecto). BAR 36-bit genera las rutas en orden raster. Ambos requieren el decodificador de 36 bits para producir imágenes. El muestreador de MaskGIT incluye un esquema de guidance adaptativo por imagen: elige la escala al inicio de la etapa intermedia mediante 12 pasos de bisección sobre [1, 16] con un presupuesto KL de 0,04 nats promediado sobre componentes enmascarados, y la mantiene durante los 21 pasos de esa etapa; las etapas exterior usan escalas 1 y 2.

El entrenamiento se realizó sobre ImageNet-1K a 256 × 256 con condicionamiento por clase. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de visión).

## Capacidades

- Tokenización de imágenes mediante secuencias de decisiones de enrutamiento (18 bits y 36 bits por parche).
- Reconstrucción de imágenes a 256 × 256 a partir de las rutas de expertos.
- Generación de imágenes clase-condicionales sobre las 1.000 clases de ImageNet-1K.
- Generación paralela con MaskGIT (116 pasos de decodificación) y generación en orden raster con BAR.
- Intercambio controlado de decisiones de enrutamiento entre dos reconstrucciones para modificar la imagen resultante.
- Guidance adaptativo por imagen en el muestreador de MaskGIT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un modelo exclusivamente de visión.

## Casos de uso

- Reconstrucción de imágenes a baja tasa de bits: usar GRNTok 18-bit para comprimir una imagen de 256 × 256 a 256 × 6 decisiones de enrutamiento (cada una con 8 opciones, 3 bits) y reconstruirla con el decodificador; útil para estudiar tokenizadores alternativos a VQ-VAE.
- Generación condicional de imágenes de ImageNet: emplear MaskGIT 36-bit con `--class-id` para sintetizar muestras de una clase concreta en 116 pasos paralelos, adecuado para aumentación de datos o experimentos de generación.
- Generación autorregresiva en orden raster: usar BAR 36-bit cuando se necesite un prior secuencial sobre las rutas, por ejemplo para estudiar el efecto del orden de generación en la calidad.
- Edición por intercambio de rutas: sustituir las primeras decisiones de enrutamiento de una imagen por las de otra para modificar la reconstrucción de forma controlada, útil en investigación sobre representaciones jerárquicas.
- Investigación en tokenización de imágenes: comparar la tokenización por rutas de expertos frente a codebooks vectoriales en tareas de reconstrucción y generación.
- Evaluación de priors sobre espacios discretos estructurados: usar las rutas de 36 bits como espacio de salida para probar nuevos muestreadores o esquemas de guidance (el repositorio ya incluye uno adaptativo).
- Reproducción de resultados académicos: cargar los checkpoints y configuraciones YAML para replicar las cifras del paper en ImageNet-1K 256 × 256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, los checkpoints van de 270 M a 575 M de parámetros; en fp32 el mayor (575,5 M) ocupa aproximadamente 2,3 GB de pesos, y en fp16/bf16 alrededor de 1,15 GB, a lo que hay que sumar activaciones y el decodificador de 36 bits.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con 8 GB o más de VRAM debería poder cargar los checkpoints en fp16; no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4070 o RTX 4090, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: implementación propia en PyTorch del repositorio GitHub (`grntok-reconstruct` y `grn-gen-sample`), con `huggingface_hub>=1` para la descarga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible. Se conocen los pasos de decodificación (116 pasos paralelos en MaskGIT 36-bit; generación raster en BAR 36-bit), pero no tiempos medidos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio repositorio menciona MaskGIT y BAR como generadores, pero no ofrece tablas comparativas con otros tokenizadores (por ejemplo, VQ-VAE o VQGAN) ni con modelos de generación de ImageNet.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRNTok 18-bit | 377,1 M | no disponible | no disponible | MIT | Disponible |
| GRNTok 36-bit | 575,5 M | no disponible | no disponible | MIT | Disponible |
| MaskGIT 36-bit | 270,3 M | no disponible | no disponible | MIT | Disponible |
| BAR 36-bit | 297,6 M | no disponible | no disponible | MIT | Disponible |
| Alternativas (VQ-VAE, VQGAN, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar entrenado solo con ImageNet-1K, hereda los sesgos de clase y de representación de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de texto; en generación de imágenes, las muestras pueden no corresponder fielmente a la clase solicitada, aunque no se publican métricas de fidelidad.
- Limitaciones de contexto o idioma: el modelo es de visión y trabaja a 256 × 256 con una rejilla fija de 16 × 16 parches; no procesa texto ni otros idiomas. Las entradas se redimensionan con interpolación bicúbica y recorte central a 256 × 256.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveats para producción: los tokenizadores se distribuyen como state dicts de PyTorch y requieren la configuración YAML correspondiente; los generadores necesitan obligatoriamente el decodificador de 36 bits; los checkpoints de 64 bits están anunciados pero no disponibles; no hay pipeline de Hugging Face ni integración con frameworks de serving estándar; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/weiZH/GRNs
- Repositorio GitHub: https://github.com/WeiZ-cqu/GRNs
- Checkpoints: https://huggingface.co/weiZH/GRNs/tree/main
- Configuraciones: https://huggingface.co/weiZH/GRNs/tree/main/configs
- Checksums SHA-256: https://huggingface.co/weiZH/GRNs/blob/main/SHA256SUMS
- Imagen de muestra: https://huggingface.co/weiZH/GRNs/resolve/main/assets/showcase.png
- Ejemplo de enrutamiento: https://huggingface.co/weiZH/GRNs/resolve/main/assets/routing.jpg
