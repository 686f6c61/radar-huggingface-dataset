# Xylolabs/INTELLECT-4-GGUF

## Resumen
INTELLECT-4-GGUF es la conversión a formato GGUF (cuantización Q8_0) del modelo INTELLECT-4 de Prime Intellect, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo Mixture-of-Experts (MoE) con 284.334.567.511 parámetros totales (aproximadamente 284B), de los cuales 13B están activos según la model card del modelo base. El modelo original se obtuvo por post-entrenamiento de DeepSeek-V4-Flash-Base y está diseñado específicamente para trabajo agéntico de larga duración (long-horizon agentic work).

El modelo es relevante porque introduce un enfoque nativo de "recursive language model" (RLM): opera escribiendo Python en un kernel persistente, llama herramientas desde código, compacta su propio contexto para superar la ventana y delega subtareas a sub-agentes. La versión GGUF de Xylolabs pesa 305,07 GB repartidos en ocho ficheros y reproduce el siguiente token del modelo MXFP8 original con una coincidencia top-1 del 97,5%.

Esta ficha documenta la variante cuantizada en GGUF publicada por Xylolabs, si bien recurre a la información del modelo base cuando la tarjeta de la cuantización no ofrece el dato. La licencia es MIT, tanto para el modelo base como para esta conversión.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); tags de la model card indican `deepseek_v4` |
| Parametros totales | 284.334.567.511 (~284B) |
| Parametros activos | 13B (según model card de INTELLECT-4) |
| Longitud de contexto | 32.768 tokens en el ejemplo de arranque con `-c 32768`; la model card indica que Q8_0 cabe en un Mac Studio de 512 GB con contexto 256K |
| Tipos de cuantizacion | Q8_0 (esta publicación); también existen NVFP4 y MLX 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (8 ficheros: `INTELLECT-4-Q8_0-00001-of-00008.gguf` a `-00008-of-00008.gguf`) |

## Arquitectura y entrenamiento
INTELLECT-4 es un modelo Mixture-of-Experts derivado de DeepSeek-V4-Flash-Base mediante post-entrenamiento realizado por Prime Intellect con sus herramientas `prime-rl` y `verifiers`. La arquitectura base corresponde a la familia DeepSeek-V4, con 284B parámetros totales y 13B activos por token. El modelo se entrena de forma nativa como *recursive language model* (RLM): actúa escribiendo Python en un kernel persistente, invoca herramientas desde código, compacta su propio contexto cuando excede la ventana disponible y delega subtareas a sub-agentes.

En cuanto a la cuantización Q8_0 publicada por Xylolabs, la model card documenta las métricas de fidelidad frente al modelo MXFP8 original: KL media de 0,0053 (WikiText-2: 0,0080; chat: 0,0034; texto reservado: 0,0044) y coincidencia top-1 media del 97,5%. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas concretas de RLHF o DPO. La model card sí menciona que el formato de prompt es propio de INTELLECT-4 (no el de DeepSeek-V4) y que la plantilla de chat del primer fichero incluye las herramientas.

## Capacidades
- Generación de texto conversacional y razonamiento general (pipeline `text-generation`, tag `conversational`).
- Trabajo agéntico de larga duración: el modelo está entrenado para sostener tareas multi-paso con un kernel de Python persistente.
- Llamada a herramientas desde código Python, no solo mediante tool calling estructurado. La model card aclara que las llamadas a herramientas se devuelven como texto.
- Compactación de contexto autónoma: el modelo puede resumir y comprimir su propio contexto para continuar más allá de la ventana nominal.
- Delegación a sub-agentes para dividir subtareas.
- Compatible con el harness Prime Agent (RLM) recomendado por el autor del modelo base.
- Compatible con `llama-server` mediante `--jinja --skip-chat-parsing`; la plantilla de chat del primer fichero reproduce los tokens del renderer del autor en 107 de 120 conversaciones de prueba.
- Capacidades multilingües: no disponible (los idiomas no se declaran en la información proporcionada).
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- Agentes de programación autónomos: el modelo puede ejecutar bucles de razonamiento-código-verificación en un kernel persistente, adecuado para tareas de refactorización o corrección de bugs en repositorios medianos.
- Orquestación de pipelines CI/CD con agentes: al devolver llamadas a herramientas como texto y soportar plantilla de chat con herramientas, puede integrarse en flujos que invocan compiladores, linters y ejecutores de tests.
- Investigación reproducible con sub-agentes: la capacidad de delegar subtareas permite dividir un experimento en consultas paralelas (extracción, análisis, redacción) coordinadas por un agente raíz.
- Tareas de conocimiento extensas con compactación de contexto: útil cuando el trabajo supera la ventana nominal de 32K o 256K tokens, ya que el modelo resume y comprime su propio estado.
- Asistentes técnicos de larga conversación: con `llama-server` y la plantilla correcta, sostiene sesiones multi-turno con razonamiento intermedio y respuesta final entre las marcas de contenido.
- Despliegue en hardware tipo Apple Silicon de gran capacidad: la model card indica que Q8_0 cabe en un Mac Studio de 512 GB con contexto 256K, lo que permite ejecutar el modelo en local sin GPUs de datacenter.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir fidelidad frente al MXFP8 original usando las métricas KL y top-1 publicadas.

