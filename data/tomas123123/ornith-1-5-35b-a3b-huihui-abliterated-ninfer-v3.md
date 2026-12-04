# tomas123123/Ornith-1.5-35B-A3B-huihui-abliterated-ninfer-v3

## Resumen

Ornith-1.5-35B-A3B-huihui-abliterated-ninfer-v3 es un contenedor de pesos en formato propietario NInfer v3 publicado por el usuario tomas123123, derivado de la versión abliterated (sin alineamiento de rechazo) del modelo Ornith-1.5-35B-A3B de ornith-ai, a su vez pasado por el proceso de abliteración de huihui-ai. No se trata de un modelo nuevo ni de un reentrenamiento: el autor indica explícitamente que la conversión parte de un contenedor v2 previo y solo modifica el layout del contenedor y el cableado de componentes, sin tocar los valores de los pesos ni añadir datos de entrenamiento.

La arquitectura subyacente es un transformer híbrido de tipo MoE con 40 capas: 10 capas de atención completa y 30 capas con atención lineal GDN (Gated DeltaNet), 40 expertos con 8 activos por token, dimensión oculta 2048 y un vocabulario de 248.320 tokens. Incluye además una torre de visión de 27 capas y cabeceras auxiliares para decodificación especulativa (MTP, DFlash y una cabecera de propuesta LmHead). El contexto lógico declarado es de 262.144 tokens.

Su relevancia es fundamentalmente práctica: empaqueta un modelo MoE de 36,61 B parámetros en 21,21 GiB con una media de 4,98 bits por parámetro, lo que permite servirlo en una única RTX 3090 de 24 GB con ventanas de 131.072 tokens. Es un artefacto orientado a despliegue en hardware de consumo, no un checkpoint para entrenamiento o fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (10 capas de atención completa + 30 capas de atención lineal GDN), 40 capas, más torre de visión de 27 capas |
| Parametros totales | 36,61 B (suma de 940 tensores) |
| Parametros activos | Aproximadamente 3 B por token (40 expertos, 8 activos) |
| Longitud de contexto | 262.144 tokens lógicos; 131.072 tokens de ventana residente en GPU en el despliegue validado |
| Tipos de cuantizacion | Mezcla interna: q4_g64_fp16, q5_g64_fp16, q6_g64_fp16, q8_g32_fp16, bf16 y fp32; media de 4,98 bits por parámetro |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Contenedor propietario `.ninfer` (NInfer v3), no safetensors ni GGUF |
| Dimension oculta | 2048 |
| Vocabulario | 248.320 tokens |
| Tamano del repositorio | 22,8 GB (archivo principal de 22.791.114.843 bytes, 21,21 GiB) |
| Componentes incluidos | text, vision, mtp, dflash, proposal |
| Modelo base | huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated |

## Arquitectura y entrenamiento

La arquitectura es un MoE híbrido de 40 capas que alterna 10 capas de atención completa con 30 capas de atención lineal GDN, una variante de atención lineal con estado recurrente que reduce el coste de memoria KV en secuencias largas. Cada capa MoE dispone de 40 expertos con 8 activos por token, lo que sitúa la computación efectiva en torno a 3 B parámetros por token pese a los 36,61 B totales. La dimensión oculta es 2048 y el vocabulario alcanza los 248.320 tokens. Se añade una torre de visión de 27 capas para entrada multimodal de imágenes.

No hay entrenamiento nuevo en este artefacto. El autor documenta una cadena de procedencia en tres niveles: el modelo arquitectónico original de ornith-ai, la versión abliterated de huihui-ai y, finalmente, la conversión de formato realizada aquí. El contenedor incluye metadatos de procedencia que indican `upgraded_from: {version: 2, model_id: qwen3.6-35b-a3b, weights_id: groupwise-int}` y `objects: 940`, lo que confirma que se trata de una actualización de layout desde un contenedor v2 y no de un proceso de entrenamiento. No se dispone de información sobre el volumen de tokens de preentrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original.

La innovación técnica destacable está en el empaquetado y en las cabeceras de decodificación especulativa: el contenedor integra una cabecera MTP (multi-token prediction), una cabecera DFlash de 6 capas en Q8 y una cabecera de propuesta LmHead en Q4, lo que permite activar decodificación especulativa con `--spec dflash --draft-tokens 11`, `--spec mtp --draft-tokens 8` o `--lm-head-draft`. La asignación de precisión es selectiva: los expertos MLP van en Q4, la embeddings del vocabulario en Q8 (0,503 GiB), la cabeza de salida en Q6 (0,37 GiB) y las cabeceras MTP/DFlash en Q8.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Ornith-1.5.
- Comprensión de imágenes mediante la torre de visión de 27 capas integrada en el contenedor.
- Decodificación especulativa con tres rutas alternativas (DFlash, MTP y propuesta LmHead), orientada a reducir latencia de decodificación.
- Uso como backend de agentes y conversaciones de contexto largo gracias a los 262.144 tokens lógicos.
- Capacidad de ejecución en una sola GPU de consumo mediante cuantización mixta agresiva.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking) en la información disponible.
- El proceso de abliterated elimina el comportamiento de rechazo del modelo original, lo que afecta a la generación de contenido sensible.

## Casos de uso

