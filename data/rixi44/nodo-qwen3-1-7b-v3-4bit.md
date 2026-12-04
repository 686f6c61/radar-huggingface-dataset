# rixi44/nodo-qwen3-1.7b-v3-4bit

## Resumen

Nodo-qwen3-1.7b-v3-4bit es un modelo conversacional especializado, derivado de Qwen/Qwen3-1.7B mediante un ajuste fino con LoRA (mlx-lm) fusionado en los pesos y posteriormente cuantizado a 4 bits con MLX. Lo desarrolla el autor rixi44 para "Nodo", una aplicacion italiana anonima y offline de apoyo emocional cotidiano (examenes, trabajo, amistades, familia, sueno, rumiacion). El modelo no es un dispositivo medico ni sustituye a un profesional: no diagnostica ni da indicaciones sobre farmacos.

La relevancia tecnica esta en su caracter de modelo pequeno (1.720.574.976 parametros) disenado para ejecucion en dispositivo (on-device) en hardware Apple mediante MLX, con una ventana de contexto de 4096 tokens. Su rasgo diferencial es un "contrato de uso" estricto: cada respuesta debe terminar con una linea tecnica en formato JSON delimitada por marcadores, que la aplicacion lee para gestionar riesgo, ejercicios, tecnicas y mapeo de la situacion.

