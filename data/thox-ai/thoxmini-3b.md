# Thox-ai/ThoxMini-3B

## Resumen

ThoxMini-3B es un ajuste fino mediante LoRA (rango 16) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por Thox-ai (THOX.ai) para su gama de dispositivos ThoxMini. El modelo se distribuye como adaptador PEFT en safetensors junto con una conversión GGUF en cuantización Q4_K_M empaquetada en el mismo repositorio, de forma que el artefacto ejecutable se obtiene sin pasos adicionales de conversión.

El problema que aborda es el despliegue local-first en hardware modesto: un asistente conversacional de 3.212.749.888 parámetros que cabe en equipos de consumo y se ejecuta directamente vía Ollama o llama.cpp. La relevancia actual radica en su orientación on-device y en la publicación pública sin gating, aunque el corpus de ajuste es reducido (1.565 ejemplos de instrucción) y el modelo solo declara soporte de inglés.

Arquitectura transformer decoder-only heredada de Llama 3.2 3B Instruct, con contexto de 128.000 tokens en el modelo base, licencia Llama 3.2 Community License y pesos en safetensors y GGUF. La model card no documenta benchmarks de evaluación propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino LoRA rango 16 sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct; no verificada en la model card del adaptador) |
| Tipos de cuantizacion | Q4_K_M empaquetada en el repositorio; otras cuantizaciones GGUF no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Llama 3.2 Community License (Copyright Meta Platforms, Inc.); Built with Llama |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre `meta-llama/Llama-3.2-3B-Instruct`. No se reentrena la arquitectura base: se conserva el transformer decoder-only de Llama 3.2 con sus mecanismos de atención habituales, y el ajuste se limita a las matrices de bajo rango del adaptador, cuyo fichero `adapter_model.safetensors` ocupa 97.307.544 bytes. El repositorio incluye además el tokenizador y la plantilla de chat (`chat_template.jinja`) necesarios para la inferencia.

El entrenamiento consistió en un SFT sobre un corpus elaborado por THOX de 1.565 ejemplos de instrucción orientados al perfil de dispositivo ThoxMini. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO posterior ni hiperparámetros de entrenamiento. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el valor diferencial está en el empaquetado del adaptador junto con el GGUF Q4_K_M (2.019.373.952 bytes) para ejecución directa.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con la plantilla de chat incluida en el repositorio.
- Razonamiento general e instrucciones de tipo asistente, heredadas del modelo base y ajustadas al corpus de THOX.
- Ejecución local on-device: el GGUF Q4_K_M permite inferencia en CPU y GPU de gama consumer.
- Dos rutas de carga: adaptador PEFT con Transformers o GGUF con Ollama, llama.cpp y Llama.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no documentado en la model card; no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en dispositivos ThoxMini: el modelo está diseñado para este perfil de hardware y se ejecuta con el GGUF Q4_K_M incluido, sin necesidad de conversión ni de conexión a la nube.
- Prototipado rápido de chatbots en inglés: al estar publicado en Ollama como `Thox-ai/thoxmini-3b`, basta un `ollama pull` para disponer de un asistente funcional en una estación de trabajo.
- Aplicaciones de escritorio con privacidad por diseño: al ejecutarse on-device, los datos del usuario no salen del equipo, lo que encaja con la propuesta local-first de THOX.
- Evaluación de adaptadores LoRA en pipelines de investigación: el adaptador safetensors se puede cargar con Transformers + PEFT sobre el modelo base para estudiar el efecto del ajuste con 1.565 ejemplos.
- Generación de texto asistida en entornos con recursos limitados: el tamaño de 3B parámetros y la cuantización Q4_K_M permiten desplegarlo en GPUs de consumo o en CPU.
- Base para ajustes posteriores: al ser un adaptador sobre Llama 3.2, sirve como punto de partida para fine-tunes adicionales manteniendo la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el GGUF Q4_K_M: en torno a 2-3 GB para los pesos (el fichero pesa 2,02 GB) más el overhead de contexto y runtime.
- VRAM estimada para el adaptador en FP16 sobre el modelo base: aproximadamente 6-7 GB para los pesos del modelo base de 3B más el adaptador.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 para mayor throughput; A100/H100 para servir en lote.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para el GGUF y en configuraciones de 12 GB o más para el modelo completo en FP16.
- Opciones de despliegue: Ollama (`ollama pull Thox-ai/thoxmini-3b`), llama.cpp, Llama, y Transformers + PEFT para el adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxMini-3B | 3,21B | 128k (heredado) | Llama 3.2 Community | Público, sin gating | Adaptador LoRA + GGUF Q4_K_M; solo inglés |
| Llama-3.2-3B-Instruct | 3,21B | 128k | Llama 3.2 Community | Público | Modelo base sin ajuste de THOX |
| Qwen2.5-3B-Instruct | ~3B | 32k | Apache 2.0 | Público | Multilingüe, licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Público | Multilingüe, orientado a razonamiento |

La comparativa se limita a datos públicos de los modelos alternativos; no hay benchmarks del ajuste de THOX que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Corpus de ajuste muy reducido (1.565 ejemplos): el ajuste puede producir sobreajuste al estilo de THOX y degradar capacidades generales del modelo base.
- Solo inglés declarado: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a un modelo de 3B, sin datos de evaluación que lo cuantifiquen.
- Sin benchmarks publicados: no hay evidencia medida de mejora frente al modelo base.
- Licencia Llama 3.2 Community License: impone restricciones de uso comercial y la Acceptable Use Policy de Meta; revisar antes de producción.
- La model card incluye notas del fundador y de la CAO que no aportan datos técnicos verificables; tratar como material promocional.
- Contexto de 128k heredado del modelo base pero no verificado para este ajuste; el rendimiento en ventanas largas puede degradarse.
- Fecha de creación del repositorio (2026-07-05) y actualización (2026-12-03) según Hugging Face; 249 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy baja.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Ollama: https://ollama.com/Thox-ai/thoxmini-3b
- Paper, blog y repositorio de código: no disponibles en la información proporcionada.
