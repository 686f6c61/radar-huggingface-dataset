# novafamilybackup/nova-metro-qwen3-0.6b-mlx

## Resumen

Nova Metro Qwen3 0.6B MLX es un ajuste fino mediante LoRA de Qwen3-0.6B orientado a la explicación de rutas y avisos de estaciones de metro en coreano, optimizado para ejecución local en dispositivos iOS mediante MLX. Desarrollado por el usuario `novafamilybackup`, el modelo está pensado para integrarse en una aplicación móvil que genera respuestas breves en coreano plano y sin adornos, utilizando únicamente los datos que la propia aplicación le proporciona en el contexto.

La especificidad funcional es su mayor rasgo diferencial: no es un modelo de propósito general, sino un especialista entrenado para transformar registros estructurados de rutas o incidencias de estaciones en texto legible, evitando inventar cifras o nombres de estación. Se distribuye en formato MLX safetensors cuantizado a 8 bits (group size 64) con un tamaño de repositorio de aproximadamente 0,7 GB, lo que facilita su despliegue en hardware de Apple.

Su relevancia actual reside en el nicho de modelos pequeños en dispositivo: demuestra que un ajuste fino cuidadoso sobre un transformer de 0,6 a 1,2 mil millones de parámetros puede alcanzar fiabilidad alta en una tarea acotada (0/40 números inventados y 0/40 estaciones inventadas en evaluación) sin necesidad de infraestructura en la nube, preservando la privacidad y reduciendo la latencia en la app.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B (base model Qwen/Qwen3-0.6B); detalle de capas no disponible |
| Parametros totales | No disponible (modelo base Qwen3-0.6B de ~0,6B; recuento verificado no proporcionado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (group size 64); MLX safetensors |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (≈651 MB cuantizado a 8 bits; repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y aplica un ajuste fino por LoRA, el mismo ajuste que el autor publica para Android en formato LiteRT-LM (`nova-metro-qwen3-0.6b-litertlm`). Posteriormente se convierte a formato MLX y se cuantiza a 8 bits con `mlx_lm.convert -q --q-bits 8`. No se documentan innovaciones arquitectónicas propias ni cambios sobre la arquitectura base de Qwen3-0.6B.

Los datos de entrenamiento se generaron a partir del motor de rutas de la propia aplicación y de datos públicos de metro, sin datos personales. La tarea supervisada consistía en explicar una ruta o un informe de estación únicamente a partir del material proporcionado en el mensaje del usuario (`[자료]`) y siguiendo las instrucciones de `[할 일]`, siempre en coreano breve y llano. No se informa de uso de RLHF/DPO ni del número de tokens de entrenamiento. La evaluación se realizó sobre 40 prompts retenidos con decodificación greedy. El modelo espera un mensaje de sistema con reglas, un mensaje de usuario con `[자료]` y `[할 일]`, y la sufijación `/no_think` para desactivar el modo de razonamiento.

## Capacidades

- Generación de explicaciones de rutas de metro y avisos de estaciones en coreano, en registro plano y conciso.
- Restricción fuerte a los datos proporcionados: grounded generation sobre el bloque `[자료]`.
- Control de alucinación numérica y nominal: en evaluación, 0/40 números inventados y 0/40 estaciones inventadas.
- Instrucción en dos partes mediante mensajes con `[자료]` y `[할 일]`, más `/no_think` para omitir el razonamiento extendido.
- Contexto lingüístico limitado estrictamente al coreano (ko).
- Especialista, no generalista: no se documenta soporte de tool calling, agentes multi-paso, visión, audio u otras capacidades.

## Casos de uso

- Explicación de rutas dentro de una app de transporte: la app introduce la ruta calculada por su motor en `[자료]` y el modelo la traduce a una frase instructiva en coreano, sin números ni nombres falsos, gracias al entrenamiento con anclaje estricto a los datos.
- Avisos de incidencias en estaciones: dado un informe estructurado del sistema de información del metro, el modelo genera un texto para el viajero que describe afectaciones y alternativas.
- Asistente en dispositivo para iOS: despliegue local con MLX sin llamadas a la nube, lo que permite atender consultas de accesibilidad o información de ruta en escenarios sin conectividad.
- Privacidad por diseño: al no requerir envío de datos de viajeros a servidores externos, encaja en aplicaciones donde la localización y los trayectos son información sensible.
- Comandos de voz o pantallas de lectura en una app de transporte: al ser breve y plano, funciona bien para redactar textos cortos mostrados en tarjetas de ruta o leídos por síntesis de voz.
- Redacción de reportes internos de operación: transformar volcados del motor de rutas en explicaciones legibles para personal que necesita un resumen rápido en coreano.
- Prototipado de asistentes ferroviarios: sirve como plantilla reproducible (LoRA + conversión MLX 8-bit) para otros dominios con datos estructurados similares.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 40 prompts retenidos con decodificación greedy:

| Modelo | Números inventados | Estaciones inventadas | Idéntico a la referencia |
|---|---|---|---|
| Nova Metro Qwen3 0.6B MLX 8-bit | 0/40 | 0/40 | 28/40 |
| Qwen3 0.6B MLX bf16 (1,2 GB, no publicado) | 0/40 | 0/40 | 29/40 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple: el formato MLX safetensors está pensado para ejecutarse en Apple Silicon (serie M) y en dispositivos iOS con soporte de MLX.
- Huella de pesos: ≈651 MB en 8-bit cuantizado; el binario bf16 de referencia ocupa 1,2 GB (no publicado).
- Cabe en GPUs consumer: cualquier Apple Silicon con al menos ~1-2 GB de memoria disponible para pesos y sobrecarga operativa.
- GPU dedicadas NVIDIA: no es el objetivo de este formato; se requeriría convertir a GGUF o safetensors estándar, algo no documentado.
- Opciones de despliegue: `mlx_lm` en macOS/iOS. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Nova Metro Qwen3 0.6B MLX | Base ~0,6 mil millones, no verificado | No disponible | Especialista en rutas de metro coreanas | Apache-2.0 | MLX safetensors 8-bit |
| Qwen/Qwen3-0.6B | ~0,6 mil millones | No disponible en la info | Modelo base generalista multilingüe | Apache-2.0 | Safetensors |
| novafamilybackup/nova-metro-qwen3-0.6b-litertlm | Base ~0,6 mil millones, no verificado | No disponible | Mismo ajuste LoRA, destino Android | Apache-2.0 | LiteRT-LM |

El modelo base Qwen3-0.6B es la alternativa natural para tareas generales; Nova Metro sacrifica generalidad por fiabilidad en el dominio. La variante LiteRT-LM cubre Android frente a iOS. No se dispone de modelos comparables especializados en rutas ferroviarias para una comparativa de rendimiento.

## Limitaciones y advertencias

- Especializado estrictamente en coreano; no está entrenado para otros idiomas.
- No es un modelo de propósito general: no se documentan herramientas, código, matemáticas generales ni razonamiento abierto.
- El protocolo de entrada es específico y rígido: mensaje de sistema con reglas, `[자료]`, `[할 일]` y `/no_think`. Salirse de ese formato puede degradar la salida.
- La evaluación se limita a 40 prompts de dominio, insuficiente para estimar comportamientos fuera de distribución.
- Riesgo residual de alucinación en escenarios no cubiertos por el ajuste; la fiabilidad de 0/40 se refiere a esa evaluación concreta.
- Licencia Apache-2.0 permite uso comercial y modificación, siempre que se respete la atribución y los términos de la licencia del modelo base Qwen3-0.6B.
- Al ser un ajuste fino recién publicado (0 descargas y 0 likes), falta validación externa.
- El contexto máximo no está documentado, por lo que conviene limitar el tamaño de `[자료]` en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novafamilybackup/nova-metro-qwen3-0.6b-mlx
- Variante Android LiteRT-LM: https://huggingface.co/novafamilybackup/nova-metro-qwen3-0.6b-litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
