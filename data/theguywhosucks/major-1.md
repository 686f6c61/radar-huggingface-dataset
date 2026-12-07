# theguywhosucks/major-1

## Resumen

Major 1 es un modelo de lenguaje conversacional de 43,36 millones de parámetros desarrollado por el usuario theguywhosucks, diseñado específicamente para ejecutarse en microcontroladores como el ESP32-S3. Se trata de un modelo entrenado desde cero sobre la arquitectura Needle 2, con pesos cuantizados a 2 bits (embeddings a 4 bits) que ocupan apenas 13,2 MB, lo que permite su despliegue en dispositivos con 16 MB de flash y 8 MB de PSRAM.

El modelo aborda un problema concreto: llevar generación de texto conversacional a hardware con recursos extremadamente limitados, donde no es viable ejecutar modelos convencionales ni siquiera en cuantizaciones agresivas. Su ventana de contexto es de 512 tokens y está entrenado exclusivamente en inglés sobre aproximadamente 1.600 millones de tokens procedentes de datasets como FineWeb-Edu, TinyStories, smol-smoltalk y conversaciones generadas con Qwen2.5-7B-Instruct.

Es relevante como ejemplo de investigación en eficiencia extrema de modelos, no como herramienta de producción. El propio autor advierte que el modelo falla a menudo en comprender el mensaje, no es fiable para hechos, código ni matemáticas, y no debe usarse para soporte, seguridad o cuestiones médicas. Su interés es demostrativo: muestra hasta dónde se puede comprimir un transformer conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Needle 2 (MLP con Hadamard, tablas engram, flujo residual de 4 carriles), entrenada desde cero |
| Parámetros totales | 43.361.908 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | 2 bits (pesos), 4 bits (embeddings) en formato `.cact`; FP16 en el GGUF |
| Idiomas soportados | inglés |
| Licencia | AGPL-3.0 (componentes de Needle 2 bajo Apache-2.0) |
| Formato de pesos | `.cact` (2 bits + tokenizer, 13,2 MB) y `.gguf` (FP16, 86,9 MB) |

## Arquitectura y entrenamiento

Major 1 emplea la arquitectura Needle 2, creada por Cactus Compute bajo licencia Apache-2.0, aunque sin reutilizar sus pesos. Se compone de un MLP con transformada de Hadamard, tablas engram y un flujo residual de 4 carriles. No es un transformer estándar, lo que explica que motores convencionales como llama.cpp, Ollama o LM Studio rechacen el GGUF con el error `unknown model architecture: 'needle2'`. El autor proporciona un motor propio en C (`nd_chat`) y una implementación en Python para su ejecución.

El entrenamiento se realizó desde cero sobre unos 1.600 millones de tokens, combinando FineWeb-Edu, Cosmopedia, TinyStories, Wikipedia en inglés simple, smol-smoltalk, everyday-conversations, OASST1, Dolly 15k y conversaciones generadas con Qwen2.5-7B-Instruct, además de conjuntos generados. La model card no detalla si hubo RLHF o DPO, ni la composición exacta del dataset. El objetivo declarado es el ESP32-S3 con 16 MB de flash y 8 MB de PSRAM, aunque también funciona en cualquier CPU.

## Capacidades

- Generación de texto conversacional breve y de tono amigable.
- Conversación multi-turno dentro de una ventana de 512 tokens.
- Retención de un dato tras entre 1 y 9 preguntas intermedias (52 aciertos de 60 en la prueba del autor).
- Mantenimiento del tema en conversación (32 aciertos de 123 comprobaciones).
- Aritmética muy limitada: sumas pequeñas (44 aciertos de 130).
- Respuestas en inglés exclusivamente.
- No soporta tool calling ni function calling.
- No soporta razonamiento agéntico ni multi-step reasoning.
- No dispone de modo thinking, visión ni audio.
- No apto para código.

## Casos de uso

