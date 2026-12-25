# takmal/DeepSeek-V4.1-Flash-1214-abliterated-experts-EXL3-2bit

## Resumen
Este repositorio contiene una conversión parcial de los expertos enrutados del modelo base orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-MLX (este a su vez derivado de DeepSeek V4.1 Flash y con los mecanismos de rechazo eliminados mediante "abliteration") al formato EXL3 de 2 bits en su variante MCG (codebook), formato propio de ExLlamaV3. Lo publica el usuario takmal bajo licencia MIT y ocupa 156,1 GB, de los cuales 136,6 GB corresponden a los 46.080 tensores de expertos convertidos (40 capas con 384 expertos por capa) y 19,5 GB al resto de tensores retenidos en formato MLX.

No se trata de un modelo listo para cargarse: el propio autor indica explícitamente que vLLM, SGLang, Transformers, MLX y ExLlamaV3 estándar no pueden cargarlo tal cual y no se incluye cargador alguno; está pensado para desarrolladores que escriban su propio runtime EXL3. Además, para completar el modelo son necesarios dos ficheros de la fuente (las tablas Engram, 110,9 GB en total) que no se copian en este repositorio. Su relevancia actual es, por tanto, de nicho: muestra un experimento de compresión agresiva de un MoE muy grande y sirve de referencia técnica sobre formatos exóticos de cuantización, no como artefacto de despliegue inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con componentes DSpark y tablas Engram; arquitectura exacta no disponible |
| Parametros totales | no disponible (el repo pesa 156,1 GB en cuantización 2 bits + tensores retenidos; el recuento de parámetros no se indica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los tensores Engram de la fuente permiten al menos entradas de aproximadamente un millón de tokens en pruebas privadas del autor) |
| Tipos de cuantizacion | Expertos enrutados: EXL3 2 bits variante MCG (trellis int16 de tiles 16x16, escalas float16 con signo). Tensores retenidos: MLX original (puente 4 bits para w1/w3 y 5 bits para w2) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (expertos en formato EXL3 personalizado; resto en MLX); incluye hybrid-index.json, audit-final.json y source/ con configuración, tokenizer y checksums de la fuente |

## Arquitectura y entrenamiento
El modelo subyacente es Decodificación un MoE de DeepSeek (familia V4.1 Flash) con 40 capas y 384 expertos enrutados por capa, además de expertos compartidos, routers, atención, embeddings y cabeza de salida, más pesos de imagen y tres bloques DSpark y tablas Engram. Este repositorio no entrena nada: convierte las matrices de expertos enrutados del release MLX de OrcaRouter (que ya usaba cuantización afín de 4 bits para w1/w3 y 5 bits para w2) a 2 bits EXL3 MCG mediante un trellis de tiles de 16x16 con dos escalas float16 con signo (suh y svh) y un escalar int32 que identifica el codebook. No se usó datos de calibración en la conversión.

Los errores de la cuantización se acumulan, al partir ya de pesos MLX cuantizados y no de los originales. Cada matriz convertida se representa con cuatro tensores bajo el nombre de módulo original: trellis (int16, [in/16, out/16, 32]), suh y svh (float16, [in] y [out]) y mcg (int32 escalar). El autor verifica que están las 46.080 matrices y que todos los ficheros coinciden con el SHA-256 registrado en la conversión, pero no se ejecutó ningún benchmark ni se conoce la pérdida de calidad respecto a la fuente.

## Capacidades
- Generación de texto en inglés y chino con arquitectura MoE de gran escala.
- Razonamiento y conocimiento general heredados del modelo DeepSeek original (no verificados en este repositorio).
- Comportamiento "uncensored": los mecanismos de rechazo fueron eliminados aguas arriba mediante abliteration; este repositorio no los restaura.
- Procesamiento de entradas muy largas: en pruebas privadas del autor el modelo localizó cadenas plantadas en diez entradas de hasta aproximadamente un millón de tokens, gracias a las tablas Engram (proporcionadas aparte).
- Soporte multimodal eventual mediante los pesos de imagen retenidos, sin confirmación de funcionamiento.
- Tool calling y agentes: no confirmados en este repositorio.
- Requiere un runtime EXL3 personalizado; los motores estándar no lo cargan.

