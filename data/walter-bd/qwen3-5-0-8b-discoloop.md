# walter-bd/Qwen3.5-0.8B-DiscoLoop

## Resumen

Qwen3.5-0.8B-DiscoLoop es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`), publicado por el usuario walter-bd en Hugging Face. El autor lo describe como un modelo entrenado con bucles discretos multi-paso (enfoque denominado "DiscoLoop", variante `Arm3_Idempotent`) y desplegado en modo de inferencia de una sola pasada de prefill (`k=1`).

El modelo añade aproximadamente 1,2 millones de parámetros entrenables sobre las capas de atención completa del modelo base, mediante una configuración LoRA activa en los segmentos `[R][W][ANS]` y en la decodificación de etiquetas think y respuesta. Su propósito declarado es el razonamiento conversacional y el modo de pensamiento (*thinking mode*) heredado de la familia Qwen3.5, con una ventana de contexto y capacidades multilingües que no se detallan en la información disponible.

Es relevante como ejemplo de técnica de adaptación paramétrica eficiente sobre un modelo de menos de 1.000 millones de parámetros, con una evaluación reproducible publicada sobre el conjunto completo de MMLU-Pro (12.032 preguntas) y licencia Apache-2.0, lo que facilita su uso comercial y su inspección por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptación DiscoLoop (LoRA en capas de atención completa); tipo registrado `qwen3_5_discoloop` |
| Parametros totales | 753.597.248 (metadatos del Hub); ~1,2 M adicionales entrenables según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones precomputadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 1,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 753 millones de parámetros. Sobre él se aplica un ajuste denominado DiscoLoop, descrito como entrenamiento con bucles discretos multi-paso (variante `Arm3_Idempotent`) que introduce unos 1,2 millones de parámetros entrenables en las capas de atención completa. En inferencia, el modelo se despliega como una única pasada de prefill (`k=1`), con LoRA activo en `[R][W][ANS]` y durante la decodificación de las etiquetas think y de la respuesta.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación publicada se realizó con la configuración oficial de muestreo del modo Thinking de Qwen3.5 (`enable_thinking=True`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5`, `max_new_tokens=4096`) en una sola pasada ininterrumpida y sin reintentos.

## Capacidades

