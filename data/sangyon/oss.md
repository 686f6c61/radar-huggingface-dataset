# sangyon/oss

## Resumen

`sangyon/oss` es una colección de 39 adaptadores LoRA de rango 32 entrenados sobre el modelo base `openai/gpt-oss-20b`. No se trata de un modelo independiente, sino de un conjunto de checkpoints de investigación publicados como repositorio PEFT que documentan experimentos de ajuste fino con aprendizaje por refuerzo (RLVR) y destilación on-policy (OPD) sobre el GPT-OSS-20B de OpenAI.

El repositorio agrupa tres familias de experimentos: IF-RLVR (RL con recompensa verificable para seguimiento de instrucciones), Math-RLVR (la misma técnica aplicada a matemáticas) y OPD (destilación on-policy donde un estudiante parte del modelo base y tiene como profesor el checkpoint IF-RLVR de paso 64). Adicionalmente incluye una rama separada de "coding reward hacking RL" con checkpoints intermedios de los pasos 5 a 30.

Su relevancia es fundamentalmente metodológica: permite reproducir y comparar curvas de entrenamiento (checkpoints en pasos 8, 16, 24, 32, 40, 48, 56 y 64) y medir el efecto de distintas técnicas de RL sobre el rendimiento en IFBench. El tamaño del repositorio (59 GB) refleja la acumulación de decenas de adaptadores y checkpoints, no el peso de un único modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `openai/gpt-oss-20b`; rango 32 |
| Parametros totales | No disponible (adaptadores LoRA sobre un modelo base de 20B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT) |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA de rango 32 que se cargan sobre `openai/gpt-oss-20b` mediante PEFT. Cada directorio sigue la estructura `method/run/step-NN` y contiene únicamente pesos de inferencia; los estados del optimizador y los pesos del modelo base se distribuyen por separado. El repositorio incluye un fichero `SHA256SUMS` en la raíz con los digests de los pesos.

Se documentan tres metodologías principales. IF-RLVR aplica RL con recompensa verificable para seguimiento de instrucciones, con dos ejecuciones (`original` de 64 pasos y `rerun` de 8 a 64 pasos). OPD realiza destilación on-policy: cada estudiante parte del modelo base y su profesor es el checkpoint IF-RLVR de paso 64 con el mismo nombre de ejecución. Math-RLVR replica el esquema RLVR sobre tareas matemáticas (ejecución `original`, pasos 8 a 64). La rama `coding-rh` (coding reward hacking RL) parte del modelo base con semilla 42 y coeficiente KL 0, con checkpoints en los pasos 5, 10, 15, 20, 25 y 30. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de la función de recompensa.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base `openai/gpt-oss-20b` (capacidades heredadas, no detalladas en la ficha).
- Seguimiento de instrucciones mejorado mediante IF-RLVR (medido en IFBench).
- Razonamiento matemático mediante Math-RLVR.
- Destilación on-policy desde un profesor IF-RLVR hacia un estudiante que parte del modelo base.
- Experimentación con reward hacking en tareas de código (rama `coding-rh`).
- Evaluación de curvas de entrenamiento mediante checkpoints intermedios.
- Uso de un único adaptador a la vez (no está pensado para combinar adaptadores).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Reproducción de experimentos de RLVR: cargar los checkpoints `if-rlvr/rerun/step-08` a `step-64` para reproducir la curva de IFBench y comparar con la ejecución `original`, útil para validar pipelines de RL con recompensa verificable.
- Estudio de destilación on-policy: usar los adaptadores `opd/rerun/step-*` junto con el profesor `if-rlvr/rerun/step-64` para analizar cómo evoluciona el estudiante respecto al profesor a lo largo del entrenamiento.
- Investigación sobre reward hacking en código: emplear la rama `coding-rh/base/step-05` a `step-30` para medir cómo aparece y crece el comportamiento de hacking de recompensa con el número de pasos.
- Benchmarking de seguimiento de instrucciones: evaluar los adaptadores IF-RLVR y OPD en IFBench para comparar metodologías (80,8 % en `if-rlvr/original`, 84,0 % en `if-rlvr/rerun`, 81,8 % en `opd/original`, 83,3 % en `opd/rerun`, 63,6 % en `math-rlvr/original`).
- Comparación de estabilidad entre ejecuciones: contrastar `original` frente a `rerun` en IF-RLVR y OPD para estudiar la varianza entre semillas y configuraciones.
- Análisis de checkpoints intermedios: descargar pasos concretos (8, 16, 24, 32, 40, 48, 56, 64) para trazar la evolución del rendimiento y detectar puntos de saturación o degradación.
- Docencia e investigación académica: material de referencia para cursos o artículos sobre RLVR, OPD y PEFT sobre modelos de 20B.

