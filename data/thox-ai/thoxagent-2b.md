# Thox-ai/ThoxAgent-2B

## Resumen

ThoxAgent-2B es un ajuste fino mediante LoRA del modelo MiniCPM5-2B de OpenBMB, desarrollado por THOX.ai para funcionar como motor de agentes locales en su plataforma de "DigitalHumans". El modelo está diseñado específicamente para el enrutamiento de tareas hacia herramientas (tool calling y function calling), manteniendo el formato de llamada válido en todo momento y respetando los límites operativos definidos para cada agente. Es un modelo pequeño, orientado a despliegue en dispositivos de borde (edge AI) y arquitecturas local-first, incluyendo hardware propietario de THOX como ThoxAir, ThoxMini, ThoxClip y ThoxKey.

La relevancia de ThoxAgent-2B radica en su enfoque: en lugar de competir en razonamiento general, se especializa en una tarea concreta —la selección y ejecución correcta de llamadas a funciones en entornos con recursos limitados— y ofrece versiones cuantizadas en GGUF que caben en dispositivos con 4 GB de RAM. El modelo se distribuye bajo una licencia propietaria de THOX.ai con base Apache 2.0 (heredada de MiniCPM5-2B), y solo declara soporte para inglés.

El modelo base MiniCPM5-2B aporta la arquitectura transformer subyacente; sobre ella, THOX.ai aplica un adaptador LoRA entrenado con el dataset openbmb/UltraData-SFT-Agent-2609. El resultado se publica tanto como adaptador PEFT en safetensors (201 MB) como en formato GGUF cuantizado para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se debe inferir del tamaño de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (ThoxAir) / 32.768 tokens (ThoxMini, ThoxClip, ThoxKey) según configuración de dispositivo |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q5_K_M, Q8_0, F16 (GGUF); adaptador en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | thox-ai-proprietary-with-apache-2.0-base (propietaria de THOX.ai sobre base Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

ThoxAgent-2B es un adaptador LoRA aplicado sobre MiniCPM5-2B, un transformer de la familia MiniCPM de OpenBMB. El adaptador tiene un tamaño de 201 MB en safetensors, lo que indica que se entrena un subconjunto reducido de parámetros sobre el modelo base congelado. El entrenamiento utiliza el dataset openbmb/UltraData-SFT-Agent-2609, orientado a tareas de agentes y llamadas a funciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no es arquitectónica sino de especialización: el modelo está optimizado para producir llamadas a herramientas con formato válido (100% de validez de formato según la model card) y para abstenerse de llamar a herramientas cuando ninguna es aplicable (88% de acierto en el conjunto de 100 preguntas sin herramienta adecuada). El modelo soporta un modo de razonamiento ("thinking") que puede activarse o desactivarse, y se distribuye con builds específicos para cada dispositivo THOX con contextos y cuantizaciones adaptadas.

## Capacidades

- Generación de texto conversacional en inglés.
- Llamada a funciones y herramientas (tool calling / function calling) con formato nativo: 98,6% de llamadas nativas realizadas y 50,7% de coincidencia exacta en 146 prompts retenidos.
- Enrutamiento de tareas hacia la herramienta correcta dentro de los límites ("lane") de cada DigitalHuman.
- Abstención controlada: 88% de acierto al no invocar herramienta cuando ninguna aplica.
- Razonamiento matemático: 84% en GSM8K y 74% en MATH niveles 1–4.
- Razonamiento de sentido común: 80% en ARC-Challenge.
- Modo de razonamiento ("thinking") activable y desactivable.
- Soporte de agentes multi-paso y razonamiento secuencial.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Enrutamiento de herramientas en asistentes locales: el modelo selecciona qué función invocar en cada turno de conversación, con formato de llamada válido el 100% de las veces, lo que lo hace adecuado para pipelines donde un fallo de formato rompe la ejecución.
- Agentes de atención al cliente en dispositivos de borde: con 32.768 tokens de contexto en ThoxMini/ThoxClip, puede gestionar conversaciones multi-turno con historial extenso en hardware de 12 GB de RAM.
- Automatización de tareas en hardware embebido: su build Q4_K_M (1,56 GB) y un pico de RAM medido de 2.000 MB en ThoxAir (4 GB) permiten desplegarlo en placas Allwinner A733 con RAM limitada.
- Asistentes personales con restricción de acciones: la capacidad de abstenerse de llamar a herramientas cuando ninguna aplica (88%) lo hace apto para agentes que no deben ejecutar acciones fuera de su dominio.
- Razonamiento matemático asistido en local: con 84% en GSM8K y respuestas medianas de 800 tokens, puede resolver problemas aritméticos en entornos sin conectividad.
- Integración en Ollama para prototipado rápido: el comando `ollama run Thox-ai/thoxagent-2b` permite probar el modelo sin infraestructura adicional, adecuado para validar flujos de agentes antes de desplegar en producción.
- Clasificación y enrutamiento de intenciones: el modelo puede decidir si una consulta requiere herramienta, qué herramienta y con qué parámetros, integrándose en arquitecturas de orquestación de agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la evaluación estándar THOX, ejecutada el 2026-12-10 sobre el modelo publicado en Ollama, 150 ítems por conjunto, ollama 0.40.13, thinking activado, semilla por ítem:

| Test | Base (MiniCPM5-2B) | ThoxAgent-2B |
|---|---|---|
| GSM8K accuracy | no medido | 84,0% |
| MATH L1–4 accuracy | no medido | 74,0% |
| ARC-Challenge accuracy | no medido | 80,0% |
| Tool calls: llamada nativa realizada | no medido | 98,6% |
| Tool calls: coincidencia exacta | no medido | 50,7% |
| Sin llamada cuando ninguna herramienta aplica | no medido | 88,0% |
| GSM8K tokens medianos de respuesta | no medido | 800 |
| MATH tokens medianos de respuesta | no medido | 680 |
| ARC tokens medianos de respuesta | no medido | 478 |

Resultados del enrutamiento de lanes (12 tareas retenidas, THOX lane eval v0.1):

| Variante | Pass rate |
|---|---|
| Adaptador bf16 | 100% |
| Q4_K_M GGUF, llama.cpp | 91,67% |
| Q4_K_M GGUF, Ollama, thinking off | 91,67% |
| Q4_0 GGUF, llama.cpp (ThoxAir, ThoxKey, Ollama latest) | 100% |
| Q5_K_M GGUF, llama.cpp (ThoxMini, ThoxClip) | 100% |
| Q8_0 GGUF, llama.cpp (ThoxUltra) | 100% |
| MiniCPM5-2B base | 75% |
| Formato válido (todas las variantes) | 100% |
| Guardrail limpio (todas las variantes) | 100% |

El autor advierte que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50 ítems) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de RAM medido de 2.000 MB en ThoxAir (Q4_K_M, contexto 8.192) y 3.041 MB en ThoxMini/ThoxClip/ThoxKey (Q4_K_M, contexto 32.768).
- Tamaños de archivo: Q4_K_M 1,56 GB; F16 5,04 GB; adaptador safetensors 201 MB.
- GPU recomendadas: no se especifican GPU de datacenter (A100, H100) en la información disponible; el modelo está orientado a CPU y hardware de borde (Allwinner A733), así como Apple Silicon según los tags.
- Cabe en GPU de consumo: sí, por tamaño (1,56 GB en Q4_K_M), aunque no se documentan pruebas específicas en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxagent-2b`), llama.cpp, y el adaptador PEFT vía librería peft.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAgent-2B | no disponible (base MiniCPM5-2B) | 8.192–32.768 | 98,6% nativo / 50,7% exacto | Propietaria THOX.ai con base Apache 2.0 | Hugging Face, Ollama |
| MiniCPM5-2B (base) | 2B (por nombre) | no disponible | 75% pass rate en lane eval | Apache 2.0 | Hugging Face |
| Otros modelos de 2B para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (modelos pequeños especializados en tool calling) no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base MiniCPM5-2B, que obtiene un 75% de pass rate frente al 100% del adaptador en la evaluación de enrutamiento de lanes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un fine-tune sobre MiniCPM5-2B, podría heredar sesgos del modelo base y del dataset UltraData-SFT-Agent-2609.
- Riesgo de alucinación: no cuantificado; la coincidencia exacta en tool calls es del 50,7%, lo que implica que aproximadamente la mitad de las llamadas no coinciden exactamente con la referencia, aunque el formato sea válido.
- Limitación de idioma: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Limitación de contexto: 8.192 tokens en ThoxAir frente a 32.768 en otros dispositivos; contextos mayores no están soportados en la configuración de borde.
- Restricciones de licencia: licencia propietaria de THOX.ai sobre base Apache 2.0; el uso comercial del adaptador puede estar restringido y requiere revisar los términos en el enlace de licencia.
- Caveat de evaluación: los benchmarks son declarados por el autor, no verificados, con conjuntos pequeños (±4 a ±7 puntos de margen) y medidos en un solo PC; el autor recomienda tratar diferencias cercanas como empates.
- El modelo base no fue evaluado en la mayoría de tests (columna "not measured"), por lo que la comparación con el base es parcial.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño del modelo a partir del tamaño de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAgent-2B
- Modelo base MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- Ollama: https://ollama.com/thox-ai/thoxagent-2b
- Sitio de THOX.ai: https://thox.ai
- Dataset de entrenamiento: openbmb/UltraData-SFT-Agent-2609 (referenciado en la model card)
- Enlace de licencia: https://huggingface.co/openbmb/MiniCPM5-2B
