# zaindanaharper/qwen3.5-2b-mmbu-track3

## Resumen

`zaindanaharper/qwen3.5-2b-mmbu-track3` es un checkpoint de investigación de tipo vision-language (image-text-to-text) derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino con LoRA. Lo publica Zain Dana Harper como envío congelado en `bfloat16` para la Massive Multimodal Biomedical Understanding (MMBU) Challenge, Track 3 (Domain Adaptation and Efficient Inference). El modelo responde preguntas visuales abiertas sobre imágenes biomédicas en el formato JSON del reto (Pass 1) y predice de forma independiente campos de metadatos de imagen biomédica (Pass 2).

El checkpoint tiene 2.213.241.664 parámetros en 617 tensores `bfloat16` y se distribuye en un repositorio de 4,4 GB. La adaptación se realizó con el codificador visual congelado y pesos LoRA de rango 16 fusionados en el merger multimodal y en el modelo de lenguaje, entrenados sobre 66 fuentes públicas de imagen biomédica más VQA-RAD. El autor declara un cortafuegos de contaminación de 0 coincidencias frente al conjunto público de desarrollo de MMBU.

Su relevancia ahora es acotada: es un artefacto de benchmark, no un modelo clínico. La propia model card advierte explícitamente que no debe usarse para leer, triage, diagnosticar ni interpretar imágenes médicas en atención al paciente. Las puntuaciones agregadas del conjunto de desarrollo se retienen hasta el cierre de envíos (31 de diciembre de 2026) por la regla 14 del reto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language derivada de Qwen3.5 (transformers, `qwen3_5`), codificador visual congelado y merger multimodal con LoRA rango 16 fusionado |
| Parametros totales | 2.213.241.664 (617 tensores `bfloat16`, 0 tensores de multi-token prediction) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en `bfloat16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | cc-by-sa-4.0 (base bajo Apache-2.0, `LICENSE` incluido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un checkpoint end-to-end de visión y lenguaje construido sobre `Qwen/Qwen3.5-2B` (licencia Apache 2.0). La adaptación mantiene congelados los bloques del codificador visual y fusiona pesos LoRA de rango 16 en el merger multimodal y en el modelo de lenguaje. No requiere código personalizado: la carga se hace con `trust_remote_code=False` mediante `AutoModelForImageTextToText` y `AutoProcessor`. El repositorio incluye los ficheros de arnés de evaluación `mmbu_eval.yaml` y `MMBU_EVAL.md` en la raíz.

El entrenamiento se realizó sobre 66 fuentes públicas curadas de imagen biomédica más VQA-RAD (VQA de radiología clínica con licencia CC0). El autor documenta un cortafuegos de contaminación con 0 coincidencias frente a `mmbu/mmbu-public`, aplicado con filtrado por SHA-256 exacto y dHash perceptual de 64 bits (Hamming > 10) sobre las 3.103 imágenes públicas de desarrollo. No se usaron filas de `REAL_COLON` (CC BY-NC-SA 4.0). Cuatro fuentes públicas (IXI y tres tareas de Medical Segmentation Decathlon) tienen términos CC BY-SA, lo que motiva que los pesos adaptados se publiquen como `cc-by-sa-4.0` junto a la licencia Apache-2.0 del modelo base. No se documenta en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas visuales biomédicas abiertas en el formato JSON del reto MMBU (Pass 1).
- Predicción independiente de campos de metadatos de imagen biomédica (Pass 2).
- Procesamiento de entrada multimodal imagen + texto mediante plantilla de chat (`apply_chat_template`).
- Modo de razonamiento desactivable en la generación (`enable_thinking=False` en la plantilla de chat).
- Conversación de un solo turno en el ejemplo de uso documentado; el pipeline declarado es `image-text-to-text`.
- Soporte exclusivo de inglés.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning en la información disponible.

## Casos de uso

- Evaluación de investigación en el reto MMBU Track 3: el modelo está pensado para ejecutarse contra el arnés incluido (`mmbu_eval.yaml`, `MMBU_EVAL.md`) y producir las respuestas JSON de Pass 1 y Pass 2 en el formato exigido por el benchmark.
- Extracción de metadatos de imagen biomédica en pipelines de curación de datasets: Pass 2 predice campos de metadatos de forma independiente, útil para etiquetar o verificar lotes de imágenes en un corpus de investigación.
- Punto de partida para ajuste fino en dominios biomédicos concretos: al ser un LoRA fusionado sobre Qwen3.5-2B con codificador visual congelado, sirve como base de bajo coste para adaptaciones posteriores en radiología o patología.
- Prototipado de VQA sobre radiología con VQA-RAD: el modelo se entrenó con VQA-RAD (CC0), por lo que es adecuado para experimentos reproducibles sobre ese conjunto en entornos de investigación.
- Estudio de eficiencia de inferencia: el Track 3 se centra en adaptación de dominio e inferencia eficiente, y el checkpoint de 2,2 mil millones de parámetros en `bfloat16` permite medir latencia y consumo en GPU de gama media.
- Comparación de estrategias de adaptación: al documentar el autor el congelado del codificador visual y el rango 16 del LoRA, el checkpoint sirve como referencia para reproducir o contrastar configuraciones alternativas de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor retiene expresamente las puntuaciones agregadas del conjunto de desarrollo hasta el cierre de envíos del reto (31 de diciembre de 2026), en cumplimiento de la regla 14 (Anti-Collusion) de MMBU.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: alrededor de 4,5 GB solo para pesos (2,21 mil millones de parámetros a 2 bytes), más la memoria del codificador visual, el procesador de imagen y la caché KV; en la práctica, un presupuesto de 8 a 12 GB cubre la inferencia con imágenes de resolución moderada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para `bfloat16`; A100, H100 o L40S para evaluación por lotes del conjunto de desarrollo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores). En tarjetas de 6 GB haría falta cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (`dtype=torch.bfloat16`, `device_map="cuda"`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zaindanaharper/qwen3.5-2b-mmbu-track3` | 2,21 mil millones | no disponible | VQA biomédico (MMBU Track 3) | cc-by-sa-4.0 | Hugging Face, safetensors, `transformers` |
| `Qwen/Qwen3.5-2B` (modelo base) | 2,21 mil millones (checkpoint base) | no disponible | Vision-language general | Apache-2.0 | Hugging Face |
| Otros modelos biomédicos de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada con datos es frente al modelo base `Qwen/Qwen3.5-2B`: mismo recuento de parámetros (2.213.241.664), misma arquitectura y misma librería de carga, con la diferencia de que el checkpoint aquí descrito incorpora LoRA fusionado sobre el merger multimodal y el modelo de lenguaje, codificador visual congelado y licencia resultante `cc-by-sa-4.0` en lugar de Apache-2.0. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- Uso clínico prohibido: la model card indica explícitamente que no se use para leer, triage, diagnosticar ni interpretar imágenes médicas en atención al paciente.
- Artefacto de investigación: es un envío de benchmark congelado, sin validación clínica ni regulatoria documentada.
- Riesgo de alucinación: no se han publicado métricas de fiabilidad ni de calibración; en VQA abierto sobre imágenes médicas el riesgo de respuestas plausibles pero incorrectas es relevante y no está cuantificado aquí.
- Sesgos: no se documenta análisis de sesgos por modalidad, equipo, población o procedencia de las 66 fuentes de entrenamiento.
- Idioma: solo inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: la longitud de contexto no está disponible en la información proporcionada, lo que impide planificar cargas de prompts largos o múltiples imágenes por petición.
- Restricciones de licencia: los pesos adaptados se publican bajo `cc-by-sa-4.0` por la presencia de cuatro fuentes CC BY-SA (IXI y tres tareas de Medical Segmentation Decathlon); esto impone atribución y compartir igual para obras derivadas, aunque el modelo base sea Apache-2.0.
- Datos retenidos: las puntuaciones del conjunto de desarrollo no se publican hasta después del 31 de diciembre de 2026 por la regla 14 del reto, por lo que no es posible evaluar su rendimiento real antes de esa fecha.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni AWQ/GPTQ en el repositorio, lo que limita el despliegue en hardware muy ajustado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni de incidencias conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaindanaharper/qwen3.5-2b-mmbu-track3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de desarrollo del reto citado en la model card: `mmbu/mmbu-public` (no se proporciona URL directa en la información disponible)
- Ficheros de evaluación incluidos en el repositorio: `mmbu_eval.yaml` y `MMBU_EVAL.md` en la raíz del repositorio de Hugging Face
