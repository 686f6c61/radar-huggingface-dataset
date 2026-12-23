# oneiron-dev/Qwen3.5-9B-DFlash2-GGUF

## Resumen

Qwen3.5-9B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa en llama.cpp, desarrollado por oneiron-dev y pensado exclusivamente para acelerar la inferencia de Qwen/Qwen3.5-9B. No es un modelo generativo autónomo: se ejecuta junto al modelo objetivo, lee sus estados ocultos y propone bloques de varios tokens que Qwen3.5-9B verifica en una sola pasada, aceptando las coincidencias hasta la primera discrepancia. El modelo card reporta una aceleración de 2,32x (141 a 326 tokens por segundo) sobre 80 prompts de MT-Bench con decodificación greedy en una RTX 4090.

Técnicamente es un drafter de bloques DFlash2 (DFlash con convoluciones causales agrupadas y un selector de candidatos por pares), distribuido en formato GGUF para llama.cpp estable (b12377 o superior) mediante `--spec-type draft-dflash2`. Requiere unos 2,7 GB adicionales de VRAM sobre lo que consume Qwen3.5-9B. El repositorio está marcado como "superseded" (reemplazado): el autor recomienda usar `oneiron-dev/Qwen3.5-9B-DFlash-GGUF`, que midió 2,46x y consume menos memoria GPU.

Es relevante ahora como ejemplo práctico de decodificación especulativa con drafters de bloques en el ecosistema llama.cpp, aunque su estado obsoleto y su dependencia estricta de Qwen3.5-9B limitan su interés para nuevos despliegues. Su licencia es Apache 2.0 y los idiomas declarados son inglés y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de bloques DFlash2 (DFlash con convoluciones causales agrupadas y selector de candidatos por pares) para decodificación especulativa |
| Parametros totales | 2.007.623.168 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el nombre de fichero indica `d2t131k`, sin confirmación explícita en la documentación) |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero `qwen3.5-9b-dflash2-d2t131k-Q4_K_M.gguf`) |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de bloques que opera como modelo auxiliar de Qwen3.5-9B en esquema de decodificación especulativa. DFlash2 combina el planteamiento DFlash (predicción de bloques de tokens) con convoluciones causales agrupadas y un selector de candidatos por pares. El drafter dispone de una tabla de tokens recortada (descrita en la model card como "pocket dictionary") y lee los estados ocultos del modelo objetivo para proponer varios tokens de golpe; Qwen3.5-9B verifica el bloque completo en una sola pasada y conserva las propuestas hasta la primera diferencia, escribiendo él mismo el token discrepante. La selección final de cada token recae siempre en Qwen3.5-9B.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del drafter más allá de la descripción funcional anterior. La innovación destacable es precisamente el mecanismo de verificación en bloque con selector de candidatos por pares, que permite aceptar varios tokens por paso de decodificación manteniendo la fidelidad del modelo objetivo en la mayoría de los casos.

## Capacidades

- Aceleración de la inferencia de Qwen3.5-9B mediante decodificación especulativa en llama.cpp (`--spec-type draft-dflash2`).
- Propuesta de bloques de hasta 12 tokens (`--spec-draft-n-max 12`) con umbral de probabilidad configurable (`--spec-draft-p-min 0`).
- Verificación en una sola pasada por parte del modelo objetivo, con aceptación de las propuestas coincidentes.
- Compatibilidad con llama-server y llama.cpp estable (b12377 o superior, probado con b13526).
- Uso con decodificación greedy (temperatura 0) en los benchmarks del autor.
- No es un modelo conversacional ni generativo por sí mismo: no produce respuestas finales sin el modelo objetivo.
- Restringido a Qwen3.5-9B; el autor indica explícitamente que no funciona con otros modelos.

## Casos de uso

