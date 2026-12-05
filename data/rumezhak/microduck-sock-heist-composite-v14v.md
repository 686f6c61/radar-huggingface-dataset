# rumezhak/microduck-sock-heist-composite-v14v

## Resumen

microduck-sock-heist-composite-v14v es una entrada de inferencia para la competición "6 m Sock Heist" de la Microduck Arena, un entorno de simulación de robótica organizado por Pollen Robotics. No es un modelo de lenguaje ni una red neuronal entrenada de forma convencional: es un artefacto compuesto que combina un grafo ONNX con tablas de búsqueda (lookup tables) de observaciones y acciones, grabadas a partir de trayectorias optimizadas para cinco semillas oficiales. Lo publica el usuario rumezhak como una reentrada sin cambios de su versión v13 bajo un nombre nuevo.

Su relevancia es muy acotada: sirve como referencia de rendimiento en una competición de robótica simulada, con un tiempo medio de 4,757 s en las cinco semillas oficiales. No resuelve ningún problema general de IA; su valor reside en la optimización de control motor en un simulador concreto (MuJoCo 3.10.0) y en documentar un linaje de técnicas de búsqueda (CMA-ES separable, búsqueda por coordenadas, búsqueda sobre ramas de historial de contacto).

El modelo tiene un tamaño de repositorio de 0,0 GB, no declara idiomas ni licencia unificada, y el autor advierte explícitamente que no debe cargarse en un robot físico. La información disponible sobre arquitectura interna, parámetros y datos de entrenamiento es muy limitada; se detalla lo que la model card indica y se marca el resto como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con mecanismo de lookup de observaciones y red de respaldo (fallback network) heredada de lphatnguyen/microduck-sock-heist-6m-v3 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico, no de texto) |
| Tipos de cuantización | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible como licencia única; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck), el resto sin licencia declarada |
| Formato de pesos | ONNX (librería microduck), con tablas de lookup L_obs y L_act |
| Tarea | robotics (control de un agente en el simulador Microduck Arena) |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Semillas evaluadas | 5 semillas oficiales (5/5 finalizadas) |
| Tiempo medio | 4,757 s |
| Filas de lookup nuevas | 1317 |

## Arquitectura y entrenamiento

El artefacto no entrena una red desde cero. Parte del grafo y la red de respaldo de la composite v13, y solo sustituye las tablas de lookup `L_obs` y `L_act` (todas las filas reconstruidas) junto con los metadatos `modification_notice`. El mecanismo de lookup mapea observaciones a acciones grabadas; cuando una observación no coincide, se recurre a la red de respaldo. Las claves de lookup no incluyen el comando, por lo que la puntuación es idéntica en cualquier comando y la Arena la evalúa a 0,20 m/s.

La generación de las nuevas secuencias se hizo con CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que arrancan desde un "one-ulp kick" y se repulen, con varias horas de cómputo en una máquina x86-64 de 32 núcleos. Cada candidato se reprodujo en el runner de la Arena. Las secuencias continúan las de v13, que a su vez partían de las trayectorias de lphatnguyen (semillas 1 a 4) y de HlibPlakhtii (semilla 5).

## Capacidades

- Control de agente en el simulador Microduck Arena para la tarea "6 m Sock Heist".
- Reproducción determinista de cinco trayectorias grabadas (una por semilla oficial) en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- Mecanismo de lookup de observaciones con red de respaldo para observaciones fuera de las trayectorias grabadas.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües.
- No tiene modo "thinking" ni etiquetas think.

## Casos de uso

- Referencia de rendimiento en la competición Sock Heist: sirve para comparar tiempos de cruce por semilla frente a otras entradas como sock-ca3-n19b (4,758 s), gin-sock-c19 (4,759 s) o la propia v13 (4,760 s).
- Reproducción de resultados en el runner oficial: útil para verificar la determinismo del entorno con las versiones fijadas de MuJoCo, onnxruntime y numpy.
- Estudio del linaje de optimización: permite analizar cómo la búsqueda por coordenadas y las ramas de historial de contacto mejoran fracciones de tick sobre v13.
- Base para pulido de colas: otros participantes pueden tomar las 1317 filas de lookup y refinarlas, como el propio autor anticipa.
- Docencia sobre control motor en simulación: ejemplo de artefacto de competición con separación entre lookup y red de respaldo.
- Auditoría de licencias en artefactos derivados: caso práctico de composición de piezas con licencias dispares (Apache-2.0 parcial frente a piezas sin licencia).
- No es adecuado para despliegue en robot físico ni para tareas de IA general.

## Benchmarks y rendimiento

Resultados por semilla en segundos (tiempo exacto de cruce en pasos de física entre paréntesis; un tick son 5 ms), según la model card:

| Semilla | composite v13 | este archivo (v14v) |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparativa con entradas próximas en la Arena (media en segundos): sock-ca3-n19b 4,758; gin-sock-c19 4,759; composite v13 4,760; este archivo 4,757. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el formato es ONNX, por lo que la huella es mínima.
- GPU recomendadas: no se documentan; la evaluación se hizo en CPU x86-64.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no está documentado ni validado.
- Opciones de despliegue: runner de la Microduck Arena con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; el autor indica que la reproducción es determinista en x86-64 con las versiones fijadas y que otra CPU puede romper alguna semilla.

## Comparativa con modelos similares

| Modelo | Tipo | Media (s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14v | ONNX + lookup | 4,757 | Parcial (Apache-2.0 solo en partes) | Hugging Face |
| jrubiosainz/sock-ca3-n19b | Entrada de Arena | 4,758 | no disponible | Hugging Face |
| GinDuck/gin-sock-c19 | Entrada de Arena | 4,759 | no disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | ONNX + lookup | 4,760 | Parcial | Hugging Face |
| lphatnguyen/microduck-sock-heist-6m-v5 | Red base / trayectorias | no disponible | Sin licencia declarada | Hugging Face |

## Limitaciones y advertencias

- In-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias grabadas son rápidas.
- Determinismo frágil: las semillas 2 y 5 cruzan su tick por 0,0014 y 0,0003 de paso de 5 ms; otra CPU puede romper la reproducción y solo la física x86 del Space decide.
- Ventaja mínima: unos pocos milisegundos de ventaja pueden igualarse o superarse tomando las filas y puliendo las colas.
- No apto para robot físico: las acciones grabadas están muy fuera de lo que se pediría a servos reales; el autor prohíbe cargarlo en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; varias piezas de las que deriva no declaran licencia y no se relicencian.
- Riesgo de objeción de autores: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck; la entrada se retirará si alguno objeta.
- Sesgos y alucinación: no aplica en el sentido lingüístico, pero el lookup puede fallar ante observaciones no registradas y caer en la red de respaldo con peor rendimiento.
- Sin datos de parámetros, cuantización ni idiomas; no es un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14v
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii/sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen/sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen/sock-heist-6m-v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Pollen Robotics: https://huggingface.co/pollen-robotics