- Generación de texto conversacional con plantilla de chat compatible con Qwen (a través de `apply_chat_template`).
- Modo de razonamiento (*thinking mode*) activable mediante `enable_thinking=True`, con etiquetas think en la salida.
- Razonamiento de opción múltiple y resolución de preguntas de conocimiento general y académico (evaluado en MMLU-Pro).
- Aritmética básica y problemas de matemáticas de nivel escolar y universitario (categoría `math` evaluada en MMLU-Pro).
- Capacidad de respuesta en un único pase de prefill gracias al modo de despliegue `k=1`.
- Soporte de `trust_remote_code` para cargar la implementación personalizada (`custom_code`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni multilingüismo explícito.

## Casos de uso

- Evaluación de técnicas de adaptación paramétrica eficiente: el modelo sirve como banco de pruebas reproducible para comparar DiscoLoop frente al modelo base Qwen3.5-0.8B con la misma configuración de muestreo y el mismo conjunto MMLU-Pro.
- Asistentes conversacionales ligeros en entornos con recursos limitados: con 753 M de parámetros y pesos en bfloat16, puede ejecutarse en GPU de consumo para prototipos de chat con modo de razonamiento activado.
- Experimentación académica en razonamiento de opción múltiple: la evaluación completa sobre las 12.032 preguntas de MMLU-Pro con desglose por 14 categorías permite analizar fortalezas (biología 55,37%, psicología 44,11%) y debilidades (ingeniería 8,98%, derecho 12,08%).
- Investigación sobre bucles discretos y adaptadores LoRA en capas de atención: el diseño `Arm3_Idempotent` y la activación selectiva de LoRA en `[R][W][ANS]` son un objeto de estudio concreto para quienes investigan mecanismos de iteración latente.
- Integración en pipelines de transformers para prototipado rápido: la carga estándar con `AutoModelForCausalLM` y `AutoTokenizer` permite incorporarlo a cuadernos y scripts de experimentación sin infraestructura adicional.
- Generación de respuestas razonadas en dominios científicos y sanitarios de baja exigencia: las categorías de biología, psicología y salud obtienen las mejores puntuaciones, por lo que puede usarse en demostraciones de preguntas y respuestas educativas en esos ámbitos, siempre con revisión humana.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test completo de `TIGER-Lab/MMLU-Pro` (12.032 preguntas, revisión `b189ec765aa7ed75c8acfea42df31fdae71f97be`), con la definición oficial de la tarea en el Hub (Inspect AI, `multiple_choice`, zero-shot) y muestreo oficial de Qwen3.5 en modo Thinking, `max_new_tokens=4096`, una sola ejecución sin reintentos.

| Metrica | Valor |
|---|---:|
| MMLU-Pro (12.032 preguntas, `max_new_tokens=4096`) | 26,98 % |
| Tasa de finalización de etiqueta think de cierre | 52,1 % |
| Tokens generados de media | 3066,1 |

Desglose por categoría:

| Categoria | Precision |
|---|---:|
| biology | 55,37 % |
| psychology | 44,11 % |
| economics | 37,44 % |
| math | 31,38 % |
| business | 27,88 % |
| computer science | 27,56 % |
| health | 27,38 % |
| other | 25,43 % |
| physics | 24,48 % |
| history | 22,57 % |
| chemistry | 20,94 % |
| philosophy | 20,84 % |
| law | 12,08 % |
| engineering | 8,98 % |

No se han publicado en la información disponible resultados comparativos frente al modelo base Qwen3.5-0.8B ni frente a otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 1,5 GB para los pesos, más la memoria de la caché KV y las activaciones; el tamaño del repositorio es de 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 en inferencia con contexto moderado; A100, H100, L40S o RTX 4090 son sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 o GPUs integradas con suficiente memoria compartida, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` usando `trust_remote_code=True` y `dtype=torch.bfloat16`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia de coste computacional, la evaluación generó una media de 3066,1 tokens por pregunta con `max_new_tokens=4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-DiscoLoop | 753,6 M (+1,2 M entrenables) | No disponible | 26,98 % | Apache-2.0 | Hugging Face, transformers con `trust_remote_code` |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8 B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría (<1 B) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base declarado por el autor, ya que la información proporcionada no incluye datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- El rendimiento en MMLU-Pro es bajo en términos absolutos (26,98 %) y muy desigual por categoría: ingeniería (8,98 %) y derecho (12,08 %) están muy por debajo de biología (55,37 %).
- La tasa de finalización de la etiqueta think de cierre es del 52,1 %: en casi la mitad de las generaciones el razonamiento no se cierra dentro de los 4096 tokens, lo que indica truncamiento frecuente y respuestas incompletas.
- El consumo medio de 3066,1 tokens por pregunta implica un coste de inferencia elevado para un modelo de 0,8 B y puede provocar latencias altas en producción.
- La evaluación se realizó en una sola ejecución sin reintentos; no hay intervalos de confianza ni repetibilidad documentada.
- El modelo requiere `trust_remote_code=True` y una arquitectura personalizada (`qwen3_5_discoloop`), lo que implica ejecutar código del repositorio y reduce la portabilidad a otros motores de inferencia.
- No se documentan idiomas soportados; no debe asumirse buen rendimiento en castellano.
- No se documentan longitudes de contexto máximas; usarlo con contextos largos sin validación previa es arriesgado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B, también Apache-2.0 según la model card.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente.
- No se han publicado datos sobre sesgos, alucinación, seguridad ni evaluación de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/walter-bd/Qwen3.5-0.8B-DiscoLoop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`)
- Registro de evaluación: `.eval_results/mmlu_pro.yaml` en el repositorio del modelo
- Conjunto de evaluación: `TIGER-Lab/MMLU-Pro` (revisión `b189ec765aa7ed75c8acfea42df31fdae71f97be`)
