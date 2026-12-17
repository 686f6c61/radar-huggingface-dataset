# openamer-max/openamer-max-ultra-e2

## Resumen

OpenAmer-Max Ultra E2 es un ajuste fino mediante LoRA de Qwen/Qwen2.5-32B-Instruct, desarrollado por Amer Sacirovic (Suiza) bajo el identificador openamer-max. El modelo está orientado a actuar como asistente conversacional del proyecto OpenAmer, con especial atención a los idiomas alemán, bosnio e inglés. Se entrenó durante dos épocas sobre un conjunto de datos curado propio (openamer-max/openamer-train) derivado de sesiones de OpenAmer, con las partes personales eliminadas.

El repositorio publica únicamente el adaptador LoRA (1,07 GB, rango 32, alpha 64, 448 módulos) y una cuantización GGUF Q4_K_M de 19,85 GB; no se ha subido el GGUF f16 (65,54 GB) por ser redundante y poco práctico para el usuario final. El modelo hereda la ventana de contexto de 128K tokens de Qwen2.5-32B-Instruct, aunque la configuración de Ollama incluida en la model card usa num_ctx 65536.

Su relevancia es limitada fuera del ecosistema OpenAmer: no es un modelo de propósito general competitivo, sino un fine-tune de nicho con evaluación propia y no estandarizada. Aun así, sirve como ejemplo reproducible de un pipeline LoRA sobre un modelo base Apache-2.0, con artefactos de despliegue listos para Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste LoRA sobre Qwen2.5-32B-Instruct |
| Parametros totales | 32B (heredados del modelo base; no verificado en el recuento del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; configuración de ejemplo con num_ctx 65536 |
| Tipos de cuantizacion | GGUF Q4_K_M (4,85 BPW); f16 reconstruible desde el adaptador |
| Idiomas soportados | Alemán (de), bosnio (bs), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-32B-Instruct, un transformer denso de 32B parámetros con atención estándar y ventana de 128K tokens. Sobre él se aplicó un ajuste LoRA con PEFT 0.22.0: rango 32, alpha 64, dropout 0.05, 448 módulos objetivo que cubren q, k, v, o, gate, up y down_proj. El adaptador resultante tiene 896 tensores y 1,07 GB. La escala de fusión declarada es 2.0 (alpha/r), y el merge produce 61,03 GB en 17 shards con 448 módulos modificados respecto al base.

El entrenamiento consistió en dos épocas sobre el dataset openamer-max/openamer-train, compuesto por sesiones de OpenAmer en alemán, bosnio e inglés con datos personales eliminados. No se documenta el número de tokens, la composición exacta del dataset ni el uso de RLHF o DPO. Tampoco se describen innovaciones técnicas propias: el interés está en el pipeline de adaptación y en los artefactos de despliegue (adaptador y GGUF Q4_K_M), no en cambios arquitectónicos.

## Capacidades

- Generación de texto conversacional en alemán, bosnio e inglés, con instrucciones de sistema personalizables.
- Conocimiento factual específico sobre el proyecto OpenAmer (desarrollador, plataformas soportadas, funcionamiento), aprendido del dataset de entrenamiento.
- Respuesta en el idioma del usuario, según la instrucción de sistema incluida en el Modelfile.
- Capacidades heredadas de Qwen2.5-32B-Instruct: razonamiento, código y matemáticas, aunque no se evalúan en la model card.
- Compatibilidad con endpoints y despliegue estándar (Ollama, llama.cpp) mediante GGUF.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional de OpenAmer: el modelo está entrenado específicamente para responder preguntas sobre el proyecto (desarrollador, plataformas, funcionamiento) en alemán, bosnio e inglés, con una tasa del 90 % en el frischtest de 20 preguntas no vistas durante el entrenamiento.
- Despliegue local en equipos modestos: con la cuantización Q4_K_M (19,85 GB) y el Modelfile incluido, se puede ejecutar en Ollama con 32 GB de RAM y una GPU consumer de 8 GB, obteniendo 27,5 tok/s con contexto de 64K completamente en CPU/RAM.
- Atención al cliente multilingüe en alemán y bosnio: el modelo responde en el idioma del usuario y mantiene conversaciones multi-turno con contexto de hasta 64K tokens, adecuado para diálogos largos con historial extenso.
- Base para fine-tunes derivados: al publicarse el adaptador LoRA (1,07 GB) y no solo los pesos fusionados, otros equipos pueden reutilizar el pipeline PEFT, aplicar nuevos adaptadores sobre Qwen2.5-32B-Instruct o fusionar con otras escalas.
- Evaluación reproducible de pipelines LoRA: el autor publica protocolos de prueba en GitHub (openamer-max/models), lo que permite reproducir el entrenamiento y la evaluación como referencia metodológica.
- Generación de texto en entornos sin conexión: al funcionar íntegramente en local con llama.cpp u Ollama, es adecuado para escenarios con requisitos de privacidad donde no se puede enviar texto a servicios en la nube.

## Benchmarks y rendimiento

Los únicos datos disponibles son pruebas propias del autor, no benchmarks de mercado. Las 45 preguntas del primer conjunto provienen del contexto de entrenamiento; el frischtest de 20 preguntas no.

| Prueba | Modelo | Resultado | Duración | Errores |
|---|---|---|---|---|
| 45 preguntas (fakten, parada, de/bs) | E1 (vorgänger) | 45/45 = 100 % | 319 s | 0 |
| 45 preguntas (fakten, parada, de/bs) | E2 (este modelo) | 44/45 = 97,8 % | 1308 s | 1 (estilo de paráfrasis) |
| Frischtest (20 preguntas no vistas) | E1 | 16/20 = 80 % | no disponible | 0 inventadas |
| Frischtest (20 preguntas no vistas) | E2 | 18/20 = 90 % | no disponible | 0 inventadas |
| Frischtest, segunda ejecución | E2 | 17/20 | no disponible | 1 inventada |

El modelo no es determinista con temperature 0.7; la variación observada es de ±1 pregunta. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM/RAM para inferencia: ~22 GB con Q4_K_M (archivo de 19,85 GB); ~70 GB con f16 (65,54 GB, reconstruible desde el adaptador).
- Medición del autor: RTX 5060 Laptop (8 GB VRAM) + 32 GB RAM, con descarga completa a CPU/RAM, 27,5 tok/s a 64K de contexto.
- GPU recomendadas: no hay datos específicos; por tamaño, cabría en GPUs de 24 GB o más con cuantización Q4, y en configuraciones consumer de 8-12 GB solo con descarga parcial a RAM.
- Opciones de despliegue: Ollama (comando `ollama pull hf.co/openamer-max/openamer-max-ultra-e2:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF; el adaptador LoRA puede cargarse con PEFT sobre Qwen2.5-32B-Instruct.
- Latencia y throughput: 27,5 tok/s en la configuración medida; no hay más datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAmer-Max Ultra E2 | 32B (base Qwen2.5) | 128K (config. ejemplo 64K) | 90 % frischtest propio; sin benchmarks estándar | Apache-2.0 | Hugging Face (adaptador + GGUF Q4_K_M) |
| Qwen2.5-32B-Instruct | 32B | 128K | Benchmarks públicos de Qwen (no incluidos aquí) | Apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct | 14B | 128K | Benchmarks públicos de Qwen | Apache-2.0 | Hugging Face |

La comparativa con modelos de la misma categoría (fine-tunes de nicho) no está disponible. Frente al modelo base, OpenAmer-Max Ultra E2 añade conocimiento factual sobre el proyecto OpenAmer a costa de un posible estrechamiento del comportamiento general, no cuantificado.

## Limitaciones y advertencias

- Sesgo de nicho: el ajuste está orientado a preguntas sobre OpenAmer; el rendimiento en tareas generales no se ha medido y puede degradarse respecto al modelo base.
- Alucinación: el frischtest registra 0 respuestas inventadas en la primera ejecución y 1 en la segunda, con temperature 0.7; el modelo no es determinista.
- Error conocido sin corregir: a la pregunta "¿De quién es OpenAmer?" responde "de nadie" en lugar de "Amer Sacirovic"; el dataset parece ponderar demasiado poco esa afirmación.
- Estilo: en el conjunto de 45 preguntas falla una por paráfrasis ("lee texto, escribe texto y conversa") en lugar de dar la respuesta factual.
- Idiomas: solo se declaran alemán, bosnio e inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Licencia: Apache-2.0 en adaptador y modelo base, lo que permite uso comercial, pero el modelo base Qwen2.5-32B-Instruct impone sus propios términos que deben revisarse.
- Reproducibilidad: los benchmarks son propios, no de mercado, y las 45 preguntas provienen del contexto de entrenamiento; no son comparables con evaluaciones estándar.
- Despliegue: el GGUF f16 no está subido; quien lo necesite debe reconstruirlo desde el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/openamer-max/openamer-max-ultra-e2
- Repositorio de protocolos de evaluación: openamer-max/models en GitHub (referenciado en la model card, sin URL directa disponible)
- Dataset de entrenamiento: openamer-max/openamer-train (referenciado en la model card, sin URL directa disponible)