## Benchmarks y rendimiento
La model card de INTELLECT-4 menciona una puntuación global de 54,3% (43,2% en código y 62,0% en trabajo de conocimiento) frente a seis modelos en una gráfica de Pareto coste-rendimiento. No se detallan los benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

La única tabla numérica completa proporcionada es la de fidelidad de la cuantización Q8_0 frente al modelo MXFP8 original:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 305,07 | 0,0080 | 0,0034 | 0,0044 | 0,0053 | 97,5% |

No se han publicado resultados de benchmarks por tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta cuantización.

## Requisitos de hardware
- VRAM estimada: descarga completa de 305,07 GB (ocho ficheros); la model card indica que el offload completo a GPU requiere 284 GiB más la caché KV.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Con 284 GiB de pesos en GPU se requiere hardware de gama alta tipo multi-GPU; la model card menciona explícitamente un Mac Studio de 512 GB con contexto 256K como configuración viable.
- Opción mixta GPU/CPU: añadiendo `-ot exps=CPU` se mantienen los expertos enrutados en RAM, lo que reduce la VRAM necesaria a costa de latencia.
- Cabe en GPU de consumo: no de forma íntegra con esta cuantización; la model card no documenta configuraciones en tarjetas de consumo individuales.
- Opciones de despliegue: `llama.cpp` (commit `80d05b1` o posterior), `llama-server` con `--jinja --skip-chat-parsing -ngl 99 -c 32768`. Formatos alternativos del mismo autor: NVFP4 y MLX 4-bit (para Apple Silicon).
- Latencia y throughput: no disponibles en la información proporcionada.

Comando de arranque documentado:

```bash
hf download Xylolabs/INTELLECT-4-GGUF --local-dir INTELLECT-4-GGUF
llama-server \
  -m INTELLECT-4-GGUF/INTELLECT-4-Q8_0-00001-of-00008.gguf \
  --jinja --skip-chat-parsing -ngl 99 -c 32768
```

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| INTELLECT-4-GGUF (Q8_0) | 284B totales / 13B activos | 32K en ejemplo; 256K en Mac Studio 512 GB | MIT | GGUF | Fidelidad top-1 97,5% frente a MXFP8 |
| INTELLECT-4 (MXFP8) | 284B / 13B activos | no disponible | MIT | MXFP8 | Modelo base de la cuantización |
| INTELLECT-4-BF16 | 284B / 13B activos | no disponible | MIT | BF16 | Versión BF16 publicada por Prime Intellect |
| DeepSeek-V4-Flash-Base | no disponible | no disponible | no disponible | no disponible | Modelo base del post-entrenamiento |

No se dispone de datos de benchmarks por tarea para comparar de forma cuantitativa con otras alternativas en la misma categoría.

## Limitaciones y advertencias
- Riesgo de alucinación: inherente a modelos de lenguaje; la model card no documenta mitigaciones específicas en la cuantización.
- Plantilla de chat específica: la model card advierte de que las versiones del primer fichero anteriores al 2026-12-27 llevaban la plantilla de DeepSeek-V4 y solo una de las dos marcas de fin, lo que producía prompts incorrectos y respuestas sin cierre. Hay que descargar de nuevo la primera parte si es anterior a esa fecha.
- Llamadas a herramientas en texto plano: `llama-server` devuelve las llamadas como texto, no como estructuras tipadas; el cliente debe parsearlas.
- Compatibilidad de servidor: la model card indica que `llama-server` alteró o eliminó campos en 13 de 120 conversaciones de prueba respecto al renderer del autor (por ejemplo, metadatos de mensaje o herramientas sin descripción).
- Descarga fragmentada: los ocho ficheros deben mantenerse juntos y cargarse solo el primero; no se pueden usar de forma aislada.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución manteniendo el aviso de copyright. La model card remite a `NOTICE` para avisos adicionales.
- Idiomas soportados no declarados: no se puede garantizar calidad en idiomas distintos del inglés sin evaluación propia.
- Cuantización Q8_0: la coincidencia top-1 del 97,5% implica que aproximadamente 1 de cada 40 tokens difiere del modelo original; esto puede acumularse en tareas agénticas largas.
- Requisitos de instalación: se requiere `llama.cpp` commit `80d05b1` o posterior para cargar correctamente la plantilla de chat.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF
- Modelo base (MXFP8): https://huggingface.co/PrimeIntellect/INTELLECT-4
- Versión BF16 del modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Cuantización NVFP4 del mismo autor: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit
- Guía de ejecución en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/intellect-4-gguf/
- Repositorio `ggml-org/llama.cpp`: https://github.com/ggml-org/llama.cpp
- Renderers de Prime Intellect: https://github.com/PrimeIntellect-ai/renderers
- Prime Agent (harness RLM): https://github.com/PrimeIntellect-ai/prime-agent
- `prime-rl`: https://github.com/PrimeIntellect-ai/prime-rl
- `verifiers`: https://github.com/PrimeIntellect-ai/verifiers
- Informe técnico de INTELLECT-4 (PDF): https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de INTELLECT-4: https://www.primeintellect.ai/blog/intellect-4