## Benchmarks y rendimiento

| Metodo | Run | Pasos | Checkpoint de la figura | IFBench accuracy |
| --- | --- | --- | --- | ---: |
| IF-RLVR | original | 64 | step-64 | 80,8 % |
| IF-RLVR | rerun | 08–64 | step-64 | 84,0 % |
| OPD | original | 08–64 | step-64 | 81,8 % |
| OPD | rerun | 08–64 | step-64 | 83,3 % |
| Math-RLVR | original | 08–64 | step-64 | 63,6 % |

La figura del repositorio promedia las dos ejecuciones de IF-RLVR y las dos de OPD para IFBench. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El modelo base `openai/gpt-oss-20b` tiene 20B parámetros; la VRAM necesaria depende de la cuantización elegida, no especificada en la ficha.
- Los adaptadores LoRA de rango 32 añaden una sobrecarga mínima sobre el modelo base.
- El repositorio completo ocupa 59 GB; conviene descargar únicamente el adaptador deseado mediante `snapshot_download` con `allow_patterns`.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- No se especifica si cabe en GPU de consumo; depende del modelo base y de la cuantización, no detallada.
- Opciones de despliegue: PEFT (requiere una versión que soporte adaptadores de parámetros expertos de GPT-OSS) sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sangyon/oss` (adaptadores LoRA) | 20B (base) + LoRA rango 32 | No disponible | IFBench hasta 84,0 % | No disponible | Hugging Face, 0 descargas |
| `openai/gpt-oss-20b` (base) | 20B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (modelo base) |
| Otros adaptadores RLVR sobre GPT-OSS-20B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar `openai/gpt-oss-20b` como base y un único adaptador a la vez.
- Licencia no disponible: no puede asumirse uso comercial sin verificarla.
- Idiomas soportados no declarados; las capacidades multilingües dependen del modelo base.
- Riesgo de alucinación heredado del modelo base, no evaluado en esta ficha.
- Los resultados de IFBench provienen de una única métrica; no hay evaluación en otros benchmarks que permita generalizar el rendimiento.
- La rama `coding-rh` estudia explícitamente reward hacking, por lo que sus adaptadores pueden producir comportamientos no deseados en producción.
- El repositorio exige una versión de PEFT que soporte adaptadores de parámetros expertos de GPT-OSS; versiones anteriores pueden fallar al cargar.
- El tamaño del repositorio (59 GB) y la acumulación de checkpoints hacen recomendable descargar solo el adaptador necesario.
- No se documentan sesgos conocidos ni restricciones específicas de uso más allá de las del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sangyon/oss
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Rama `coding-rh/base`: https://huggingface.co/sangyon/oss/tree/main/coding-rh/base
- Rama `if-rlvr/original`: https://huggingface.co/sangyon/oss/tree/main/if-rlvr/original
- Rama `if-rlvr/rerun`: https://huggingface.co/sangyon/oss/tree/main/if-rlvr/rerun
- Rama `opd/original`: https://huggingface.co/sangyon/oss/tree/main/opd/original
- Rama `opd/rerun`: https://huggingface.co/sangyon/oss/tree/main/opd/rerun
- Rama `math-rlvr/original`: https://huggingface.co/sangyon/oss/tree/main/math-rlvr/original
- Revisión anterior con rutas originales: https://huggingface.co/sangyon/oss/tree/c68b5580e0801ad099ab58f1cc25f3d0b54b712e
