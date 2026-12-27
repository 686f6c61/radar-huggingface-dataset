# webmp3/Sakura-Agent-Venus-35BA3B-GGUF

## Resumen

Sakura-Agent-Venus-35BA3B-GGUF es una conversión comunitaria a formato GGUF del modelo inclusionAI/Agent-Venus-35BA3B, un modelo multimodal de mezcla de expertos (MoE) desarrollado por el Venus Team de Ant Group. El modelo base, de 35.000 millones de parámetros totales y 3.000 millones activos, está ajustado a partir de Qwen4-35B-A3B y está orientado al uso de herramientas, ficheros, navegadores y aplicaciones de escritorio.

La relevancia de esta conversión radica en que permite ejecutar el modelo en llama.cpp, con cuantizaciones que van de Q4_K_M (33,6 GB) a IQ2_XS (23,0 GB), e incluye un proyector de visión (mmproj) en F16 de 0,9 GB para entrada de imágenes. Además, incorpora una tabla de n-gramas por capa de 11,5 GB que llama.cpp puede leer desde disco en lugar de cargarla en memoria, lo que reduce de forma significativa la memoria RAM o VRAM necesaria.

El repo ha registrado 8.937 descargas en dos días desde su creación el 23 de diciembre de 2026, lo que refleja el interés por disponer de una versión ejecutable localmente de un modelo de agentes multimodal de tamaño medio. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con bloque de predicción multi-token y tensores de hiper-conexión |
| Parametros totales | 35.000 millones (56.376.690.560 según metadatos del Hub para los pesos completos) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M, IQ3_XXS, IQ2_XS; proyector de visión en F16; tabla n-gramas en IQ4_NL |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); versión BF16 en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos multimodal con 35.000 millones de parámetros totales y 3.000 millones activos por token, clasificado con la etiqueta qwen4_moe. Incluye bloques específicos: una tabla de n-gramas por capa (11,5 GB en todos los ficheros), tensores de hiper-conexión y un bloque de predicción multi-token. Está ajustado a partir de Qwen4-35B-A3B para operar con herramientas, ficheros, navegadores y aplicaciones de escritorio, lo que implica datos de entrenamiento orientados a agentes y llamadas a herramientas.

La cuantización se realizó con `llama-quantize` sin modificar de llama.cpp b13642, partiendo de una conversión BF16 propia (repositorio Sakura-Agent-Venus-35BA3B-BF16-GGUF). La matriz de importancia (imatrix) proviene de unsloth/Qwen4-35B-A3B-GGUF, es decir, se calculó sobre el modelo base Qwen4-35B-A3B y no sobre Agent-Venus. La tabla de n-gramas se convirtió por separado con la librería ggml de la misma build y se unió con `llama-gguf-split`. El proyector de visión se convirtió directamente a F16 desde los pesos originales. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas básicas (el autor verificó 17 × 23 = 391 en los tres ficheros).
- Generación de código (el autor verificó un prompt de Python).
- Entrada de imagen mediante el proyector de visión mmproj (pipeline image-text-to-text); no se midió su funcionamiento.
- Uso de herramientas (tool use / function calling), según las etiquetas y la descripción del modelo base; no verificado en esta conversión.
- Operación sobre ficheros, navegadores y aplicaciones de escritorio, según la model card original.
- Modo agente y razonamiento multi-paso, heredado del ajuste del modelo base.
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Agentes de automatización de escritorio: el modelo está ajustado específicamente para operar aplicaciones y ficheros, por lo que puede integrarse en bucles agente que lean el estado de la interfaz y emitan acciones.
- Automatización de navegador: tareas de navegación web multi-paso con selección de elementos y rellenado de formularios, aprovechando la ventana de contexto de al menos 32.768 tokens.
- Atención al cliente multilingüe en inglés y chino: conversaciones multi-turno con contexto amplio, con la ventaja de poder ejecutarse localmente sin enviar datos a terceros.
- Asistente de análisis de documentos con imágenes: combinación del proyector de visión con el modelo de texto para extraer información de capturas, diagramas o documentos escaneados.
- Generación de código asistida por herramientas: pipelines de CI/CD donde el modelo invoca herramientas y valida resultados, beneficiándose de la cuantización Q4_K_M para despliegues con poca memoria.
- Orquestación de agentes en local con llama.cpp: servidor `llama-server` con API compatible, útil en entornos aislados o sin acceso a la nube.
- Extracción estructurada de información de interfaces: reconocimiento de elementos de UI mediante imagen y generación de comandos de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre esta conversión cuantizada. La model card incluye una figura con resultados de los modelos originales Agent-Venus (125BA6B y 35BA3B) en 8 de 20 benchmarks de capacidad y seguridad, pero explícitamente indica que no se midieron sobre estos ficheros cuantizados. Tampoco se midió la divergencia KL respecto al original, ni las llamadas a herramientas, ni la entrada de imagen, ni la velocidad.

