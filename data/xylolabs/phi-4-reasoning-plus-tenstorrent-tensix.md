# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix es una versión cuantizada del modelo de razonamiento Phi-4-reasoning-plus de Microsoft, adaptada específicamente para su ejecución en aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. El trabajo lo publica Xylolabs, que aplica su pipeline de cuantización de punto flotante por bloques (block floating point, BFP) para reducir el peso del modelo de los 29,3 GB del checkpoint original a 11,03 GB en el formato bfp4, manteniendo una divergencia KL media de 0,021 frente al modelo BF16 de referencia.

La relevancia de esta ficha no está en el modelo base, sino en el formato de despliegue: es una de las pocas alternativas públicas que permite ejecutar un modelo de razonamiento de la familia Phi-4 sobre hardware de Tenstorrent, una plataforma de inferencia alternativa a las GPU de NVIDIA que está ganando tracción en entornos de borde y centros de datos con requisitos de eficiencia energética. El modelo conserva las capacidades del Phi-4-reasoning-plus original, incluido su modo de razonamiento explícito con bloque de pensamiento antes de responder.

El modelo base es un transformer denso de 14.700 millones de parámetros, con contexto de 32.768 tokens y entrenado principalmente para tareas de razonamiento matemático y lógico. Esta versión cuantizada mantiene la licencia MIT del original y se distribuye en formato safetensors con metadatos de cuantización propios del ecosistema ttnn de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4), cuantizado con block floating point para Tensix |
| Parametros totales | 14.700 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bfloat4_b para capas MLP, bfloat8_b para atención, bf16 para el resto |
| Idiomas soportados | Inglés (según model card y tags) |
| Licencia | MIT (igual que el modelo original) |
| Formato de pesos | safetensors con metadatos de cuantización ttnn; scripts pack_tensix.py y verify_grid.py incluidos |

## Arquitectura y entrenamiento

El modelo base Phi-4-reasoning-plus es un transformer denso de 14.700 millones de parámetros desarrollado por Microsoft, entrenado con un énfasis explícito en razonamiento matemático y lógico, e incluye un modo de razonamiento que genera un bloque de pensamiento antes de la respuesta final. Sobre esa base, Xylolabs aplica su pipeline tensix-bfp-gptq v0.1.0, que convierte los pesos a formatos de punto flotante por bloques (bfloat4_b y bfloat8_b) compatibles con las unidades de cómputo Tensix de Tenstorrent a través de la librería ttnn.

La cuantización es selectiva: las capas MLP se comprimen a bfloat4_b (4 bits por bloque con exponente compartido) y las capas de atención a bfloat8_b, mientras el resto de parámetros permanece en bf16. El resultado empaquetado ocupa 11,03 GB, frente a los 29,3 GB del repositorio completo. La model card reporta una divergencia KL media de 0,0211821047483 sobre 14.528 posiciones de una referencia bilingüe inglés/coreano, frente a 0,014722 para un Q4_K_M del mismo checkpoint original, lo que sitúa la pérdida de fidelidad de esta cuantización ligeramente por encima de la de un GGUF Q4_K_M convencional. No se documentan detalles adicionales sobre el dataset de calibración ni sobre el proceso de entrenamiento del modelo base en la información disponible.

## Capacidades

- Generación de texto con razonamiento explícito: el modelo emite un bloque de pensamiento antes de la respuesta final, según indica la model card.
- Razonamiento matemático y lógico, capacidad principal del modelo base Phi-4-reasoning-plus.
- Generación de código y resolución de problemas algorítmicos (heredado del modelo base).
- Conversación multi-turno mediante plantilla de chat (apply_chat_template) con rol de usuario y asistente.
- Ejecución en NPU Tenstorrent Tensix mediante ttnn, con empaquetado de matrices en formatos bfloat4_b y bfloat8_b.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Razonamiento matemático asistido en entornos con hardware Tenstorrent: el modelo puede resolver problemas de varios pasos mostrando el bloque de pensamiento, lo que facilita la auditoría del razonamiento en aplicaciones educativas o de investigación.
- Despliegue en infraestructura NPU de bajo consumo: al ocupar 11,03 GB en formato bfp4, permite servir el modelo en aceleradores Tensix con menos memoria que el checkpoint BF16 original, útil en centros de datos con restricciones energéticas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de fidelidad (KL 0,021) frente a otras cuantizaciones del mismo modelo, como Q4_K_M, en estudios de compresión.
- Generación de código en pipelines internos: el modelo base soporta tareas de programación; esta versión permite integrarlo en flujos que ya operan sobre hardware Tenstorrent.
- Prototipado de inferencia en borde: la reducción de tamaño facilita experimentar con modelos de razonamiento de 14,7B en dispositivos Tensix de gama baja.
- Investigación en formatos block floating point: los scripts pack_tensix.py y verify_grid.py permiten validar el empaquetado y la ida y vuelta de pesos, útil para quienes desarrollan kernels ttnn.
- Chat multi-turno en inglés: con 32.768 tokens de contexto, puede mantener conversaciones largas dentro de ese límite idiomático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la divergencia KL frente al modelo BF16 (0,0211821047483 sobre 14.528 posiciones) y frente a un Q4_K_M del mismo checkpoint (0,014722), sin tablas de MMLU, HumanEval, GSM8K ni métricas de throughput o latencia.

## Requisitos de hardware

- VRAM o memoria NPU estimada: 11,03 GB para el formato bfp4 empaquetado; el repositorio completo ocupa 29,3 GB.
- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix y soporte de ttnn (tt-metal).
- No se documenta compatibilidad con GPU NVIDIA, AMD ni Apple Silicon en la información disponible; el formato está pensado para Tensix.
- Opciones de despliegue: ttnn (open_device, as_tensor con TILE_LAYOUT y DRAM_MEMORY_CONFIG) y transformers con dtype bfloat16 para carga en CPU/GPU de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix (este) | 14,7B | 32.768 | bfp4/bfp8 selectiva | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-reasoning-plus (BF16) | 14,7B | 32.768 | BF16 | MIT | GPU/CPU |
| Q4_K_M del mismo checkpoint | 14,7B | 32.768 | Q4_K_M (GGUF) | MIT | llama.cpp y afines |

La comparación con otras alternativas de razonamiento de tamaño similar (por ejemplo, Qwen2.5-14B o DeepSeek-R1-Distill-Qwen-14B) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento del modelo base ni de sus competidores.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Alucinación: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en dominios fuera de su entrenamiento; el bloque de pensamiento no garantiza la corrección del resultado.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Licencia: MIT permite uso comercial, pero se recomienda revisar el archivo NOTICE por los cambios introducidos respecto al modelo original.
- Dependencia de hardware: el formato está diseñado para Tensix; cargarlo fuera de ttnn requiere el flujo de transformers con dtype bfloat16 y puede no reproducir el comportamiento cuantizado.
- Fidelidad: la divergencia KL (0,021) es superior a la de un Q4_K_M (0,0147), por lo que puede haber una degradación algo mayor en tareas sensibles a la precisión.
- Contexto limitado a 32.768 tokens; no apto para documentos muy extensos sin técnicas de recuperación.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
