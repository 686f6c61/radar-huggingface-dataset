# wjiaxin853-ctrl/PaddleOCR-VL-selected-real-v1

## Resumen
`PaddleOCR-VL-selected-real-v1` es un adaptador LoRA experimental sobre el modelo base `PaddlePaddle/PaddleOCR-VL` (0,9B), orientado a la generación de descripciones de imágenes en chino e inglés. Está publicado por el usuario `wjiaxin853-ctrl` y etiquetado como `image-captioning` dentro de la librería `peft`. No es un modelo completo, sino un delta de pesos que se carga encima del modelo base oficial.

El adaptador corresponde al proyecto `selected-real` y se ha entrenado durante 520 pasos partiendo de un adaptador entrenado previamente con imágenes sintéticas, con rango LoRA 8 y alpha 16. El objetivo declarado es añadir capacidades descriptivas en idioma dual sin modificar la funcionalidad OCR que conserva el modelo base.

El modelo es relevante únicamente como experimento reproducible: su autor lo publica junto a un conjunto reducido de 13 imágenes de desarrollo y 5 imágenes de retención, y las limitaciones observadas son significativas. No dispone de descargas ni valoraciones al día de su publicación, y la propia tarjeta no respalda conclusiones sobre reconocimiento general de imágenes ni verificación de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre PaddleOCR-VL, modelo base de visión y lenguaje de 0,9B; arquitectura interna del base no disponible en la información proporcionada |
| Parametros totales | 0,9B en el modelo base; parámetros propios del adaptador no disponibles |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors del adaptador) |
| Idiomas soportados | Inglés (en) y chino mandarín (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA con librería peft) |

## Arquitectura y entrenamiento
El modelo no es una arquitectura propia: es un adaptador LoRA que se monta sobre `PaddlePaddle/PaddleOCR-VL`, un modelo de visión y lenguaje de 900 millones de parámetros desarrollado por PaddlePaddle para tareas OCR. La ficha del adaptador no detalla la arquitectura interna del modelo base (bloques de visión, atención del decodificador, etc.), por lo que se indica como no disponible.

El entrenamiento consistió en 520 pasos de ajuste LoRA con rango 8 y alpha 16, partiendo de un adaptador inicial entrenado sobre imágenes sintéticas y continuando con fotografías reales del proyecto `selected-real`. La tarjeta cita dependencias exactas: PyTorch 2.11.0, torchvision 0.26.0, Transformers 5.17.0, PEFT 0.21.1, Accelerate 1.13.0, safetensors 0.8.0 y Pillow 11.3.0. No se indica el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF/DPO ni procesos de alineación.

El uso previsto es mediante enrutado de tareas por prefijo de instrucción: `Describe:` para descripción en inglés, `Describe: 中文` para chino y `OCR:` para invocar la capacidad OCR del base con el adaptador desactivado (`model.disable_adapter()`). La revisión del modelo base debe ser la `967022274027de13da6925a6ea615ac60c298aa8`, cuya SHA-256 coincide con el archivo de entrenamiento.

## Capacidades
- Generación de descripciones de imágenes bilingües (inglés y chino) mediante instrucciones con prefijo `Describe:` y `Describe: 中文`.
- Conservación de la funcionalidad OCR original del modelo base: con el adaptador desactivado, las salidas OCR coinciden carácter por carácter con las del base en las 13 imágenes de desarrollo y las 5 de retención.
- Enrutado por instrucción: el prefijo de la petición determina si se ejecuta descripción o OCR.
- Soporte multilingüe limitado a inglés y chino.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general fuera de descripción y OCR, ni modo de razonamiento extendido.

## Casos de uso
- Experimentación académica sobre adaptadores LoRA en modelos de visión y lenguaje: el repositorio permite reproducir el ajuste con rangos conocidos (r=8, alpha=16) y comprobar la degradación en dominios reales frente a sintéticos.
- Descripción de escenas controladas en inglés o chino: útil para generar pies de foto en conjuntos pequeños con categorías acotadas (por ejemplo, imágenes de casas, acciones con cartas), siempre que se valide el sesgo detectado en colores y acciones.
- Auditoría de conservación del comportamiento OCR: comparar salidas del base frente al modelo con adaptador activo y desactivado para verificar que una nueva capacidad LoRA no degrada una capacidad previa.
- Prototipos de enrutado por instrucción: implementar un router que decida entre OCR y descripción según el prefijo del prompt, útil en pipelines de extracción documental donde se necesita además una descripción breve.
- Base de pruebas negativas para detección de alucinaciones: el control negativo de cartas sobre mesa fue mal clasificado, lo que sirve como caso de referencia para sistemas que deban detectar falsos positivos en descripción.
- Investigación sobre calidad de adaptadores entrenados en pocos pasos: 520 pasos con rango 8 sobre 13 imágenes de desarrollo documentadas externamente permiten estudiar cuánta capacidad añade un ajuste pequeño sin sobreajuste evidente.

## Benchmarks y rendimiento
No hay benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas tipo BLEU/CIDEr) en la información proporcionada. La evaluación publicada es cualitativa y sobre conjuntos muy pequeños:

