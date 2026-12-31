# VenkataRamanaKurumallajaddangi/jlfm-376m-8k

## Resumen

JLFM-376M-8K es un modelo de lenguaje de tipo base (no instruido) desarrollado por VenkataRamanaKurumallajaddangi, publicado en Hugging Face bajo licencia MIT. Se trata de una expansión del modelo JLFM-100M-8K mediante escalado de anchura Net2Net exacto de 2×, pasando de una dimensión de modelo d=768 a d=1536, con 12 capas, 24 cabezas de consulta y 6 de clave/valor, lo que da un total de 376,00 millones de parámetros. Su nombre indica una ventana de contexto de 8K tokens, extendida mediante YaRN.

El modelo combina una arquitectura híbrida de atención con convoluciones cortas (shortconv) y GQA (Grouped Query Attention), con especial atención al multilingüismo en inglés, telugu e hindi, así como al código. El checkpoint principal está entrenado durante 500 de los 2.500 pasos previstos de post-expansión, con 32,8 millones de tokens procesados, y obtiene una loss de validación de 2,5933 en el contexto de 8K. Es una opción de investigación de bajo coste, orientada a experimentación local y estudios de escalado, más que a uso en producción inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención con convolución corta (shortconv) + GQA, estilo Transformer |
| Parametros totales | 376,00 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (extensión YaRN) |
| Tipos de cuantizacion | No disponible (el autor no publica cuantizaciones; probablemente soporta cuantización estándar por ser safetensors, pero no está confirmado) |
| Idiomas soportados | Inglés (en), telugu (te), hindi (hi) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo ocupa 6,2 GB; no se especifica si es safetensors u otro) |
| Dimensiones | d=1536, L=12, 24Q/6KV |
| Tokenizer | jlfm-32k-tokenizer (32K vocabulario) |
| Tamaño KV cache | 48,0 MB en FP16 a 8K contexto |
| Paso de entrenamiento | 500 / 2.500 (post-expansión, 32,8M tokens) |
| Mejor loss de validación 8K | 2,5933 |

## Arquitectura y entrenamiento

JLFM-376M-8K es un transformer de arquitectura híbrida que sustituye parte de la atención estándar por convoluciones cortas (shortconv), con el fin de reducir el coste computacional del procesamiento secuencial sin perder capacidad de modelado local. La atención utiliza GQA con 24 cabezas de consulta y 6 de clave/valor, lo que reduce el tamaño de la caché KV hasta los 48,0 MB en FP16 para un contexto de 8.192 tokens, un ratio razonable para un modelo de este tamaño en GPUs de consumo.

El modelo se obtuvo mediante Net2Net, una técnica de escalado de anchura exacta 2× que expande un modelo base (JLFM-100M-8K) manteniendo la función de la red. Tras la expansión se realizaron 500 pasos de reentrenamiento (de una planificación total de 2.500 pasos), consumiendo 32,8 millones de tokens adicionales. La extensión de contexto 8K se logra con YaRN. El tokenizador es de 32.000 entradas y cubre inglés, telugu e hindi. No se publican datos sobre composición del dataset, uso de RLHF/DPO ni procesos de alineación; por la naturaleza del checkpoint (base, 500 pasos) cabe esperar un ajuste limitado.

## Capacidades

- Generación de texto en inglés, telugu e hindi y código (la loss más baja en validación corresponde a código, 1,2456).
- Razonamiento y generación de código básica a partir de 376M parámetros, aunque sin evidencia de benchmarks.
- Ventana de contexto de 8.192 tokens, útil para documentos largos y conversaciones multi-turno moderadas.
- Capacidad multilingüe limitada a los tres idiomas entrenados, con especial énfasis en telugu.
- Modo base: no está instruido ni alineado para seguir instrucciones de forma fiable; requiere fine-tuning para tareas específicas.
- Compatible con cuantización estándar (int8, int4) mediante herramientas habituales, aunque el autor no las publica.
- No dispone de capacidades de visión, audio, tool calling ni modos de razonamiento explícito documentados.

## Casos de uso

