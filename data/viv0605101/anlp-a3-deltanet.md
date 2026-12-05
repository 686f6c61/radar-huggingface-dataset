# Viv0605101/anlp-a3-deltanet

## Resumen

DeltaNet cipher decoder es un modelo de investigación publicado por Viv0605101 (usuario asociado a IIIT Hyderabad) como parte de la asignatura Advanced NLP, Assignment 3, Part A. Su propósito es muy concreto: descifrar textos cifrados mediante un esquema de sustitución simbólica, reconstruyendo el mensaje en claro a partir de un flujo de símbolos cifrados. No es un modelo de lenguaje generalista, sino un decodificador especializado entrenado sobre un corpus concreto.

El modelo tiene una arquitectura neuronal recurrente de tipo DeltaNet con aproximadamente 2,96 millones de parámetros totales según los pesos en safetensors (la model card indica 812.176 parámetros entrenables; la diferencia se explica por los búferes no entrenables asociados a la tabla de símbolos y la recurrencia). Se entrenó durante 2.000 pasos y emplea un front end fijo: una recurrencia que elimina el flujo de clave (key stream) y unas tablas por posición calculadas sobre el split de entrenamiento que mapean cada símbolo a un token de letra o a un token desconocido.

Su relevancia es limitada fuera del ámbito académico: sirve como referencia reproducible de cómo combinar una recurrencia lineal con tablas de decodificación para resolver tareas de cifrado por sustitución, y muestra resultados muy altos (98,94 % de exact match en test) en ese dominio restringido. No está pensado para generación de texto libre, razonamiento general ni despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaNet (recurrencia lineal) con front end de decodificación por tablas |
| Parametros totales | 2.962.870 (safetensors); 812.176 entrenables según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (tag declarado); no se detallan otras |
| Idiomas soportados | no disponible (entrada simbólica, salida en alfabeto latino) |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch (pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

El modelo se basa en DeltaNet, una familia de arquitecturas recurrentes lineales que sustituyen la atención cuadrática por una actualización de estado matricial con regla delta. Sobre esa base, el autor añade un front end determinista: una recurrencia que elimina el key stream del cifrado y un conjunto de tablas por posición (`sym_table`) calculadas sobre el split de entrenamiento, que traducen cada símbolo a un token de letra o a un token desconocido. La red no aprende la clave criptográfica; su función es copiar los tokens conocidos y rellenar los desconocidos a partir del contexto ya decodificado.

El entrenamiento se realizó durante 2.000 pasos sobre un dataset no especificado en la información disponible. No se documentan detalles sobre composición del corpus, número de tokens, uso de RLHF/DPO ni técnicas de decodificación especulativa. La model card menciona dos ramas previas del mismo modelo (`rule-inputs` y `step-inputs`) que corresponden a etapas intermedias del desarrollo con distintas representaciones de entrada.

## Capacidades

- Decodificación de texto cifrado por sustitución simbólica: reconstruye el mensaje en claro a partir de una secuencia de símbolos cifrados.
- Eliminación de key stream mediante una recurrencia fija integrada en el modelo.
- Mapeo símbolo-a-letra mediante tablas por posición almacenadas en el búfer `sym_table`.
- Relleno de tokens desconocidos a partir del contexto decodificado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de capacidades multilingües declaradas; trabaja sobre un alfabeto latino concreto.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Investigación académica en NLP: reproducción de experimentos de decodificación con arquitecturas recurrentes lineales, usando el script `scripts/part1/test_assn.sh` del repositorio del autor.
- Docencia y evaluación: sirve como baseline para asignaturas de NLP avanzado que planteen tareas de criptoanálisis simbólico.
- Estudio de arquitecturas DeltaNet: permite inspeccionar cómo una recurrencia lineal gestiona el estado en tareas de sustitución con dependencias locales.
- Comparación de front ends: las ramas `rule-inputs` y `step-inputs` permiten contrastar el efecto de distintas representaciones de entrada sobre la precisión de decodificación.
- Validación de pipelines de decodificación: útil para comprobar el correcto funcionamiento de herramientas de carga de pesos en PyTorch y de scripts de evaluación con métricas de exact match y Levenshtein.
- Referencia metodológica: el informe `2024122002_a3.pdf` incluido en el repositorio documenta el diseño y puede citarse en trabajos sobre decodificación con tablas auxiliares.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Split | Exact match (%) | Character accuracy (%) | Word accuracy (%) | Mean Levenshtein |
|---|---|---|---|---|
| validation | 98,70 | 99,998 | 99,71 | 0,017 |
| test | 98,94 | 99,987 | 98,96 | 0,116 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (2,96 M de parámetros); menos de 100 MB en 8-bit.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en iGPU y CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en Raspberry Pi.
- Opciones de despliegue: PyTorch nativo con `model_hub_mixin`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamaño, la latencia será del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeltaNet cipher decoder (este) | 2,96 M | no disponible | Decodificación de cifrado por sustitución | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos públicos directamente comparables en la información disponible; se trata de un artefacto académico específico de una asignatura.

## Limitaciones y advertencias

- Modelo de ámbito estrictamente académico: no es un modelo de lenguaje generalista ni sirve para generación de texto libre.
- Depende de tablas por posición calculadas sobre el split de entrenamiento; su generalización a otros cifrados o alfabetos no está documentada.
- No aprende la clave criptográfica: solo elimina el key stream mediante una recurrencia fija y rellena huecos con el contexto.
- Licencia no disponible: no se puede asumir permiso para uso comercial.
- Idiomas y contexto no documentados; no apto para tareas multilingües.
- Riesgo de alucinación en tokens desconocidos: el relleno contextual puede producir letras plausibles pero incorrectas.
- Sin garantías de mantenimiento, soporte ni actualizaciones por parte del autor.
- El número de parámetros reportado en la model card (812.176) difiere del total en safetensors (2.962.870); conviene verificar la configuración antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Viv0605101/anlp-a3-deltanet
- Repositorio de código y comandos: https://code.iiit.ac.in/advanced-nlp/m26-assignment3-vidvathama.babu
- Informe incluido en el repositorio: `2024122002_a3.pdf`
- Ramas con etapas previas: `rule-inputs`, `step-inputs`