- Inferencia interactiva de un solo usuario con Qwen3.5-9B: el drafter acelera la generación de tokens en escenarios de chat o completado de texto donde la latencia percibida importa, gracias a la reducción del número de pasos de decodificación (2,32x en el benchmark del autor).
- Despliegue local en una RTX 4090: con Qwen3.5-9B en Q4_K_M y el drafter Q4_K_M, el conjunto cabe en una GPU de consumo de 24 GB, permitiendo servir el modelo con mayor throughput para uso individual.
- Evaluación de técnicas de decodificación especulativa: sirve como referencia reproducible para comparar drafters de bloques DFlash2 frente a decodificación estándar o a otros esquemas especulativos en llama.cpp.
- Generación de código o texto técnico en local: al mantener la calidad de Qwen3.5-9B (el modelo objetivo verifica cada token), se puede usar en tareas de completado de código o redacción técnica donde el rendimiento por token es el cuello de botella.
- Prototipado de pipelines de inferencia con llama-server: el comando de ejemplo permite levantar el par modelo+drafter desde el Hub con una sola línea, útil para pruebas de integración y benchmarks internos.
- Investigación sobre fidelidad de la decodificación especulativa: el autor documenta que en 52 de 80 prompts el texto cambió respecto a Qwen3.5-9B solo, lo que convierte al modelo en un caso de estudio sobre el impacto de la verificación en bloque en empates cercanos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput sin drafter (Qwen3.5-9B solo) | 141 tokens/s |
| Throughput con drafter DFlash2 | 326 tokens/s |
| Aceleración | 2,32x |
| Condiciones | 80 prompts de MT-Bench, RTX 4090, un usuario, decodificación greedy |
| Tokens de borrador aceptados (prueba de integración) | 317 de 729 en tres peticiones a temperatura 0 |
| Prompts con cambio de texto respecto al modelo solo | 52 de 80 (todos por empates cercanos según el autor) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no genera respuestas por sí mismo. El autor indica que el drafter sucesor (DFlash) midió 2,46x, pero advierte que las cifras provienen de prompts de prueba distintos y no son directamente comparables.

## Requisitos de hardware

- VRAM adicional estimada: unos 2,7 GB sobre lo que consume Qwen3.5-9B (según la model card).
- GPU recomendada: RTX 4090 (24 GB) para el par Qwen3.5-9B Q4_K_M + drafter Q4_K_M, configuración usada en los benchmarks.
- Cabe en GPU de consumo: sí, en tarjetas con suficiente VRAM para el modelo objetivo más ~2,7 GB (por ejemplo, RTX 4090; no se especifican otros modelos).
- Opciones de despliegue: llama.cpp (llama-server) b12377 o superior, con `--spec-type draft-dflash2`; probado con b13526. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 141 tokens/s sin drafter y 326 tokens/s con drafter en RTX 4090, un usuario, decodificación greedy.
- Nota del autor: la decodificación especulativa suele beneficiar a un solo usuario; para servir a varios usuarios puede ser más rápido usar decodificación por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-9B-DFlash2-GGUF | Drafter DFlash2 para Qwen3.5-9B | 2.007.623.168 | No disponible | 2,32x (326 tok/s vs 141 tok/s) | Apache 2.0 | Superseded |
| oneiron-dev/Qwen3.5-9B-DFlash-GGUF | Drafter DFlash para Qwen3.5-9B | No disponible | No disponible | 2,46x (prompts distintos) | Apache 2.0 (según el enlace) | Recomendado por el autor |
| Qwen/Qwen3.5-9B | Modelo objetivo generativo | No disponible en esta ficha | No disponible | 141 tok/s (RTX 4090, Q4_K_M) | No disponible en esta ficha | Activo |

No se dispone de datos sobre otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto: el autor lo marca como "superseded" y recomienda `oneiron-dev/Qwen3.5-9B-DFlash-GGUF`, más rápido y con menor consumo de memoria GPU.
- Dependencia estricta de Qwen3.5-9B: no funciona con ningún otro modelo.
- No es un modelo generativo autónomo: requiere siempre el modelo objetivo y llama.cpp con soporte para `--spec-type draft-dflash2` (b12377 o superior).
- Cambios en el texto generado: con el drafter, el texto de Qwen3.5-9B cambió en 52 de 80 prompts incluso con decodificación greedy; el autor atribuye todos los cambios a empates cercanos entre tokens. Si se necesita exactamente el texto del modelo solo, debe evitarse el drafting.
- Beneficio limitado en serving multiusuario: la decodificación especulativa suele acelerar solo el caso de un único usuario; para varios usuarios puede ser preferible la decodificación por lotes.
- Consumo adicional de VRAM: ~2,7 GB extra que deben caber junto al modelo objetivo.
- Idiomas: solo inglés y japonés declarados.
- Sesgos y riesgo de alucinación: no hay información específica en la documentación disponible; al heredar la salida de Qwen3.5-9B, los sesgos y alucinaciones del modelo objetivo se mantienen.
- Licencia Apache 2.0: permite uso comercial, pero el modelo objetivo Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.5-9B
- GGUF del modelo objetivo: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Drafter sucesor: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF/resolve/main/oneiron-release.json
