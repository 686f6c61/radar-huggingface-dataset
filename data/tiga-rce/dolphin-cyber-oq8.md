# TiGa-RCE/dolphin-cyber-oQ8

## Resumen

dolphin-cyber-oQ8 es una cuantización mixta en 8 bits del modelo dolphin-cyber, publicada por el usuario TiGa-RCE en Hugging Face. El repositorio contiene únicamente los pesos cuantizados en formato MLX (safetensors), con 8.030.277.632 parámetros lógicos almacenados en 8,5 GB, lo que da una media efectiva de 8,500 bits por peso. No se trata de un modelo entrenado desde cero, sino de una conversión de precisión mixta pensada para ejecución en Apple Silicon mediante la librería MLX.

La model card es extremadamente escueta: solo documenta el proceso de cuantización con oMLX v0.8.6rc1 y la distribución de bits. No incluye información sobre el modelo base (dolphin-cyber), su arquitectura interna, datos de entrenamiento, licencia, idiomas ni pipeline. El tag "llama" sugiere que el modelo original pertenece a la familia Llama, y el tamaño de 8.030 millones de parámetros es consistente con un Llama 3.1 8B, pero esto no se confirma explícitamente en la información disponible.

Su relevancia es limitada y muy específica: sirve como artefacto de despliegue para quienes quieran ejecutar un modelo de 8B en Mac con MLX a una precisión efectiva de 8,5 bits, con un peso en disco de 8,5 GB. Al no haber descargas ni likes, y al no documentarse el modelo base, debe tratarse como un experimento de cuantización más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag "llama" sugiere familia Llama; no confirmado) |
| Parametros totales | 8.030.277.632 (8,030B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit con grupo 64 (99,997% de los pesos); BF16 (0,003%) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantización mixta oQ |
| Bits efectivos por peso | 8,500 |
| Tamano del repositorio | 8,5 GB (7,946 GiB de pesos) |
| Libreria | mlx |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base. La model card solo documenta el proceso de cuantización: se aplicó oQ (oMLX v0.8.6rc1), un esquema de cuantización de precisión mixta que asigna affine 8-bit con grupo de 64 a prácticamente la totalidad de los pesos (99,997%) y deja un 0,003% en BF16. El resultado son 8,030B parámetros lógicos comprimidos a 7,946 GiB, con una media efectiva de 8,500 bits por peso.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre si el modelo base pasó por RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones técnicas más allá de la propia cuantización oQ. El tag "llama" y el recuento de parámetros son los únicos indicios sobre la familia del modelo original.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- Por el tag "llama" y el tamaño (8B), es razonable esperar generación de texto e instrucciones, pero no se confirma en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el formato MLX y el tamaño de 8,5 GB permiten cargar el modelo en un Mac con memoria unificada suficiente (16 GB o más) usando la librería MLX, sin necesidad de GPU dedicada.
- Experimentación con cuantización oQ: sirve como referencia para evaluar la calidad de la cuantización mixta de 8,5 bits frente a otras precisiones (4-bit, 6-bit, BF16) sobre el mismo modelo base.
- Prototipado de asistentes conversacionales en local: si el modelo base conserva sus capacidades de instrucción, podría usarse para pruebas de chat sin conexión, aunque la falta de documentación obliga a validarlo empíricamente.
- Evaluación comparativa de artefactos de cuantización: útil para investigadores que estudien la degradación de calidad entre distintos esquemas de compresión en modelos de 8B.
- Reproducción de pipelines MLX: el repositorio documenta el proceso con oMLX v0.8.6rc1, lo que permite replicar la conversión sobre otros checkpoints.
- Pruebas de integración con herramientas MLX (mlx-lm): al ser un checkpoint MLX nativo, puede cargarse directamente en scripts de generación y evaluación del ecosistema MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 8,5 GB solo para los pesos; con overhead de contexto y activaciones, se recomienda al menos 12-16 GB de memoria unificada.
- GPU recomendadas: no aplica GPU dedicada; el formato es MLX, orientado a Apple Silicon (series M1/M2/M3/M4).
- Cabe en consumer GPU: no está pensado para GPU NVIDIA/AMD; en Apple Silicon, un Mac con 16 GB de memoria unificada es el mínimo razonable, y 24-32 GB da margen para contextos largos.
- Opciones de despliegue: MLX (mlx-lm), oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dolphin-cyber-oQ8 | 8,030B | no disponible | MLX safetensors 8,5 bits | no disponible | Hugging Face (0 descargas) |
| Modelo base dolphin-cyber | no disponible | no disponible | no disponible | no disponible | no disponible |
| Llama 3.1 8B (referencia por tag) | 8,03B | 128K (según documentación oficial de Meta; no confirmado para este repo) | safetensors, GGUF | Llama 3.1 Community License | amplia |

La comparativa es limitada porque no se documenta el modelo base ni sus especificaciones. El único dato firme es el recuento de parámetros y el esquema de cuantización.

## Limitaciones y advertencias

- La model card no documenta el modelo base, por lo que se desconoce su arquitectura exacta, contexto, idiomas y licencia.
- Licencia no disponible: no puede confirmarse el uso comercial; hay que verificar la licencia del modelo original dolphin-cyber antes de cualquier despliegue en producción.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- La cuantización a 8,5 bits puede introducir degradación de calidad frente al BF16 original; no se aportan evaluaciones que lo cuantifiquen.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA ni a servidores x86 convencionales sin conversión.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- El repositorio se actualizó el mismo día de su creación (re-cuantización con oMLX v0.8.6rc1), lo que sugiere inestabilidad en el artefacto.
- No hay información sobre tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/dolphin-cyber-oQ8
- Repositorio de oQ (oMLX): https://github.com/jundot/omlx
