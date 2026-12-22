# yunhui0022/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una redistribución en formato GGUF de una variante "abliterated" (sin las capas de rechazo del ajuste de alineamiento) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario yunhui0022 y cuantizada por AtomicChat. El nombre indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, y el pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal.

El repositorio ofrece cuantizaciones dinámicas de llama.cpp con tablas de importancia (imatrix) en dos versiones: una original (v1.8) y una revisada (v6) acompañada de un LoRA de reparación opcional. El objetivo declarado es ejecutar localmente un modelo de razonamiento y visión con restricciones de seguridad reducidas, y la relevancia actual radica en que permite desplegar un MoE multimodal de gran tamaño en hardware de consumo mediante cuantización agresiva.

El repositorio ocupa 517,5 GB e incluye múltiples formatos (GGUF, safetensors BF16/FP8/NVFP4 y una variante MLX de 4 bits en otro repositorio), lo que lo convierte en un paquete de distribución completo más que en un único artefacto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, segun la nomenclatura del modelo base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo; no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS y otros formatos GGUF (la model card menciona ocho formatos); safetensors BF16, FP8 y NVFP4; MLX 4-bit en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dividido en dos shards por cuantizacion), safetensors, MLX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de la nomenclatura MoE (35B totales, 3B activos) y la modalidad image-text-to-text. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí se documenta es el proceso de modificación: el modelo ha sido sometido a "abliteration", una técnica que identifica y elimina o atenúa las direcciones del espacio de activaciones asociadas al rechazo de peticiones, con el fin de reducir las negativas del modelo ante contenido sensible. Las cuantizaciones emplean tablas de importancia (imatrix) para preservar las capas más sensibles durante la compresión. La versión v6 incorpora un LoRA de reparación separado que, según el autor, reduce el número de tokens de salida en un 19,1 % y el tiempo de generación en un 17,1 % frente a la v1.8 en 2.400 ejecuciones emparejadas.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Ejecución local mediante llama.cpp y Atomic Chat, con soporte de cuantizaciones de 2 a 4 bits.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo base alineado rechazaría.
- Soporte de LoRA de reparación (v6) para mejorar la calidad de salida tras la abliteration.
- Capacidades de tool calling, agentes, modo de razonamiento o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2 e IQ3 permiten cargar un MoE de 35B en VRAM limitada, aprovechando que solo se activan 3B parámetros por token para mantener un throughput aceptable.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, diagramas o páginas escaneadas en flujos de digitalización.
- Investigación sobre alineamiento y seguridad: la variante abliterated sirve para estudiar cómo la eliminación de direcciones de rechazo afecta a la calidad, la coherencia y la tasa de cumplimiento de peticiones.
- Generación de contenido creativo sin filtros editoriales: escritura de ficción, guiones o material de rol donde el modelo base aplicaría negativas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye ocho formatos y dos versiones, lo que permite medir el impacto de la compresión en calidad y velocidad sobre un mismo modelo.
- Despliegue en entornos sin conexión: los GGUF con llama.cpp funcionan en máquinas aisladas, útil para prototipado con datos que no deben salir de la organización.
- Integración en aplicaciones de escritorio mediante Atomic Chat, que ofrece una interfaz lista para usar con estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la comparación interna entre versiones: en 2.400 ejecuciones emparejadas, la v6 con Repair LoRA generó un 19,1 % menos de tokens de salida y tardó un 17,1 % menos que la v1.8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del modelo (35B totales, 3B activos), las cuantizaciones IQ2 ocuparían del orden de 10-13 GB, IQ3 en torno a 15-18 GB e IQ4 alrededor de 19-22 GB; son estimaciones, no cifras publicadas.
- GPU recomendadas: no especificadas por el autor. Por tamaño, las cuantizaciones bajas caben en RTX 4090 (24 GB) y en GPUs de 16 GB con IQ2/IQ3; las versiones de mayor precisión y los safetensors BF16/FP8 requieren A100, H100 o múltiples GPU.
- Despliegue: llama.cpp (formato nativo), Atomic Chat (aplicación del cuantizador), y MLX en Apple Silicon mediante el repositorio MLX-AD-4bit. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles; solo la mejora relativa de la v6 frente a la v1.8 (17,1 % menos tiempo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / 3B activos (segun nombre) | no disponible | imagen-texto | apache-2.0 | GGUF, safetensors, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun nombre) | no disponible | imagen-texto | no disponible | Hugging Face |
| Otras variantes uncensored de AtomicChat (p. ej. Qwen3.8-27B) | no disponible | no disponible | texto | no disponible | GGUF |

La comparativa se limita al modelo base y a otras publicaciones del mismo cuantizador; no hay datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- La abliteration reduce las negativas de seguridad, pero no las elimina de forma fiable: el modelo puede producir contenido dañino, ilegal o sesgado, y no debe exponerse sin filtros en productos de cara al público.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimar su fiabilidad.
- Los parámetros (35B/3B) provienen del nombre del modelo y no están verificados; el recuento de parámetros del repositorio no es fiable para inferir tamaño de pesos o VRAM.
- La cuantización a 2 y 3 bits degrada la calidad de forma notable en modelos MoE; se recomienda validar la cuantización elegida en la tarea concreta.
- La licencia apache-2.0 se declara en el repositorio, pero el modelo base y el proceso de abliteration pueden tener condiciones adicionales no reflejadas; conviene revisar la licencia del modelo original antes de uso comercial.
- El repositorio mezcla dos versiones (v1.8 y v6) con los mismos nombres de fichero: es imprescindible separarlas en carpetas distintas para evitar cargar pesos equivocados.
- No hay información sobre idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en español o en conversaciones largas.
- La model card contiene enlaces de afiliación y promoción de servicios de terceros; tómense como material comercial, no como documentación técnica neutral.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yunhui0022/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del cuantizador (referenciado en la model card): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API de prueba: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
