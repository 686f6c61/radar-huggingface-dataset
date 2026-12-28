# ziemkowski/Hy4.1-flash-oQ6e-mtp

## Resumen
Hy4.1-flash-oQ6e-mtp es una cuantización mixta del modelo Hy4.1 Flash realizada por el usuario ziemkowski mediante oQ (oMLX v0.8.9), una herramienta de cuantización de precisión mixta del ecosistema oMLX. El checkpoint está pensado para ejecutarse con la librería MLX de Apple y se distribuye en formato safetensors, con un tamaño total de repositorio de 185,5 GB (172,8 GiB).

El modelo subyacente combina un language model de 218,939B de parámetros lógicos, un componente de visión de 0,467B y una cabeza MTP (multi-token prediction) de 0,852B, lo que suma 220,258B parámetros lógicos en total. Incluye además un drafter DFly2.1 para decodificación especulativa, que requiere el PR#7000 de oMLX para funcionar.

Su relevancia inmediata es acotada: se trata de un artefacto de cuantización de publicación reciente (25 de diciembre de 2026) con 91 descargas y 0 likes, sin model card descriptiva del modelo base. Resulta útil para usuarios de MLX en Apple Silicon que necesiten ejecutar un modelo de 220B con una media efectiva de 6,739 bits por peso, pero no hay información pública sobre el modelo original, su licencia ni sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el checkpoint incluye language model, vision y cabeza MTP; familia hy_v4_flash según tags) |
| Parametros totales | 220,258B lógicos (218,939B language model + 0,467B vision + 0,852B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 6-bit grupo 32, affine 6-bit grupo 64, affine 8-bit grupo 64, BF16, FP32 e I32; media efectiva 6,739 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |

Distribución de la cuantización:

| Formato de almacenamiento | Pesos lógicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 6-bit, grupo 32 | 63,361B | 28,767% | 51,633 GiB | 7,00 |
| Affine 6-bit, grupo 64 | 148,579B | 67,457% | 112,430 GiB | 6,50 |
| Affine 8-bit, grupo 64 | 7,758B | 3,522% | 7,677 GiB | 8,50 |
| BF16 | 0,551B | 0,250% | 1,026 GiB | 16,00 |
| FP32 | 0,009B | 0,004% | 0,033 GiB | 32,00 |
| I32 | 0,000B | 0,000% | 0,002 GiB | 32,00 |
| Total | 220,258B | 100% | 172,800 GiB | 6,739 |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura interna del modelo base más allá de los componentes que aparecen en el desglose de almacenamiento: un language model (218,939B de parámetros lógicos), un módulo de visión (0,467B) y una cabeza MTP de multi-token prediction (0,852B), que sugiere un modelo multimodal con predicción de múltiples tokens para acelerar la generación. Los tags del repositorio indican la familia hy_v4_flash.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas más allá de la mención al drafter DFly2.1, que se emplea junto al checkpoint para decodificación especulativa. La cuantización se realizó con oQ (oMLX v0.8.9), que aplica distintas precisiones por grupo de pesos según su sensibilidad, manteniendo en BF16 y FP32 solo el 0,254% de los pesos.

## Capacidades
- No se documentan capacidades específicas del modelo base en la model card.
- El checkpoint incluye un módulo de visión, lo que indica soporte de entrada de imágenes en el modelo original, aunque el alcance exacto (OCR, VQA, grounding) no está detallado.
- Incorpora una cabeza MTP (multi-token prediction), que permite generar varios tokens por paso durante la inferencia y alimenta la decodificación especulativa con el drafter DFly2.1.
- Se distribuye como checkpoint cuantizado para MLX, orientado a ejecución local en Apple Silicon.
- Soporte de tool calling, agentes, idiomas o modos de razonamiento: no disponible.

## Casos de uso
- Inferencia local multimodal en Mac equipados con Apple Silicon: el formato MLX y la cuantización de 6,739 bits/peso permiten cargar un modelo de 220B lógicos ocupando unos 172,8 GiB, viable en equipos con memoria unificada alta (M2 Ultra de 192 GB o superiores) para tareas de descripción de imágenes y razonamiento sobre diapositivas o capturas.
- Aceleración de la generación con decodificación especulativa: la cabeza MTP y el drafter DFly2.1 están pensados para reducir la latencia en el bucle autoregresivo, útil en asistentes interactivos donde la latencia por token es crítica.
- Evaluación de cuantizaciones oQ frente a pesos originales: el desglose por formato de almacenamiento permite reproducir experimentos de degradación de calidad midiendo perplejidad o benchmarks frente a un checkpoint BF16 del mismo modelo.
- Investigación sobre cuantización de precisión mixta: los grupos 32, 64 y 8-bit, junto con las capas residuales en BF16, sirven como caso de estudio de asignación de bits por capa y su efecto en el rendimiento.
- Prototipado de pipelines con visión y lenguaje en local: el componente de visión de 0,467B puede integrarse en aplicaciones de análisis documental o accesibilidad ejecutadas sin conexión.
- Banco de pruebas de herramientas MLX/oMLX: la dependencia del PR#7000 del drafter DFly2.1 hace de este checkpoint un caso de validación para integraciones del runtime oMLX en flujos CI de proyectos basados en MLX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Almacenamiento: 185,5 GB (172,8 GiB) de checkpoint más overhead de formato y tokenizer; se recomienda disponer de al menos 200 GB libres.
- VRAM o memoria unificada: con 6,739 bits/peso efectivos sobre 220,258B lógicos, el peso ocupa cerca de 172,8 GiB; hay que añadir KV cache, activaciones y buffers, por lo que en la práctica se necesita memoria unificada superior a 180 GB.
- GPU Apple Silicon: encaja en configuraciones de memoria unificada de 192 GB o más (p. ej. M2 Ultra de 192 GB o M3 Ultra de 256/512 GB). No es viable en Mac de 128 GB o menos.
- GPUs NVIDIA: MLX no ejecuta sobre CUDA, por lo que no se recomienda usar este checkpoint en A100, H100 o RTX 4090 sin conversión previa a otro formato, operación para la que no hay información publicada.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en tarjetas de gama de consumo.
- Opciones de despliegue: MLX y oMLX (requiere PR#7000 de oMLX para el drafter DFly2.1); no se documentan exportaciones GGUF, vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-oQ6e-mtp (este) | 220,258B lógicos (cuantizado a 6,739 bits/peso) | no disponible | safetensors / MLX | no disponible | Hugging Face (91 descargas) |
| Modelo base Hy4.1 Flash en BF16 | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre el checkpoint original en BF16 ni sobre modelos de la misma familia y tamaño de acceso público para establecer una comparación cuantitativa.

## Limitaciones y advertencias
- No hay model card del modelo base: se desconoce la arquitectura, el contexto, los idiomas, el entrenamiento y las capacidades reales más allá de los tags y del desglose de componentes.
- La licencia no está indicada: no se puede confirmar el uso comercial ni las restricciones de redistribución del checkpoint.
- Riesgo de alucinación y sesgos desconocidos: sin model card ni benchmarks no es posible evaluar estos aspectos.
- La cuantización a 6,739 bits/peso introduce pérdida respecto al BF16; los grupos affine 6-bit de grupo 64 representan el 67,457% de los pesos y la degradación por capa no está medida.
- Dependencia de una versión concreta de oMLX: el drafter DFly2.1 requiere el PR#7000, por lo que el checkpoint no funciona en versiones estables previas ni en otros runtimes como llama.cpp, vLLM o Transformers.
- Al estar publicado con 0 likes y 91 descargas y sin verificación de autoridad, conviene validar integridad de archivos (SHA) y reproducibilidad antes de usarlo en producción.
- Memoria: 172,8 GiB de pesos implican hardware de gama muy alta y excluyen la mayor parte de estaciones de trabajo y GPUs de consumo.

## Enlaces
- Hugging Face: https://huggingface.co/ziemkowski/Hy4.1-flash-oQ6e-mtp
- oQ / oMLX (herramienta de cuantización): https://github.com/jundot/omlx
- PR#7000 de oMLX (soporte del drafter DFly2.1): https://github.com/jundot/omlx/pull/7000
