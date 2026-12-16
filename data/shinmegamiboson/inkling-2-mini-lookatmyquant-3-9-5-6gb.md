# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9-5.6GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-3.9-5.6GB es una cuantizacion experimental del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario shinmegamiboson bajo el metodo LookAtMyQuant v4. Se trata de un reparto "flash split" en dos niveles (residente en RAM y en almacenamiento) que comprime un transformer MoE de 24 capas con un bucle recurrente de tres pasadas (capas 6-17) hasta un presupuesto de 3,878 GB de RAM residente y 9,374 GB en disco, pensado para ejecutarse en Apple Silicon (macOS e iOS) mediante el runtime LookAtMyQuant 0.8.7 o superior.

El artefacto se construye a partir del checkpoint cuantizado de 8,9 GB del mismo autor (2,72 bits por parametro, KL de 0,0348 nats en ingles general y 0,0296 nats en thinking retenido frente al profesor BF16). La innovacion principal es una compilacion de una biblioteca candidata compartida de 24 capas y 48 visitas, calibrada con secuencias verificadas de prosa en ingles, codigo, 13 idiomas y trazas de razonamiento on-policy, con asignacion conjunta de anchos de bit mediante Rate-Constrained Optimization.

Su relevancia radica en demostrar inferencia de un MoE grande en un presupuesto de memoria de movil (menos de 4 GB residentes) con streaming bajo demanda de 2.489 expertos frios desde flash, lo que habilita despliegue local en iOS con Swift y MLX sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente de 3 pasadas (capas 6-17), 24 capas fisicas, 48 visitas |
| Parametros totales | No disponible de forma explicita (el profesor BF16 ocupa 18,89 GB a 5,80 bits/parametro) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.000 tokens (reserva de cache key-value de 780 MB) |
| Tipos de cuantizacion | LookAtMyQuant v4 (Rate-Constrained Optimization + NVFP4 en buckets sensibles), embeddings int8 mapeados en memoria, expertos frios en int8 |
| Idiomas soportados | Ingles y multilingue (13 idiomas evaluados en la calibracion) |
| Licencia | No disponible |
| Formato de pesos | Formato propietario del runtime LookAtMyQuant con manifiesto `split.json`; no se indica safetensors ni GGUF |
| Bits por parametro (checkpoint fuente) | 2,72 bits/parametro (8,849 GB de texto) |
| Presupuesto de RAM residente | 3,878 GB (limite 3,880 GB) |
| Huella en disco | 9,374 GB (limite 9,500 GB) |
| Expertos calientes residentes | 583 expertos (1,782 GB) |
| Expertos frios en flash | 2.489 expertos (6,135 GB) |
| Cache LRU de expertos frios | 256 MB |
| Libreria de ejecucion | trellis (runtime LookAtMyQuant >= 0.8.7) |
| Plataformas objetivo | Apple Silicon (macOS e iOS), MLX y Swift |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 24 capas fisicas y un bucle recurrente que visita las capas 6-17 tres veces, lo que da 48 visitas efectivas. La cuantizacion LookAtMyQuant v4 compila el modelo a partir de una unica biblioteca candidata compartida, calibrada sobre secuencias con filtracion de fugas de prosa en ingles, codigo, 13 idiomas y trazas de razonamiento generadas on-policy. En el bucle recurrente, cada capa fisica acumula curvatura de Hessian a lo largo de las tres visitas en lugar de aproximarla solo desde la pasada cero.

