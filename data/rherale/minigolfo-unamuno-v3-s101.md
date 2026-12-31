# RHerAle/minigolfo-unamuno-v3-s101

## Resumen
unamuno-v3 (Minigolfo, semilla 101) es un modelo de lenguaje de tipo MoE (mezcla de expertos) publicado por RHerAle dentro de la iniciativa Parámetro golfo, orientada a crear modelos en castellano, catalán, gallego y euskera con un presupuesto de entrenamiento acotado (3 × 10¹⁷ FLOPs). El modelo parte de alberti-v4 de @Iznardo y modifica tres anchos de la arquitectura para que las matrices de atención y de expertos tengan entradas múltiplos de 256, el tamaño de bloque del formato ternario TQ2_0 de llama.cpp.

Con 488 millones de parámetros totales y 62 millones activos por token, es un MoE de 32 expertos por capa con top-3. Se publican dos variantes: el modelo en coma flotante (`ck_100`, 0,9594 de BPB ponderado) y una versión ternaria (`ck_tq2`, 1,0008 de BPB) obtenida mediante QAT con destilación sobre 49.984.000 tokens. Es relevante como experimento reproducible de arquitectura MoE eficiente en parámetros activos y de cuantización ternaria para lenguas ibéricas de menores recursos, con código, receta y auditoría de FLOPs abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 32 expertos por capa con top-3, experto compartido, tablas léxicas por hash, ROSA, puntero y mezcla de 11 ramas |
| Parametros totales | 488.033.046 |
| Parametros activos | 61.926.038 por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria TQ2_0 (bloques de 256, valores −1/0/+1 con escala por bloque); checkpoint `ck_tq2` en float32 con matrices ternarias exactas |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (código propio `modeling_w7.py`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo es un transformer con capas MoE de 32 expertos y enrutamiento top-3, más un experto compartido. Respecto a alberti-v4, cambia la dimensión Q de la atención de 384 a 512, el ancho de cada experto MoE de 320 a 256 y el ancho del experto compartido de 576 a 512, de modo que toda matriz de atención y de expertos tenga entradas múltiplos de 256. Incorpora piezas propias como tablas léxicas por hash, ROSA, puntero y mezcla de 11 ramas, lo que impide su ejecución en llama.cpp.

El entrenamiento en coma flotante consta de 12.489 pasos de 64 filas de 1.000 tokens (799.296.000 tokens, con 500.000 filas distintas y 299.296 repetidas) y un coste de 2,9698 × 10¹⁷ FLOPs, realizado en una RTX 5090 de 32 GB en 3,10 horas. El ajuste ternario posterior emplea 781 pasos y 49.984.000 tokens con QAT y destilación desde `ck_100_raw` como profesor, gastando 2,4762 × 10¹⁶ FLOPs adicionales que no computan en el presupuesto del envío. Deja ternarias 1.230 matrices, el 93,84 % de los elementos de matriz sin contar tablas ni embeddings. Se publican checkpoints EMA en los cortes `ck_010` a `ck_100`, además de `ck_100_raw` y `ck_tq2`.

## Capacidades
- Generación de texto en castellano, catalán, gallego y euskera.
- Modelado de lenguaje y continuación de texto; el autor indica explícitamente que el modelo no entiende preguntas.
- Capacidad de comprensión lectora muy limitada: en IberoBench queda en el azar en Belebele y algo por encima en COPA en castellano y catalán (56 %).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso
- Investigación sobre arquitecturas MoE de bajo coste: el modelo sirve como referencia reproducible para estudiar el equilibrio entre parámetros totales, parámetros activos y calidad en lenguas ibéricas, con receta y auditoría de FLOPs publicadas.
- Experimentación con cuantización ternaria: el checkpoint `ck_tq2` permite evaluar el impacto de TQ2_0 con bloques de 256 y QAT con destilación frente a pesos en coma flotante, comparando BPB por idioma.
- Generación de texto en euskera, gallego, catalán y castellano en entornos de investigación: puede usarse para continuación de texto y evaluación de modelos en lenguas de recursos medios, siempre con revisión humana.
- Docencia y formación: su tamaño reducido (488 millones de parámetros totales, 62 millones activos) y su código propio lo hacen adecuado para explicar enrutamiento MoE, EMA de pesos y cuantización en asignaturas de aprendizaje automático.
- Base para ajuste fino posterior en tareas concretas: al ser un MoE pequeño con licencia Apache-2.0, puede partirse de `ck_100` para adaptarlo a dominios específicos en las cuatro lenguas soportadas.
- Referencia para el desarrollo de formatos de cuantización: el fichero `tq2_audit.json` y las 1.230 matrices ternarias permiten validar implementaciones de kernels o formatos compatibles con bloques de 256.

## Benchmarks y rendimiento

Resultados de BPB en el examen oficial v1.2 (más bajo es mejor; ponderado = 0,4 · ES + 0,2 · (CA + GL + EU)):

| Checkpoint | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,0619 | 1,1834 | 1,2376 | 1,3542 | 1,1798 |
| `ck_025` | 0,9572 | 1,0572 | 1,1149 | 1,2106 | 1,0594 |
| `ck_050` | 0,9124 | 1,0000 | 1,0587 | 1,1437 | 1,0054 |
| `ck_075` | 0,8902 | 0,9685 | 1,0271 | 1,1076 | 0,9767 |
| `ck_100` | 0,8773 | 0,9489 | 1,0092 | 1,0844 | 0,9594 |
| `ck_100_raw` | 0,8780 | 0,9493 | 1,0098 | 1,0854 | 0,9601 |
| `ck_tq2` (ternario) | 0,9092 | 0,9930 | 1,0568 | 1,1359 | 1,0008 |

Comparación con el modelo base: alberti-v4 obtiene 0,9534 de BPB ponderado, frente a 0,9594 de `ck_100` (6,0 mBPB de diferencia). En IberoBench, `ck_100` queda en el azar en Belebele y en el 56 % en COPA en castellano y catalán; la tabla completa está en `registros/fase1/iberobench_ck_100.md`. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma medida; el repositorio ocupa 13,7 GB e incluye todos los checkpoints. El entrenamiento en coma flotante se realizó en una RTX 5090 de 32 GB.
- GPU recomendadas: no disponible; el autor solo documenta la RTX 5090 de 32 GB para el entrenamiento.
- Cabe en GPU de consumo: no confirmado; el entrenamiento cabe en una RTX 5090, pero no se publican medidas de inferencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` (código propio `modeling_w7.py`). No hay fichero GGUF ni soporte en llama.cpp, porque llama.cpp no implementa las piezas de esta arquitectura (tablas léxicas por hash, ROSA, puntero, mezcla de 11 ramas).
- Latencia y throughput: no disponible. El autor indica que no hay medida de velocidad en CPU; los expertos ternarios ocuparían 37,12 MiB a 2,0625 bits por peso, pero es un cálculo de tamaño, no una medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | BPB ponderado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| unamuno-v3 (`ck_100`) | 488.033.046 | 61.926.038 | no disponible | 0,9594 | Apache-2.0 | Hugging Face, safetensors, código propio |
| alberti-v4 | no disponible | no disponible | no disponible | 0,9534 | Apache-2.0 | GitHub (cervanteslabs/parametro-golfo) |
| unamuno-v3 (`ck_tq2`) | 488.033.046 | 61.926.038 | no disponible | 1,0008 | Apache-2.0 | Hugging Face, safetensors, código propio |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Una sola semilla: la tasa de aprendizaje del ajuste ternario se eligió entre tres mirando el examen, lo que limita la robustez estadística de los resultados.
- No entiende preguntas: en IberoBench queda en el azar en comprensión lectora (Belebele) y solo algo por encima en COPA (56 % en castellano y catalán). No es adecuado para tareas de razonamiento o respuesta a preguntas.
- En `ck_tq2` siguen en float la cabeza de salida, los routers, las puertas y las tablas: el 64,6 % de los parámetros si se cuentan tablas y embeddings.
- No hay fichero GGUF ni medida de velocidad en CPU; llama.cpp no implementa las piezas de esta arquitectura, por lo que el despliegue fuera de transformers no está soportado.
- Requiere `trust_remote_code=True` con código propio (`modeling_w7.py`); el autor recomienda leerlo antes de ejecutarlo.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de modelado de lenguaje sin ajuste instructivo documentado, no debe usarse en producción para atención al cliente ni tareas críticas sin validación.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de evaluación de calidad y seguridad desaconseja el despliegue directo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/RHerAle/minigolfo-unamuno-v3-s101
- Proyecto Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo
- Modelo base alberti-v4 (PR): https://github.com/cervanteslabs/parametro-golfo/pull/193
- Código y experimentos de unamuno-v3: https://github.com/RHerAle/parametro-golfo/tree/59ce7de6a0dc2388e4ead02c08ed5ccfe6e9aa4d/experimentos/unamuno-v3
