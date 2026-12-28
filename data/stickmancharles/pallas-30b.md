# StickmanCharles/Pallas-30B

## Resumen

Pallas-30B es un adaptador LoRA publicado por Charles Tao (StickmanCharles) sobre el modelo base Muse-Glimmer-1.5-30B de Meta, especializado en la generación de contratos inteligentes en Aiken, el lenguaje de contratos para la red Cardano. No es un modelo entrenado desde cero ni un fine-tuning nuevo: es el resultado de promediar los pesos de otros dos adaptadores del mismo autor, Athena-30B y Metis-30B, mediante la técnica conocida como model soup (Wortsman et al., 2022).

El objetivo del proyecto es disponer de un asistente de código capaz de escribir código Aiken v1.1 contra la biblioteca estándar v2.2.1 sin depender de paquetes externos. El autor lo publica como liberación de investigación de un proyecto de estudiante y advierte explícitamente de que su rendimiento no supera al de Athena, por lo que recomienda usar Athena para escribir Aiken en producción.

La relevancia práctica es limitada pero concreta: el ecosistema de herramientas de IA para Aiken es muy reducido y este modelo, junto con sus progenitores, ofrece una referencia reproducible y con evaluación pública sobre una batería de 30 tareas de programación verificadas con el compilador real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Muse-Glimmer-1.5-30B); se distribuye como adaptador LoRA (PEFT) |
| Parámetros totales | 30B en el modelo base (el adaptador LoRA añade un número reducido de parámetros, no desglosado) |
| Parámetros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (bitsandbytes, copia Unsloth del base) y GGUF Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors` + `adapter_config.json`) y GGUF (`Pallas-30B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

Pallas-30B no introduce arquitectura nueva. Hereda la del modelo base Muse-Glimmer-1.5-30B, un transformer decoder-only de 30B de parámetros, y se distribuye exclusivamente como adaptador LoRA sobre ese base. La construcción del adaptador es un promedio elemento a elemento de los tensores de dos adaptadores previos, Athena-30B y Metis-30B, aplicado por separado a las matrices A y B de cada capa LoRA. El autor señala que esto no equivale exactamente al promedio de los dos modelos completos, aunque la diferencia es pequeña dado que ambos adaptadores parten del mismo base y son muy similares entre sí (Metis se entrenó a partir de Athena con solo 80 pasos pequeños).

No hay entrenamiento propio ni datos nuevos: el adaptador hereda los datos de Athena (AmiBening/cardano-aiken-stdlib-v2-1 y StickmanCharles/Athena-Aiken-Examples) y los prompts de Metis. La evaluación se realizó con decodificación greedy, hasta 2.048 tokens nuevos por respuesta en esfuerzo bajo y 3.072 en medio, con reintentos basados en el error del compilador (hasta tres intentos por tarea). El autor indica que no se usó ninguna tarea del examen en el entrenamiento.

## Capacidades

- Generación de código Aiken v1.1 contra la biblioteca estándar v2.2.1, sin paquetes adicionales.
- Generación de funciones simples, validadores y validadores con múltiples comprobaciones (niveles 1, 2 y 3 del examen del autor).
- Razonamiento en modo "thinking" con etiquetas think, con niveles de esfuerzo configurables (low y medium documentados).
- Capacidad de autocorrección iterativa: el modelo puede recibir el error del compilador y reescribir el código (hasta tres intentos en la evaluación).
- Generación de texto conversacional en inglés (pipeline text-generation, tag conversational).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Prototipado de validadores Cardano en Aiken: el modelo genera validadores completos que compilan contra Aiken v1.1.24 y stdlib v2.2.1, útil para explorar diseños de contratos antes de escribir la versión definitiva a mano.
- Asistencia en el desarrollo de funciones auxiliares de la biblioteca estándar: tareas de nivel 1 (funciones puras) son el punto más fuerte del modelo según la evaluación del autor (9 de 10 tareas superadas en tres intentos).
- Bucle de compilación y corrección automática: el modelo acepta el mensaje de error del compilador y reintenta, lo que permite integrarlo en un script que itere hasta que el código compile.
- Generación de ejemplos y tests de Aiken para documentación o material formativo: el modelo puede producir fragmentos compilables que sirvan como base para ejercicios.
- Investigación sobre model soups en dominios de código especializado: Pallas es un caso reproducible y con código de fusión publicado (unas pocas líneas con safetensors), útil para estudiar cómo se comporta el promedio de adaptadores LoRA cuando los modelos son muy similares.
- Evaluación comparativa de adaptadores LoRA: sirve como referencia para medir el impacto del promediado frente a los adaptadores originales Athena y Metis con el mismo examen y las mismas reglas.
- No se recomienda su uso para desplegar contratos que gestionen fondos reales sin revisión y auditoría humana, tal como advierte el propio autor.

## Benchmarks y rendimiento

Evaluación sobre el "Aiken exam" del autor: 30 tareas de programación con tests ocultos, corregidas con el compilador Aiken v1.1.24 y stdlib v2.2.1. Nivel 1: funciones; nivel 2: validadores simples; nivel 3: validadores con varias comprobaciones. Una respuesta aprueba solo si compila y supera todos los tests ocultos. Una ejecución por modelo, decodificación greedy.

| Modelo | Esfuerzo | Aprueba al primer intento (de 30) | Aprueba en tres intentos (de 30) | Nivel 1 / 2 / 3 (tres intentos) | Compila en tres intentos |
|---|:-:|:-:|:-:|:-:|:-:|
| Muse Glimmer 1.5 30B (sin fine-tuning) | low | 4 | 9 | 9 / 0 / 0 | 9 |
| Athena | low | 13 | 18 | 10 / 5 / 3 | 19 |
| Metis | low | 12 | 17 | 9 / 6 / 2 | 18 |
| **Pallas** | low | **11** | **17** | 9 / 7 / 1 | 21 |
| Muse Glimmer 1.5 30B (sin fine-tuning) | medium | 5 | 9 | 9 / 0 / 0 | 9 |
| Athena | medium | 14 | 22 | 10 / 7 / 5 | 23 |
| Metis | medium | 11 | 17 | 9 / 6 / 2 | 20 |
| **Pallas** | medium | **12** | **19** | 9 / 6 / 4 | 22 |

Observaciones del autor: Pallas queda por debajo de Athena en ambos niveles de esfuerzo (una tarea menos en low, tres menos en medium). En esfuerzo bajo, Pallas es el que más compila (21 tareas) pero falla tests ocultos en 4 de ellas, frente a 1 de 19 en Athena. El autor atribuye el resultado a que Athena y Metis eran demasiado similares para que el promedio aportase ganancia.

## Requisitos de hardware

- El adaptador LoRA se carga sobre el modelo base en su copia 4-bit de Unsloth (`unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit`), que según el autor requiere una GPU con al menos 24 GB de memoria.
- GPU recomendadas: no hay recomendaciones explícitas del autor; por el requisito de 24 GB, encajan A100 40/80 GB, H100, L40S y, en el segmento consumer, RTX 3090, RTX 4090 y RTX 5090 (24 GB o más).
- No cabe en GPUs consumer de 16 GB o menos en la configuración 4-bit documentada.
- También se ofrece una versión GGUF Q4_K_M (`Pallas-30B-Q4_K_M.gguf`), pensada para llama.cpp y derivados; el autor no detalla requisitos de VRAM para esa ruta.
- Opciones de despliegue: Transformers + PEFT + bitsandbytes + accelerate (ruta documentada), llama.cpp/Ollama mediante el GGUF. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles. La evaluación se realizó en Colab con hasta 2.048 tokens nuevos por respuesta en esfuerzo bajo y 3.072 en medio, sin métricas de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Rendimiento en el examen (medium, tres intentos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Pallas-30B** | Muse-Glimmer-1.5-30B | 30B (LoRA) | No disponible | 19 / 30 | Apache 2.0 | HF: adaptador LoRA + GGUF Q4_K_M |
| Athena-30B | Muse-Glimmer-1.5-30B | 30B (LoRA) | No disponible | 22 / 30 | Apache 2.0 | HF (modelo del mismo autor) |
| Metis-30B | Muse-Glimmer-1.5-30B | 30B (LoRA) | No disponible | 17 / 30 | Apache 2.0 | HF (modelo del mismo autor) |
| Muse-Glimmer-1.5-30B (sin fine-tuning) | — | 30B | No disponible | 9 / 30 | No disponible | HF (modelo base de Meta) |

No se dispone de datos de benchmarks de modelos de código generalistas (tipo Qwen-Coder, DeepSeek-Coder o Codestral) evaluados con este mismo examen, por lo que la comparación se limita a los modelos del mismo linaje.

## Limitaciones y advertencias

- Es una liberación de investigación de un proyecto de estudiante; el autor recomienda usar Athena en lugar de Pallas para escribir Aiken.
- El promedio de adaptadores no mejoró al mejor progenitor: Pallas rinde por debajo de Athena en ambos niveles de esfuerzo evaluados.
- Compilar no equivale a pasar: en esfuerzo bajo, 4 de las 21 tareas que compilan fallan tests ocultos.
- Hereda los problemas de los datos de entrenamiento de Athena y el punto ciego de la recompensa de Metis, según el propio autor.
- Riesgo de alucinación en APIs de la biblioteca estándar de Aiken: el modelo está fijado a Aiken v1.1 y stdlib v2.2.1 y no cubre otros paquetes.
- Solo inglés; no se documenta soporte multilingüe.
- Las puntuaciones provienen de una única ejecución por modelo, por lo que las diferencias de una o tres tareas pueden deberse al azar.
- Los tests ocultos verifican el comportamiento descrito en cada tarea, no buscan todos los posibles ataques; superar el examen no es prueba de seguridad del contrato generado.
- No desplegar el código generado en contratos que gestionen fondos reales sin revisión y auditoría.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso en proyectos grandes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StickmanCharles/Pallas-30B
- Athena-30B: https://huggingface.co/StickmanCharles/Athena-30B
- Metis-30B: https://huggingface.co/StickmanCharles/Metis-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Copia 4-bit del base (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
- Dataset AmiBening/cardano-aiken-stdlib-v2-1: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Dataset StickmanCharles/Athena-Aiken-Examples: https://huggingface.co/datasets/StickmanCharles/Athena-Aiken-Examples
- Paper de model soups (Wortsman et al., 2022): https://arxiv.org/abs/2203.05482
- Lenguaje Aiken: https://aiken-lang.org
- Sitio del autor: https://stickmancharles.com
- Sitio del autor (segundo dominio): https://echoforgeef.com
