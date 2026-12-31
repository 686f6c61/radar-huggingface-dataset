# vectolith/ash-prime-GGUF

## Resumen

ASH PRIME 1.1 GGUF es la distribucion cuantizada en formato GGUF de ASH PRIME 1.1, un modelo afinado por Vectolith sobre la base Qwen/Qwen3.5-9B (Apache-2.0) para uso como asistente personal conversacional. El ajuste se realizo con QLoRA sobre un corpus de 40.000 filas del dataset distillation-lab, y el resultado busca una voz propia (directa, animada y calida), adaptacion a rol y personalidad, llamadas a herramientas limpias y reconocimiento honesto de la incertidumbre.

El modelo conserva los 8.953.803.264 parametros del base (aproximadamente 9B) y se publica en tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) listas para usarse en llama.cpp y Ollama. Es relevante ahora porque ofrece un asistente afinado de ~9B con licencia Apache-2.0, pesos cuantizados verificados con pruebas de humo y una evaluacion declarada de 115/120 en un conjunto de 120 items (54/56 en el subconjunto legacy), lo que lo convierte en una opcion comoda para despliegue local en portatiles y estaciones de trabajo sin GPU de gran formato.

La ficha se basa unicamente en la informacion publicada en la model card y en los metadatos del Hub; los datos no disponibles se indican de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (Copyright 2026 Vectolith; aplican tambien los terminos del base Qwen/Qwen3.5-9B) |
| Formato de pesos | GGUF (libreria llama.cpp); el repositorio principal ofrece modelo, adaptador y pesos fusionados |

## Arquitectura y entrenamiento

ASH PRIME 1.1 parte de Qwen/Qwen3.5-9B y se ajusta mediante QLoRA sobre un corpus de 40.000 filas procedente del dataset distillation-lab (`ash-prime/1.1/`). La model card no detalla la composicion del corpus, el numero de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO; estos datos no estan disponibles. Tampoco se describen innovaciones de arquitectura propias distintas de las del modelo base.

El objetivo del ajuste es el comportamiento conversacional: voz directa, animada y calida, adaptacion a rol o personalidad, emision de llamadas a herramientas en formato limpio y explicitacion honesta de la incertidumbre. La distribucion GGUF incluye la plantilla de chat de Qwen3.5 incrustada en el fichero, que se aplica automaticamente en Ollama, LM Studio y el servidor de llama.cpp. Segun el autor, cada cuantizacion fue sometida a pruebas de humo antes de subirse, verificando identidad coherente y respuestas matematicas generadas desde el propio fichero GGUF.

## Capacidades

- Generacion de texto conversacional en ingles con tono directo, animado y calido.
- Adaptacion a rol y personalidad, orientada a asistencia personal.
- Llamadas a herramientas y function calling con formato limpio.
- Agentes con uso de herramientas (la model card menciona agentes que usan tools).
- Ayuda en escritura, planificacion y programacion.
- Reconocimiento explicito de incertidumbre y control de fabricacion (el autor declara cero marcas de fabricacion y cero marcas de herramienta alucinada en la evaluacion de 120 items).
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente personal local: el modelo esta afinado especificamente para conversacion de asistencia personal, por lo que puede usarse como interlocutor diario en escritorio o portatil con llama.cpp u Ollama, manteniendo la voz y el estilo del ajuste.
- Integracion en agentes con herramientas: al emitir llamadas a herramientas limpias, encaja en flujos donde el asistente debe decidir cuando invocar una funcion (calendario, busqueda, calculadora) y responder despues con el resultado.
- Soporte en edicion y redaccion en ingles: para resumir, reescribir y redactar correos o notas con un tono calido y directo, aprovechando la adaptacion a rol para ajustar el registro al destinatario.
- Ayuda a la programacion en entornos de desarrollo: asistencia en explicaciones, generacion de fragmentos y depuracion en ingles, desplegable en local para evitar enviar codigo a servicios externos.
- Planificacion de tareas y organizacion personal: descomposicion de objetivos en pasos y mantenimiento de conversaciones multi-turno en ingles; conviene verificar la longitud de contexto real del base antes de fijar ventanas largas, ya que no esta publicada.
- Evaluacion comparativa de ajustes conversacionales: el autor publica evaluaciones de 120 items y resultados por version, lo que permite usar este modelo como referencia reproducible en experimentos de destilacion y afinado dentro del proyecto distillation-lab.
- Despliegue en portatiles con recursos limitados: la cuantizacion Q4_K_M (5,68 GB) permite ejecutar el asistente en equipos sin GPU dedicada o con GPU de gama media, manteniendo coherencia de identidad segun las pruebas del autor.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (evaluacion de 120 items, decodificacion greedy; 56 legacy + 44 nuevos + 20 dificiles; puntuaciones provisionales de calificacion automatica, no verificadas):