La asignacion de bits se realiza con Rate-Constrained Optimization multvisita, que reparte anchos de bit de forma conjunta entre embeddings, proyecciones de atencion, cabeza de salida y buckets de expertos bajo un tope exacto de bytes de texto. En los niveles de 8,9, 11,2 y 12,8 GB se aplica passthrough nativo de NVFP4 en los buckets de expertos mas sensibles, lo que segun el autor mejora entre un 21 % y un 24 % la divergencia KL en 13 idiomas respecto a compilaciones v5 previas y elimina por completo un adaptador de direccionamiento de 121,8 MB. El reparto flash `inkling2-split-v2` divide los 3.072 expertos totales en 583 calientes residentes y 2.489 frios en disco, con dos routers conmutados por modo (`effort = 0` y alto esfuerzo) y una memoria flash de capa 18 de 0,23 GB.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think en el modelo base).
- Razonamiento matematico: el ejemplo oficial de la model card resuelve un sistema de ecuaciones lineales (`3x + 4y = 31`, `5x - 2y = 17`) con `--max-tokens 512`.
- Capacidad multilingue: calibrado y evaluado sobre 13 idiomas, con metrica KL especifica por idioma.
- Soporte de dos modos de esfuerzo mediante routers conmutados (`effort = 0` y alto esfuerzo), lo que permite ajustar coste computacional por consulta.
- Ejecucion local en Apple Silicon (macOS e iOS) con MLX y Swift, sin GPU dedicada ni conexion de red.
- Generacion de codigo y texto tecnico, dado que el dataset de calibracion incluye codigo.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Asistente de razonamiento en el iPhone: el modelo cabe en 3,878 GB de RAM residente y 9,374 GB de disco, por lo que puede ejecutarse en un dispositivo iOS con Swift y MLX para resolver problemas matematicos y consultas multi-turno sin salir del dispositivo.
- Aplicacion macOS de productividad offline: con 16.000 tokens de contexto y streaming de expertos frios desde SSD, sirve para resumir documentos, redactar correos y responder preguntas sobre ficheros locales en un Mac con Apple Silicon.
- Modo de bajo esfuerzo para autocompletado y clasificacion: el router `effort = 0` permite respuestas rapidas y baratas en tareas sencillas, reservando el modo de alto esfuerzo para consultas complejas.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar la KL del checkpoint de 8,9 GB (0,0348 nats en ingles) frente a los niveles de 12,8, 11,2, 5,4, 4,7 y 3,9 GB para estudiar la curva calidad-tamano en MoE recurrentes.
- Prototipado de agentes locales con presupuesto de memoria estricto: el reparto flash con cache LRU de 256 MB y manifiesto `split.json` permite experimentar con inferencia de un MoE de gran tamano en entornos de memoria limitada.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ejecutarse integramente en dispositivo, es adecuado para procesar texto confidencial (clinico, legal, financiero) sin enviar datos a un servidor.
- Investigacion sobre inferencia con streaming de expertos: el diseno de 583 expertos calientes y 2.489 frios sirve como banco de pruebas para politicas de prefetch y gestion de cache en memoria flash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente divergencias KL frente al profesor BF16:

| Version | Tamano texto (GB) | Bits/parametro | KL ingles general (nats) | KL 13 idiomas (nats) | KL 6 clases plantilla (nats) | KL thinking retenido (nats) | Metodo |
|---|---:|---:|---:|---:|---:|---:|---|
| Profesor BF16 original | 18,89 | 5,80 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | Profesor sin tocar |
| LookAtMyQuant 12,8 GB | 12,739 | 3,91 | 0,0106 | 0,0159 | 0,0597 | 0,0101 | One-shot v4 RCO + NVFP4 |
| LookAtMyQuant 11,2 GB | 11,159 | 3,42 | 0,0166 | 0,0243 | 0,0741 | 0,0151 | One-shot v4 RCO + NVFP4 |
| Checkpoint fuente 8,9 GB | 8,849 | 2,72 | 0,0348 | 0,0497 | 0,0930 | 0,0296 | One-shot v4 RCO + NVFP4 |
| LookAtMyQuant 5,4 GB | 5,378 | 1,65 | 0,1169 | 0,1657 | 0,1591 | 0,1107 | v4 RCO + QAD 160 pasos |
| LookAtMyQuant 4,7 GB | 4,716 | 1,45 | 0,1735 | 0,2518 | 0,1987 | 0,1506 | v4 RCO + QAD 160 pasos |
| LookAtMyQuant 3,9 GB | 3,846 | 1,18 | 0,2590 | 0,3935 | 0,2467 | 0,2469 | v4 RCO + QAD 160 pasos |

