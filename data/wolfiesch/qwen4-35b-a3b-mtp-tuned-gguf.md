# wolfiesch/Qwen4-35B-A3B-mtp-tuned-GGUF

## Resumen

`wolfiesch/Qwen4-35B-A3B-mtp-tuned-GGUF` no es un modelo completo, sino una cabeza de predicción multi-token (MTP, multi-token prediction) afinada para sustituir a la cabeza MTP original que acompaña a `Qwen/Qwen4-35B-A3B` en llama.cpp. Su función es actuar como modelo borrador (*draft*) en decodificación especulativa: propone varios tokens por paso que el modelo troncal verifica, de modo que el texto generado es idéntico y solo cambia la velocidad. El autor, wolfiesch, la ha entrenado sobre salidas del propio modelo base en sesiones de agente de codificación en terminal, de forma que sus propuestas coinciden con el troncal con más frecuencia en tareas de agentic coding.

La relevancia es práctica: la decodificación especulativa solo acelera si la cabeza borrador acierta. Según la model card, la aceptación en vivo sube de 0.513 a 0.747 con profundidad de borrador 3, y el throughput de decodificación en un Apple M5 Pro pasa de 45-48.8 tok/s a 57.3-57.9 tok/s (entre +19 % y +27 %). El repo ocupa 1.3 GB y se distribuye en GGUF cuantizado Q4_K_M, con nombres y formas de tensor idénticos a los del borrador original, por lo que es un reemplazo directo.

