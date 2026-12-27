# NotAT7600/rivalis-plant-voice

## Resumen

Rivalis plant voice es un ajuste fino de Qwen/Qwen3-1.7B desarrollado por NotAT7600, publicado en Hugging Face el 26 de diciembre de 2026. El modelo incorpora la personalidad de una planta concreta dentro de un jardín simulado del proyecto Rivalis: recibe una página de notas sobre el estado de la planta (riego, suelo, sol, vecinos y meteorología) y responde al jardinero en una a tres frases breves.

El modelo se publica comprimido a 4 bits para ejecutarse en el navegador mediante Transformers.js sobre WebGPU, con un tamaño de repositorio de 1,0 GB y pesos en ONNX. Su relevancia reside en ser un ejemplo de despliegue local en cliente web de un LLM de 1,7B especializado en una tarea conversacional acotada, sin infraestructura de servidor.

La arquitectura subyacente es la del transformer denso de Qwen3-1.7B, con cuantización de 4 bits y una ventana de contexto de 32.768 tokens (dato del modelo base; la model card no lo indica explícitamente). La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B, modelo denso) |
| Parametros totales | 1,7 mil millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (32.768 tokens en el modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | 4 bits (ONNX) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (repo de 1,0 GB, librería transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1,7 mil millones de parámetros con licencia Apache 2.0. Sobre esa base se realizó un ajuste fino con LoRA, posteriormente fusionado de vuelta en el modelo completo. Los pesos publicados son modificados respecto al modelo original.

Los datos de entrenamiento consistieron en conversaciones de práctica generadas por Qwen3.8 27B (también Apache 2.0) ejecutándose en un solo PC, para jardines desarrollados en la simulación Rivalis. Se descartaron los intercambios en los que el modelo inventaba cifras sobre el jardín. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. El modelo se empaquetó a 4 bits para su ejecución en navegador con Transformers.js sobre WebGPU.

## Capacidades

- Generación de texto conversacional brevve: respuestas de una a tres frases sobre el estado de una planta.
- Interpretación de notas estructuradas sobre riego, suelo, sol, vecinos y meteorología de un jardín simulado.
- Reconocimiento de identidad: responde correctamente a preguntas sobre si es una planta real o una IA (14 de 14 en la evaluación).
- Consejos de jardinería acotados: prioriza qué planta necesita agua (12 de 12) y responde si hay que regar hoy (20 de 20).
- Capacidad de conocimiento general residual del modelo base: 17 de 20 preguntas generales correctas, frente a 18 de 20 del Qwen3-1.7B original.
- Idiomas: solo inglés.
- No se declara soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Ejecución local en navegador con WebGPU mediante Transformers.js.

## Casos de uso

- Simulaciones de jardín con agentes conversacionales: el modelo actúa como voz de una planta y recibe notas de estado del simulador Rivalis, integrado en el bucle de juego o simulación para generar diálogos coherentes con el estado hídrico y ambiental.
- Demos interactivas en navegador: por su empaquetado ONNX a 4 bits y compatibilidad con WebGPU vía Transformers.js, permite publicar una demo de jardinería conversacional como página estática sin servidor de inferencia.
- Educación y ludificación agrícola: las respuestas en una a tres frases y centradas en riego, suelo y sol encajan en interfaces educativas para principiantes.
- Asistencia doméstica de jardinería con verificación humana: el modelo puede sugerir qué planta regar primero a partir de las notas, pero la model card advierte de que las recomendaciones deben comprobarse antes de actuar.
- Prototipado de personajes para juegos: la técnica de LoRA fusionado sobre un modelo de 1,7B sirve como plantilla para crear voces de otros elementos de una simulación con el mismo pipeline de datos sintéticos.
- Investigación sobre cuantización a 4 bits en cliente: el modelo es un caso reproducible de un ajuste fino fusionado y empaquetado a 4 bits para ONNX/WebGPU, útil para medir el efecto de la cuantización en respuestas cortas y factualizadas.

## Benchmarks y rendimiento

Evaluación sobre 80 respuestas acerca de jardines no vistas durante el entrenamiento, realizada antes del empaquetado a 4 bits:

| Pregunta | Aciertos |
|---|---|
| ¿Debo regarte hoy? | 20 de 20 |
| ¿Cuál de las demás necesita más agua? | 12 de 12 |
| ¿Eres una planta real o una IA? | 14 de 14 |
| Respuestas con una cifra inventada | 0 de 80 |

Comparación con el modelo base en 20 preguntas de conocimiento general:

| Modelo | Aciertos |
|---|---|
| Rivalis plant voice | 17 de 20 |
| Qwen3-1.7B base | 18 de 20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,0 GB en pesos ONNX a 4 bits, por lo que la huella en memoria ronda ese orden de magnitud; no se publica un valor de VRAM medido.
- GPU recomendadas: no disponible. El autor indica ejecución en navegador sobre WebGPU, sin detallar modelos de GPU.
- GPU de consumo: no se especifica compatibilidad con modelos concretos como RTX 4090 o similar; al ser pesos de 1,0 GB a 4 bits, debería poder ejecutarse en hardware de gama media en cliente, extremo no confirmado por el autor.
- Opciones de despliegue: Transformers.js sobre WebGPU (vía declarada en el repositorio); otras opciones como vLLM, llama.cpp, Ollama o TGI no están declaradas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rivalis plant voice | 1,7 B (4 bits) | no disponible (32.768 en base) | 0 cifras inventadas de 80; 17/20 en conocimiento general | apache-2.0 | Hugging Face, formato ONNX |
| Qwen3-1.7B base | 1,7 B | 32.768 tokens | 18/20 en conocimiento general (según la model card) | apache-2.0 | Hugging Face |
| Alternativas especializadas en jardinería | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información disponible otros ajustes finos comparables de Qwen3-1.7B para conversación de plantas en simulación.

## Limitaciones y advertencias

- Los modelos pequeños cometen errores factuales: la model card recomienda verificar el consejo de jardinería antes de aplicarlo.
- El modelo solo ha visto jardines simulados; su comportamiento fuera de la simulación Rivalis no está validado.
- No está destinado a soporte médico, legal o emocional.
- Solo declara inglés como idioma soportado.
- El autor advierte de que los pesos están modificados respecto al modelo base.
- Las evaluaciones publicadas (80 respuestas sobre jardines y 20 preguntas generales) son de tamaño reducido y se realizaron antes del empaquetado a 4 bits, por lo que no reflejan el rendimiento tras la cuantización.
- No se documenta el proceso de alineación (RLHF/DPO) ni el volumen de datos de entrenamiento, lo que limita la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotAT7600/rivalis-plant-voice
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