El checkpoint fuente de 8,9 GB presenta una KL de thinking retenido un 35 % inferior a la del modelo Majorana-1, segun el autor.

## Requisitos de hardware

- RAM residente: 3,878 GB (limite de diseno 3,880 GB), que incluye 1,782 GB de expertos calientes, 256 MB de cache LRU y 780 MB de cache key-value para 16.000 tokens.
- Almacenamiento: 9,374 GB en disco para el reparto completo, con acceso a SSD necesario para el streaming de los 2.489 expertos frios (6,135 GB) y la memoria flash de capa 18 (0,23 GB).
- Plataforma: Apple Silicon exclusivamente (macOS e iOS), con runtime LookAtMyQuant 0.8.7 o superior; no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- GPU dedicada: no aplica; no se mencionan A100, H100 ni RTX 4090.
- Opciones de despliegue: runtime LookAtMyQuant via CLI (`lamq generate`) y librerias MLX y Swift para integracion en apps iOS/macOS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Bits/parametro | KL ingles general (nats) | KL thinking retenido (nats) | Plataforma | Licencia |
|---|---:|---:|---:|---:|---|---|
| Inkling-2-Mini LookAtMyQuant 3.9-5.6GB (este) | 9,374 GB | 2,72 (checkpoint fuente) | 0,0348 | 0,0296 | Apple Silicon (macOS/iOS) | No disponible |
| Inkling-2-Mini LookAtMyQuant 12.8GB | 12,739 GB | 3,91 | 0,0106 | 0,0101 | Apple Silicon | No disponible |
| Inkling-2-Mini LookAtMyQuant 5.4GB | 5,378 GB | 1,65 | 0,1169 | 0,1107 | Apple Silicon | No disponible |
| Inkling-2-Mini LookAtMyQuant 3.9GB | 3,846 GB | 1,18 | 0,2590 | 0,2469 | Apple Silicon | No disponible |
| Profesor BF16 original | 18,89 GB | 5,80 | 0,0000 | 0,0000 | No especificada | No disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial del artefacto ni del modelo base.
- El reparto depende del runtime propietario LookAtMyQuant (version 0.8.7 o superior) y del formato `split.json`; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La ejecucion esta restringida a Apple Silicon (macOS e iOS); no hay soporte documentado para otras plataformas.
- El rendimiento en disco depende del SSD: el streaming de 6,135 GB de expertos frios introduce latencia variable y puede degradar el throughput si el almacenamiento es lento.
- El checkpoint fuente de 8,9 GB presenta una KL de 0,0348 nats en ingles general y 0,0497 nats en 13 idiomas frente al profesor BF16, lo que implica una perdida medible de fidelidad respecto al modelo original.
- Los niveles mas agresivos (5,4, 4,7 y 3,9 GB) elevan la KL hasta 0,2590 nats en ingles y 0,2469 nats en thinking, con riesgo de alucinacion y degradacion de calidad mas acusado.
- La evaluacion publicada se limita a divergencias KL; no hay benchmarks estandar de capacidades (MMLU, HumanEval, GSM8K) que permitan comparar con otros modelos.
- La cuantizacion int8 de embeddings y expertos frios, junto con NVFP4 en buckets sensibles, puede afectar de forma desigual a idiomas distintos del ingles; la KL multilingue (0,0497 nats) es un 43 % superior a la inglesa.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad del modelo cuantizado.
- El modelo base incluye modo de pensamiento con etiquetas think; en produccion conviene filtrar esas etiquetas de la salida antes de mostrarla al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9-5.6GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint fuente 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- LookAtMyQuant 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- LookAtMyQuant 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- LookAtMyQuant 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- LookAtMyQuant 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- LookAtMyQuant 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio del proyecto: https://lookatmyquant.com
