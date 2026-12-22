# reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF

## Resumen

DualMind-TKD-Agentic-1.7B-GGUF es un modelo de lenguaje conversacional de 1.720.574.976 parametros (aproximadamente 1,7B), publicado por el usuario reaperdoesntknow en Hugging Face. Se distribuye exclusivamente en formato GGUF, lo que lo hace directamente ejecutable con llama.cpp y compatible con el ecosistema de inferencia local. Los metadatos del Hub lo etiquetan como derivado de la familia Qwen3, y el autor indica que el ajuste fino y la conversion a GGUF se realizaron con Unsloth.

El modelo esta orientado a tareas agenticas, segun su nombre y la etiqueta "conversational". Al tratarse de una publicacion de la comunidad, no hay model card extendida ni documentacion tecnica sobre datos de entrenamiento, regimen de licencia o evaluaciones. Su relevancia practica radica en que ofrece un checkpoint pequeno y cuantizado, ejecutable en hardware de consumo, para prototipado rapido de agentes y flujos conversacionales con llama.cpp.

El repositorio ocupa 8,7 GB e incluye tres cuantizaciones: Q4_K_M, Q6_K y Q8_0. Las descargas registradas (3484) y la actualizacion mas reciente (diciembre de 2026) indican un uso activo dentro de la comunidad, aunque con muy baja interaccion social (1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (familia indicada por etiquetas; detalles no disponibles) |
| Parametros totales | 1.720.574.976 (aprox. 1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint de la familia Qwen3, segun la etiqueta `qwen3` del Hub, y fue ajustado y convertido a GGUF con Unsloth, herramienta que optimiza el entrenamiento y la cuantizacion de modelos de lenguaje. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT especifico.

El sufijo "TKD" y el termino "Agentic" en el nombre sugieren un ajuste orientado a razonamiento multi-paso o uso como agente, pero el autor no documenta la metodologia. Tampoco se indica si el modelo conserva las capacidades de razonamiento extendido de la familia Qwen3 (etiquetas think) o si las ha modificado durante el ajuste. No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del Hub.
- Orientacion a flujos agenticos y razonamiento multi-paso, inferida del nombre "Agentic" (no documentada formalmente).
- Compatibilidad con llama.cpp mediante la interfaz `llama-cli` y el flag `--jinja` para plantillas de chat.
- Posible soporte de plantillas de chat estructuradas al usar `--jinja`, lo que habilita tool calling si la plantilla subyacente de Qwen3 lo contempla (no confirmado en la model card).
- Capacidades multilingues: no disponibles.
- Vision, audio: no disponibles; la model card menciona `llama-mtmd-cli` como ejemplo generico, pero no confirma que este checkpoint sea multimodal.

## Casos de uso

- Prototipado de agentes locales: el modelo puede ejecutarse con llama.cpp en equipos de consumo y usarse como nucleo de un agente sencillo con bucle de razonamiento y llamadas a herramientas, gracias a su tamano reducido y a la compatibilidad con `--jinja`.
- Asistentes conversacionales en local: adecuado para chatbots de proposito general en entornos sin GPU dedicada, usando la cuantizacion Q4_K_M para minimizar el uso de memoria.
- Automatizacion de tareas de texto en pipelines internos: generacion de resumenes, reescritura y clasificacion simple integradas en scripts mediante la CLI de llama.cpp.
- Educacion y experimentacion: util como modelo de referencia para estudiar ajustes finos de la comunidad sobre Qwen3 y comparar cuantizaciones (Q4_K_M frente a Q6_K y Q8_0) en terminos de calidad y velocidad.
- Despliegue en entornos con restricciones de red: al ser un GGUF autocontenido, puede distribuirse y ejecutarse sin acceso a APIs externas, util en entornos aislados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tres niveles de cuantizacion, lo que permite medir el impacto de la precision en tareas agenticas concretas antes de elegir un despliegue definitivo.
- Base para ajuste adicional: al ser un modelo pequeno, puede servir como punto de partida para LoRA o ajustes especificos en dominios concretos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB con Q4_K_M, 1,7-2,0 GB con Q6_K y 2,0-2,5 GB con Q8_0, incluyendo overhead de contexto (estimacion basada en el numero de parametros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o GPUs integradas con memoria compartida pueden ejecutarlo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y en CPU con RAM suficiente (8 GB o mas recomendables).
- Opciones de despliegue: llama.cpp (documentado por el autor con `llama-cli --jinja`), Ollama (compatible con GGUF), y cualquier runtime que consuma GGUF como LM Studio o kobold.cpp. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,7B, se espera una generacion fluida en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B-GGUF | 1,7B | no disponible | no disponible | GGUF | Ajuste comunitario sobre Qwen3 |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen3) | safetensors, GGUF | Modelo base oficial de Alibaba |
| Llama 3.2 1B | 1,2B | 128K (segun documentacion oficial) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de Meta para tamano similar |
| Gemma 3 1B | 1B | 32K (segun documentacion oficial) | Gemma Terms of Use | safetensors, GGUF | Alternativa de Google |

La comparativa se basa en caracteristicas generales de la categoria; no hay datos de rendimiento del modelo evaluado para comparar numericamente.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, sesgos, ni evaluaciones, lo que dificulta estimar su fiabilidad en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen3 y la del ajuste antes de desplegarlo.
- Riesgo de alucinacion: al ser un modelo de 1,7B, la tasa de errores factuales es previsiblemente alta en tareas complejas; no hay mediciones que lo cuantifiquen.
- Contexto desconocido: no se indica la longitud de contexto soportada, por lo que no se recomienda asumir ventanas largas sin pruebas.
- Idiomas no confirmados: aunque la familia Qwen3 es multilingue, no hay confirmacion de que el ajuste conserve esas capacidades.
- Etiquetas think: no se confirma si el modelo mantiene el modo de razonamiento extendido de Qwen3 ni como se activa.
- Modelo de la comunidad: no cuenta con soporte oficial ni mantenimiento garantizado; la ultima actualizacion es de diciembre de 2026 y el autor no documenta cambios.
- Cuantizaciones limitadas: solo se ofrecen Q4_K_M, Q6_K y Q8_0; no hay versiones de menor precision (Q2, Q3) para entornos muy restringidos.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF
- Listado de modelos del autor: https://huggingface.co/models?author=reaperdoesntknow
- Unsloth (herramienta de ajuste y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