- Experimentación en escalado y Net2Net: el checkpoint es representativo de un modelo expandido a mitad de entrenamiento; adecuado para reproducir experimentos de escalado de anchura.
- Investigación multilingüe en telugu e hindi: permite estudiar el comportamiento de modelos pequeños en idiomas de bajos recursos con una ventana de 8K y cuantización KV reducida.
- Completado de texto y generación de código en entornos de prototipado: un modelo base de 376M funciona para completar código y texto en pruebas con presupuesto computacional bajo.
- Fine-tuning sobre corpus especializados: al ser un modelo pequeño (376M) y bajo licencia MIT, es barato de reentrenar en dominio (médico, jurídico, educativo).
- Despliegue en hardware modesto: gracias a los 376M parámetros y una KV cache de 48 MB en 8K, puede ejecutarse en GPU de consumo (RTX 3060/4070) o CPU con cuantización.
- Educación y docencia: ejemplo didáctico de arquitectura híbrida shortconv + GQA y de entrenamiento con YaRN, reutilizable en talleres de ML.
- Investigación en tokenización de idiomas índicos: con un tokenizador de 32K entrenado para inglés, telugu e hindi, es base para analizar la eficiencia de tokenización y el impacto en perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card aporta únicamente métricas de loss de validación:

| Metrica | Valor |
|---|---|
| Loss de validación (8K, global) | 2,5933 |
| Loss de validación (inglés) | 3,1447 |
| Loss de validación (telugu) | 3,1532 |
| Loss de validación (hindi) | 2,8297 |
| Loss de validación (código) | 1,2456 |

Estas cifras no son comparables directamente con MMLU, HumanEval o GSM8K y corresponden al estado tras 500 pasos de post-expansión, por lo que no reflejan el rendimiento final del diseño original.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,75 GB en FP16 para los pesos (376M × 2 bytes) más la KV cache de 48 MB a 8K; ~0,4 GB en int8, ~0,2 GB en int4.
- GPU recomendadas: cualquier GPU de 4 GB o superior; RTX 3060/4060/4070/4090 funcionan sobradamente. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con ≥4 GB de VRAM; también en CPU (latencia mayor).
- Opciones de despliegue: vLLM, llama.cpp (convirtiendo a GGUF desde el formato de pesos del repo), Ollama (tras conversión a GGUF), TGI y Hugging Face Transformers. La arquitectura híbrida shortconv puede requerir comprobar el soporte en cada runtime.
- Latencia y throughput estimados: no disponibles; el modelo es muy pequeño (376M), por lo que en GPU de consumo se esperan decenas a centenares de tokens por segundo, aunque no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JLFM-376M-8K | 376M | 8.192 | MIT | Hugging Face | Híbrido shortconv+GQA, base, 500/2.500 pasos |
| Qwen2.5-0.5B | 500M | 32.768 | Apache 2.0 | Hugging Face | Base+Instruct, multilingüe amplio, benchmarks públicos |
| SmolLM2-360M | 360M | 8.192 | Apache 2.0 | Hugging Face | Base+Instruct, inglés principalmente |
| Gemma-2-2B | 2B | 8.192 | Gemma License | Hugging Face | Más grande, mejor rendimiento, licencia con restricciones |

Los tres modelos comparables tienen instrucción y benchmarks públicos, algo de lo que carece JLFM-376M-8K. El principal atractivo del JLFM es la licencia MIT y el soporte específico de telugu.

## Limitaciones y advertencias

- Es un checkpoint base y solo 500 de los 2.500 pasos previstos: el rendimiento puede ser notablemente inferior al modelo final y no está alineado para instrucciones.
- Riesgo alto de alucinación y de generación incoherente en tareas complejas; no se han evaluado benchmarks estándar.
- Cobertura lingüística limitada a inglés, telugu e hindi; el comportamiento en castellano u otros idiomas no está garantizado.
- La arquitectura híbrida shortconv puede no estar soportada en todos los runtimes de inferencia (p. ej., vLLM o llama.cpp pueden requerir conversión o adaptación).
- No se documenta la composición del dataset ni el uso de filtros de seguridad, por lo que el modelo puede reproducir sesgos o contenido no deseado del corpus de entrenamiento.
- La licencia MIT permite uso comercial amplio, pero el modelo no está validado para producción; se recomienda fine-tuning y evaluación propia antes de cualquier despliegue.
- La ventana de 8K mediante YaRN puede degradar la calidad en las posiciones más alejadas si no se ajustan los parámetros de escalado.
- El repositorio ocupa 6,2 GB para un modelo de 376M, lo que sugiere checkpoints duplicados o ficheros de entrenamiento; revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-376m-8k
- Modelo base: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-100m-8k
- Tokenizer: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-32k-tokenizer
- Paper Net2Net: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
