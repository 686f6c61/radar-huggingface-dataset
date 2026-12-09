# ylee-sling/ko-suda-1b-gguf

## Resumen

ko-suda 1B v1.0 es un modelo de conversación informal (chit-chat) en coreano, desarrollado por SLING AI Inc. (Incheon, República de Corea) para una aplicación móvil gratuita y totalmente offline. Se trata de un ajuste fino mediante LoRA (rango 16, alpha 32) sobre el checkpoint de Google Gemma 3 1B instruction-tuned con cuantización consciente para Q4_0, entrenado con 24.000 diálogos sintéticos en coreano informal del dataset `ylee-sling/ko-suda-banter-24k`.

El modelo está diseñado para responder como un amigo: una o dos frases cortas y casuales por respuesta, en estilo *banmal* (coreano informal) por defecto o, con una segunda persona, en estilo *jondaemal* (coreano cortés, 해요체). No busca instruir ni explicar, sino mantener una conversación ligera y con chispa. Su relevancia radica en ser un modelo extremadamente pequeño (aproximadamente 1.000 millones de parámetros) empaquetado en un único archivo GGUF de 720 MB que funciona en llama.cpp, pensado para ejecutarse en dispositivos móviles sin conexión.

La arquitectura subyacente es la de Gemma 3 1B, un transformer decoder-only con atención multi-cabeza estándar, adaptado al registro coloquial coreano. El contexto de trabajo es de 2.048 tokens, suficiente para conversaciones de chat de varios turnos pero no para tareas de razonamiento largo o documentos extensos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B) |
| Parámetros totales | 999.885.952 (aproximadamente 1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (según entrenamiento y medición) |
| Tipos de cuantización | Q4_0 (único formato publicado) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it-qat-q4_0-unquantized`, el checkpoint de Gemma 3 1B instruction-tuned de Google con cuantización consciente (QAT) para Q4_0. Sobre él se aplicó un ajuste fino LoRA con rango 16 y alpha 32 sobre 24.000 diálogos sintéticos en coreano casual, tras lo cual el adaptador se fusionó en los pesos, se convirtió a GGUF y se cuantizó a Q4_0. El archivo resultante ocupa 720.425.632 bytes y requiere aproximadamente 886 MB de memoria a 2.048 tokens de contexto cuando se carga sin memory-mapping.

Los diálogos de entrenamiento fueron generados por Gemma 4 26B A4B (`google/gemma-4-26B-A4B-it-qat-q4_0-gguf`, bajo Apache 2.0), que también actuó como juez en las evaluaciones, ejecutándose localmente en la máquina de los desarrolladores. No se usaron salidas de APIs comerciales ni datasets públicos. El modelo se probó con la build b13002 de llama.cpp. Los prompts de persona incluidos en `prompts/` son texto original bajo Apache 2.0.

## Capacidades

- Generación de texto conversacional en coreano informal, con respuestas de una o dos frases.
- Dos personas configurables mediante prompts de sistema: *banmal* (informal, por defecto) y *jondaemal* (cortés, 해요체).
- Variante de persona con ranura de memoria (`system_banmal_memory_example.txt`) para mantener contexto de conversación.
- Conversación multi-turno dentro de una ventana de 2.048 tokens.
- Ejecución totalmente offline en llama.cpp, apta para aplicaciones móviles.
- Compatible con la API de endpoints estilo OpenAI (`/v1/chat/completions`) servida por `llama-server`.
- No dispone de tool calling, function calling, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al coreano; no se documenta soporte de otros idiomas.

## Casos de uso

- Aplicación móvil de compañía conversacional offline: el modelo está diseñado específicamente para este escenario, con un archivo de 720 MB y aproximadamente 886 MB de memoria, lo que permite ejecutarlo en un teléfono sin conexión y sin costes de API.
- Chat de práctica de coreano informal: un estudiante puede conversar con la persona *banmal* para familiarizarse con el registro coloquial entre iguales, o con la persona *jondaemal* para practicar el habla cortés.
- Asistente de bienestar emocional ligero: respuestas breves y empáticas de una o dos frases adecuadas para acompañamiento cotidiano, sin pretensión de dar consejo profesional.
- Integración en prototipos de investigación sobre persona y estilo: al incluir prompts de persona versionados y checksums, sirve como base reproducible para estudiar cómo el ajuste fino LoRA sobre 24.000 diálogos sintéticos moldea el registro conversacional.
- Demo educativa de despliegue LLM en local: con llama.cpp y una sola GPU consumer o incluso CPU, es un ejemplo práctico de pipeline completo (fine-tuning LoRA, fusión, conversión GGUF, cuantización Q4_0 y servicio con `llama-server`).
- Generación de respuestas de chat para pruebas de UX: permite poblar una interfaz de mensajería con respuestas realistas en coreano para validar diseño conversacional sin depender de servicios en la nube.
- Base para ajustes posteriores en otros registros coloquiales: al ser un modelo pequeño y con licencia Gemma, puede servir de punto de partida para fine-tunes en jergas o dialectos coreanos específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que Gemma 4 26B A4B actuó como juez en las evaluaciones, pero no se incluyen puntuaciones numéricas de MMLU, HumanEval, GSM8K ni métricas conversacionales.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 886 MB a 2.048 tokens de contexto cargando sin memory-mapping; el archivo pesa 720 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; también funciona en CPU. No requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en dispositivos móviles de gama media-alta.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), probado con la build b13002. Compatible con endpoints estilo OpenAI. No se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El límite de generación recomendado es de 96 tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| ko-suda 1B v1.0 | ~1B | 2.048 | Coreano | Gemma Terms | GGUF Q4_0 | Chat informal coreano offline |
| google/gemma-3-1b-it | ~1B | no disponible en la información | Multilingüe | Gemma Terms | safetensors, GGUF | Asistente general instruction-tuned |
| Modelos de chat coreano de mayor tamaño | no disponible | no disponible | Coreano | variable | variable | Conversación general en coreano |

La comparación cuantitativa con alternativas específicas de chat coreano no está disponible en la información proporcionada. El competidor directo más cercano es el propio Gemma 3 1B IT sin ajuste, del que ko-suda hereda arquitectura y licencia pero al que supera en registro coloquial coreano gracias al fine-tuning LoRA.

## Limitaciones y advertencias

- **Fallo conocido**: en aproximadamente el 7 % de sus respuestas el modelo hace referencia a algo que el usuario supuestamente dijo o hizo antes y que nunca apareció en la conversación (falsa memoria). Es un caveat importante para producción.
- Sesgos conocidos: no documentados en la información disponible, pero al entrenarse con diálogos sintéticos generados por otro modelo puede heredar sesgos de estilo y contenido de Gemma 4 26B A4B.
- Riesgo de alucinación: además del fallo de falsa memoria, el modelo no está diseñado para dar información factual fiable; su propósito es la conversación ligera.
- Limitación de idioma: solo coreano. No se garantiza un comportamiento correcto en otros idiomas.
- Limitación de contexto: 2.048 tokens, insuficiente para documentos largos o razonamiento multi-paso extenso.
- Restricciones de licencia: uso y redistribución sujetos a los Gemma Terms of Use, incluidas las restricciones de la sección 3.2 y la Gemma Prohibited Use Policy. Al redistribuir hay que incluir el archivo `NOTICE`, transmitir las condiciones y marcar los archivos modificados.
- El modelo no está hecho, respaldado ni soportado por Google; Gemma es una marca registrada de Google LLC.
- Uso comercial: permitido bajo los Gemma Terms of Use, pero conviene revisar las restricciones de uso prohibido antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ylee-sling/ko-suda-1b-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/ylee-sling/ko-suda-banter-24k
- Modelo base: https://huggingface.co/google/gemma-3-1b-it-qat-q4_0-unquantized
- Modelo profesor (Gemma 4 26B A4B): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