| Prueba | Resultado en inglés | Resultado en chino |
|---|---|---|
| Conjunto de desarrollo (13 imágenes): color de casa | 5/6 aciertos | 5/6 aciertos |
| Conjunto de desarrollo (13 imágenes): acción de sostener objeto | 7/7 aciertos | 7/7 aciertos |
| Conjunto de desarrollo: precisión de descripción general | No disponible (se mencionan 4 imágenes con error añadido en color de mano) | No disponible |
| Retención (5 imágenes): casa roja | Correcto | Correcto |
| Retención: 3 imágenes de personas | 1 de 3 menciona la acción y añade color incorrecto | 3 de 3 mencionan cartas pero omiten el contexto de actuación |
| Control negativo: cartas en mesa | Error de clasificación | Error de clasificación |
| Consistencia OCR con adaptador desactivado | 13/13 y 5/5 idénticos al base | 13/13 y 5/5 idénticos al base |

El propio autor advierte que muestras tan reducidas no permiten concluir capacidades generales de descripción ni reconocimiento fiable de acciones o documentos reales. Tampoco se ha medido la precisión de reconocimiento OCR en esta comparación, solo la coincidencia con el modelo base.

## Requisitos de hardware
- VRAM estimada: el modelo base tiene 0,9B de parámetros; en fp16 ocupa aproximadamente 1,8 GB de pesos, y añadir el adaptador LoRA ocupa unos pocos megabytes (rango 8). Los requisitos de activaciones para procesar imágenes no están detallados.
- GPUs recomendadas: no disponible información oficial; por tamaño del base, cabría previsiblemente en cualquier GPU con 8 GB o más (RTX 3060/4060, RTX 4070, RTX 4090) y en GPUs de datacenter (A10G, L4, A100, H100).
- Compatibilidad con GPU de consumo: probable por debajo del GB de pesos en cuantización int8 o int4; la tarjeta no documenta cuantización del adaptador.
- Opciones de despliegue: Transformers 5.17.0 con PEFT 0.21.1 es la vía documentada. La tarjeta indica explícitamente que la inferencia de imágenes con Ollama no está verificada. vLLM, TGI, llama.cpp y otros runtimes no están probados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidad principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-selected-real-v1 | LoRA sobre base 0,9B | No disponible | Descripción bilingüe + OCR (vía base) | Apache-2.0 | Hugging Face, PEFT |
| PaddleOcean-VL | 0,9B | No disponible en esta ficha | OCR y visión-lenguaje | Apache-2.0 | Hugging Face (base oficial) |
| Qwen2-VL-2B | 2B | 32K tokens (según documentación pública de Qwen) | Visión-lenguaje generalista | Apache-2.0 | Hugging Face |
| Multiple-OCRs / Loreto-OCR | No disponible | No disponible | OCR especializado | Apache-2.0 (según repositorio) | No disponible |

La comparativa es limitada porque el adaptador hereda todas las prestaciones del base y no publica datos de la modelo ficha además de los experimentos propios. No se dispone de cifras comparativas internas con otros modelos de visión-lenguaje.

## Limitaciones y advertencias
- Conjunto de evaluación muy pequeño (13 imágenes de desarrollo y 5 de retención): no permite conclusiones sobre descripción general, detección de acciones ni lectura de documentos.
- Alucinación observada: en 4 imágenes de desarrollo el inglés añadió un color de mano incorrecto; en retención, una imagen de persona mencionó la acción con color erróneo y las otras dos no la mencionaron.
- Pérdida de contexto en chino: las tres imágenes de personas mencionaron cartas pero omitieron el contexto de actuación.
- Falso positivo en control negativo: el modelo clasificó erróneamente las cartas sobre la mesa en ambos idiomas.
- Escenas complejas no resueltas: objetos pequeños, fondos cargados y escenas con varias personas u objetos muestran descripciones poco fiables.
- No se ha medido la precisión real del OCR del adaptador; solo se comprueba que con el adaptador desactivado coincide con el base.
- Restricción de licencia: Apache-2.0 permite uso comercial y deriva, pero el uso del modelo base también está sujeto a los términos de PaddleOCR-VL.
- Riesgo de reproducción nula: el repositorio tiene 0 descargas y 0 valoraciones; no hay garantía de revisión por terceros ni de mantenimiento.
- Es necesario fijar la revisión exacta del base (`967022274027de13da6925a6ea615ac60c298aa8`) para reproducir el comportamiento documentado; otras revisiones pueden cambiar los resultados.
- Dependencias muy específicas (Transformers 5.17.0, PEFT 0.21.1, PyTorch 2.11.0) que pueden no estar estables o disponibles en pipelines de producción actuales.
- La tarjeta no documenta el contexto máximo, la cuantización del adaptador, ni una API estable para servir el modelo.

## Enlaces
- Hugging Face: https://huggingface.co/wjiaxin853-ctrl/PaddleOCR-VL-selected-real-v1
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL
- Revisión exacta del base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL/tree/967022274027de13da6925a6ea615ac60c298aa8