- Asistente conversacional local en una RTX 3090: el contenedor de 21,21 GiB permite servir un modelo de 36,61 B parámetros en 24 GB de VRAM con ventana de 131.072 tokens, adecuado para un asistente personal autoalojado sin dependencia de API externa.
- Procesamiento de documentos largos en chino e inglés: con 262.144 tokens de contexto lógico y atención lineal GDN en 30 de las 40 capas, el coste de memoria KV crece de forma más contenida que en un transformer denso equivalente, lo que facilita el análisis de contratos, informes o bases de código extensas.
- Análisis de imágenes con descripción textual: la torre de visión integrada permite tareas de captioning, extracción de información de capturas o moderación de contenido visual, aunque el autor solo la ha validado con la torre residiendo en CPU.
- Backend de agentes con decodificación especulativa: las cabeceras DFlash y MTP permiten acelerar la generación en bucles de agente donde la latencia por token es crítica, configurando `--spec dflash --draft-tokens 11`.
- Generación de contenido sin restricciones de alineamiento: el proceso de abliterated hace que el modelo no aplique rechazos, útil en entornos de investigación sobre comportamiento de modelos o en aplicaciones creativas donde el filtrado previo resulta limitante, siempre con revisión humana.
- Despliegue en estaciones de trabajo Windows con GPU única: el motor de referencia es un binario sm_86 para Windows, lo que encaja en flujos de trabajo de investigación que no disponen de clústeres Linux con A100 o H100.
- Evaluación comparativa de formatos de cuantización: al documentar la asignación de bits por componente, el contenedor sirve como referencia para estudiar el impacto de cuantizar expertos en Q4 frente a embeddings en Q8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de despliegue en una RTX 3090 de 24 GB:

| Metrica | Valor |
|---|---|
| Carga de pesos | 20,0 GiB en 14,0 s (1,42 GiB/s) |
| Ventana residente maxima validada | 131.072 tokens |
| Ventana de 200.192 tokens en 24 GB | No arranca (requiere 3,56 GB de reserva, disponibles 2,99 GB) |
| Runtime GPU1 (dflash draft11 + vision) | 2,53 GiB, 680 MiB libres |
| Runtime GPU0 (vision en CPU) | 2,41 GiB, 420 MiB libres |
| Memoria de la torre de vision | 2.717.041.152 B requeridos frente a 2.660.618.240 B disponibles en el modo con menos margen |

## Requisitos de hardware

- VRAM estimada para inferencia: 21,21 GiB de pesos más overhead de runtime; en la configuración validada, 2,41-2,53 GiB adicionales de runtime por GPU.
- GPU recomendadas: RTX 3090 de 24 GB (sm_86) es la única arquitectura validada por el autor. Ada (RTX 4090) y Blackwell no están verificadas.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB con ventana de 131.072 tokens. En 24 GB no es posible una ventana residente de 200K.
- Configuración multi-GPU: el autor documenta un despliegue con dos RTX 3090, una para texto con DFlash y otra con la torre de visión en CPU y `--cuda-graph-allowance-mib 320`.
- Opciones de despliegue: exclusivamente el motor NInfer (build sm_86 para Windows, repositorio Ambolio/ninfer-4090-windows, licencia Apache-2.0). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- Latencia y throughput: no se proporcionan cifras de tokens por segundo en la información disponible. La decodificación especulativa con DFlash (11 tokens de borrador) y MTP (8 tokens) está pensada para reducir la latencia de decode.
- Almacenamiento: 22,8 GB de repositorio más el archivo de sumas de verificación SHA256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-huihui-abliterated-ninfer-v3 | 36,61 B totales, ~3 B activos | 262.144 | MIT | `.ninfer` (NInfer v3) | 12 descargas, 0 likes |
| huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated | 35,95 B | no disponible | MIT | safetensors (presumiblemente) | Modelo base directo |
| ornith-ai/Ornith-1.5-35B-A3B | 35 B clase A3B | 262.144 | no disponible | no disponible | Modelo arquitectónico original |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamaño similar con contexto largo) no está disponible en la información proporcionada. La diferencia principal frente a sus predecesores es el formato: este contenedor solo es utilizable con el motor NInfer, mientras que los modelos base emplean formatos estándar.

## Limitaciones y advertencias

- Solo se ha validado en sm_86 (RTX 3090 de 24 GB); las arquitecturas Ada y Blackwell no están probadas y pueden requerir recálculo de la cuenta de VRAM.
- En tarjetas de 24 GB no es posible mantener una ventana residente de 200K tokens; las secuencias que exceden los 131.072 tokens recurren a la memoria del host (16 GiB de pool KV), con la consiguiente caída de velocidad en textos largos.
- La torre de visión solo se ha verificado con residencia en CPU; el modo con residencia en GPU tiene un margen de memoria muy ajustado (falla con 56 MiB menos de lo requerido).
- El formato `.ninfer` es propietario y solo lo carga el motor NInfer; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en infraestructura existente.
- El tamaño del archivo no es múltiplo de 512 bytes porque procede de una actualización in situ de un contenedor v2; el autor advierte de que no debe usarse para comparaciones byte a byte con la versión v2.
- El proceso de abliterated elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible o inapropiado sin filtro; el repositorio está etiquetado como `not-for-all-audiences`.
- No se ha realizado evaluación de tasa de rechazo ni de alineamiento de seguridad; la responsabilidad de cumplimiento recae en el desplegador.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- El modelo tiene 12 descargas y 0 likes, sin validación independiente por parte de la comunidad.
- La licencia MIT del contenedor no exime de las obligaciones derivadas de la licencia del modelo base, que no se detalla en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tomas123123/Ornith-1.5-35B-A3B-huihui-abliterated-ninfer-v3
- Modelo base directo: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo arquitectónico original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor de inferencia NInfer (build sm_86 para Windows): https://github.com/Ambolio/ninfer-4090-windows
- Sumas de verificación SHA256: incluidas en el repositorio como `SHA256SUMS.txt`
