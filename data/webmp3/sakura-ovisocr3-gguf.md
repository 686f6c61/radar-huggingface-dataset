# webmp3/Sakura-OvisOCR3-GGUF

## Resumen

Sakura-OvisOCR3-GGUF es una recuantización comunitaria en formato GGUF del modelo ATH-MaaS/OvisOCR3, un modelo multimodal orientado a OCR y comprensión de documentos. Lo publica el usuario webmp3 bajo el paraguas "Sakura", y no constituye un lanzamiento oficial del autor original. El modelo parte de una arquitectura denominada `qwen3_5` con aproximadamente 0,75 mil millones de parámetros (752.393.024 según los safetensors del modelo base), lo que lo sitúa en la gama ultraligera y lo hace apto para inferencia en CPU y GPU de consumo.

El interés práctico de esta ficha reside en que ofrece seis niveles de cuantización (Q2_K a Q8_0) más un proyector visual F16 independiente, todo derivado de un GGUF F16 intermedio publicado por mradermacher. El modelo base es un ajuste fino de Qwen/Qwen3.5-0.8B según la model card, y está pensado para tareas de lectura de texto en imágenes y documentos en inglés y chino.

Es relevante ahora porque permite desplegar un pipeline de OCR multimodal en hardware muy modesto (menos de 1 GB de pesos en Q4_K_M), con API compatible con OpenAI a través de llama.cpp. No obstante, el autor advierte explícitamente de que la entrada de imagen no ha sido probada en esta release y de que no se reclama ningún benchmark de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal con proyector visual) |
| Parametros totales | 752.393.024 (~0,75 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa -c 8192) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (más proyector visual F16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `qwen3_5`, con 0,9 B de parámetros declarados en la descripción general y 752.393.024 parámetros reales en los safetensors del modelo base. Se trata de un modelo multimodal: el repositorio incluye un proyector visual (`OvisOCR3.mmproj-f16.gguf`, 0,2 GB) que se carga junto al modelo de lenguaje para habilitar la entrada de imágenes. El modelo base declarado es Qwen/Qwen3.5-0.8B con relación `finetune`, es decir, OvisOCR3 sería un ajuste fino de esa base orientado a OCR.

Sobre el entrenamiento no hay información en la model card: no se especifican tokens, composición del dataset, ni si hubo RLHF o DPO. La recuantización se realizó por la ruta de "requantización de GGUF existente" partiendo del fichero F16 de mradermacher, sin calibrar con matrices de importancia (se solicitó pero no estaba disponible para la ruta cualificada), por lo que se usó cuantización normal. El autor documenta que llama.cpp mantiene algunos tensores (por ejemplo, pesos de normalización) en mayor precisión, de modo que cada fichero contiene una mezcla de tipos que se detalla en la model card.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`).
- OCR y comprensión de documentos e imágenes, presumiblemente su función principal dado el nombre del modelo base.
- Entrada multimodal de imágenes mediante el proyector visual `mmproj-f16.gguf`.
- Soporte multilingüe limitado a inglés y chino.
- Compatible con endpoints (tag `endpoints_compatible`) y con la API compatible con OpenAI de llama-server.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede extraer texto de imágenes de documentos en inglés y chino, adecuado para archivos históricos o facturas donde no se requiere un OCR de altísima precisión y se prefiere un modelo pequeño desplegable localmente.
- Procesamiento por lotes en CPU: con Q4_K_M (0,5 GB) cabe en servidores sin GPU y permite procesar grandes volúmenes de imágenes con llama.cpp, reduciendo coste frente a APIs externas.
- Asistente de lectura de capturas en aplicaciones de escritorio: integrado vía llama-server con API compatible con OpenAI en `http://127.0.0.1:8080/v1`, se puede conectar a un front-end que describa o transcriba imágenes pegadas por el usuario.
- Extracción de texto en pipelines de accesibilidad: convertir imágenes de texto en texto plano para lectores de pantalla en entornos con recursos limitados.
- Prototipado rápido de productos OCR: la variedad de cuantizaciones permite probar desde Q2_K (0,4 GB) para entornos muy restringidos hasta Q8_0 (0,8 GB) para mayor fidelidad, sin cambiar de modelo.
- Despliegue en dispositivos edge o portátiles: el tamaño reducido y el soporte de Ollama y LM Studio facilitan pruebas en máquinas de desarrollo con versiones de llama.cpp que soporten la arquitectura `qwen3_5`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ningún benchmark de código, perplejidad ni puntuación de calidad, y que la única verificación realizada es que cada fichero se carga en llama.cpp y genera texto una vez.

## Requisitos de hardware

- VRAM estimada: entre 0,4 GB (Q2_K) y 0,8 GB (Q8_0) para los pesos, más 0,2 GB del proyector visual F16 si se usa entrada de imagen; el overhead de contexto y de llama.cpp añade un margen adicional.
- GPU recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), LM Studio y Ollama. Se requiere una build de llama.cpp que soporte la arquitectura `qwen3_5`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sakura-OvisOCR3-GGUF (este) | ~0,75 B | no disponible | en, zh | Apache 2.0 | GGUF |
| ATH-MaaS/OvisOCR3 (base) | ~0,75 B | no disponible | en, zh | Apache 2.0 | safetensors |
| Qwen/Qwen3.5-0.8B (base del finetune) | ~0,8 B | no disponible | no disponible | no disponible | safetensors |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La entrada de imagen no ha sido probada en esta release según el autor; el uso multimodal es, por tanto, experimental.
- No se reclama ningún benchmark de calidad, perplejidad ni evaluación de OCR; el rendimiento real es desconocido.
- La recuantización se hizo sin calibración con matrices de importancia, lo que puede degradar la calidad en las cuantizaciones más agresivas (Q2_K, Q3_K_M).
- Solo soporta inglés y chino; no hay soporte declarado de castellano.
- Requiere una build de llama.cpp que soporte la arquitectura `qwen3_5`; versiones antiguas fallarán al cargar el modelo.
- No es un lanzamiento oficial del autor original; los autores upstream conservan su licencia y atribución.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del proyector visual por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-OvisOCR3-GGUF
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Model card del modelo base en el commit referenciado: https://huggingface.co/ATH-MaaS/OvisOCR3/blob/17f255e2c8ae6d18d5d5edb0a474bd4ed39aef90/README.md
- Base del finetune: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/OvisOCR3-GGUF
