# William-WSDS/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha describe la conversión a GGUF publicada por William-WSDS bajo el identificador `William-WSDS/Qwen4-35B-A3B-GGUF`, pensada para el sistema operativo embraOS de Ward Software Defined Systems LLC. No se trata de un modelo nuevo: es el modelo original de Qwen convertido a formato GGUF y cuantizado a Q4_K_M con llama.cpp 1.1.1, sin fine-tuning ni matriz de importancia.

El modelo base emplea una arquitectura denominada `qwen4exp` en el convertidor, con 40 bloques y 256 expertos por bloque, de los que se activan 8 por token además de uno compartido. La ventana de contexto declarada es de 1.048.576 tokens. El repositorio pesa 37,0 GB y contiene dos ficheros: el modelo cuantizado y el proyector multimodal en F16, que permite el procesamiento de imágenes (pipeline `image-text-to-text`).

La relevancia de esta publicación es operativa: proporciona artefactos GGUF verificados por sha256, listos para servirse con llama.cpp 1.1.1 (la versión 1.1.0 no reconoce el modelo) y con soporte de visión a través del proyector `qwen3vl_merger`. La licencia es Apache-2.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen4exp`, 40 bloques, 256 expertos por bloque (8 activos + 1 compartido) |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | 8 de 256 expertos por bloque mas uno compartido (recuento exacto no disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Q4_K_M (modelo), Q5_0 (tabla de embeddings n-gram), F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp 1.1.1) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 bloques y 256 expertos por bloque, de los que se seleccionan 8 por token junto a un experto compartido. Una particularidad destacable es su tabla de embeddings n-gram por capa (`per_layer_token_embd.weight`, 160.003.584 filas de 128 dimensiones): el modelo consulta dieciséis filas por token y no realiza multiplicación matricial con la tabla. Diez de los bloques emplean atención dispersa con un indexador cuyas proyecciones permanecen en BF16.

La conversión se realizó con llama.cpp en la etiqueta `v1.1.1` a partir de la revisión `849378c8db0d4537b7c6731738147378729d8920` del modelo original, verificando el sha256 de cada fichero de pesos. El conversor requirió un alias de compatibilidad (`transformers.TokenizersBackend = transformers.PreTrainedTokenizerFast`) porque la versión de `transformers` fijada por llama.cpp 1.1.1 no reconoce la clase de tokenizador declarada por el modelo. No se aplicó fine-tuning, matriz de importancia ni modificación de la plantilla de chat. El bloque de predicción multi-token (`nextn_predict_layers = 1`) se incluye en el fichero pero llama.cpp 1.1.1 no lo utiliza al arrancar el servidor.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Procesamiento de imágenes mediante el proyector multimodal F16 (`qwen3vl_merger`), con un mínimo y máximo de 1.024 tokens por imagen en llama.cpp.
- Modo de razonamiento configurable mediante `reasoning_effort` con valores `low`, `high` y `xhigh` (por defecto `high`); se puede desactivar con `chat_template_kwargs: {"enable_thinking": false}`.
- Razonamiento multi-paso y respuesta con etiquetas think antes de la contestación final cuando el modo de razonamiento está activo.
- Soporte de plantilla de chat propia del modelo original, sin modificaciones.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: la ventana de 1.048.576 tokens permite mantener conversaciones o procesar documentos extensos sin truncamiento, adecuado para análisis de contratos, informes o bases de código completas.
- Análisis de documentos con imágenes: el proyector multimodal permite extraer información de capturas, diagramas o páginas escaneadas junto a texto, útil en digitalización de archivos y extracción de datos.
- Razonamiento configurable en producción: el parámetro `reasoning_effort` permite ajustar el coste computacional por consulta (nivel `low` para tareas simples, `xhigh` para problemas complejos), lo que facilita el control de latencia y recursos.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de 36 GB, puede servirse con llama.cpp en hardware de gama alta sin depender de servicios en la nube, útil para entornos con requisitos de privacidad.
- Integración en embraOS como modelo nativo: los ficheros están verificados por sha256 y pensados para el servidor llama.cpp integrado en la imagen del sistema operativo, lo que simplifica el despliegue en máquinas gestionadas por esa plataforma.
- Procesamiento por lotes de texto e imagen: mediante `llama-server` con `--mmproj` se pueden atender peticiones concurrentes de clasificación, resumen o extracción sobre entradas mixtas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para el fichero Q4_K_M (36.078.191.936 bytes) más unos 0,9 GB del proyector F16, además del espacio para la caché KV según la longitud de contexto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, requiere GPUs con al menos 40-48 GB de memoria para cargar el modelo completo, o bien ejecución parcial en CPU.
- Cabe en GPU de consumo: no con el modelo completo; sería necesario repartir capas entre GPU y CPU (offloading) o usar cuantizaciones más agresivas no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp 1.1.1 mediante `llama-server` con `--mmproj` y `--image-min-tokens 1024 --image-max-tokens 1024`; llama.cpp 1.1.0 no reconoce el modelo. No se indica compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota de compatibilidad: el código vectorial para BF16 de llama.cpp 1.1.1 existe en x86 desde AVX, pero no en Arm ni en x86 sin AVX; esto afecta a los 22 tensores que permanecen en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,4 mil millones | 1.048.576 | safetensors | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-GGUF (esta ficha) | 56,4 mil millones | 1.048.576 | GGUF Q4_K_M | Apache-2.0 | Hugging Face (William-WSDS) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ficheros son modificados: la conversión a GGUF y la cuantización Q4_K_M pueden alterar el comportamiento y reducir la precisión respecto al modelo original. El equipo Qwen no ha probado ni respaldado estos artefactos.
- El bloque de predicción multi-token se incluye pero no se usa con llama.cpp 1.1.1 según la configuración de embraOS, lo que genera un aviso de tensor no utilizado al cargar.
- Los 22 tensores en BF16 no tienen código vectorial en Arm ni en x86 sin AVX, lo que puede degradar el rendimiento en esas plataformas.
- El tokenizador requiere la versión de `transformers` adecuada o el alias de compatibilidad descrito; sin él, la conversión falla.
- El modo de razonamiento solo acepta `low`, `high` y `xhigh`; otros valores devuelven error HTTP 400 o 500 según el caso.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero "Qwen" es una marca de su propietario y Ward Software Defined Systems LLC no reclama titularidad sobre el modelo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/William-WSDS/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS
