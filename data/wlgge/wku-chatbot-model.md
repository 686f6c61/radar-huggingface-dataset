# wlgge/wku-chatbot-model

## Resumen

wku-chatbot-model (identificador interno `wku-run-06`) es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario wlgge en Hugging Face. No es un modelo de propósito general: está entrenado específicamente para responder preguntas sobre la Universidad Wonkwang (원광대학교) devolviendo un JSON corto con tres claves (`answers`, `sources`, `abstain`), a partir de un conjunto de documentos de referencia que le inyecta un arnés externo (`src/student_bot`). Se trata de un artefacto académico para un proyecto de fin de curso, no de un modelo pensado para producción general.

El modelo parte de la arquitectura transformer densa de Qwen2.5-0.5B-Instruct (494.032.768 parámetros, contexto nativo de 32.768 tokens en el modelo base) y aplica un LoRA de rango 16 sobre 7 capas lineales, que después se fusiona con los pesos base y se convierte a GGUF en precisión f16. El entrenamiento fue muy reducido: 98 ejemplos, 3 épocas (75 pasos), learning rate 2e-4 y 116,2 segundos en una GPU, con una pérdida media de 0,0759.

Su relevancia es limitada y muy acotada: sirve como ejemplo reproducible de ajuste fino con LoRA para una tarea de extracción factual con citación de fuentes y abstención explícita, y como pieza de un pipeline RAG mínimo en coreano. Fuera de ese contexto (preguntas sobre la Universidad Wonkwang con documentos de referencia inyectados) el modelo no está diseñado para funcionar y su utilidad es prácticamente nula.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), ajuste LoRA fusionado |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantización | GGUF f16 (único artefacto publicado); el modelo base admite cuantizaciones GGUF/AWQ/GPTQ habituales, no verificadas para este ajuste |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`wku-run-06.gguf`, 994 MB); el repo incluye también el adaptador LoRA |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct, revisión `7ae557604adf67be50417f59c2c2f167def9a775` |
| Método de ajuste | LoRA, rango 16, 7 capas lineales, fusionado con el base |
| Tamaño del repo | 1,0 GB |
| Hash del GGUF | sha256 `3f519ef04bc7457ae74fdb8fa468e402fc95dc6d41a2444d688f2f860c04ca3a` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atención de causal estándar, normalización RMSNorm y embeddings RoPE. Sobre esa base se entrenó un adaptador LoRA de rango 16 aplicado a 7 capas lineales, que posteriormente se fusionó con los pesos originales y se exportó a GGUF en f16. No hay innovaciones arquitectónicas propias: el valor del modelo está exclusivamente en el ajuste de comportamiento.

El conjunto de entrenamiento es muy pequeño: 98 preguntas (55 de tipo factual, 18 compuestas y 25 marcadas como "unknown", es decir, sin respuesta en los documentos de referencia), con 98 ejemplos efectivos y ningún descarte. Se entrenó durante 3 épocas (75 pasos) con learning rate 2e-4 en CUDA, en 116,2 segundos, alcanzando una pérdida media de 0,0759. El arnés de evaluación y entrenamiento (`src/student_bot/__init__.py`, sha256 `e5d05d333b81`) impide que las preguntas de validación y del conjunto público de 20 preguntas se filtren al conjunto de entrenamiento. No se documenta uso de RLHF ni DPO; el ajuste es puramente supervisado sobre pares pregunta-documentos-respuesta en formato JSON.

## Capacidades

- Generación de JSON estructurado con exactamente tres claves: `answers` (lista de cadenas), `sources` (lista de identificadores de documento) y `abstain` (booleano).
- Extracción factual a partir de documentos de referencia inyectados en el prompt por el arnés externo.
- Respuestas compuestas que combinan varios hechos de distintos documentos en una sola salida.
- Abstención explícita (`abstain: true` o respuesta "답변 불가") cuando la información no figura en los documentos de referencia, aunque con fiabilidad limitada (véanse los fallos en la sección de benchmarks).
- Citación de las fuentes utilizadas mediante identificadores de documento (`wku-history`, `wku-values`, `wku-symbols`, `wku-location`, `wku-services`).
- Multilingüe: no. El modelo está entrenado y evaluado únicamente en coreano.
- Tool calling / function calling: no disponible; no se menciona en la model card.
- Capacidades de agente o razonamiento multi-paso: no; el modelo no está diseñado para ello.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Chatbot de preguntas frecuentes sobre la Universidad Wonkwang: el modelo responde en JSON con hechos extraídos de los documentos de referencia que le pasa el arnés, lo que permite integrarlo en una interfaz conversacional que renderice las respuestas y las fuentes citadas. Es su caso de uso previsto y el único validado.
- Evaluación de pipelines RAG en docencia: sirve como banco de pruebas para medir extracción factual, citación correcta y abstención en un dominio cerrado, con un conjunto de 20 preguntas de validación y 20 públicas ya definidas.
- Reproducción de experimentos de ajuste fino con LoRA: al documentar rango, capas, hiperparámetros, tiempo de entrenamiento y hashes, es un ejemplo reproducible de ajuste de un modelo de 0,5B en una sola GPU en menos de dos minutos.
- Extracción estructurada de datos institucionales: dado un conjunto de documentos y una pregunta, devuelve un JSON con las respuestas y las fuentes, lo que facilita su consumo por un backend que necesite datos normalizados (por ejemplo, para rellenar fichas o tarjetas informativas).
- Verificación de citación de fuentes: el campo `sources` permite auditar de qué documento procede cada dato, útil en flujos donde la trazabilidad es requisito (por ejemplo, atención al estudiante con respaldo documental).
- Pruebas de robustez frente a preguntas sin respuesta: el conjunto "unknown" permite evaluar la tasa de alucinación de un modelo pequeño en tareas de abstención, un escenario habitual en sistemas de preguntas y respuestas sobre documentación corporativa.

