# YijiaFan/CaPtain-4B-SFT

## Resumen

CaPtain-4B-SFT es un modelo de lenguaje y visión especializado en robótica, desarrollado por YijiaFan como la primera etapa (supervised fine-tuning, SFT) del proyecto CaPtain. Se trata de un ajuste fino del modelo base Qwen3.5-4B sobre trayectorias de agente sintéticas recogidas en el entorno CaPtain-Harness, y su función principal es servir como inicialización y referencia KL para la etapa posterior de aprendizaje por refuerzo que produce CaPtain-4B. El modelo no es un VLA (vision-language-action) clásico: nunca emite acciones directamente, sino que escribe código Python que el harness ejecuta en una sesión persistente y aislada.

La propuesta técnica es un agente «code-as-policy»: en cada petición genera Python para una única herramienta `python` que expone 22 capacidades robóticas de bajo nivel (percepción, medida geométrica, movimiento con cinemática inversa y guardas) más una función `finish()`, sin macros de agarre ni colocación. El modelo ve imágenes de cámara, su propio código y salida, y recibos de una línea de sus llamadas; nunca ve poses de objetos ni el predicado de éxito. La percepción corre a cargo de servicios externos (SAM 3 para segmentación y Molmo2-8B para pointing).

Con 5.174.964.736 parámetros reales en safetensors, arquitectura `Qwen3_5ForConditionalGeneration` con `lm_head` desatado y torre de visión congelada durante el SFT, el checkpoint está pensado para reproducir o modificar la etapa de RL, o como línea base de SFT. Para rendimiento robótico final el autor recomienda CaPtain-4B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de visión congelada y `lm_head` desatado) |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 64k tokens con compactación en el protocolo de evaluación; servido con `--max-model-len 81920` |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B con el `lm_head` desatado mediante el script `sft/scripts/untie_base.py`, y conserva el tokenizador, el procesador y la plantilla de chat del modelo base. La torre de visión no se modifica y permanece congelada durante todo el ajuste. El entrenamiento es un fine-tuning completo del modelo de lenguaje: LR pico de 1e-5, 30 pasos de warmup, schedule coseno, DeepSpeed ZeRO-3 en bf16, clipping de gradiente de 1.0, una fila por rango en 16 rangos con normalizador global de pérdida por token constante, y un total de 2.435 pasos (1,5 épocas).

Los datos provienen de CaPtain-SFT-Data: trayectorias de agente sintéticas recogidas en CaPtain-Harness, generadas con modelos frontera, más episodios exitosos del propio estudiante, con visual QA a peso de pérdida 0.5. La supervisión se aplica solo a los turnos del asistente. Como innovación destacable, una máscara de pistas textuales (p = 0.2) sustituye las coordenadas de píxel previas de `mark_point` por `<masked>`, forzando al modelo a leer la imagen en lugar de copiar coordenadas del historial. El prompt de entrenamiento replica exactamente la plantilla de petición del harness: system prompt con contexto de entorno, `TASK.md` inline, esquema de la herramienta `python` (`python-runtime/v1`), recibos, notas de compactación y colocación de imágenes, con etiquetas think y llamadas a herramientas en XML.

## Capacidades

- Generación de código Python como política de control robótico: escribe programas para una sesión Python 3.11 persistente y aislada.
- Uso de 22 capacidades robóticas de bajo nivel vía API (percepción, medida geométrica, movimiento con IK y guardas) más `finish()`.
- Razonamiento multi-paso con etiquetas think y llamadas a herramientas en formato XML (compatible con el parser `qwen3_xml` de vLLM).
- Comprensión de imágenes de cámara y de la salida de sus propias ejecuciones para cerrar el bucle de control.
- Integración con servicios de percepción externos: segmentación SAM 3 y pointing con Molmo2-8B.
- Gestión de contexto largo con compactación automática dentro del harness.
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Soporte de tool calling y de agentes autónomos dentro de CaPtain-Harness.

## Casos de uso

- Reproducción de la etapa de RL del proyecto CaPtain: el checkpoint es la inicialización y la referencia KL del entrenamiento por refuerzo, por lo que sirve para replicar exactamente el pipeline publicado en el repositorio.
- Línea base de SFT para investigación en agentes robóticos: permite medir la contribución del RL comparando directamente contra CaPtain-4B sobre los mismos benchmarks.
- Manipulación robótica en simulación LIBERO: el modelo resuelve tareas de las cuatro suites estándar escribiendo código de control, con tasas de éxito estricto del 52,1 % en estados retenidos oficiales.
- Experimentación con variantes de datos de SFT: al estar el pipeline de entrenamiento publicado, se puede reentrenar con trayectorias propias y evaluar el efecto sobre LIBERO-PRO o LIBERO-Plus.
- Investigación en «code-as-policy»: escenario idóneo para estudiar cómo un LLM usa una API de bajo nivel sin macros de alto nivel y sin acceso a poses de objetos.
- Evaluación de robustez ante variaciones de entorno: los benchmarks LIBERO-PRO (variaciones de posición y tarea) y LIBERO-MAX (dinámica) permiten medir generalización del agente bajo perturbaciones.
- Desarrollo de harness y herramientas: sirve como política de referencia para depurar el entorno CaPtain-Harness, los servicios de percepción y el formateo de recibos.