La única verificación publicada por el autor es que los tres ficheros completaron correctamente tres prompts cortos (inglés, alemán y Python) en CPU y respondieron 391 a la pregunta «Was ist 17 mal 23?» con límite de 300 tokens.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que la memoria necesaria equivale aproximadamente al tamaño del fichero sin la tabla de n-gramas (columna «Without the n-gram table»), más el contexto, siempre que llama.cpp lea la tabla desde el SSD. Es decir: 22,1 GB para Q4_K_M, 14,6 GB para IQ3_XXS y 11,5 GB para IQ2_XS. No se han medido consumos reales.
- GPU recomendadas: no disponibles en la información (no se especifican modelos concretos como A100, H100 o RTX 4090).
- ¿Cabe en GPU consumer? Con 22,1 GB para Q4_K_M, no cabe en tarjetas de 16 GB cómodamente; IQ3_XXS (14,6 GB) e IQ2_XS (11,5 GB) sí podrían caber en tarjetas de 16 GB y 12 GB respectivamente, siempre añadiendo el contexto. No confirmado por el autor.
- Opciones de despliegue: llama.cpp (requiere build b13642 o posterior), `llama-server` con `--jinja`; con `-hf` descarga el proyector de visión automáticamente. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Comando de referencia: `llama-server -hf webmp3/Sakura-Agent-Venus-35BA3B-GGUF:Q4_K_M --jinja -c 32768 --temp 1.0 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sakura-Agent-Venus-35BA3B-GGUF | 35B totales / 3B activos | no disponible (uso a 32.768) | Apache 2.0 | GGUF en Hub, llama.cpp | Conversión comunitaria de Agent-Venus |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos originales en Hub | Modelo base oficial |
| Sakura-Agent-Venus-35BA3B-BF16-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF BF16 en Hub | Misma conversión sin cuantizar |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible en la información | Hub | Modelo base del que deriva Agent-Venus |

No se dispone de comparativas de rendimiento con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La verificación del autor es básica (tres prompts y una pregunta aritmética en CPU); no mide calidad ni diferencia respecto al original (KL divergence).
- La matriz de importancia procede de Qwen4-35B-A3B, no de Agent-Venus, por lo que la cuantización no está optimizada para las capas ajustadas del modelo final.
- La tabla de n-gramas ocupa 11,5 GB en todos los ficheros; si llama.cpp no la lee desde disco, se carga íntegra en memoria.
- IQ2_XS implica, según el autor, «una pérdida clara de calidad».
- No verificado: tool calls, entrada de imagen y velocidad de inferencia.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos no cuantificados en la información disponible.
- Licencia Apache 2.0, permisiva para uso comercial; conservar atribuciones a Venus Team (Ant Group), Qwen y Unsloth.
- Requiere llama.cpp b13642 o posterior; versiones anteriores pueden no soportar los tensores especiales (hiper-conexión, predicción multi-token, n-gramas).

## Enlaces

- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-Agent-Venus-35BA3B-GGUF
- Versión BF16 GGUF: https://huggingface.co/webmp3/Sakura-Agent-Venus-35BA3B-BF16-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Qwen4-35B-A3B con imatrix (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
