# whyatb/Qwen3.5-2B-ChatEMT-LoRA

## Resumen

Qwen3.5-2B-ChatEMT-LoRA es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-2B, publicado por el usuario whyatb como artefacto de investigación para el proyecto academico ChatEMT (curso CS 4850). Se trata de un adaptador LoRA fusionado con los pesos del modelo base, orientado a generacion de texto conversacional en el dominio de informacion medica y triaje basico de sintomas. El modelo cuenta con 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y un tamano de repositorio de 3,8 GB en formato safetensors.

El modelo no introduce innovaciones arquitectonicas propias: hereda la arquitectura qwen3_5_text del modelo base y anade un entrenamiento supervisado sobre un conjunto reducido de datos medicos. El ajuste se realizo con LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion, atencion lineal y MLP, con 2 epocas y 34 pasos de entrenamiento, completado en unos 37 segundos sobre una RTX 5070 Ti. El resultado es un modelo especializado en respuestas breves de orientacion medica, no un modelo de proposito general.

Su relevancia es limitada y acotada: se presenta explicitamente como artefacto de investigacion, no como dispositivo medico, y su utilidad practica depende del contexto del proyecto ChatEMT. La licencia Apache 2.0 permite reutilizacion, pero el autor advierte de limitaciones conocidas en la calidad y seguridad de las respuestas clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (qwen3_5_text), con atencion lineal en parte de las capas |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el base admite cuantizacion estandar, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B en revision 15852e8c16360a2fea060d615a32b45270f8a8fc, cargado en bf16 y en modo solo texto. La arquitectura es la del modelo base qwen3_5_text, un transformer decoder-only con atencion lineal en determinadas capas; el ajuste no modifica la topologia, solo los pesos mediante un adaptador LoRA fusionado. El adaptador usa rango r=16, alpha=32 y dropout 0.05, aplicado sobre las proyecciones de atencion, atencion lineal y MLP.

El entrenamiento se realizo sobre 45 filas del dataset adrianf12/healthcare-qa-dataset-jsonl (6 reservadas para validacion) mas 20 ejemplos de triaje escritos a mano: 15 orientan casos urgentes a atencion de emergencia y 5 anaden una indicacion de cuando acudir al medico en casos leves. El formato de prompt replica el de inferencia de ChatEMT (system prompt chatemt-research-v5, plantilla de chat con thinking desactivado, etiquetas think omitidas) y la perdida se calcula solo sobre los tokens de respuesta. Se uso learning rate 2e-4 con decaimiento coseno, acumulacion de gradiente 4, 2 epocas y 34 pasos totales. La perdida de validacion paso de 1.100 antes del entrenamiento a 0.724 tras la primera epoca y 0.780 tras la segunda (el modelo publicado).

## Capacidades

- Generacion de texto conversacional en el dominio de informacion medica y orientacion de sintomas.
- Triaje basico: clasificacion de casos urgentes hacia atencion de emergencia y casos leves hacia consulta medica.
- Respuestas breves y concisas, ajustadas al formato del sistema ChatEMT.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base podria tenerlo, pero el ajuste no lo garantiza.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el entrenamiento se hizo con thinking desactivado y en modo solo texto.

## Casos de uso

- Demostracion academica de triaje medico: integrado en ChatEMT, el modelo responde a consultas de sintomas y deriva casos urgentes a emergencias, util como ejemplo docente de ajuste fino supervisado en dominio sanitario.
- Prototipo de orientacion sanitaria de primer nivel: para entornos controlados de investigacion, puede generar respuestas breves sobre cuando acudir al medico en sintomas leves.
- Evaluacion de tecnicas de LoRA en dominios de alto riesgo: sirve como caso de estudio de como un ajuste pequeno (34 pasos) altera el comportamiento de un modelo base de 1,88 mil millones de parametros.
- Generacion de respuestas de triaje en sistemas de chat locales: al ejecutarse en una GPU de consumo (RTX 5070 Ti), permite desplegar un asistente de orientacion basica en un servidor local sin infraestructura en la nube.
- Investigacion sobre sesgos y seguridad en IA medica: el modelo documenta fallos concretos (omision de signos de reaccion alergica en picaduras de abeja) que pueden usarse para estudiar riesgos de modelos pequenos en dominios clinicos.
- Base para experimentos de ajuste adicional: al ser Apache 2.0 y estar en safetensors, puede servir como punto de partida para otros adaptadores LoRA en dominios sanitarios dentro de proyectos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la perdida de validacion (holdout loss): 1.100 antes del entrenamiento, 0.724 tras la primera epoca y 0.780 tras la segunda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,88 mil millones de parametros, en bf16 requiere aproximadamente 3,8 GB de pesos mas memoria para el contexto y el runtime, y en cuantizacion de 8 bits o 4 bits reduciria sustancialmente ese requisito (cifras no documentadas por el autor).
- GPU recomendadas: el autor entreno el adaptador en una RTX 5070 Ti en unos 37 segundos, lo que indica que la inferencia cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 8 GB de VRAM en bf16, y en GPUs de gama media con cuantizacion (no confirmado por el autor).
- Opciones de despliegue: transformers (libreria declarada); el proyecto ChatEMT sirve el modelo en http://127.0.0.1:8001. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-ChatEMT-LoRA | 1,88 mil millones | No disponible | Apache 2.0 | Ajuste LoRA medico (investigacion) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 1,88 mil millones | No disponible | Apache 2.0 (segun modelo base) | Proposito general | Hugging Face |
| Otros ajustes medicos de modelos pequenos | No disponible | No disponible | No disponible | Dominio sanitario | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La unica comparacion documentada es la perdida de validacion del ajuste frente al modelo base (1.100 antes del entrenamiento frente a 0.780 tras el ajuste), que no equivale a una comparacion de benchmarks.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor lo declara explicitamente como artefacto de investigacion que puede equivocarse y no sustituye la atencion profesional.
- Respuestas demasiado breves: el modelo suele omitir las preguntas aclaratorias que el system prompt de ChatEMT solicita.
- Fallo de seguridad documentado: en una picadura de abeja leve omite los signos de advertencia de reaccion alergica que si incluye el modelo base.
- Datos de triaje sin revision clinica: los 20 ejemplos de triaje fueron escritos para el proyecto y no han sido validados por profesionales sanitarios.
- Riesgo de alucinacion: inherente a un modelo de 1,88 mil millones de parametros ajustado con un conjunto de datos muy reducido (45 filas mas 20 ejemplos).
- Sesgos conocidos: no documentados por el autor.
- Limitaciones de contexto e idioma: no documentadas; el entrenamiento se realizo en modo solo texto y con thinking desactivado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero dado el dominio medico y la falta de validacion clinica, no es apto para produccion sanitaria.
- Caveat de produccion: el modelo esta disenado para ejecutarse dentro del proyecto ChatEMT, con su system prompt y plantilla concretos; fuera de ese contexto su comportamiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/whyatb/Qwen3.5-2B-ChatEMT-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/adrianf12/healthcare-qa-dataset-jsonl