## Casos de uso
- Investigación de formatos de cuantización: util para medir el impacto real de bajar expertos MoE a 2 bits EXL3 y construir kernels propios de decodificación MCG contra la referencia de ExLlamaV3.
- Integración en motores propios de inferencia: equipos que mantienen un runtime EXL3 custom pueden incorporar el repositorio como capa de compresión de expertos y usar los tensores MLX retenidos para el resto de la red.
- Experimentos de contexto extremo: las tablas Engram permiten probar recuperación de información en ventanas de cerca de un millón de tokens siempre que se copien los dos ficheros fuente de 110,9 GB.
- Evaluación de seguridad y alineación: útil para estudiar la eliminación de rechazos en un MoE grande y medir sus efectos con arneses propios.
- Docencia de inferencia cuantizada: muestra un ejemplo completo de representación trellis con escalas por fila/columna y auditoría SHA-256 reproducible.
- Benchmarking interno de precisión mixta: al combinar 2 bits EXL3 para expertos y formatos MLX para atención y embeddings, sirve para comparar variantes de precisión en la práctica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Según el autor, no se ejecutó ningún benchmark y la pérdida de calidad frente a la fuente es desconocida. Sí se documentan métricas de conversión: error relativo L2 mediano del 26,18 % de los pesos decodificados frente a los pesos MLX decodificados, y coincidencia de productos de entre el kernel independiente y ExLlamaV3 en 960 matrices muestreadas dentro de un 0,081 %.

## Requisitos de hardware
- VRAM: el repositorio pesa 156,1 GB; añadiendo las tablas Engram de la fuente (110,9 GB) se superan los 267 GB, y hace falta memoria adicional para escalas, activaciones y atención (cifra final no disponible).
- GPU recomendadas: no disponible; por capacidad de memoria, configuraciones multigpu de alta gama o nodos con varios aceleradores de gran memoria son plausibles, pero no hay validación documentada.
- GPU de consumo: no cabe en una RTX 4090 ni en tarjetas de 24-32 GB.
- Despliegue: vLLM, SGLang, Transformers, MLX y ExLlamaV3 no están soportados; se requiere un runtime EXL3 propio para los expertos y un cargador MLX o equivalente para el resto.
- Latencia y throughput: no disponibles; el autor solo menciona seis comprobaciones funcionales cortas superadas en un motor privado.

## Comparativa con modelos similares

| Modelo | Formato | Tamano repo | Licencia | Cargable en motores estandar | Notas |
|---|---|---|---|---|---|
| takmal/DeepSeek-V4.1-Flash-1214-abliterated-experts-EXL3-2bit | Expertos EXL3 2 bits + resto MLX | 156,1 GB (+110,9 GB Engram) | MIT | No | Requiere runtime propio; sin benchmarks |
| orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-MLX (fuente) | MLX 4/5 bits | no disponible | no disponible | Si (MLX) | Modelo base del repositorio, también abliterated |
| ExLlamaV3 (referencia de formato) | EXL3 3-8 bits tipico | no disponible | no disponible (licencia del proyecto) | Si (ExLlamaV3) | Los formatos 2 bits EXL3 fuera de variantes estándar pueden requerir runtime propio |

## Limitaciones y advertencias
- No es un artefacto listo para producción: no lleva cargador, los motores estándar no lo cargan y faltan dos ficheros de la fuente (tablas Engram, 110,9 GB) sin los cuales el modelo está incompleto.
- Calidad desconocida: no hay benchmarks y el error relativo de pesos es del 26,18 %; el propio autor advierte que el error de pesos no equivale a pérdida de precisión, pero tampoco la mide.
- Los efectos de la cuantización MLX 4/5 bits y de la conversión EXL3 2 bits se acumulan.
- Riesgo de alucinación elevado en entradas largas (más de un millón de tokens no verificados públicamente) y en tareas de razonamiento.
- Sesgos del modelo DeepSeek original, agravados por la abliteration, que elimina los rechazos y puede aumentar la generación de contenido dañino.
- Idiomas: solo inglés y chino; no hay soporte documentado de castellano.
- Licencia MIT, pero el crédito del modelo es de DeepSeek y del release modificado de OrcaRouter; el repositorio no está afiliado a ninguna de las partes y el aviso de responsabilidad del usuario es explícito.
- El repositorio tiene 0 descargas y 0 likes; no existe validación de la comunidad.
- Los datos de configuración en source/ describen la fuente, no los tensores convertidos, por lo que no sirven para deducir dimensiones correctas de los expertos.

## Enlaces
- Hugging Face: https://huggingface.co/takmal/DeepSeek-V4.1-Flash-1214-abliterated-experts-EXL3-2bit
- Modelo fuente (MLX): https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-MLX
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia: archivo LICENSE en el repositorio de Hugging Face
