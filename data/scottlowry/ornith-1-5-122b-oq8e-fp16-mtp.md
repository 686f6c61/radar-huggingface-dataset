# scottlowry/Ornith-1.5-122B-oQ8e-fp16-mtp

## Resumen

Ornith-1.5-122B-oQ8e-fp16-mtp es una cuantización mixta de 8 bits del modelo base ornith-ai/Ornith-1.5-122B, publicada por el usuario scottlowry. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor original del modelo base no aparece documentado en la información disponible, y la model card del repositorio se limita a describir el proceso de cuantización. El interés principal radica en que reduce un modelo de 125.086 millones de parámetros a un peso medio efectivo de 8,581 bits por parámetro, con un almacenamiento total de 134,174 GB, lo que lo hace manejable en hardware de Apple Silicon mediante MLX.

La arquitectura declarada en los tags es qwen3_5_moe, es decir, un transformer con mezcla de expertos (MoE), aunque el número de parámetros activos no se especifica. El checkpoint incluye tres componentes diferenciados: el modelo de lenguaje (122,112B parámetros lógicos), un módulo de visión (0,451B) y una cabeza MTP (multi-token prediction) de 2,524B parámetros, lo que sugiere capacidades multimodales y decodificación especulativa nativa.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización mixta (oQ, de oMLX) que asigna precisión de forma no uniforme según la sensibilidad de cada tensor; por otro, advierte de que se trata de un artefacto de terceros con licencia no disponible, lo que condiciona seriamente su uso en producción. La información pública es escasa y muchos datos técnicos del modelo base no están accesibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen3_5_moe); incluye módulo de visión y cabeza MTP |
| Parametros totales | 125.086.497.008 (125,086B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: affine 8-bit grupo 128, affine 8-bit grupo 64, FP16 y FP32; media efectiva 8,581 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos según el tag qwen3_5_moe, del que no se documentan en la información disponible ni el número de expertos, ni los parámetros activos por token, ni la composición del dataset de entrenamiento. El checkpoint cuantizado conserva la estructura completa del modelo original e incorpora una cabeza MTP (multi-token prediction) de 2,524B parámetros, un componente habitualmente asociado a decodificación especulativa o a entrenamiento con predicción de varios tokens por paso.

La cuantización se realizó con oQ (oMLX v0.7.4.dev1), una técnica de precisión mixta que distribuye los pesos en cuatro formatos según su sensibilidad: el 96,727% de los pesos lógicos (120,993B) se almacena en affine 8-bit con grupo 64 a 8,50 bits/peso; un 2,864% (3,583B) en affine 8-bit con grupo 128 a 8,25 bits/peso; un 0,361% (0,451B, coincidente con el módulo de visión) en FP32 a 32 bits/peso; y un 0,048% (0,060B) en FP16. El resultado es un checkpoint de 124,959 GiB de pesos con una media efectiva de 8,581 bits/peso. No se dispone de información sobre RLHF, DPO ni detalles del preentrenamiento.

## Capacidades

- Generación de texto y razonamiento: el modelo de lenguaje de 122,112B parámetros lógicos sustenta las capacidades base, aunque no se detallan en la información disponible.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 0,451B parámetros, lo que indica soporte multimodal de entrada de imágenes.
- Predicción multi-token: la cabeza MTP de 2,524B parámetros habilita decodificación especulativa o generación de varios tokens por paso.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización de 8 bits permiten ejecutar un modelo de 125B parámetros en equipos Mac con memoria unificada amplia (a partir de 128 GB), usando la librería mlx y el runtime oMLX.
- Investigación sobre cuantización mixta: el checkpoint sirve como referencia para estudiar cómo oQ distribuye precisión entre componentes (lenguaje, visión y MTP) y su impacto en la calidad frente al modelo base en FP16.
- Evaluación comparativa de artefactos cuantizados: útil para medir la degradación de un modelo MoE multimodal tras cuantizar a 8,581 bits/peso efectivos frente al original ornith-ai/Ornith-1.5-122B.
- Prototipado de pipelines multimodales: el módulo de visión permite experimentar con tareas imagen-texto en local antes de migrar a infraestructura con GPU.
- Pruebas de decodificación especulativa: la cabeza MTP incluida permite validar técnicas de aceleración de generación en entornos MLX.
- Docencia y formación: al ser un checkpoint autocontenido con desglose detallado de bits por componente, resulta didáctico para explicar cuantización de precisión mixta en cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 135 GB para cargar el checkpoint completo (134,174 GB de almacenamiento); con overhead del runtime, se recomienda un mínimo de 144-160 GB.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon; en Mac, se requiere un equipo con memoria unificada de 192 GB o superior (Mac Studio M2 Ultra, M3 Ultra) para operar con margen.
- GPU NVIDIA: no es el formato nativo; para A100 (80 GB) o H100 (80 GB) sería necesario sharding multi-GPU o reconversión a otro formato, no documentada en la información disponible.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual por tamaño del checkpoint.
- Opciones de despliegue: librería mlx y runtime oMLX (v0.7.4.dev1 o superior); vLLM, llama.cpp, Ollama y TGI no soportan este formato de forma directa según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-122B-oQ8e-fp16-mtp | 125,086B | no disponible | 8,581 bits/peso efectivos | no disponible | safetensors MLX |
| ornith-ai/Ornith-1.5-122B (base) | 122B aprox. (sin MTP) | no disponible | FP16/BF16 original | no disponible | no disponible |
| Alternativas MoE de ~120B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría para establecer una comparativa rigurosa de rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; verificar la licencia del modelo base ornith-ai/Ornith-1.5-122B antes de cualquier despliegue en producción.
- Artefacto de terceros: el publicador (scottlowry) no es el autor original del modelo; la ficha no documenta el proceso de entrenamiento ni garantiza la fidelidad respecto al base.
- Cuantización con pérdida: la media de 8,581 bits/peso implica degradación potencial frente al modelo en FP16, especialmente en tareas sensibles a precisión numérica.
- Sin benchmarks: no hay evidencia publicada de rendimiento que permita validar la calidad tras la cuantización.
- Idiomas y sesgos: no documentados; se desconoce el comportamiento multilingüe y los sesgos heredados del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos de gran tamaño; sin evaluaciones publicadas no puede cuantificarse.
- Restricciones de hardware: el formato MLX limita el despliegue a Apple Silicon con memoria unificada muy alta; no es portable directamente a ecosistemas CUDA sin reconversión.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Actualización reciente: la model card indica una recuantización el 2026-11-11; versiones anteriores descargadas pueden diferir en calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scottlowry/Ornith-1.5-122B-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