## Benchmarks y rendimiento

Los únicos datos disponibles son las puntuaciones del evaluador del curso (sobre 100 puntos), no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Conjunto | Preguntas | Total | Fact | Composite | Unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 88,17 | 91,67 | 90,83 | 75,00 |
| public | 20 | 88,30 | 90,00 | 96,50 | 75,00 |

Desglose de fallos en validación: 1 pregunta "unknown" respondida incorrectamente (-5,00 en la media), 2 preguntas con hechos omitidos o sobrantes (-6,33) y 1 pregunta con fuente omitida o sobrante (-0,50). En el conjunto público: 1 "unknown" respondida (-5,00), 1 factual con hecho omitido (-5,00) y 3 con fuentes incorrectas (-1,70). No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF f16 ocupa 994 MB, por lo que requiere aproximadamente 1,5-2 GB de VRAM en función del contexto y del runtime. Una cuantización Q4_K_M reduciría el peso a unos 300-400 MB, aunque no se publica ese artefacto.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.). En A100 o H100 el modelo queda enormemente infrautilizado; no tiene sentido desplegarlo en hardware de centro de datos.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (la model card indica Ollama 0.40.19 como entorno de prueba), y cualquier runtime compatible con GGUF. vLLM y TGI no están verificados para este artefacto concreto.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (0,5B) se espera una latencia de decodificación de decenas de tokens por segundo en CPU y de cientos en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---:|---|---|---|---|
| wku-chatbot-model | 494 M | no disponible (base: 32.768) | ko | Apache-2.0 | Ajuste LoRA para QA cerrado sobre la Universidad Wonkwang con salida JSON |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 | multilingüe (incluye ko) | Apache-2.0 | Modelo base de propósito general, sin formato JSON forzado ni citación de fuentes |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | multilingüe | Apache-2.0 | Alternativa de mayor tamaño con mejores capacidades generales, sin ajuste específico |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 | multilingüe | Llama 3.2 Community License | Alternativa de tamaño similar, con licencia más restrictiva y sin ajuste específico |

La comparación relevante es frente al propio modelo base: el ajuste LoRA mejora la adherencia al contrato JSON y la citación de fuentes en el dominio concreto, a costa de perder cualquier capacidad de conversación general. Frente a modelos de 1-1,5B, este ajuste es más pequeño y especializado, pero no ofrece mejor rendimiento fuera de su dominio. No se dispone de comparaciones con otros ajustes equivalentes.

## Limitaciones y advertencias

- No es un modelo de conversación general: sin el arnés que inyecta las instrucciones de sistema y los documentos de referencia, no produce respuestas útiles ni respeta el contrato JSON.
- Riesgo de alucinación documentado: en el conjunto de validación responde "1967" a una pregunta cuya respuesta correcta era "답변 불가" (pregunta sobre el año de instalación del doctorado), y en el conjunto público responde "1946" a una pregunta sin respuesta en los documentos.
- Errores de extracción factual: en `valid-09` devuelve "12월 31일" en lugar de "1971년 12월 31일", y en `public-01` responde "전북특별자치도" cuando se pedía la ciudad ("익산시").
- Errores de citación: en varias preguntas asigna la fuente `wku-values` cuando la correcta era `wku-history` (`public-09`, `public-14`), y omite fuentes en respuestas compuestas (`public-16`).
- Entrenamiento con solo 98 ejemplos: la cobertura del dominio es muy limitada y el modelo probablemente falla ante preguntas sobre la universidad que no se parezcan a las del conjunto de entrenamiento.
- Idioma: solo coreano; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial, pero el modelo no está pensado para producción y su calidad en un dominio abierto no está garantizada.
- Artefacto académico: el autor lo publica como entrega de un curso, con 0 descargas y 1 "like" en el momento de la consulta; no hay mantenimiento ni soporte esperados.
- El repositorio incluye el adaptador LoRA y el GGUF fusionado; conviene verificar el hash sha256 antes de usarlo en cualquier flujo automatizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wlgge/wku-chatbot-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Ollama (runtime indicado en la model card): https://ollama.com
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
