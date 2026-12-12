# Userk21/OFFFELLIA_Falcon-H1R-7B-Heretic-V2_HORUS.gguf

## Resumen

OFFFELLIA_Falcon-H1R-7B-Heretic-V2_HORUS es un repositorio de cuantizaciones GGUF publicado por el usuario Userk21 en Hugging Face, derivado del modelo Falcon-H1R-7B-Heretic-V2 de netcat420. El repositorio no contiene un modelo original, sino una conversión a formato GGUF (aparentemente en cuantización Q8_0 según la línea de comandos de la model card) junto con documentación sobre un fork personalizado de llama.cpp denominado "Offline & Phosphor Green Edition". El tamaño del repositorio, 40,5 GB, es coherente con un artefacto de pesos cuantizados de gran volumen, aunque desproporcionado para un modelo de 7B en Q8_0 (que rondaría los 7-8 GB), lo que sugiere la presencia de múltiples ficheros o artefactos adicionales no detallados.

El modelo base, Falcon-H1R-7B, pertenece a la familia Falcon-H1 de Technology Innovation Institute (TII), una arquitectura híbrida que combina capas transformer con capas de espacio de estados (SSM) tipo Mamba-2. La variante "Heretic" hace referencia a un proceso de desalineación o eliminación de rechazos (abliteration) aplicado sobre el modelo original, orientado a reducir las negativas del modelo a peticiones sensibles. La model card del repositorio no documenta el proceso de entrenamiento, los datos utilizados ni las evaluaciones del modelo base.

La relevancia de esta ficha es limitada: se trata de un artefacto de cuantización de un modelo derivado, con documentación escasa y sin métricas publicadas. Su interés principal radica en la receta de compilación offline de llama.cpp con soporte Vulkan y en la configuración de servidor con soporte de agentes y herramientas, más que en las capacidades del modelo en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + SSM (familia Falcon-H1), según el modelo base; no confirmado en el repositorio |
| Parametros totales | 7B (según el nombre del modelo base); no confirmado en el repositorio |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 70.000 tokens en la configuración de servidor de ejemplo; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (según la línea de comandos); otras cuantizaciones no confirmadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la licencia MIT citada en la model card corresponde a llama.cpp, no al modelo) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo. Por el nombre del modelo base (Falcon-H1R-7B), se infiere que se trata de un modelo de la familia Falcon-H1 de TII, caracterizada por una arquitectura híbrida que intercala capas de atención transformer con capas de espacio de estados (SSM) del tipo Mamba-2, lo que reduce el coste computacional en contextos largos frente a un transformer puro. No obstante, esta información no está confirmada en el repositorio y debe tratarse como inferencia a partir de la nomenclatura.

El sufijo "Heretic" indica que el modelo base ha sido sometido a un proceso de abliteration o desalineación, una técnica que identifica y neutraliza las direcciones de activación asociadas al rechazo de peticiones para reducir la tasa de negativas del modelo. No se dispone de información sobre los datos de entrenamiento originales, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta el proceso de cuantización más allá del formato Q8_0 mencionado en la línea de comandos.

La parte técnica más documentada del repositorio es el fork de llama.cpp: compilación 100% offline (sin descargas en tiempo de build, sin verificación SHA256 remota, sin npm ci), eliminación de componentes PWA y service workers, y desactivación de pings externos hacia Hugging Face, el catálogo de llama.app y CDNs. El build de ejemplo usa Vulkan con LTO y optimizaciones nativas.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Falcon-H1R-7B, no verificadas en el repositorio.
- Modo de razonamiento: la configuración de servidor de ejemplo activa `--reasoning on`, lo que sugiere soporte de cadenas de razonamiento con etiquetas think, aunque no se documenta el formato exacto.
- Tool calling y function calling: la configuración de ejemplo activa `--agent` y `--tools all`, lo que indica soporte de herramientas en el servidor llama.cpp, no necesariamente capacidades nativas del modelo.
- Soporte de agentes y razonamiento multi-paso: habilitado a nivel de servidor mediante el flag `--agent` del fork.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.
- Integración con WebUI y proxy MCP: la configuración de ejemplo incluye `--webui-mcp-proxy`, lo que permite conectar herramientas vía Model Context Protocol.

## Casos de uso