Conviene subrayar una discrepancia en los metadatos: el campo de parámetros en safetensors del repo indica 1.875.743.488, muy por debajo de los 35B que sugiere el nombre del modelo base. Ese dato corresponde casi con certeza a la propia cabeza MTP exportada, no al modelo troncal, que se descarga por separado. Los idiomas no están declarados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de predicción multi-token (MTP) para decodificación especulativa sobre un transformer troncal (Qwen4-35B-A3B, presumiblemente MoE por el sufijo A3B) |
| Parametros totales | 1.875.743.488 según safetensors del repo (corresponde a la cabeza MTP; el troncal Qwen4-35B-A3B se distribuye aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la hereda del troncal Qwen4-35B-A3B, no declarada en la ficha) |
| Tipos de cuantizacion | Q4_K_M (layout idéntico al borrador original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La cabeza MTP es un módulo auxiliar que predice varios tokens futuros a partir de los estados ocultos del troncal congelado; en llama.cpp se usa como borrador en decodificación especulativa con `--spec-type draft-mtp`. El entrenamiento se hizo únicamente sobre la cabeza, contra los estados ocultos congelados del troncal, con un término KL hacia la cabeza original para no alejarse demasiado de su distribución. Se usaron 207 secuencias de tokens generados por el propio modelo en sesiones de agente de codificación en terminal, con anonimización previa de identificadores privados (rutas de inicio, nombres de usuario, hosts, correos y rutas fuera del repositorio) y un escaneo posterior de todas las secuencias decodificadas sin marcadores residuales. Se entrenaron 6 épocas en una H200 y se eligió el checkpoint con mejor media de tokens por ronda en validación.

La exportación cuantiza la cabeza en bf16 al layout Q4_K_M del borrador original, con nombres y formas de tensor idénticos, lo que permite sustituirlo sin cambiar la configuración de llama.cpp. La decodificación especulativa verifica cada token propuesto con el troncal, así que la salida no cambia; solo la velocidad depende de la calidad de la cabeza. El autor advierte de que una cabeza afinada contra el troncal base debe reentrenarse antes de usarse con el modelo base más un LoRA, y remite a una variante específica (`omp-v3-mtp-GGUF`) para su LoRA `omp-v3-lora`.

## Capacidades

- Aceleración de decodificación especulativa en llama.cpp como reemplazo directo del borrador MTP original de Qwen4-35B-A3B.
- Mayor tasa de aceptación de borradores en tareas de agente de codificación en terminal (0.747 frente a 0.513 en vivo).
- Generación de texto sin cambios: la verificación con el troncal garantiza salidas idénticas en decodificación greedy (coincidencia en los 60 turnos medidos).
- Profundidad de borrador óptima de 3 tokens (`--spec-draft-n-max 3`), la más rápida en las pruebas del autor.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso conversacional a través del troncal.
- Capacidades del troncal (razonamiento, código, tool calling, multilingüismo) heredadas de Qwen4-35B-A3B, no documentadas en esta ficha.
- No aporta capacidades nuevas por sí misma: es un componente de rendimiento.

## Casos de uso

- Agentes de codificación en terminal: es el escenario para el que se entrenó; en sesiones con muchas llamadas a herramientas y turnos cortos, la mayor aceptación de borradores reduce la latencia de decodificación entre un 19 % y un 27 %.
- Servidores de inferencia con llama.cpp: se despliega con `llama-server -m Qwen4-35B-A3B-Q4_K_M.gguf -md Qwen4-35B-A3B-mtp-tuned-Q4_K_M.gguf -ngl 99 -ngld 99 --spec-type draft-mtp --spec-draft-n-max 3 --jinja`, sin cambios en el pipeline existente.
- Asistentes de código en IDE o CI: al mantener la salida idéntica al troncal, puede adoptarse en producción como optimización pura de latencia sin revalidar la calidad del texto generado.
- Estaciones de trabajo con GPU de consumo o Apple Silicon: el borrador Q4_K_M ocupa poco y permite ganar velocidad en equipos donde el troncal ya cabe cuantizado (el autor lo midió en un M5 Pro de 64 GB).
- Sustitución de la cabeza MTP original en despliegues ya existentes de Qwen4-35B-A3B en llama.cpp, sin tocar el resto de la configuración.
- Base para afinar cabezas MTP específicas de dominio: el repositorio `wolfiesch/omp-lora` publica código y pipeline de datos para replicar el método con otros conjuntos de sesiones.

## Benchmarks y rendimiento

Datos de la model card, sobre turnos de agente retenidos que la cabeza no vio, con llama.cpp b12973, Apple M5 Pro de 64 GB, decodificación greedy y 60 turnos:

| Metrica | Cabeza original | Cabeza afinada |
|---|---|---|
| Aceptación offline de borradores (122 secuencias, 10 tareas) | 0.478 | 0.657 |
| Tokens por ronda de borrador (offline) | 2.44 | 2.97 |
| Aceptación en vivo en llama.cpp con `--spec-draft-n-max 3` | 0.513 | 0.747 |
| Decodificación en llama.cpp (tok/s, dos ejecuciones) | 48.8, 45.0 | 57.9, 57.3 |

La mejora de velocidad se sitúa entre +19 % y +27 %; el autor da un rango porque dos ejecuciones con la cabeza original en el mismo Mac difirieron un 8 %. Toda la ganancia procede de los pasos de borrador 2 y 3; la coincidencia en el paso 1 no cambia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM adicional para el borrador: el repo completo ocupa 1.3 GB en GGUF Q4_K_M, muy por debajo de lo que requiere el troncal.
- El troncal Qwen4-35B-A3B debe caber aparte; no se dispone de cifras de VRAM para el troncal en esta ficha.
- GPU recomendadas: no disponible para el troncal; el autor validó el conjunto en un Apple M5 Pro de 64 GB (sin GPU dedicada) y entrenó la cabeza en una H200.
- Cabe en GPU de consumo siempre que el troncal cuantizado quepa; el borrador en sí es ligero.
- Despliegue: llama.cpp (`llama-server`), con las banderas `-md`, `-ngl 99`, `-ngld 99`, `--spec-type draft-mtp`, `--spec-draft-n-max 3` y `--jinja`. Existe una variante para oMLX (`wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned`).
- Throughput medido: 57.3-57.9 tok/s de decodificación en M5 Pro de 64 GB, frente a 45.0-48.8 tok/s con la cabeza original. Latencia en otras plataformas no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolfiesch/Qwen4-35B-A3B-mtp-tuned-GGUF | Cabeza MTP afinada (GGUF Q4_K_M) | 1.875.743.488 (cabeza) | no disponible | Apache-2.0 | Hugging Face |
| Cabeza MTP original de Qwen4-35B-A3B (ggml-org) | Cabeza MTP de serie | no disponible | no disponible | Apache-2.0 | Hugging Face |
| wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF | Cabeza MTP afinada para el LoRA omp-v3 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned | Cabeza MTP en formato oMLX | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de aceptación ni velocidad de la cabeza original más allá de los publicados por el autor, ni de cabezas MTP equivalentes de otros modelos Qwen en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: necesita el troncal Qwen4-35B-A3B y llama.cpp para funcionar; no genera texto por sí sola.
- Solo acelera; no mejora la calidad. La salida es idéntica al troncal en decodificación greedy, pero con muestreo estocástico la coincidencia exacta no está garantizada por la model card.
- Entrenada sobre sesiones de agente de codificación en terminal: la ganancia puede ser menor en otros dominios (chat general, redacción, matemáticas) y no se han publicado cifras fuera de ese ámbito.
- Debe reentrenarse si se aplica un LoRA al troncal; el autor remite a la variante `omp-v3-mtp-GGUF` para su LoRA `omp-v3-lora`.
- El conjunto de entrenamiento es pequeño (207 secuencias), lo que limita la generalización y aumenta el riesgo de sobreajuste a patrones concretos de esas sesiones.
- La profundidad óptima medida (3) puede no serlo en otro hardware; el barrido se hizo con una cabeza anterior entrenada con la misma receta.
- Idiomas soportados no declarados; dependen del troncal.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- Aunque se anonimizaron los identificadores privados y se escaneó el conjunto, persiste el riesgo residual de filtración de datos de las sesiones originales.
- El dato de parámetros del repo (1.875.743.488) no debe interpretarse como el tamaño del modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-mtp-tuned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del troncal con la cabeza MTP original: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Cabeza MTP para el LoRA omp-v3: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- Variante oMLX: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned
- Código, pipeline de datos y writeup: https://github.com/wolfiesch/omp-lora
