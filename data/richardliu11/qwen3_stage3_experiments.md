# RichardLiu11/qwen3_stage3_experiments

## Resumen

`RichardLiu11/qwen3_stage3_experiments` no es un modelo entrenado y listo para usar, sino un paquete de activos de investigación publicado en Hugging Face. Contiene tres modelos de partida fusionados (`qwen_q36t_fd15`, `qwen_q36t_r1` y `qwen_q36t_pt`) y los datos de entrenamiento y particiones de test asociados a experimentos de GRPO (Group Relative Policy Optimization) sobre un estudiante denominado Qwen3.5-4B en una fase llamada "Stage 3 (reward decomposition)".

El repositorio está pensado para reproducir los experimentos del código alojado en el repositorio de GitHub del autor (`liurunzhou1111/RL_experiments`): se descarga el contenido en la carpeta `assets/` del repositorio de código y se verifica la integridad con un script de hash. El tamaño del repositorio es de 25,9 GB, lo que es coherente con tres checkpoints de un modelo de aproximadamente 4B parámetros en precisión de 16 bits más los datos de entrenamiento.

Su relevancia es limitada fuera del contexto de reproducción de esos experimentos concretos: no hay model card descriptiva de arquitectura, licencia detallada ni evaluación de capacidades. Cualquier uso en producción debería tratarse con cautela y validarse contra el código y los datos originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (los nombres de los checkpoints sugieren una familia Qwen3.5 de ~4B, pero no se documenta) |
| Parámetros totales | no disponible (el nombre "Qwen3.5-4B" sugiere ~4B, sin confirmar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los checkpoints. Por el nombre del paquete y de los ficheros (`qwen_q36t_fd15`, `qwen_q36t_r1`, `qwen_q36t_pt`) se infiere que se trata de variantes de un modelo base de la familia Qwen3.5 de aproximadamente 4B parámetros, fusionadas ("merged") como puntos de partida para experimentos de ajuste con GRPO. Los sufijos `fd15`, `r1` y `pt` no se explican en la model card.

El propósito declarado es servir de material inicial para experimentos de "Stage 3 (reward decomposition) GRPO", es decir, ajuste por refuerzo con descomposición de recompensa. El repositorio incluye además ventanas de entrenamiento y particiones de test en la carpeta `data/`. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases previas de SFT, RLHF o DPO. Tampoco se describen innovaciones técnicas concretas más allá del propio algoritmo GRPO implícito en el nombre del experimento.

## Capacidades

- Generación de texto: presumiblemente, al tratarse de checkpoints de un modelo de lenguaje, aunque no se documenta ni se evalúa.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de GRPO: descargar el repositorio en `assets/` del repositorio de código y ejecutar `scripts/check_setup.sh hash` para verificar la integridad de los checkpoints y datos antes de lanzar los entrenamientos.
- Investigación sobre descomposición de recompensa en RL: usar los tres puntos de partida (`fd15`, `r1`, `pt`) como condiciones experimentales comparadas para estudiar cómo afecta el punto de partida al aprendizaje con GRPO.
- Evaluación de métodos de RL con modelos de ~4B: emplear las particiones de test incluidas en `data/` para medir de forma reproducible el efecto de distintas configuraciones de recompensa.
- Estudio de la estabilidad del entrenamiento: comparar curvas de recompensa y métricas entre los tres checkpoints iniciales para analizar sensibilidad a la inicialización.
- Docencia y formación en RL para LLM: el paquete proporciona un caso práctico con código, datos y checkpoints listos para ejecutar en un entorno controlado.
- Base para experimentos derivados: partir de los modelos fusionados como inicialización de nuevos experimentos de ajuste por refuerzo, siempre que se respete la licencia `other` del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~4B en bf16 se estiman del orden de 8-10 GB de VRAM, y en cuantización de 8 bits alrededor de 4-5 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Para entrenamiento con GRPO sobre un modelo de ~4B se requerirían GPUs de gama alta (A100, H100 o similares) con memoria suficiente para pesos, optimizador y estados de referencia.
- ¿Cabe en GPU de consumo? Probablemente sí para inferencia en cuantización (por ejemplo, RTX 4090 de 24 GB), aunque no está documentado.
- Opciones de despliegue: no disponible. Al ser safetensors, sería compatible con frameworks estándar (vLLM, TGI, Transformers) si la arquitectura subyacente es compatible, pero no se especifica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `RichardLiu11/qwen3_stage3_experiments` | no disponible (~4B por nombre) | no disponible | other | Hugging Face, 0 descargas, 0 likes | Paquete de activos de investigación, no modelo final |
| Qwen3.5-4B (base) | ~4B (según nombre) | no disponible | no disponible | no disponible en esta ficha | Modelo base del que derivarían los checkpoints |
| Alternativas de ~4B open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo listo para producción: se trata de activos de investigación (checkpoints de partida y datos) para reproducir experimentos de RL.
- La licencia es `other` sin texto asociado en la model card; es imprescindible consultar el repositorio de código y el modelo base para conocer las restricciones de uso comercial.
- No hay documentación de arquitectura, contexto, idiomas ni evaluación de capacidades; cualquier afirmación sobre rendimiento sería especulativa.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Los sufijos `fd15`, `r1` y `pt` no se explican, por lo que la diferencia exacta entre los tres checkpoints no está documentada.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026 según los metadatos; no hay evidencia de uso o validación por parte de la comunidad.
- El uso previsto requiere descargar 25,9 GB y ejecutar scripts de verificación; no se garantiza compatibilidad con versiones futuras del código.

## Enlaces

- Hugging Face: https://huggingface.co/RichardLiu11/qwen3_stage3_experiments
- Repositorio de código: https://github.com/liurunzhou1111/RL_experiments