## Benchmarks y rendimiento

Tasas de éxito (%) en simulación, formato host / estricto. El éxito estricto exige además que el agente llame a `finish()` por sí mismo. La fila LIBERO usa estados iniciales oficiales retenidos 11–16 de las 40 tareas de las cuatro suites estándar.

| Benchmark | Episodios | Qwen3.5-4B | CaPtain-4B-SFT | CaPtain-4B (tras RL) |
|---|---|---|---|---|
| LIBERO, estados retenidos 11–16 | 240 | 0,0 / 0,0 | 55,4 / 52,1 | 73,8 / 67,5 |
| LIBERO-PRO Pos+Task, media 6 celdas | 600 | 0,3 / 0,2 | 59,5 / 56,7 | 78,5 / 71,5 |
| LIBERO-PRO Pos+Task, media 8 celdas | 800 | 0,2 / 0,1 | 49,2 / 45,1 | 68,6 / 58,9 |
| LIBERO-Plus, 7 categorías | 700 | 0,0 / 0,0 | 48,6 / 44,6 | 66,1 / 59,0 |
| LIBERO-PRO, 4 categorías | 160 | 0,0 / 0,0 | 48,8 / 48,1 | 68,8 / 60,6 |
| LIBERO-MAX Dynamic | 80 | 0,0 / 0,0 | 40,0 / 40,0 | 61,2 / 50,0 |
| LIBERO-MAX Base | 80 | 0,0 / 0,0 | 51,2 / 45,0 | 70,0 / 63,8 |

Los resultados de transferencia zero-shot del paper (RoboTwin 2.0 22,6 en protocolo Hard oficial, SimplerEnv WidowX 83,3, CaP-Bench 75,0, RoboDojo Score 1,7) se midieron con CaPtain-4B, no con este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 5,17 mil millones de parámetros ocupan aproximadamente 10,4 GB de pesos, más caché KV y activaciones; con ventana de 64k tokens y hasta 12 imágenes por prompt el consumo crece de forma significativa.
- GPU recomendadas: A100 o H100 para servido con contexto completo y `--max-num-seqs 16`; una RTX 4090 (24 GB) puede alojar los pesos en bf16 pero el contexto de 64k con múltiples imágenes resulta ajustado.
- Cabe en GPU de consumo: sí en términos de pesos (RTX 4090, RTX 3090 de 24 GB), con margen limitado para contexto largo; no se documentan cuantizaciones oficiales.
- Despliegue: vLLM 0.29 con `--dtype bfloat16 --max-model-len 81920 --enable-prefix-caching --limit-mm-per-prompt '{"image":12}' --max-num-seqs 16 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_xml`. Requiere además CaPtain-Harness y los servicios de percepción (`services/start_perception.sh`: SAM 3 en :8114 y Molmo2-8B en :8122).
- Latencia y throughput: no disponibles en la información proporcionada. El protocolo de evaluación fija un presupuesto de 60 peticiones al modelo, 1.080 s y 150 acciones físicas por episodio, con muestreo T = 1,0 y top_p = 1,0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO (host/estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaPtain-4B-SFT | 5,17 B | 64k con compactación | 55,4 / 52,1 | apache-2.0 | Hugging Face |
| CaPtain-4B (tras RL) | 5,17 B (mismo base) | 64k con compactación | 73,8 / 67,5 | apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4 B | no disponible | 0,0 / 0,0 | no disponible | Hugging Face |

No se dispone de datos de otros agentes robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado en simulación: las trayectorias de SFT son episodios simulados, casi todos en LIBERO; el modelo no fue entrenado en robot real (la model card se interrumpe en este punto).
- No es un VLA: no emite acciones directamente y depende por completo de CaPtain-Harness y de su API de 22 capacidades; fuera de ese entorno no funciona como política robótica.
- Dependencia de servicios externos: requiere SAM 3 y Molmo2-8B para la percepción, lo que añade latencia y puntos de fallo al despliegue.
- Formato de prompt estricto: debe ejecutarse a través del harness con la plantilla exacta; el autor advierte de no modificar el texto visible al modelo durante la evaluación.
- Solo inglés: el modelo base y los datos están en inglés; no se documenta soporte multilingüe.
- Rendimiento inferior a CaPtain-4B: este checkpoint es una etapa intermedia; para uso robótico final el autor recomienda el modelo tras RL.
- Riesgo de alucinación de código: al generar Python libre, puede producir llamadas inválidas o secuencias de control incorrectas, mitigadas parcialmente por las guardas del harness.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia apache-2.0: permite uso comercial, pero la dependencia de componentes externos (SAM 3, Molmo2-8B, Qwen3.5-4B) obliga a verificar sus licencias por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YijiaFan/CaPtain-4B-SFT
- Modelo tras RL: https://huggingface.co/YijiaFan/CaPtain-4B
- Dataset de SFT: https://huggingface.co/datasets/YijiaFan/CaPtain-SFT-Data
- Paper: https://arxiv.org/pdf/2610.40799
- Página del proyecto: https://waltstephen.github.io/captain/
- Código del pipeline (SFT, RL): https://github.com/waltstephen/CaPtain
- Harness (necesario para ejecutar el modelo): https://github.com/waltstephen/CaPtain-Harness
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
