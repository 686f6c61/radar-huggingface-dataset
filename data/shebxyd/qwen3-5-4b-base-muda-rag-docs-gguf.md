# shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs-GGUF

## Resumen

Qwen3.5-4B-Base-Muda-RAG-Docs-GGUF es una cuantizacion oficial en formato GGUF (Q4_K_M) del modelo documental silencioso shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs, publicado por el usuario shebxyd. Se trata de un ajuste fino sobre una base Qwen3.5-4B orientado a tareas de generacion aumentada por recuperacion (RAG) y a la produccion de documentos estructurados (JSON, APA7, DOCX, PPTX, XLSX) mediante un protocolo de "modelo mudo" que evita texto conversacional y emite unicamente llamadas a herramientas y JSON puro.

El modelo cuenta con 4.205.751.296 parametros en pesos completos y se distribuye en un unico archivo GGUF de 2,55 GB, lo que permite ejecutarlo en CPU o en GPU de consumo con llama.cpp u Ollama. Su relevancia actual radica en que combina un tamano pequeno (4B) con soporte explicito de tool calling y salidas estrictas, lo que lo hace adecuado para pipelines de automatizacion documental donde la latencia y el coste importan mas que la capacidad conversacional.

La ficha se centra en la version cuantizada; los detalles de entrenamiento, metricas y pesos en BF16 se remiten al modelo base del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B, ajuste fino documental) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor sugerido en la configuracion de llama-server) |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-4B-Base-Muda-Q4_K_M.gguf`, 2,55 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3.5 con 4B de parametros, sobre el que el autor ha realizado un ajuste fino especializado en tareas documentales y RAG. El modelo base declarado es shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs, del que esta version es una cuantizacion Q4_K_M. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable es el denominado "protocolo mudo" (silent-agent / modelo-mudo): el modelo esta disenado para no emitir texto conversacional y responder exclusivamente con llamadas a herramientas en etiquetas tool_call y JSON puro, siguiendo un system_prompt especifico incluido en `protocol_spec.json`. Se recomienda una temperatura entre 0,0 y 0,15 para mantener la estrictez de las salidas. No se han documentado innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto con enfoque en salidas estructuradas (JSON puro sin texto conversacional).
- Tool calling / function calling mediante etiquetas tool_call.
- Generacion de documentos en formatos DOCX, PPTX y XLSX.
- Formateo academico APA7.
- Soporte de RAG (generacion aumentada por recuperacion) como caso de uso principal.
- Modo agente silencioso (silent-agent / modelo-mudo) orientado a automatizacion multi-paso.
- Capacidades multilingues limitadas a espanol e ingles.
- No se ha documentado soporte de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Automatizacion de informes en APA7: el modelo puede recibir contexto recuperado via RAG y devolver citas y estructura academica en JSON, lo que permite integrarlo en pipelines de generacion de bibliografias y documentos academicos sin post-procesado conversacional.
- Generacion de documentos Office: con tool calling puede emitir llamadas para crear o rellenar archivos DOCX, PPTX y XLSX, siendo util en flujos de back-office donde se requiere producir entregables estructurados a partir de datos recuperados.
- Agente silencioso en pipelines RAG: al no emitir texto conversacional, encaja en cadenas donde el orquestador espera unicamente JSON o tool_call, reduciendo errores de parseo y coste de tokens.
- Extraccion estructurada de informacion: a partir de documentos recuperados, el modelo puede devolver campos en JSON estricto, adecuado para tareas de normalizacion de datos y llenado de formularios.
- Asistente interno de documentacion tecnica: para consultas sobre manuales o bases de conocimiento en espanol e ingles, con respuestas en formato estructurado que alimentan interfaces o bases de datos.
- Integracion en CI/CD de generacion documental: al ejecutarse en GGUF sobre llama.cpp u Ollama, puede desplegarse en contenedores ligeros para generar changelogs, actas o resumenes estructurados en cada build.
- Chatbot de atencion al cliente con salida controlada: en escenarios donde la respuesta debe ser una accion (tool_call) en lugar de texto libre, el modelo evita respuestas ambiguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB para el archivo Q4_K_M, mas overhead de contexto (estimacion de 3 a 4 GB con contexto de 8192 tokens).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama; compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-Muda-RAG-Docs-GGUF | 4,2B | 8192 | Apache-2.0 | GGUF Q4_K_M | Ajuste documental silencioso, tool calling, JSON |
| Qwen3.5-4B (base generico) | 4B | no disponible | no disponible | safetensors/GGUF | Base sin ajuste documental |
| shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs | 4,2B | no disponible | Apache-2.0 | safetensors (BF16) | Version completa sin cuantizar |

No se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier LLM de 4B; el modo silencioso reduce texto libre pero no elimina errores en campos JSON.
- Limitaciones de contexto: la ventana sugerida es de 8192 tokens; no se documenta soporte para contextos mayores.
- Idiomas: solo espanol e ingles; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; revisar obligaciones de la licencia.
- Caveats de produccion: requiere usar el system_prompt exacto de `protocol_spec.json` y temperaturas bajas (0,0 a 0,15); desviarse puede romper el formato de salida. El modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay validacion comunitaria.
- La cuantizacion Q4_K_M puede degradar la precision estructural de JSON/APA7 frente al modelo en BF16.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs-GGUF
- Modelo base (BF16): https://huggingface.co/shebxyd/Qwen3.5-4B-Base-Muda-RAG-Docs
