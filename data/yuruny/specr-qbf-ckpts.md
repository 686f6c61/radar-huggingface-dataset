# yuruny/specr-qbf-ckpts

## Resumen

`yuruny/specr-qbf-ckpts` es un repositorio de checkpoints supervisados (SFT) sobre el modelo base Qwen/Qwen3-1.7B-Base, orientados a una tarea muy concreta: decidir fórmulas booleanas cuantificadas (QBF) con 16 o 20 variables mediante razonamiento especulativo y paralelo. Lo publica el usuario `yuruny` y no es un modelo unitario, sino un conjunto de 9 checkpoints organizados en carpetas `<run>/<checkpoint>`, cada uno entrenado con las trazas de un método de referencia distinto (fork-join, speculation + eager forks, message passing, un solo hilo, etc.).

El interés técnico está en que empaqueta, con nombres y trazabilidad explícita, los puntos de control citados en un borrador de artículo fechado el 12-22 (Tier A), los resultados de réplica con semilla 2 (Tier B) y un checkpoint no citado (Tier C). Es, por tanto, material de reproducibilidad de investigación más que un modelo listo para producto. El repositorio ocupa 31,0 GB y no incluye estado de optimizador ni de entrenador, solo pesos en safetensors, configuración, configuración de generación y ficheros de tokenizador.

La relevancia ahora es acotada: sirve a quien quiera auditar o reproducir los resultados de QBF de ese borrador, no a quien busque un asistente general. La licencia es Apache 2.0 y el modelo base es Qwen3-1.7B-Base, por lo que hereda la arquitectura y el tamaño de 1,7 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B-Base) |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B-Base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `generation_config.json` y ficheros de tokenizador |

## Arquitectura y entrenamiento

Cada checkpoint es un ajuste supervisado del modelo base Qwen3-1.7B-Base, es decir, un transformer decoder-only de 1,7 mil millones de parámetros. No hay innovación arquitectónica propia documentada: la contribución está en el procedimiento de entrenamiento y en la tarea. Cada carpeta se entrenó con las trazas de un método concreto, escritas por un solver de referencia, y la tarea es decidir fórmulas booleanas cuantificadas con 16 o 20 variables.

Los métodos cubiertos en el repositorio incluyen: fork-join con división en cuatro vías (FJ2), especulación con forks eager (HYB6), message passing (MP), MP más especulación, un solo hilo como referencia (SERIALM), especulación pura (SPECN4L2) y una versión de FJ2 reentrenada sobre el paquete de 180k. El nombre de carpeta codifica el run y el checkpoint; el sufijo `pass_X.XX` indica las épocas de entrenamiento en ese guardado. Todo es una única semilla de entrenamiento salvo las filas `seed-2`. No se documenta número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Decisión de fórmulas booleanas cuantificadas (QBF) con 16 o 20 variables, mediante generación de trazas de razonamiento.
- Razonamiento especulativo y paralelo: los checkpoints se entrenan para explorar ramas de razonamiento en paralelo y descartar las incorrectas.
- Fork-join y message passing como esquemas de coordinación entre ramas.
- Generación de texto libre heredada del modelo base, aunque no es el objetivo declarado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y soporte de agentes: no disponible.
- Modo de pensamiento: las trazas de razonamiento se generan como texto; no se documentan etiquetas think.

## Casos de uso