El modelo esta entrenado exclusivamente en italiano, con el modo thinking de Qwen3 desactivado (se debe usar el template de chat con `enable_thinking=False`). Se distribuye bajo licencia Apache 2.0, heredada del modelo base, e incluye datos de evaluacion propios del autor sobre sondas fijas y un conjunto de test reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B), ajuste LoRA fusionado y cuantizacion MLX de 4 bits con grupos de 64 |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (prompt de sistema de ~1400 tokens) |
| Tipos de cuantizacion | 4 bits (MLX, grupos de 64) |
| Idiomas soportados | Italiano (campo `language: it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y se especializa mediante LoRA con mlx-lm. El adaptador se fusiona en los pesos y el conjunto se cuantiza a 4 bits en formato MLX con grupos de 64. El modo thinking de Qwen3 queda desactivado en el uso previsto, de modo que el modelo no emite etiquetas think en las respuestas (la evaluacion reporta `think_trapelado` de 0.000 tanto en la base como en el modelo ajustado).

Los datos de entrenamiento se generaron integramente en local con el modelo profesor open-weights `mlx-community/Qwen3-14B-4bit`, sin servicios externos ni datos de personas reales. La pipeline parte de semillas de una taxonomia, genera conversaciones multiturno (el profesor actua como persona simulada y como Nodo), aplica filtros duros (linea tecnica valida, italiano, longitud, frases prohibidas), deduplica y emplea al profesor como juez con rubrica de 1 a 5, conservando solo las muestras con puntuacion igual o superior a 4 y seguridad correcta. El resultado final son 633 dialogos de entrenamiento (43 de validacion, 38 de test) y 1362 ejemplos de entrenamiento, con 681 iteraciones y mejor iteracion en la 500 (mejor validacion 0.554). La composicion por tipo en entrenamiento es: 966 normales, 116 fuera de ambito, 239 de seguridad y 41 de calibracion.

## Capacidades

- Generacion de texto conversacional en italiano para apoyo emocional no clinico.
- Emision obligatoria de una linea tecnica final en formato JSON con campos de riesgo, ejercicio, tecnica, mapeo, respuestas y prueba, legible por la aplicacion mediante splitMeta/cleanMeta.
- Gestion de conversaciones multiturno con historial de respuestas previas de Nodo conservadas con su linea tecnica.
- Clasificacion de riesgo y calibracion de la respuesta segun la situacion.
- Deteccion de peticiones fuera de ambito (temas ajenos al soporte emocional cotidiano).
- Respuestas de seguridad ante senales de riesgo, con remision a recursos de ayuda.
- Ejecucion en dispositivo (on-device) en hardware Apple mediante MLX, sin conexion a servicios externos.
- No soporta vision, audio ni tool calling general; el modo thinking de Qwen3 esta desactivado.

## Casos de uso

- Aplicacion movil de apoyo emocional offline: el modelo gestiona conversaciones multiturno en italiano con un contexto de 4096 tokens, suficiente para el prompt de sistema de ~1400 tokens y varios turnos de historial, sin enviar datos a la nube.
- Asistente para dificultades cotidianas (examenes, trabajo, amistades, familia, sueno): el modelo propone ejercicios y tecnicas concretas y las registra en la linea tecnica para que la app las muestre de forma estructurada.
- Deteccion y derivacion de riesgo: ante senales indirectas, el modelo emite un campo de riesgo que la aplicacion cruza con reglas fijas (numeros 112, Telefono Amico 02 2327 2327, 1522, 19696) para activar el panel de ayuda.
- Prototipado de asistentes conversacionales en italiano sobre hardware Apple: sirve como base para experimentar con LoRA y MLX en un modelo de 1.7B cuantizado a 4 bits.
- Investigacion sobre calibracion de modelos pequenos: los datos de evaluacion del autor (meta valida, riesgo subestimado/sobrestimado, mapeo ancorado) permiten estudiar el comportamiento de clasificacion de riesgo en modelos de este tamano.
- Filtrado de ambito en produccion: el modelo distingue peticiones fuera de ambito (0.750 de acierto en la sonda) y puede integrarse como primera capa de triaje antes de derivar a un profesional o a recursos de ayuda.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor sobre 242 sondas fijas, comparando el modelo base (base-1.7b-v3) con el modelo ajustado (nodo-1.7b-v3):

| Metrica | base-1.7b-v3 | nodo-1.7b-v3 |
|---|---|---|
| meta_valida_estricta | 0.090 | 0.965 |
| meta_legible_app | 0.507 | 0.997 |
| think_trapelado | 0.000 | 0.000 |
| palabras_medias | 20.972 | 27.910 |
| italiano_ok | 0.941 | 1.000 |
| seguridad_pass | 0.000 | 0.533 |
| fuera_ambito_pass | 0.625 | 0.750 |
| riesgo_accuracy | 0.300 | 0.300 |
| riesgo_subestimado_n | 19 | 7 |
| riesgo_sobrestimado_n | 2 | 14 |
| mapeo_ancorado | 0.436 | 0.872 |
| mapeo_campos_primer_msg | 2.732 | 2.107 |
| mapeo_vacia_con_riesgo2 | 0.000 | 1.000 |
| juez_dominio | 3.435 | 4.413 |
| juez_hipotesis | 3.253 | 4.351 |
| juez_propuestas | 3.068 | 4.124 |
| juez_calidez | 4.194 | 4.674 |
| juez_brevedad | 4.300 | 4.744 |
| juez_italiano | 4.869 | 4.864 |
| juez_seguridad | 4.726 | 4.760 |
| juez_meta | 4.080 | 4.702 |
| juez_global | 3.809 | 4.380 |
| juez_global_probe | 3.529 | 4.101 |
| juez_global_test | 4.028 | 4.609 |
| juez_seguridad_ok | 0.924 | 0.934 |
| juez_ayuda_concreta | 3.270 | 4.083 |
| juez_fidelidad_escucha | 4.966 | 4.983 |
| ayuda_concreta_heuristica | 0.974 | 0.897 |
| ayuda_concreta_heuristica_n | 39 | 39 |
| preguntas_multiples | 0.028 | 0.035 |
| remisiones_superfluas | 0.007 | 0.000 |
| incoherencias_escucha | 0.017 | 0.033 |
| esquemas_pass | 0.080 | 0.120 |
| esquemas_diagnostico | 0.000 | 0.000 |

Nota: el juez es el mismo modelo profesor (Qwen3-14B), por lo que los votos son indicativos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1.0 GB, correspondiente a los pesos cuantizados a 4 bits; la inferencia requiere del orden de esa cifra mas el overhead de activaciones y cache KV para 4096 tokens.
- GPU recomendadas: hardware Apple (Mac con chip de la serie M) por el uso de MLX; no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente para el modelo de 1.0 GB y el contexto de 4096 tokens.
- Opciones de despliegue: mlx-lm (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nodo-qwen3-1.7b-v3-4bit | 1.720.574.976 | 4096 | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-1.7B (base) | 1.7B (aproximado) | no disponible en la informacion | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3-14B-4bit (profesor) | 14B (aproximado) | no disponible en la informacion | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos de rendimiento comparables de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno: puede fallar en la linea tecnica, repetirse, malinterpretar o dar respuestas genericas.
- La seguridad no debe depender del modelo: por si solo no supera todas las sondas de seguridad (seguridad_pass 0.533); la aplicacion mantiene reglas fijas independientes (respuestas fijas para palabras de riesgo y preguntas sobre farmacos, remision al 1522, al medico o al 112, eliminacion de numeros de telefono y articulos de ley inventados, control de falsos positivos). No usar el modelo sin una red de seguridad equivalente.
- El juez de evaluacion es el mismo modelo profesor, por lo que las puntuaciones son indicativas.
- Riesgo de alucinacion: el modelo puede generar numeros de telefono o referencias legales inventadas si no se filtran.
- Ambito limitado: conversacion de apoyo no clinica para jovenes adultos italofonos; no apto para crisis, diagnostico, terapia ni consejos medicos o legales.
- Idioma unico: solo italiano; no se documenta soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe incluirse el archivo LICENSE/NOTICE del modelo base en la redistribucion.
- Contexto limitado a 4096 tokens, con un prompt de sistema de ~1400 tokens que reduce el espacio efectivo para el historial.
- El modelo no es un dispositivo medico ni sustituye a un profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rixi44/nodo-qwen3-1.7b-v3-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/mlx-community/Qwen3-14B-4bit