| Metrica | Resultado | Notas |
|---|---|---|
| Legacy eval | 54 / 56 | La version anterior de ASH PRIME obtuvo 44/56 |
| Total eval | 115 / 120 | 120 items en total |
| Marcas de fabricacion | 0 | Declarado por el autor |
| Marcas de herramienta alucinada | 0 | Declarado por el autor |
| Tasa de apertura calida (voice) | 0,38 | Metrica de estilo declarada |
| Longitud mediana de respuesta | 574 caracteres | Metrica de estilo declarada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El dataset de evaluacion es `vectolith/distillation-lab` (ASH PRIME 1.1 eval).

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero, con overhead de contexto adicional):
  - Q4_K_M: 5,68 GB de pesos; aproximadamente 6-8 GB de VRAM efectiva con contexto moderado.
  - Q5_K_M: 6,49 GB de pesos; aproximadamente 7-9 GB de VRAM efectiva.
  - Q8_0: 9,53 GB de pesos; aproximadamente 10-12 GB de VRAM efectiva.
- GPU recomendadas: no se indican en la informacion disponible. Por tamano, Q4_K_M y Q5_K_M son adecuados para GPU de consumo con 8-12 GB de VRAM; Q8_0 requiere 12 GB o mas, o bien ejecucion parcial en CPU.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB o superiores con las cuantizaciones Q4_K_M y Q5_K_M; el autor presenta Q4_K_M como opcion por defecto para portatiles.
- Opciones de despliegue: Ollama (`ollama run hf.co/vectolith/ash-prime-GGUF:Q4_K_M`), llama.cpp (`llama-cli` y servidor), LM Studio y cualquier runtime compatible con GGUF. La plantilla de chat de Qwen3.5 va incrustada en el fichero. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASH PRIME 1.1 GGUF | 8.953.803.264 | no disponible | 115/120 en eval propia de 120 items (no verificada) | Apache-2.0 | GGUF en Hugging Face; Ollama y llama.cpp |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | no disponible | no disponible en esta informacion | Apache-2.0 | Hugging Face |
| ASH PRIME (version anterior) | no disponible | no disponible | 44/56 en el subconjunto legacy | no disponible | Repositorio vectolith/ash-prime |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria; la comparativa se limita al modelo base y a la version anterior del propio ajuste.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; al estar afinado sobre un corpus de destilacion propio, puede heredar los sesgos del modelo base y del dataset, cuya composicion no se detalla.
- Alucinacion: el autor declara cero marcas de fabricacion en la evaluacion de 120 items, pero advierte que el modelo puede cometer errores aritmeticos y factuales; hay que verificar las salidas con consecuencias.
- Contexto e idioma: la longitud de contexto del base no se publica en esta informacion, y el soporte linguistico se limita al ingles segun los metadatos.
- Licencia: Apache-2.0 para esta distribucion y para el base Qwen/Qwen3.5-9B; los terminos de ambos aplican a las cuantizaciones, y el uso comercial esta permitido por la licencia, aunque no se han evaluado usos medicos, legales ni financieros.
- Evaluacion provisional: las puntuaciones son de calificacion automatica, provisionales y marcadas como no verificadas; no sustituyen a evaluaciones independientes.
- Alcance: el autor indica explicitamente que no es un modelo de frontera y que esta acotado por su base de 9B; no esta evaluado para asesoramiento medico, legal o financiero.
- Produccion: la plantilla de chat es la de Qwen3.5 y debe respetarse; el uso fuera de runtimes que la apliquen automaticamente puede degradar el comportamiento.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/vectolith/ash-prime-GGUF
- Modelo, adaptador, pesos fusionados y resultados de evaluacion: https://huggingface.co/vectolith/ash-prime
- Dataset: https://huggingface.co/datasets/vectolith/distillation-lab
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
