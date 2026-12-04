# openamer-max/openamer-max-ultra

## Resumen

OpenAmer-Max-Ultra es un ajuste fino mediante QLoRA del modelo Qwen2.5-32B-Instruct, desarrollado por el colectivo openamer-max dentro de su familia de modelos locales orientados a un asistente de escritorio. El modelo resuelve el problema de dotar de un comportamiento conversacional afinado en alemán, inglés y bosnio a un transformer denso de 32.760 millones de parámetros, manteniendo la licencia Apache-2.0 del modelo base y distribuyéndose principalmente como GGUF cuantizado en Q4_K_M para su uso con Ollama y llama.cpp.

La relevancia del modelo es doble: por un lado demuestra un flujo de trabajo de ajuste fino accesible (QLoRA de una época sobre 2.716 frases, con un pico de VRAM de 25,79 GB en una L40S) y, por otro, el propio autor documenta de forma inusualmente honesta que la escala de 32B no rinde mejor que sus etapas menores de 14B y 24B en su banco de pruebas interno de 45 casos. Es, por tanto, un caso de estudio sobre los límites del escalado cuando el volumen de datos de ajuste es reducido.

El modelo conserva la arquitectura Qwen2 con una longitud de contexto de 32.768 tokens (con un máximo medido de 30.067 tokens, el 92 % de la ventana) y se publica en un repositorio de 19,9 GB que incluye los pesos GGUF y un adaptador LoRA separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino QLoRA |
| Parametros totales | 32.763.876.352 (32,76B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (máximo medido: 30.067 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); QLoRA 4-bit NF4 durante el entrenamiento |
| Idiomas soportados | de, en, bs (entrenados); es y fr declarados en la model card; albanés entrenado pero excluido por errores de palabra |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (openamer-max-ultra-q4.gguf, 18,49 GB) y adaptador LoRA separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-32B-Instruct, un transformer denso con atención completa y RoPE, y aplica un ajuste fino supervisado mediante QLoRA con rango r=32, alpha=64, una sola época y cuantización de 4 bits NF4. El conjunto de entrenamiento consta de 2.716 frases (2.890 según la tabla de medición), un volumen muy reducido para un modelo de 32B, lo que el propio autor señala como causa directa de que la etapa Ultra no supere a las etapas Desktop (14,7B) y Pro (24B) de la misma familia. El pico de VRAM durante el entrenamiento fue de 25,79 GB sobre una NVIDIA L40S de 48 GB.

No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa. La innovación destacable no es arquitectónica sino de proceso: el autor publica un banco de pruebas interno de 45 casos que mide hechos concretos, seguimiento de formato, negaciones y honestidad ante preguntas sin respuesta conocida, y reporta los resultados de todas las etapas de la familia junto con el del modelo base sin entrenar. El adaptador se distribuye por separado del GGUF, lo que permite reutilizarlo sobre el modelo base original.

## Capacidades

- Generación de texto conversacional multi-turno en alemán, inglés y bosnio, con soporte declarado (aunque no verificado) para español y francés.
- Seguimiento de instrucciones y de formato, evaluado explícitamente en el banco de pruebas interno.
- Manejo de negaciones y respuestas de honestidad ante preguntas cuya respuesta no es conocida.
- Capacidad de contexto largo: ventana de 32.768 tokens con un máximo medido de 30.067 tokens.
- Integración con el asistente OpenAmer, que aporta 126 herramientas, interfaz de escritorio, entrada de voz y control de navegador; el modelo en sí no documenta soporte nativo de tool calling.
- Ejecución local sin cloud ni API key mediante Ollama y llama.cpp.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente de escritorio local: el modelo se integra en el agente OpenAmer sobre Ollama para ofrecer conversación y ejecución de herramientas sin conexión a la nube, aprovechando la licencia Apache-2.0 y el formato GGUF para un despliegue de un solo comando.
- Atención al cliente en alemán y bosnio: la ventana de 32.768 tokens permite mantener conversaciones multi-turno con historial extenso y documentación adjunta, en los idiomas para los que el ajuste está verificado.
- Generación de documentación técnica multilingüe: el modelo puede redactar y traducir entre de, en y bs, lo que encaja en equipos con documentación en estos tres idiomas.
- Prototipado de pipelines de ajuste fino: el adaptador LoRA publicado sirve como referencia reproducible para experimentar con QLoRA sobre Qwen2.5-32B en hardware de 48 GB.
- Procesamiento por lotes de textos largos: con 30.067 tokens medidos de contexto efectivo, es adecuado para resumir o extraer información de documentos extensos en local.
- Evaluación comparativa de escalado: útil como caso de estudio para investigadores que analizan por qué un modelo mayor con pocos datos de ajuste rinde peor que etapas menores de la misma familia.
- Despliegue en estaciones de trabajo con 22 GB de RAM: el GGUF Q4_K_M de 18,49 GB permite ejecución en CPU o GPU de gama alta de consumo sin infraestructura cloud.

## Benchmarks y rendimiento

El autor publica un banco de pruebas interno de 45 casos (no benchmarks estándar como MMLU o HumanEval) que mide hechos concretos, formato, negaciones y honestidad:

| Modelo | Parámetros | Prueba interna (45 casos) |
|---|---|---|
| Desktop | 14,70B | 44/45 (97,8 %) |
| Pro | 24,00B | 43/45 (95,6 %) |
| Phone | 3,09B | 43/45 (95,6 %) |
| Tab | 7,62B | 42/45 (93,3 %) |
| Ultra (este modelo) | 32,00B | 41/45 (91,1 %) |
| Watch | 0,60B | 37/45 (82,2 %) |
| Qwen2.5-14B sin entrenar | 14,7B | 22/45 (48,9 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte que 45 casos son una señal, no una prueba, y que la prueba no mide razonamiento libre ni contexto largo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB de RAM/VRAM con la cuantización Q4_K_M publicada (18,49 GB de pesos más overhead).
- GPU recomendadas: NVIDIA L40S (48 GB, usada para el entrenamiento), A100 o H100 para margen amplio; en consumo, RTX 4090 (24 GB) queda al límite y puede requerir offload parcial.
- Cabe en GPU de consumo: sí en RTX 4090 de 24 GB con Q4_K_M, aunque con poco margen; en GPUs de 16 GB o menos requiere offload a CPU.
- Opciones de despliegue: Ollama (`ollama run amersacirovic/openamer-max-ultra`), llama.cpp y el agente OpenAmer para Windows.
- Latencia y throughput: no disponible en la información proporcionada; el autor remite a su página de "Gerätepass" para tiempos de respuesta medidos por dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Prueba interna | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAmer-Max-Ultra | 32,76B | 32.768 | 41/45 | Apache-2.0 | GGUF + adaptador LoRA en HF |
| OpenAmer Desktop | 14,70B | no disponible | 44/45 | Apache-2.0 (familia) | familia OpenAmer |
| OpenAmer Pro | 24B | no disponible | 43/45 | Apache-2.0 (familia) | familia OpenAmer |
| Qwen2.5-32B-Instruct (base) | 32,76B | 32.768 | no disponible | Apache-2.0 | safetensors en HF |

La comparación más informativa es interna a la familia: Ultra, siendo la etapa de mayor tamaño, obtiene dos puntos menos que Desktop y uno menos que Pro en la prueba de 45 casos, lo que refleja la insuficiencia de datos de ajuste para 32B. Frente al Qwen2.5-32B-Instruct original no hay medición publicada en esta prueba.

## Limitaciones y advertencias

- El autor reconoce explícitamente que 32B no está justificado por el volumen de datos (2.716 frases) y que las etapas menores son más eficientes.
- La prueba interna de 45 casos es una muestra pequeña y no mide razonamiento libre ni contexto largo; no debe tomarse como evidencia de rendimiento general.
- Idiomas verificados solo de, en y bs; español y francés figuran en la model card pero no están comprobados, y el albanés se excluye por errores de palabra documentados.
- Riesgo de alucinación no cuantificado; el modelo hereda los sesgos de Qwen2.5-32B-Instruct y del corpus de ajuste.
- La model card incluye enlaces de descarga a un ejecutable de Windows y a un enlace de donaciones; conviene tratar el binario como software de terceros y verificar su procedencia antes de ejecutarlo.
- Licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantías ni evaluación de seguridad para producción.
- El contexto máximo medido (30.067 tokens) queda por debajo de la ventana nominal de 32.768, por lo que conviene no saturar el límite en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openamer-max/openamer-max-ultra
- Adaptador LoRA: https://huggingface.co/openamer-max/openamer-max-ultra-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Sitio web del proyecto: https://openamer-max.github.io
- Página de compatibilidad por dispositivo: https://openamer-max.github.io/geraetepass/
- Página de Android: https://openamer-max.github.io/android.html
- Código fuente del agente: https://github.com/openamer-max/openamer
- Repositorio del instalador: https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- API de traducción (138 idiomas): https://openamer-max-openamer-translate.hf.space/health
- Enlace de donaciones: https://www.paypal.com/qrcodes/managed/bfb5b6b5-c04c-4836-af60-987dff8cff61
