# rumezhak/microduck-sock-heist-composite-v20

## Resumen

`rumezhak/microduck-sock-heist-composite-v20` es una entrada para la prueba de 6 metros "Sock Heist" de la Microduck Arena, un entorno de simulación de robótica del robot MicroDuck. Lo publica el usuario rumezhak como un híbrido (remix) de trayectorias optimizadas: combina las primeras piernas de las ejecuciones de `DenRakEiw/microduck-sockrates-v4-4639` con segundas piernas nuevas y más rápidas. Se distribuye como grafo ONNX acompañado de tablas de búsqueda de observaciones y acciones, con una red de respaldo para semillas no oficiales.

El modelo no es un modelo de lenguaje: es un artefacto de control robótico para un simulador. Su métrica principal es el tiempo medio de finalización sobre cinco semillas oficiales, que en este archivo es de 4,619 s (5/5 finalizadas), medido con el scorer oficial de microduck-arena 0.7.0 en x86-64. El interés ahora radica en que ejemplifica las competiciones de robótica simulada basadas en híbridos de búsqueda evolutiva y tablas de imitación, y en que documenta con transparencia una cadena de autoría y licencias compleja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con tablas de búsqueda de observaciones (`L_obs`) y acciones (`L_act`) y red de respaldo (fallback network) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | No disponible como licencia del repositorio completo; Apache-2.0 solo aplica a partes concretas (disposición del grafo y mecanismo de búsqueda de observaciones) |
| Formato de pesos | ONNX (grafo) más tablas de búsqueda; 1281 filas en `L_obs`/`L_act` |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repo | 0.0 GB (según Hugging Face) |
| Modelos base | `DenRakEiw/microduck-sockrates-v4-4639` y `rumezhak/microduck-sock-heist-composite-v19` |

## Arquitectura y entrenamiento

El artefacto no se entrena con descenso de gradiente clásico sobre un dataset masivo. Su construcción parte de la grabación de las acciones publicadas por `DenRakEiw/microduck-sockrates-v4-4639` ejecutadas en x86-64, una fila por paso de control (20 ms). Sobre esas trazas se ejecuta una búsqueda por etapas en el simulador de la Arena: cadenas de evolución con matriz de covarianza en paralelo y pasos de Gauss-Newton por ensamblado sobre los objetivos articulares, que conservan la postura y las velocidades de la ejecución grabada (para la semilla 3, de su propio composite v19) y reciben recompensa por cada milímetro de ventaja. La búsqueda comienza entre 10 y 26 pasos de control antes del cambio de semáforo, añade finales aleatorizados y una búsqueda sobre el tiempo de finalización. El pato debe permanecer dentro del círculo de 30 mm hasta que el semáforo se pone en verde.

La disposición del grafo y el mecanismo de búsqueda de observaciones provienen de `a1rb4Ck/microduck-heist@94cd2cfe`. La red de respaldo (que interviene fuera de las cinco semillas oficiales) es la de `lphatnguyen/sock-heist-6m-v3`, sin modificar. Respecto a composite v19, solo cambian las tablas `L_obs` y `L_act` (1281 filas) y se amplía la metadata `modification_notice`; el grafo, la red de respaldo y el resto de tensores permanecen iguales.

## Capacidades

- Control de un robot simulado MicroDuck en la prueba de 6 m "Sock Heist" de la Microduck Arena.
- Ejecución determinista de cinco trayectorias optimizadas (semillas 1 a 5) con tiempos de finalización entre 4,495 s y 4,655 s.
- Reproducción de acciones en pasos de control de 20 ms mediante tablas de búsqueda de observaciones y acciones.
- Red de respaldo para comportamientos fuera de las cinco semillas oficiales.
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- Restricción operativa: mantiene el robot dentro del círculo de 30 mm hasta el inicio de la señal verde.

## Casos de uso

- Investigación en optimización de trayectorias robóticas: sirve como referencia reproducible de cómo una búsqueda evolutiva por etapas con pasos de Gauss-Newton puede mejorar trazas grabadas en un simulador físico (MuJoCo 3.10.0).
- Participación en la Microduck Arena: el archivo se envía y puntúa con `python -m arena.cli score` (microduck-arena 0.7.0) sobre las cinco semillas oficiales, con un tiempo medio de 4,619 s.
- Estudio de métodos de remezcla (remix) de políticas: permite analizar cómo se combinan primeras y segundas piernas de distintos autores manteniendo consistencia física en la transición.
- Benchmarking de entornos de simulación: útil para validar la reproducibilidad determinista de un simulador fijando versiones concretas de MuJoCo, onnxruntime y numpy en x86-64.
- Docencia en robótica simulada: ejemplo de pipeline completo (grabación, búsqueda, verificación, puntuación) con trazabilidad de autoría por semilla.
- Auditoría de licencias en artefactos derivados: el archivo documenta con detalle qué partes son Apache-2.0, cuáles no tienen licencia declarada y cómo se ha cumplido la sección 4(b) de Apache-2.0 mediante `NOTICE`.

