# zgcagi/ZGCM-1.5-27B

## Resumen

ZGCM-1.5-27B es un modelo de lenguaje multimodal de 27.356.728.560 parametros (aproximadamente 27,4 mil millones) publicado por el usuario zgcagi en Hugging Face. Acepta entrada de texto e imagen y produce salida de texto, con una longitud de contexto declarada de 262.144 tokens. La arquitectura es `Qwen3_5ForConditionalGeneration`, descrita en la model card como un transformer hibrido de 64 capas que combina atencion lineal y atencion completa, junto con un codificador de vision.

El modelo se posiciona para tareas de razonamiento paso a paso, generacion de codigo, flujos agenticos con llamadas a herramientas y comprension de imagenes. Segun la model card, incorpora razonamiento nativo mediante etiquetas think, soporte de tool calling multi-paso y se puede servir con vLLM usando parsers de razonamiento y de llamadas a herramientas compatibles con la familia Qwen3.

Su relevancia practica radica en la combinacion de contexto muy largo (262.144 tokens), licencia Apache-2.0 y un tamano que permite despliegue en dos GPU de clase servidor con tensor parallelism 2 en bfloat16. No obstante, la informacion publica disponible es muy escasa: no hay detalles sobre el dataset de entrenamiento, no se han publicado resultados de benchmarks y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration`: transformer hibrido de 64 capas con atencion lineal y atencion completa, mas codificador de vision |
| Parametros totales | 27.356.728.560 (aproximadamente 27,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (la model card solo documenta bfloat16) |
| Idiomas soportados | ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modalidades | entrada de texto e imagen, salida de texto |
| Precision declarada | bfloat16 |
| Tamano del repositorio | 54,7 GB |

## Arquitectura y entrenamiento

La model card describe una arquitectura `Qwen3_5ForConditionalGeneration` de 64 capas que alterna atencion lineal y atencion completa, e incorpora un codificador de vision para procesar entradas de imagen. Esta combinacion de atencion hibrida suele emplearse para reducir el coste computacional en contextos largos manteniendo la capacidad de atencion global en determinadas capas, aunque la informacion proporcionada no detalla la distribucion exacta entre capas lineales y completas ni la dimension oculta o el numero de cabezas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones adicionales como decodificacion especulativa. La model card unicamente confirma la precision bfloat16, el soporte de contexto hasta 262.144 tokens y la integracion con parsers de razonamiento (`qwen3`) y de tool calling (`qwen3_coder`) en vLLM, lo que sugiere compatibilidad con el ecosistema de plantillas y formatos de la familia Qwen3.

## Capacidades

- Generacion de texto y razonamiento paso a paso mediante etiquetas think, con soporte de parser de razonamiento en vLLM.
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`).
- Generacion de codigo, incluyendo ejemplos como implementaciones de algoritmos (ordenacion topologica en el quickstart).
- Llamadas a herramientas y funciones (tool calling), con soporte de eleccion automatica de herramienta en vLLM.
- Flujos agenticos multi-paso y razonamiento encadenado.
- Procesamiento de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Conversacion multi-turno mediante plantilla de chat aplicada por el procesador.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: el modelo puede procesar hasta 262.144 tokens, lo que permite ingerir informes largos, manuales tecnicos o expedientes con figuras y tablas en una sola pasada sin troceado agresivo.
- Asistencia a desarrolladores en generacion de codigo: el quickstart muestra generacion de implementaciones de algoritmos; con tool calling puede integrarse en entornos que ejecutan tests y devuelven resultados al modelo para iterar.
- Agentes automatizados con multiples herramientas: gracias al soporte de tool calling multi-paso y al parser `qwen3_coder` en vLLM, se puede construir un agente que consulte APIs, ejecute comandos y encadene resultados.
- Atencion al cliente con contexto largo: la ventana de 262.144 tokens permite mantener historiales de conversacion muy extensos o adjuntar base de conocimiento en el propio contexto, aunque solo cubre ingles y chino.
- Extraccion de informacion de capturas de pantalla o documentos escaneados: la entrada multimodal permite enviar imagenes junto con instrucciones textuales para transcribir o estructurar datos.
- Razonamiento asistido en investigacion: el modo de razonamiento con etiquetas think facilita obtener cadenas de razonamiento auditables en tareas de analisis, aunque requiere validacion por el riesgo de alucinacion.
- Prototipado de pipelines multimodales en transformers: al usar `AutoModelForImageTextToText` y `AutoProcessor`, se puede integrar rapidamente en experimentos con `device_map="auto"`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 54,7 GB solo para pesos, mas memoria para el codificador de vision, cache KV y activaciones; en la practica se recomienda un margen adicional significativo, especialmente con contexto de 262.144 tokens.
- La model card sugiere servir con vLLM usando `--tensor-parallel-size 2`, lo que implica al menos dos GPU de clase servidor (por ejemplo, A100 80 GB o H100) para repartir los pesos en bfloat16.
- No cabe en GPU de consumo convencionales en bfloat16; seria necesario cuantizar, pero no se documentan formatos de cuantizacion oficiales (GGUF, AWQ, GPTQ) en la informacion disponible.
- Opciones de despliegue documentadas: vLLM (con `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`) y transformers con `AutoModelForImageTextToText`.
- No se documentan opciones para llama.cpp, Ollama o TGI, ni datos de latencia o throughput.
- La cache KV para 262.144 tokens puede ser muy costosa en memoria; no se especifican tecnicas de atencion eficiente mas alla de la atencion lineal hibrida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZGCM-1.5-27B | 27,4 mil millones | 262.144 | texto e imagen | Apache-2.0 | Hugging Face (zgcagi) |
| Alternativas de la familia Qwen3 (referencia por arquitectura) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos multimodales de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Informacion publica muy limitada: la model card no detalla dataset de entrenamiento, proceso de alineacion ni evaluaciones, lo que dificulta validar su calidad.
- Sin resultados de benchmarks publicados; no se puede confirmar su rendimiento frente a modelos establecidos.
- Idiomas soportados unicamente ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la ausencia de evaluaciones publicas.
- El modo de razonamiento con etiquetas think puede producir cadenas de razonamiento que no reflejen el proceso real ni garanticen correccion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar el archivo LICENSE del repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide su comportamiento.
- El contexto de 262.144 tokens implica un coste de memoria elevado; sin cuantizacion documentada, el despliegue en produccion requiere hardware de clase servidor.
- El identificador de arquitectura `qwen3_5` sugiere dependencia de una version especifica de transformers; verificar compatibilidad de la libreria antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/zgcagi/ZGCM-1.5-27B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentacion de vLLM: no disponible en la informacion proporcionada
- Paper o blog tecnico del modelo: no disponible
- Repositorio de codigo o demo: no disponible
