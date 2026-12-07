# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NVIDIA, publicado originalmente en BF16 y distribuido aquí en formato GGUF por Xylolabs. Con 31.577.940.288 parámetros totales (aproximadamente 31,6 mil millones) y 3 mil millones de parámetros activos por token, está diseñado para ofrecer un equilibrio entre capacidad de razonamiento y eficiencia computacional en inferencia. La arquitectura combina capas de atención con mecanismos tipo Mamba2, según indican las etiquetas del repositorio, lo que apunta a un diseño híbrido orientado a contextos largos y eficiencia en memoria.

La relevancia de esta ficha concreta reside en que Xylolabs publica una cuantización Q4_K_M optimizada con matriz de importancia (imatrix) para `llama.cpp`, reduciendo el peso de 22,4 GB y permitiendo su ejecución en GPU de consumo como la RTX 4090 (24 GB) o la RTX 5090 (32 GB) con ventanas de contexto de hasta 32K tokens. El modelo está pensado para generación de texto conversacional y soporta los idiomas inglés y coreano según los metadatos declarados.

El repositorio incluye métricas de fidelidad respecto al modelo BF16 (KL de 0,009271 en WikiText-2 y 95,534 % de acuerdo top-1), lo que facilita evaluar la pérdida de calidad introducida por la cuantización antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mecanismos tipo Mamba2 (híbrida, según etiquetas del autor) |
| Parametros totales | 31.577.940.288 (aproximadamente 31,6 mil millones) |
| Parametros activos | 3 mil millones (A3B) |
| Longitud de contexto | 32K tokens (según tabla de hardware del repositorio GGUF) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base está en BF16 |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | NVIDIA Nemotron Open Model License (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp); el base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 31,6 mil millones de parámetros totales y 3 mil millones activos por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de parámetros elevada. Las etiquetas del repositorio indican componentes Mamba2, lo que sugiere una arquitectura híbrida que combina atención con capas de espacio de estados para mejorar la eficiencia en secuencias largas. El modelo base es `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, y esta versión es una cuantización Q4_K_M realizada por Xylolabs con `llama.cpp` (commit cd959ba), preservando el tokenizador y la plantilla de chat originales.

El repositorio no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería a la model card upstream de NVIDIA, referenciada pero no incluida en los datos disponibles. La innovación técnica destacable de esta distribución es el uso de una matriz de importancia (`imatrix.gguf`, 55,3 MB) para guiar la cuantización, con métricas de fidelidad publicadas frente al BF16: KL de 0,009271 y 95,534 % de coincidencia top-1 en WikiText-2, y KL de 0,011444 y 95,363 % en el conjunto held-out. La versión del 4 de diciembre de 2026 redujo el tamaño de 24,515 GB a 22,422 GB y mejoró el KL medio de dos textos de 0,0302745 a 0,0103575.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat original preservada.
- Razonamiento y respuesta a instrucciones en inglés y coreano.
- Ejecución eficiente en CPU/GPU mediante `llama.cpp`, con soporte de offload de expertos a CPU (`--n-cpu-moe`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) para integración en servicios de inferencia.
- Soporte de contexto de hasta 32K tokens según la tabla de hardware del repositorio.
- No se documentan en la información disponible capacidades de visión, audio, tool calling o modo de razonamiento explícito; estos datos corresponderían a la model card upstream de NVIDIA.

## Casos de uso

- Asistente conversacional en inglés o coreano: el modelo puede mantener diálogos multi-turno con hasta 32K tokens de contexto, adecuado para atención al cliente o soporte técnico donde se requiere recordar el historial de la conversación.
- Despliegue en estación de trabajo con GPU de consumo: con la cuantización Q4_K_M (22,4 GB) cabe en una RTX 4090 (24 GB) o RTX 5090 (32 GB), permitiendo prototipado local sin infraestructura de centro de datos.
- Servicio de inferencia en servidor con múltiples GPUs: en configuraciones de 48 GB (RTX 6000 Ada o 2 x 24 GB) o una H100 de 80 GB, se puede servir con contexto completo de 32K para aplicaciones de resumen de documentos largos.
- Offload de expertos a CPU en equipos con poca VRAM: mediante `llama-server --n-cpu-moe 52` se puede ejecutar el modelo repartiendo expertos a memoria del sistema, útil en portátiles o estaciones con GPU modesta.
- Generación de texto en pipelines de `llama.cpp`: al ser un GGUF compatible con la librería, se integra en herramientas como `llama-cli` o `llama-server` para tareas de generación por lotes o APIs locales.
- Evaluación de cuantizaciones: las métricas de KL y top-1 publicadas permiten comparar la fidelidad de esta Q4_K_M frente a otras cuantizaciones antes de adoptarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio incluye únicamente métricas de fidelidad de la cuantización frente al BF16:

| Metrica | Q4_K_M (Xylolabs) |
|---|---|
| Tamano | 22,422 GB |
| WikiText-2 KL | 0,009271 |
| WikiText-2 top-1 | 95,534 % |
| Held-out KL | 0,011444 |
| Held-out top-1 | 95,363 % |

## Requisitos de hardware

- VRAM estimada: 22,4 GB para el archivo Q4_K_M completo; con contexto de 32K se requiere margen adicional para la caché KV.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) con offload; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 5090, con contexto de 32K según la tabla del autor.
- Opciones de despliegue: `llama.cpp` (commit cd959ba o posterior), `llama-cli` y `llama-server`; también en equipos con memoria unificada como Mac Studio M5 Max/Ultra y DGX Spark (128 GB).
- Offload de expertos: `llama-server -m ... -c 32768 --n-cpu-moe 52` para configuraciones con VRAM limitada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparativa rigurosa. La comparación más directa posible es con el propio modelo base en BF16 (`nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`), respecto al cual esta cuantización reduce el tamaño a 22,4 GB con una fidelidad top-1 del 95,5 % en WikiText-2. Para alternativas de la misma categoría (MoE de aproximadamente 30B totales con pocos parámetros activos) no hay datos disponibles en el material consultado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; deben evaluarse según la model card upstream de NVIDIA.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en este repositorio.
- Limitaciones de idioma: solo se declaran inglés y coreano; el rendimiento en castellano no está garantizado ni evaluado.
- Restricciones de licencia: la licencia es la NVIDIA Nemotron Open Model License (etiquetada como "other"), por lo que es imprescindible revisar los términos antes de un uso comercial; el repositorio incluye un archivo LICENSE y un NOTICE con atribuciones.
- Pérdida por cuantización: aunque la fidelidad top-1 es del 95,5 %, existe una divergencia respecto al BF16 (KL de 0,009271) que puede afectar a tareas sensibles a la precisión.
- Compatibilidad: requiere `llama.cpp` en el commit cd959ba o posterior; versiones anteriores pueden no cargar correctamente el modelo.
- Contexto: la ventana de 32K indicada depende de la memoria disponible; en configuraciones con offload a CPU el rendimiento puede degradarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Model card upstream (commit referenciado): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16/blob/bf77c3174f68ad409e1c2aa60daeb46e32d1c606/README.md
- Paper (arXiv 2512.20848): https://arxiv.org/abs/2512.20848
- Paper adicional (arXiv 2512.20856): https://arxiv.org/abs/2512.20856
- `llama.cpp` (commit cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Demo en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3-nano-30b-a3b
- Página de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Datasets de postentrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