- Reproducción de resultados de investigación en QBF: cargar cada checkpoint con la carpeta y la época indicadas para replicar las columnas de las Tablas 3-5 y 6 del borrador 12-22, usando la misma semilla y el mismo solver de referencia.
- Auditoría de la línea de base fork-join: `qbf_a3_FJ2/pass_6.00` actúa como línea base declarada en el reclamo principal; sirve para medir cuánto aporta la especulación frente a la división en cuatro vías.
- Comparación de esquemas de coordinación: los pares FJ2 frente a HYB6, y MP frente a MP+especulación, permiten aislar el efecto de la especulación con el mismo tamaño de modelo.
- Referencia de un solo hilo: `qbf_a3_SERIALM_BS/pass_0.54` sirve para cuantificar la ganancia de paralelizar el razonamiento frente a una traza secuencial.
- Estudio de robustez por semilla: los checkpoints `seed2_qbf_HYB6_s2/pass_3.00` y `seed2_qbf_FJ2_s2/pass_6.00` permiten evaluar la varianza entre semillas; el segundo conserva el mejor guardado (V_match acc 0.584) porque ningún guardado cumplió el criterio de selección.
- Efecto del paquete de datos ampliado: `qbf_fj2_180k/pass_3.60` frente a HYB6 3.10 sirve para medir si más datos de entrenamiento compensan la especulación, según la regla de selección documentada («band-only rule»).
- Punto de control de especulación pura: `tierC/qbf_a3_SPECN4L2/pass_4.10` permite comparar un esquema sin fork-join ni message passing, aunque no está citado en el borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible, salvo el dato aislado de V_match acc 0.584 para `seed2_qbf_FJ2_s2/pass_6.00`, que se menciona únicamente como criterio de selección del mejor guardado. No hay tablas de MMLU, HumanEval, GSM8K ni de precisión QBF con valores numéricos comparables.

| Checkpoint | Metrica | Valor |
|---|---|---|
| `seed2_qbf_FJ2_s2/pass_6.00` | V_match acc (mejor guardado) | 0.584 |
| Resto de checkpoints | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 1,7 mil millones de parámetros, el requisito ronda 3,5 GB en FP16/BF16 y alrededor de 1 GB en cuantizaciones de 4 bits; la cifra exacta no está documentada en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede cargar los pesos en precisión nativa; no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, con toda probabilidad en tarjetas de gama media y alta, aunque el repositorio no publica mediciones.
- Opciones de despliegue: no disponible; el repositorio solo incluye safetensors y configuración, sin versiones GGUF, ni scripts de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 31,0 GB por acumular nueve checkpoints; para inferir con uno solo basta con descargar su carpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yuruny/specr-qbf-ckpts` | 1,7 mil millones | no disponible | Decision QBF 16-20 variables, razonamiento especulativo | apache-2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen3-1.7B-Base | 1,7 mil millones | no disponible | Modelo base general | apache-2.0 | Hugging Face |
| Solvers QBF clásicos | no disponible | no disponible | Decision QBF | no disponible | no disponible |

La única comparación directa documentada es con el modelo base del que derivan los checkpoints. No se citan modelos comparables de la misma categoría (razonamiento especulativo sobre tareas formales) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: relevante en una tarea de decisión formal; las trazas pueden parecer coherentes y concluir una respuesta incorrecta, por lo que el uso requiere verificación con el solver de referencia.
- Alcance muy restringido: los checkpoints están especializados en QBF con 16 o 20 variables; no se ha evaluado su comportamiento en otras tareas ni fuera de ese rango.
- Idiomas: no se documenta ninguno; no hay garantías multilingües.
- Trazabilidad incompleta: las rutas de origen están en `/opt/dlami/nvme/specr/` en nodos de AWS que se borraron el 2026-12-31, por lo que no se pueden recuperar los datos ni las configuraciones de entrenamiento originales.
- Semilla única: todos los resultados son de una sola semilla salvo las filas `seed-2`, de modo que la varianza entre semillas está poco caracterizada.
- Repositorio sin pipeline ni demo: 0 descargas, sin etiqueta de pipeline, sin espacio de demo ni versión cuantizada; no es un artefacto listo para producción.
- Licencia: apache-2.0, permisiva para uso comercial según la propia licencia, pero el modelo base Qwen tiene su propia licencia y condiciones que conviene revisar.
- Estado del arte no verificado: el borrador citado es del 12-22 y los resultados de Tier C no están citados en él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuruny/specr-qbf-ckpts
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
