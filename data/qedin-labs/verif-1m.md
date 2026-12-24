# qedin-labs/verif-1m

## Resumen

Verif-1M es un modelo neuro-simbólico de síntesis y verificación de programas desarrollado por Qedin Labs, publicado el 15 de diciembre de 2026 bajo licencia Apache-2.0. Con 1.002.368 parámetros (aproximadamente 4 MB), es un Transformer encoder–decoder que propone programas cortos en un DSL determinista de 24 primitivas para tareas de razonamiento sobre rejillas de 8×8 (estilo ARC). Un ejecutor simbólico exacto verifica cada candidato contra todos los pares de contexto antes de emitir una respuesta; el sistema se abstiene en lugar de adivinar.

Es relevante porque demuestra que un modelo de un millón de parámetros, ejecutable íntegramente en CPU, puede alcanzar cobertura completa con cero falsos positivos en modo certificado (71/100 de cobertura de rejilla completa en una auditoría de 100 tareas, y 100 % de tareas respondidas con 0 celdas erróneas mediante certificados por celda). Frente a la tendencia de modelos de razonamiento de miles de millones de parámetros, Verif-1M apuesta por la verificabilidad formal y la interpretabilidad como mecanismo de fiabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder–decoder neuro-simbólico |
| Parámetros totales | 1.002.368 (aprox. 4 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint PyTorch `verif_1m_best.pt`) |
| Idiomas soportados | No disponible (modelo orientado a DSL y rejillas, no a texto natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Verif-1M es un Transformer encoder–decoder de 1.002.368 parámetros que genera candidatos de programa en un DSL determinista de 24 primitivas diseñado para describir transformaciones sobre rejillas de 8×8. La innovación principal no está en el tamaño sino en el acoplamiento con un ejecutor simbólico exacto: cada candidato propuesto por la red se ejecuta y se comprueba contra todos los pares de contexto de la tarea, de modo que solo se emite una respuesta cuando la verificación es concluyente.

El entrenamiento se realizó sobre un dataset sintético (tag `dataset:synthetic`) y el checkpoint publicado corresponde al paso 5000 (`verif_1m_best.pt`). No se dispone de información detallada sobre el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El sistema contempla dos modos de operación: modo certificado, con búsqueda exhaustiva hasta 4 pasos que solo emite cuando todos los programas consistentes con el contexto coinciden, y una ruta rápida basada en beam search neuronal más verificación exacta.

## Capacidades

- Síntesis de programas cortos en un DSL determinista de 24 primitivas para rejillas de 8×8.
- Verificación simbólica exacta de cada candidato contra todos los pares de contexto.
- Abstención explícita: el modelo no responde cuando no puede certificar la solución.
- Modo certificado con búsqueda exhaustiva hasta 4 pasos (71/100 cobertura de rejilla completa, 0 falsos positivos).
- Certificados por celda: 100 % de tareas respondidas con 0 celdas erróneas (92,8 % de celdas probadas).
- Ruta rápida con beam search neuronal y verificación exacta: 64,0 % de resolución con K=128 (n=200).
- Ejecución en CPU sin GPU.
- Orientado a interpretabilidad: la salida es un programa verificable, no texto libre.
- No soporta tool calling, agentes multi-paso ni capacidades multilingües de texto natural.

## Casos de uso

- Razonamiento visual abstracto (ARC): resolver tareas de transformación de rejillas 8×8 proponiendo un programa DSL y certificándolo contra los pares de contexto, con abstención cuando no hay prueba.
- Investigación en neuro-simbólico: banco de pruebas reproducible de 1M de parámetros para comparar enfoques de síntesis de programas con verificación formal frente a modelos puramente neuronales.
- Evaluación de interpretabilidad: cada respuesta va acompañada de un programa corto y un certificado, lo que permite auditar la decisión del modelo paso a paso.
- Educación en razonamiento formal: ilustrar cómo un sistema puede abstenerse en lugar de alucinar, con demos locales vía Gradio (`app.py --share`).
- Benchmarking en CPU: servir como línea base ligera (~4 MB) para pipelines de evaluación que no disponen de GPU.
- Prototipado de verificadores: reutilizar el ejecutor simbólico exacto y el DSL de 24 primitivas en pipelines propios de síntesis y comprobación de programas.
- Auditoría de falsos positivos: usar el modo certificado como referencia para medir la tasa de error de rutas rápidas (8,2 % de falsos positivos auditado en K=32).

## Benchmarks y rendimiento

| Modo | Métrica | Resultado |
|---|---|---|
| Certificado (búsqueda exhaustiva ≤4 pasos) | Cobertura de rejilla completa | 71/100 |
| Certificado | Falsos positivos (auditoría de 100 tareas) | 0 |
| Certificado por celda | Tareas respondidas | 100 % |
| Certificado por celda | Celdas erróneas | 0 |
| Certificado por celda | Celdas probadas | 92,8 % |
| Ruta rápida (beam + verificación) | Resolución K=128 (n=200) | 64,0 % |
| Ruta rápida (beam + verificación) | Falsos positivos auditados K=32 | 8,2 % (no proof-carrying) |

## Requisitos de hardware

- Inferencia exclusivamente en CPU según la model card (~4 MB, 1.002.368 parámetros).
- No requiere VRAM; cabe en cualquier equipo con Python, PyTorch y NumPy.
- El modo certificado ejecuta búsqueda exhaustiva hasta 4 pasos, por lo que el coste depende de la tarea y no del modelo.
- Despliegue local mediante `demo.py --checkpoint checkpoints/verif_1m_best.pt --certify --cells` y demo web con Gradio (`app.py --host 127.0.0.1 --port 7860`).
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el checkpoint es PyTorch (`.pt`) y el pipeline es `other`.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verif-1M | 1.002.368 | No disponible | Neuro-simbólico con verificación exacta (DSL 24 primitivas, ARC 8×8) | Apache-2.0 | Hugging Face + GitHub |
| Modelos ARC puramente neuronales | No disponible | No disponible | Red neuronal sin verificación formal | Variable | No disponible en esta fuente |
| LLM de razonamiento de gran escala | No disponible | No disponible | Texto natural, sin certificados por celda | Variable | No disponible en esta fuente |

No se dispone de modelos comparables cuantificados en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo rejillas 8×8 y un DSL de 24 primitivas; no es un modelo de propósito general ni de texto natural.
- No hay datos sobre sesgos, idiomas ni comportamiento fuera del dominio ARC.
- La ruta rápida (beam search) presenta un 8,2 % de falsos positivos auditado en K=32 y no es proof-carrying; para producción fiable debe usarse el modo certificado.
- El modo certificado con búsqueda exhaustiva hasta 4 pasos puede ser lento en tareas grandes.
- La demo Gradio en línea es temporal y puede caerse; se recomienda ejecución local.
- La model card no documenta longitud de contexto, cuantizaciones ni rendimiento en GPU.
- Licencia Apache-2.0 permite uso comercial, pero el modelo está orientado a investigación y evaluación, no a aplicaciones de usuario final.
- No se han publicado resultados de benchmarks en la información disponible más allá de las métricas del propio autor en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/qedin-labs/verif-1m
- Repositorio GitHub: https://github.com/Qedin-Labs/verif-1m
- Informe técnico (PDF): https://github.com/Qedin-Labs/verif-1m/blob/main/paper/Verif_1M_Technical_Report_Musa_Ceesay_at_Qedin_Labs.pdf
- DOI Zenodo: https://doi.org/10.5281/zenodo.25275381
- Demo Gradio (temporal): https://978cc120f0c11239be.gradio.live/