## Benchmarks y rendimiento

Resultados sobre las cinco semillas oficiales de la prueba de 6 m Sock Heist (scorer de la Arena, x86-64, microduck-arena 0.7.0, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1):

| Semilla | composite v19 (s) | DenRakEiw v4 (s) | Este archivo (s) | Procedencia de la ejecución |
|---|---|---|---|---|
| 1 | 4,565 | 4,515 | 4,500 | primera pierna de DenRakEiw, segunda pierna propia |
| 2 | 4,970 | 4,960 | 4,940 | primera pierna de DenRakEiw, segunda pierna propia |
| 3 | 4,580 | 4,545 | 4,505 | propia (primera pierna de v19) |
| 4 | 4,535 | 4,520 | 4,495 | primera pierna de DenRakEiw, segunda pierna propia |
| 5 | 4,735 | 4,655 | 4,655 | de DenRakEiw, sin cambios |
| Media | 4,677 | 4,639 | 4,619 | |

Tasa de finalización: 5/5 semillas oficiales. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB según Hugging Face, por lo que el modelo es muy ligero.
- GPU recomendadas: no disponible. La evaluación de referencia se ha realizado en CPU x86-64.
- Compatibilidad con GPU de consumo: no disponible como dato confirmado; por el tamaño del grafo ONNX es previsible que quepa en cualquier GPU de consumo, pero no se documenta.
- Opciones de despliegue: ejecución con onnxruntime (versión fijada 1.24.4 en la evaluación) y el entorno microduck-arena 0.7.0; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles como cifras independientes; el tiempo de finalización de la tarea completa es de 4,619 s de media en simulación sobre x86-64.
- Dependencias fijadas para reproducibilidad: MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64.

## Comparativa con modelos similares

| Modelo | Tiempo medio (5 semillas) | Tasa de finalización | Semilla 1 | Semilla 2 | Semilla 3 | Semilla 4 | Semilla 5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|---|
| Este archivo (composite v20) | 4,619 s | 5/5 | 4,500 s | 4,940 s | 4,505 s | 4,495 s | 4,655 s | Repositorio sin licencia global; partes Apache-2.0 | Hugging Face |
| `DenRakEiw/microduck-sockrates-v4-4639` | 4,639 s | 5/5 (derivado de la tabla) | 4,515 s | 4,960 s | 4,545 s | 4,520 s | 4,655 s | Sin licencia declarada | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v19` | 4,677 s | no disponible | 4,565 s | 4,970 s | 4,580 s | 4,535 s | 4,735 s | Sin licencia declarada | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste a las semillas oficiales (in-sample): fuera de las cinco semillas, el archivo recurre a la red de respaldo de su modelo base; solo las cinco trayectorias grabadas son rápidas.
- Determinismo condicionado: las réplicas solo son deterministas en x86-64 con las versiones fijadas de MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo en otra CPU podría romper una ejecución.
- Las acciones grabadas están muy por encima de lo que se pediría a servos reales. El autor lo indica explícitamente: no cargar en un MicroDuck físico; es solo para simulación.
- Licencias: el repositorio en su conjunto no está etiquetado como Apache-2.0. Apache-2.0 solo cubre la disposición del grafo y el mecanismo de búsqueda de observaciones de `a1rb4Ck/microduck-heist@94cd2cfe` y las modificaciones de sus contribuidores, con `LICENSE-apache-2.0.txt` y `NOTICE`.
- Varios modelos fuente no declaran licencia (`HlibPlakhtii/microduck-sock-heist-nov18-v5`, `jrubiosainz/microduck-sock-counter-s1s5`, `lphatnguyen/microduck-sock-heist-6m-v5`, `DenRakEiw/microduck-sockrates-v4-4639` y entradas propias anteriores); sus partes no se relicencian aquí, lo que deja incertidumbre para uso comercial o redistribución.
- Conflictos de autoría posibles: el autor no pidió permiso a DenRakEiw, bp-tsuji, HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar, y ofrece retirar el repositorio si alguno presenta objeción mediante una discusión en el mismo.
- No es un modelo de lenguaje, por lo que no tiene capacidades de generación de texto, multilingüismo ni razonamiento simbólico que evaluar; las secciones de sesgos y riesgo de alucinación lingüística no aplican.
- Herramientas y búsquedas fueron construidas y ejecutadas con la ayuda de un asistente de IA (Claude), según declara la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/DenRakEiw/microduck-sockrates-v4-4639
- Modelo base 2 (composite v19): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Mecanismo de grafo y búsqueda de observaciones: https://huggingface.co/a1rb4Ck
- Red de respaldo: https://huggingface.co/lphatnguyen
- Perfil de DenRakEiw: https://huggingface.co/DenRakEiw
- Perfil de bp-tsuji y entrada sprint: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- Sprint quicksilver v5: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Perfil de HlibPlakhtii: https://huggingface.co/HlibPlakhtii