- Demostración educativa de inferencia en microcontroladores: ejecutar un chatbot completo en un ESP32-S3 con 16 MB de flash y 8 MB de PSRAM, útil para enseñar cuantización extrema y arquitecturas eficientes.
- Pruebas de concepto de interfaz de voz o texto en dispositivos embebidos: un asistente de saludos y conversación trivial en un dispositivo sin conectividad.
- Investigación sobre arquitecturas alternativas al transformer: el formato `.cact` y la arquitectura Needle 2 sirven como banco de pruebas para estudiar MLPs con tablas engram.
- Juguete conversacional o arte interactivo: instalaciones o dispositivos que responden con frases cortas y amables, donde la precisión factual no es un requisito.
- Benchmark de referencia para modelos ultra pequeños: comparar curvas de rendimiento en ARC-Easy, PIQA o HellaSwag frente a otros modelos de menos de 100 M de parámetros.
- Prototipado de tokenizadores y pipelines de conversión: el GGUF en FP16 permite estudiar la conversión de pesos de 2 bits a punto flotante y validar herramientas propias.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La fila de benchmarks zero-shot se midió sobre el checkpoint inmediatamente anterior al publicado. Las pruebas propias son pequeñas, por lo que diferencias de pocos puntos son ruido.

| Prueba | Major 1 |
|---|---|
| Recuerda un dato tras 1 a 9 preguntas (60) | 52 |
| Mantiene el tema (123 comprobaciones) | 32 |
| Aritmética (130) | 44 |
| Hechos nunca entrenados (31) | 4 |
| ARC-Easy (zero-shot) | 36,2 |
| ARC-Challenge (zero-shot) | 23,0 |
| PIQA (zero-shot) | 57,2 |
| HellaSwag (zero-shot) | 28,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en formato `.cact` (13,2 MB de pesos más estado de inferencia); el GGUF FP16 ocupa 86,9 MB.
- GPU recomendadas: no requiere GPU; el motor en C está pensado para CPU. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores: ESP32-S3 con 16 MB de flash y 8 MB de PSRAM, o cualquier CPU.
- Opciones de despliegue: motor propio `nd_chat` en C (recomendado), implementación en Python (`chat.py`), o la demo web del autor. No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI, ya que ninguno soporta la arquitectura `needle2`.
- Latencia y throughput: no disponibles de forma cuantificada. La implementación en Python recalcula toda la conversación en cada palabra y puede tardar de segundos a un minuto por respuesta; el motor en C es sustancialmente más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue en microcontrolador |
|---|---|---|---|---|
| Major 1 | 43,36 M | 512 | AGPL-3.0 | Sí (ESP32-S3) |
| Major 1 Think | no disponible | no disponible | no disponible | no disponible |
| TinyStories-based (p. ej. modelos de <50 M) | ~10-50 M | variable | variable | Parcial, según cuantización |
| Needle 2 (Cactus Compute) | no disponible | no disponible | Apache-2.0 | Sí, arquitectura de referencia |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada. El propio autor remite a Major 1 Think como versión de mejor calidad conversacional al mismo tamaño.

## Limitaciones y advertencias

- Frecuentemente no capta el sentido del mensaje y responde con frases hechas.
- Hechos poco fiables: 13 MB entrenados sobre 1.600 millones de tokens implican un conocimiento factual mínimo (4 aciertos de 31 en hechos nunca vistos).
- No es apto para código ni para matemáticas más allá de sumas pequeñas.
- No comprende mensajes serios o angustiosos; el autor prohíbe explícitamente su uso para soporte, seguridad o preguntas médicas.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos o conversaciones largas.
- Solo inglés; no soporta otros idiomas.
- Licencia AGPL-3.0: el uso comercial requiere cumplir sus obligaciones de copyleft, lo que puede ser incompatible con productos propietarios.
- Riesgo de alucinación elevado y sin mecanismos de verificación.
- No integrable en stacks estándar (llama.cpp, Ollama, vLLM), lo que limita su adopción en producción.
- Los benchmarks propios son pequeños y el autor advierte que diferencias de pocos puntos son ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theguywhosucks/major-1
- Versión Major 1 Think: https://huggingface.co/theguywhosucks/major-1-think
- Demo web de chat: https://yixuanxu-ai.github.io/major/chat/
- Repositorio GitHub: https://github.com/yixuanxu-ai/major
- White paper: https://yixuanxu-ai.github.io/major/paper/
