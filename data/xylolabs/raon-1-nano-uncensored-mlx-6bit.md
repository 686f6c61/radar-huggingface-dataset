# Xylolabs/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano Uncensored MLX 6-bit es una variante cuantizada y modificada del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs (el repositorio aparece también bajo la cuenta hletrd en los enlaces internos de la model card). El modelo base es un transformer de 3.130.797.136 parámetros (aproximadamente 3,1 mil millones) desarrollado por KRAFTON, orientado a generación de texto conversacional en coreano e inglés. Esta versión concreta aplica dos transformaciones: la eliminación de la dirección de rechazo (refusal direction) de los pesos, lo que da lugar a la etiqueta "abliterated"/"uncensored", y la conversión a formato MLX de 6 bits para su uso con la librería mlx-lm en hardware Apple Silicon.

El resultado es un modelo de 2,69 GB que, según la model card, mantiene una divergencia KL de 0,009804 frente a los pesos BF16 originales en WikiText-2, con una concordancia top-1 del 93,67 %, y una tasa de rechazo del 0,5 % en HarmBench y del 0,0 % en Alpaca con el modo de razonamiento desactivado. La ventana de contexto declarada en la tabla de hardware es de 256K tokens.

Su relevancia es doble: por un lado, ofrece una alternativa ligera y ejecutable en local para desarrolladores que trabajan en Mac con memoria unificada; por otro, ejemplifica la práctica del "abliteration" aplicada a modelos pequeños, con las implicaciones éticas y de seguridad que ello conlleva. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque las modificaciones introducidas deben valorarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base KRAFTON/Raon-1-nano; sin bloque MTP en esta conversión) |
| Parametros totales | 3.130.797.136 (aproximadamente 3,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 6 bits en formato MLX (el repositorio incluye la etiqueta 4-bit, pero el nombre y la tarjeta indican 6-bit) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-nano es un transformer de aproximadamente 3,1 mil millones de parámetros. La model card de esta variante no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información correspondería a la tarjeta del modelo original de KRAFTON, que no se incluye en la información proporcionada. La conversión a MLX 6-bit elimina el bloque MTP (multi-token prediction) presente en el modelo original, según se indica explícitamente en la tarjeta.

La innovación técnica principal de esta publicación es el proceso de "abliteration": se identifica una dirección de rechazo en el espacio de activaciones y se elimina de los pesos, de modo que el modelo deja de producir negativas sistemáticas ante ciertas peticiones. La tarjeta reporta métricas de fidelidad frente al BF16 original (KL y top-1 en WikiText-2, chat y conjunto held-out), lo que permite evaluar la degradación introducida por la cuantización. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Modo de razonamiento activado por defecto (el modelo "piensa" antes de responder); puede desactivarse mediante `enable_thinking: false` en la configuración de la plantilla de chat.
- Razonamiento de varios pasos y respuestas encadenadas gracias al modo thinking.
- Generación de código y matemáticas: capacidad esperable por el tamaño del modelo base, aunque no se aportan benchmarks específicos en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no documentadas explícitamente; el modo thinking facilita razonamiento multi-paso, pero no se confirma integración con frameworks de agentes.
- Multilingüismo limitado a coreano e inglés según los metadatos.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Asistente conversacional local en Mac: con 2,69 GB de pesos, el modelo cabe holgadamente en cualquier Mac con memoria unificada de 16 GB o más, permitiendo un chatbot privado sin conexión a internet.
- Prototipado rápido de aplicaciones de chat en coreano e inglés: mlx-lm ofrece comandos `generate` y `chat` que permiten iterar sobre prompts en minutos sin infraestructura de GPU dedicada.
- Generación de texto creativo sin filtros: la eliminación de la dirección de rechazo permite explorar narrativa, guiones o contenido de ficción que modelos alineados rechazarían por defecto.
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio para medir el efecto del abliteration sobre la tasa de rechazo (0,5 % en HarmBench) y la calidad (KL de 0,0098 frente a BF16).
- Evaluación de cuantización MLX: útil para comparar la fidelidad de 6 bits frente al BF16 original en tareas de generación y chat, con métricas reproducibles publicadas.
- Procesamiento de documentos largos en local: la ventana de 256K tokens permite resumir o extraer información de textos extensos en un Mac Studio con memoria suficiente.
- Educación y demos offline: al no requerir GPU NVIDIA ni servicios en la nube, es adecuado para talleres y entornos con hardware Apple.

## Benchmarks y rendimiento

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | 7-question answer check | HarmBench refused | Alpaca refused |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| hletrd MLX 6-bit | 2,69 GB | 0,009804 | 93,67 % | 0,021895 | 93,00 % | 0,010994 | 93,75 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores miden fidelidad frente a los pesos BF16 originales y tasas de rechazo, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 2,69 GB para los pesos en 6 bits MLX; el consumo real en inferencia depende de la longitud de contexto y del tamaño del KV cache. Con 256K tokens de contexto el KV cache puede crecer de forma significativa.
- Hardware recomendado según la model card: Mac Studio M5 Max (36 GB, 48 GB, 64 GB, 128 GB) y Mac Studio M5 Ultra (96 GB, 256 GB, 512 GB), todos con contexto de 256K.
- Cabe en GPU de consumo: no aplica directamente, ya que el formato MLX está pensado para Apple Silicon; en Mac con chip M-series de gama alta (M5 Max o superior) funciona sin problemas. En Macs con menos memoria unificada también cabría el modelo, aunque con contextos más cortos.
- Opciones de despliegue: mlx-lm (versión 0.32.2 recomendada en la tarjeta), con `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del chip Apple Silicon y del contexto utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-MLX-6bit | 3,1 B | 256K | MLX 6-bit | Apache 2.0 | Abliterated, solo Apple Silicon |
| KRAFTON/Raon-1-nano (base) | 3,1 B | no disponible | safetensors BF16 | Apache 2.0 (según metadatos) | Modelo original alineado |
| Alternativas de ~3B tipo Llama 3.2 3B o Qwen2.5 3B | ~3 B | 128K (típico) | safetensors, GGUF, MLX | Licencias variables | No disponibles en la información proporcionada para comparación directa |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El proceso de abliteration elimina la dirección de rechazo, lo que reduce drásticamente las negativas de seguridad (0,5 % en HarmBench, 0,0 % en Alpaca) y puede producir contenido dañino, ofensivo o ilegal si se le solicita. No es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a un modelo de 3,1 B: la capacidad de razonamiento y de conocimiento factual es limitada en comparación con modelos de mayor tamaño.
- Idiomas soportados únicamente coreano e inglés; el rendimiento en castellano no está garantizado ni documentado.
- La cuantización a 6 bits introduce una degradación medible (KL de 0,0098 en WikiText-2, top-1 del 93,67 %) que puede afectar a tareas sensibles a la precisión.
- El bloque MTP se ha eliminado en esta conversión, por lo que no se dispone de decodificación multi-token especulativa.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA ni a servidores x86 convencionales sin reconversión.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede acarrear riesgos reputacionales y legales según la jurisdicción; conviene revisar los avisos en `NOTICE` y `LICENSES/`.
- El repositorio muestra discrepancias menores entre etiquetas (4-bit) y nombre/tarjeta (6-bit), lo que conviene verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentación de MLX: https://github.com/ml-explore/mlx
- Benchmarks completos (referenciados en la tarjeta): BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE dentro del repositorio del modelo