- Despliegue local de un asistente conversacional: la configuración de ejemplo con contexto de 70.000 tokens y KV cache cuantizada en Q8_0 permite mantener conversaciones multi-turno largas en hardware de consumo con suficiente VRAM o con descarga de capas MoE a CPU.
- Servidor de agentes con herramientas: los flags `--agent`, `--tools all` y `--webui-mcp-proxy` permiten montar un endpoint compatible con OpenAI que ejecute llamadas a herramientas y agentes multi-paso, útil para prototipos de automatización.
- Experimentación con modelos desalineados: la variante Heretic permite estudiar el comportamiento de modelos con rechazos reducidos en entornos controlados de investigación sobre seguridad y alineación.
- Inferencia en hardware heterogéneo: el build con Vulkan y la opción `--n-cpu-moe` permiten repartir capas entre GPU y CPU, adecuado para estaciones de trabajo con GPU de gama media y mucha RAM.
- Compilación reproducible offline: la receta de compilación sin descargas de red es útil en entornos air-gapped o con requisitos estrictos de reproducibilidad y auditoría de dependencias.
- Evaluación comparativa de cuantizaciones: al ser un artefacto Q8_0, sirve como referencia de calidad casi sin pérdida frente a cuantizaciones menores del mismo modelo base en pruebas de perplexidad y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 7B en Q8_0 ocupa aproximadamente 7-8 GB de pesos; con KV cache Q8_0 para 70.000 tokens el consumo adicional puede ser de varios GB según la arquitectura híbrida.
- GPU recomendadas: no documentadas. Por tamaño, una RTX 4090 (24 GB) o A100/H100 permitirían cargar el modelo completo; una RTX 3090 o 4080 (16-24 GB) también sería suficiente para Q8_0 con contexto moderado.
- GPU de consumo: sí, cabe en GPUs de 12-16 GB en Q8_0 con contexto reducido; para contexto largo conviene cuantizar más los pesos o el KV cache.
- Opciones de despliegue: llama.cpp (fork documentado), llama-server con flags `--agent`, `--tools`, `--reasoning`, `--kv-unified`, `--fa on`; también debería funcionar con Ollama y otros frontends compatibles con GGUF, aunque no está verificado.
- Latencia y throughput: no disponibles. La configuración de ejemplo usa 6 hilos de CPU y 6 de batch, con `--parallel 1`, lo que sugiere despliegue en una sola estación de trabajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OFFFELLIA_Falcon-H1R-7B-Heretic-V2_HORUS | 7B (según nombre) | 70.000 en config de ejemplo | no disponible | GGUF | Cuantización Q8_0 de un derivado Heretic; sin benchmarks |
| Falcon-H1-7B (TII) | 7B | no disponible en esta ficha | Falcon-H1 license (no confirmada) | safetensors | Modelo base original de la familia híbrida |
| Modelos 7B transformer convencionales (p. ej. Llama 3.1 8B, Qwen2.5 7B) | 7-8B | 32K-128K | licencias permisivas | safetensors, GGUF | Referencia de comparación por tamaño y despliegue |

La comparación cuantitativa no es posible: no hay benchmarks publicados para este artefacto ni datos verificados del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentación del modelo base: no se especifican datos de entrenamiento, licencia, idiomas ni evaluaciones.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. La licencia MIT visible en la model card corresponde a llama.cpp, no al modelo.
- Riesgo elevado de alucinación y de comportamiento no alineado: la variante Heretic reduce los rechazos, lo que puede aumentar la probabilidad de respuestas dañinas o incorrectas sin salvaguardas.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos de género, raza, idioma o dominio.
- Contexto de 70.000 tokens solo verificado en la configuración de servidor de ejemplo; el contexto nativo real del modelo base no está confirmado.
- Tamaño del repositorio (40,5 GB) desproporcionado para un Q8_0 de 7B: puede contener múltiples ficheros o artefactos no descritos, lo que complica la descarga y el despliegue.
- Artefacto de cuantización de un tercero: no es el repositorio oficial del modelo, por lo que la integridad y la fidelidad de la conversión no están garantizadas por el autor original.
- El fork de llama.cpp elimina verificaciones SHA256 y descargas de red: conveniente para entornos offline, pero reduce las comprobaciones de integridad de dependencias.
- No apto para producción sin auditoría previa: sin benchmarks, sin licencia clara y con un proceso de desalineación aplicado, requiere evaluación propia antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Userk21/OFFFELLIA_Falcon-H1R-7B-Heretic-V2_HORUS.gguf
- Modelo original (netcat420): https://huggingface.co/netcat420/Falcon-H1R-7B-Heretic-V2
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
- ggml: https://github.com/ggml-org/ggml
- Blog llama.cpp v1.0.0: https://huggingface.co/blog/ggml-org/llama-cpp-v1
- Documentación de operaciones llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/ops.md
- API REST de llama-server: https://github.com/ggml-org/llama.cpp/issues/9291
- API lib llama: https://github.com/ggml-org/llama.cpp/issues/9289
