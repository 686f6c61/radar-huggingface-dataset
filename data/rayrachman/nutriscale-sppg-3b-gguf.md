# rayrachman/nutriscale-sppg-3b-gguf

## Resumen

Nutriscale SPPG 3B (GGUF) es un modelo de lenguaje especializado en nutrición y seguridad alimentaria en indonesio, desarrollado por Moch Rayhan Aulia Rachman (usuario `rayrachman` en Hugging Face). Se trata de un fine-tuning mediante QLoRA de `Qwen2.5-3B-Instruct` de Unsloth, orientado a alimentar el asistente de IA de la plataforma Nutriscale SPPG (*Satuan Pelayanan Pemenuhan Gizi*), un sistema de análisis nutricional y operaciones de seguridad alimentaria.

El modelo resuelve tres problemas concretos: responder consultas sobre composición nutricional ancladas en la Tabla de Composición de Alimentos de Indonesia (TKPI, más de 1.200 registros) sin inventar valores numéricos, ofrecer guías operativas de seguridad alimentaria (umbrales de temperatura, monitorización de almacenamiento, estándares AKG) y traducir comandos en lenguaje natural a cargas JSON deterministas para ejecución en base de datos mediante tool calling.

Su relevancia radica en que demuestra cómo un modelo pequeño (3.085.938.688 parámetros) cuantizado en 4 bits puede desplegarse en CPU o hardware ligero para tareas RAG y agentes estructurados en un dominio vertical, con una huella de disco de aproximadamente 1,93 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), fine-tuning QLoRA |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la documentación; el ejemplo de uso fija `n_ctx=2048` |
| Tipos de cuantizacion | Q4_K_M (4 bits) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen2.5-3B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-3B-Instruct`, un transformer decoder-only denso de la familia Qwen2.5 con 3,09 mil millones de parámetros. Sobre esa base se aplicó un fine-tuning con QLoRA de rango `r=16` y `lora_alpha=16`, entrenado en una GPU NVIDIA T4 utilizando la librería Unsloth. El resultado se exportó a GGUF en cuantización Q4_K_M para inferencia en CPU y entornos locales ligeros.

El conjunto de entrenamiento es `rayrachman/nutriscale-sppg-dataset`, compuesto por pares de pregunta-respuesta RAG sobre la tabla TKPI indonesia, guías de seguridad alimentaria de SPPG e instrucciones de tool calling con salida JSON estructurada. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. El modelo emplea la plantilla de chat estándar ChatML de Qwen2.5.

## Capacidades

- Generación de texto en indonesio con foco en dominio nutricional y de seguridad alimentaria.
- RAG anclado a la tabla TKPI: responde consultas de energía, proteínas, grasas, carbohidratos y porción comestible (`%BDD`) citando los registros proporcionados en el contexto.
- Tool calling estructurado: convierte comandos en lenguaje natural (programar menús diarios, registrar temperaturas de cocción o almacenamiento) en objetos JSON válidos según el esquema de herramientas de Nutriscale.
- Guía operativa de seguridad alimentaria: umbrales de mantenimiento en caliente (`>= 60 °C`), monitorización dos veces al día de congelador, refrigerador y almacenes seco y húmedo, y estándares AKG por grupo objetivo.
- Razonamiento multi-paso limitado a flujos de agente simples (consulta RAG + generación de payload JSON).
- Capacidades multilingües: únicamente indonesio declarado; no se documenta soporte fiable de otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente nutricional de atención al público: el modelo responde consultas sobre composición de alimentos indonesios citando los registros TKPI inyectados en el contexto, lo que permite construir un chatbot de consulta nutricional con trazabilidad de la fuente.
- Registro automatizado de menús: a partir de una instrucción en indonesio como "programa el menú del lunes", el modelo emite un JSON determinista que puede insertarse directamente en la base de datos de la plataforma SPPG.
- Monitorización de temperaturas en cocinas: el operador dicta la temperatura de cámara o de mantenimiento en caliente y el modelo genera el payload de registro, validando contra el umbral de `>= 60 °C` para alimentos calientes.
- Cumplimiento de estándares AKG: el modelo calcula y explica las recomendaciones dietéticas por grupo objetivo usando las guías inyectadas en el contexto, útil para auditores y responsables de menús escolares o comunitarios.
- Pipeline RAG en producción: al ser un GGUF Q4_K_M de menos de 2 GB, puede desplegarse en servidores sin GPU para servir consultas de bajo volumen con latencia aceptable vía `llama.cpp` o `llama-cpp-python`.
- Integración como agente de base de datos: el tool calling JSON permite encadenar el modelo con funciones de backend (programación de menús, registro de temperaturas) en flujos de agente de un solo paso.
- Despliegue en entornos con recursos limitados: adecuado para instalaciones locales en centros SPPG con hardware modesto donde no es viable un modelo de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en Q4_K_M (tamaño del archivo ~1,93 GB más overhead de contexto y KV cache).
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA T4, y la inferencia es viable en GPU consumer de gama baja (por ejemplo, GTX 1650, RTX 3050) o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM; también en CPU con 4-8 GB de RAM.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf rayrachman/nutriscale-sppg-3b-gguf --jinja`), `llama-cpp-python`, y cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui). No se documenta compatibilidad con vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nutriscale SPPG 3B (GGUF) | 3,09 B | No disponible (ejemplo con `n_ctx=2048`) | Apache 2.0 | GGUF Q4_K_M | Fine-tuning QLoRA de Qwen2.5-3B-Instruct, dominio nutrición indonesia |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (según documentación de Qwen2.5) | Apache 2.0 | Safetensors, GGUF | Modelo base generalista; sin especialización nutricional ni tool calling de dominio |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens (según documentación de Llama 3.2) | Llama 3.2 Community License | Safetensors, GGUF | Modelo generalista multilingüe; no especializado en TKPI ni SPPG |
| Gemma 2 2B Instruct | 2,61 B | 8.192 tokens (según documentación de Gemma 2) | Gemma Terms of Use | Safetensors, GGUF | Modelo generalista; sin adaptación a dominio nutricional indonesio |

La ventaja diferencial de Nutriscale SPPG 3B es la especialización vertical en TKPI y seguridad alimentaria indonesia con salida JSON determinista; su desventaja es el alcance restringido al indonesio y la ausencia de benchmarks públicos comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado solo con datos indonesios de nutrición, puede presentar sesgos de dominio y de idioma.
- Riesgo de alucinación: el modelo está diseñado para responder anclado al contexto TKPI, pero no se han publicado evaluaciones cuantitativas de fidelidad; en ausencia de contexto puede generar valores nutricionales plausibles pero incorrectos.
- Limitaciones de contexto e idioma: solo se declara indonesio; el ejemplo de uso fija `n_ctx=2048`, lo que limita la cantidad de registros TKPI que caben en una consulta RAG.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: el modelo está especializado en un dominio muy concreto (SPPG/TKPI) y no debe usarse como asistente generalista; la salida JSON debe validarse contra el esquema antes de ejecutarla en base de datos; no hay benchmarks públicos que respalden el rendimiento en tareas fuera del dominio.
- El modelo tiene 0 likes y 409 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/rayrachman/nutriscale-sppg-3b-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/rayrachman/nutriscale-sppg-dataset
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct
- GitHub del desarrollador: https://github.com/rayrachman
- Unsloth: https://github.com/unslothai/unsloth
- Plataforma Nutriscale SPPG (enlace citado en la model card): https://streamlit.app
