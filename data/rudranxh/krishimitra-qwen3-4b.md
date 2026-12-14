# Rudranxh/krishimitra-qwen3-4b

## Resumen

KrishiMitra es un ajuste fino del modelo Qwen3-4B-Instruct-2507 orientado a consultas agrícolas en inglés, hindi e hinglish (hindi escrito en alfabeto latino). Lo desarrolla el usuario Rudranxh y se distribuye con licencia Apache 2.0. El modelo parte de la arquitectura transformer densa de Qwen3 con 4.000 millones de parámetros y se especializa en un dominio muy concreto: tipos de suelo, elección de cultivo y estación de siembra (kharif, rabi y zaid).

El ajuste se realizó con QLoRA (r=16, alpha=32, aplicado a todas las capas lineales) en dos fases: una primera versión entrenada con 9.561 ejemplos de fuentes como KisanVaani, el dataset de preguntas y respuestas agrícolas de Argilla, QA agrícola en hindi y conversaciones en hinglish, y una segunda versión que continúa el entrenamiento con 2.542 ejemplos adicionales, de los cuales 1.242 se generaron a partir de tablas de cultivo, suelo y estación (34 cultivos y 7 suelos) en los tres idiomas, más 1.300 ejemplos de repetición de la primera fase.

Es relevante por su enfoque de dominio estrecho y bajo coste de despliegue: el autor publica pesos fusionados en fp16 y una cuantización GGUF de 8 bits de 4,3 GB, pensada para ejecutarse en local con Ollama o llama.cpp. No obstante, el propio autor advierte de una precisión aproximada del 70 % en respuestas de prueba, por lo que su uso en producción requiere verificación externa de los datos agronómicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits); pesos completos en fp16 |
| Idiomas soportados | ingles, hindi, hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, 3 shards) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, sin modificaciones estructurales. El ajuste se aplicó mediante QLoRA con rango 16, alpha 32 y adaptadores en todas las capas lineales, sobre un total de dos fases de entrenamiento. La primera versión usó 9.561 ejemplos durante una época, combinando KisanVaani, el conjunto de preguntas y respuestas agrícolas de Argilla, QA agrícola en hindi y conversaciones en hinglish. La segunda versión continuó desde la primera con 2.542 ejemplos: 1.242 pares generados a partir de tablas de cultivo, suelo y estación (34 cultivos, 7 suelos) en los tres idiomas, más 1.300 ejemplos de repetición de la primera fase para mitigar el olvido catastrófico.

La pérdida de evaluación descendió de 0,929 a 0,785 y la precisión por token en evaluación se sitúa en el 79,2 %. El formato de prompt es ChatML plano con un system prompt fijo que instruye al modelo a responder en el mismo idioma y estilo que el usuario (inglés, hindi o hinglish). Para Ollama se recomienda temperatura 0,3. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, hindi e hinglish sobre temáticas agrícolas.
- Respuesta a preguntas sobre tipos de suelo y su idoneidad para distintos cultivos.
- Recomendación de cultivo según estación (kharif, rabi, zaid).
- Cobertura de 34 cultivos y 7 tipos de suelo en el conjunto de entrenamiento tabular.
- Adaptación al registro lingüístico del usuario, incluyendo hinglish en alfabeto latino.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento explícito (etiquetas think): no documentado para este ajuste.

## Casos de uso

- Asistente de consulta agrícola en local para zonas con conectividad limitada: el GGUF Q8_0 de 4,3 GB se ejecuta con Ollama o llama.cpp en hardware modesto, sin depender de la nube.
- Atención al agricultor en centros de extensión agraria: el modelo responde en hindi e hinglish, lo que facilita la comunicación con usuarios que no dominan el inglés.
- Recomendación de estación de siembra: dado un cultivo y una región, el modelo sugiere la estación adecuada (kharif, rabi, zaid), siempre contrastando con la tabla de referencia.
- Clasificación orientativa de suelos: el modelo puede describir qué cultivos encajan con un tipo de suelo concreto entre los 7 contemplados en el entrenamiento.
- Generación de borradores de material divulgativo: redacción de fichas breves sobre cultivos en los tres idiomas para su revisión posterior por un técnico.
- Chatbot de primera línea con derivación a experto: al tener una precisión aproximada del 70 %, encaja como filtro inicial que escala las consultas críticas a un agrónomo humano.
- Prototipado rápido de asistentes de dominio: sirve como base para experimentar con QLoRA en nichos verticales dado su bajo coste de ajuste y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son métricas internas de entrenamiento: pérdida de evaluación de 0,929 a 0,785 y precisión por token del 79,2 % en evaluación. El autor indica que aproximadamente 7 de cada 10 respuestas de prueba son correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos fp16 completos requieren alrededor de 8 GB; el GGUF Q8_0 de 4,3 GB requiere aproximadamente 5-6 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el GGUF Q8_0; una RTX 3060 de 12 GB o superior permite ejecutar los pesos fp16.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores con la cuantización Q8_0.
- Opciones de despliegue: Ollama (con Modelfile proporcionado por el autor), llama.cpp, Transformers y vLLM para los pesos fp16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrishiMitra (Qwen3-4B) | 4.000 M | no disponible | Agricultura (en, hi, hinglish) | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3-4B-Instruct-2507 | 4.000 M | no disponible | Generalista | Apache 2.0 | Hugging Face, Ollama |
| KisanVaani (dataset/base agrícola) | no disponible | no disponible | Agricultura | no disponible | Usado como fuente de entrenamiento |

No se dispone de datos de benchmarks comparativos que permitan contrastar el rendimiento de KrishiMitra frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Precisión limitada: el autor estima que alrededor de 7 de cada 10 respuestas de prueba son correctas.
- Errores documentados en combinaciones de suelo y estación, y en meses de siembra, especialmente en hindi.
- Riesgo de alucinación en datos agronómicos: el autor recomienda consultar tablas de referencia y pasarlas en el prompt en lugar de confiar en la memoria del modelo.
- Cobertura de idiomas restringida a inglés, hindi y hinglish; no se documenta soporte para otras lenguas.
- Longitud de contexto no documentada en la información disponible.
- Uso en producción: requiere verificación contra fuentes oficiales (departamentos de agricultura estatales) antes de dar recomendaciones al agricultor.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre la exactitud de las recomendaciones agronómicas recae en el integrador.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Rudranxh/krishimitra-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub con Modelfile: mencionado en la model card, URL no disponible en la información proporcionada
- Dataset KisanVaani: no disponible
- Dataset agrícola de Argilla: no disponible
