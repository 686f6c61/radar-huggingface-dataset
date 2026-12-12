# sally77/odir5k-dual-eye-convnext

## Resumen

Dual-Eye ODIR-5K Classifier v2 es un modelo de visión por computador para clasificación multi-etiqueta de enfermedades oculares a partir de fotografías de fondo de ojo. Lo desarrolla Sanchita Sunil (usuario `sally77` en Hugging Face) como modelo de investigación, y clasifica cada paciente en ocho categorías diagnósticas (normal, diabetes, glaucoma, catarata, hipertensión, miopía patológica, AMD y otras) a partir de un par de imágenes, una del ojo izquierdo y otra del derecho.

El modelo se construye sobre una arquitectura ConvNeXt-Small preentrenada y utiliza una estrategia de fusión por concatenación de las representaciones de ambos ojos, lo que le permite explotar la información bilateral del paciente en lugar de clasificar cada ojo de forma independiente. Trabaja a una resolución de entrada de 384×384 píxeles y se distribuye tanto en formato PyTorch (`state_dict`) como en ONNX para inferencia en navegador.

Es relevante porque aborda una tarea clínica concreta (detección de patología ocular múltiple) con un modelo compacto (~0,3 GB de repo) y un pipeline de preprocesado bien definido, además de incluir mapas Grad-CAM por clase y por ojo en la propia salida ONNX. El autor advierte explícitamente de que no es un dispositivo médico ni debe usarse para diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small con fusión por concatenación de dos ramas (ojo izquierdo y derecho) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 2×3×384×384) |
| Tipos de cuantización | no disponible (pesos ONNX almacenados en float16 y convertidos a float32 en ejecución) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`model.pth`) y ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo es un `DualEyeNet` con variante `concat` y backbone `convnext_small` a `img_size=384`. Cada ojo pasa por el backbone ConvNeXt-Small; las representaciones resultantes de ambos ojos se concatenan y se alimentan de una cabeza de clasificación que produce ocho logits (clases `[N, D, G, C, A, H, M, O]`), con umbrales por clase ajustados sobre el split de validación.

El entrenamiento se realiza sobre el dataset ODIR-5K con un split a nivel de paciente 70/15/15. El preprocesado es parte del contrato del modelo: recorte al círculo del fondo de ojo, redimensionado a 384×384, espejado del ojo derecho, round-trip JPEG con calidad 95 (como en entrenamiento) y normalización ImageNet. El test (519 pacientes) se evaluó una sola vez. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica a un modelo de clasificación).

Como innovación destacable, la exportación ONNX incluye no solo las probabilidades (8) sino también los mapas Grad-CAM (8×2×12×12) para cada clase y cada ojo, lo que facilita la interpretabilidad en la demo en navegador. La exportación ONNX se validó sobre 60 pares de validación, con una diferencia máxima de probabilidad de 0,003 frente a PyTorch.

## Capacidades

- Clasificación multi-etiqueta de ocho categorías diagnósticas oculares a partir de un par de imágenes de fondo de ojo.
- Fusión bilateral: usa conjuntamente el ojo izquierdo y el derecho del mismo paciente.
- Salida de probabilidades por clase (8 valores) con umbrales por clase preajustados.
- Generación de mapas Grad-CAM por clase y por ojo (salida `cams` en ONNX) para interpretabilidad.
- Comprobación de entrada fondo/no-fondo incluida en el script de inferencia del repositorio GitHub.
- Inferencia en navegador mediante ONNX Runtime (demo en Hugging Face Spaces).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Triaje asistido en cribado oftalmológico: dado un par de retinografías, el modelo produce probabilidades por patología que un profesional puede usar como señal de priorización, siempre con supervisión humana y sin valor diagnóstico.
- Investigación en detección de miopía patológica: es la clase con mejor rendimiento (F1 0,94), por lo que resulta adecuada para estudios comparativos de cribado de esta patología.
- Detección de catarata en campañas de cribado: con F1 0,83, puede integrarse en pipelines de pre-selección de imágenes para revisión especializada.
- Análisis retrospectivo de cohortes: procesar lotes de retinografías pareadas de estudios existentes para generar etiquetas preliminares y mapas de atención por clase.
- Desarrollo de herramientas de interpretabilidad: los Grad-CAM incluidos en la salida ONNX permiten construir interfaces que muestren qué regiones del fondo de ojo activan cada clase.
- Despliegue en entornos con recursos limitados: el modelo es compacto (repo de 0,3 GB) y exportable a ONNX, lo que permite inferencia en CPU o en navegador sin GPU dedicada.
- Prototipado de sistemas de segunda opinión: combinado con revisión clínica, sirve para evaluar la viabilidad de asistentes de lectura de retinografías en entornos de investigación.

## Benchmarks y rendimiento

Evaluación a nivel de paciente sobre el split de test de ODIR-5K (519 pacientes), evaluado una sola vez:

| Métrica | Valor |
|---|---|
| F1-micro | 0,697 |
| F1-macro | 0,662 |
| mAP | 0,674 |
| macro-AUC | 0,889 |
| ODIR score | 0,825 |

Rendimiento por clase destacado por el autor: mejor en miopía patológica (F1 0,94) y catarata (F1 0,83); peor en retinopatía hipertensiva (F1 0,19) y AMD (F1 0,56). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,3 GB) y un backbone ConvNeXt-Small, la inferencia en float32 cabe holgadamente en GPUs de consumo (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; cualquier GPU con suficiente memoria para ConvNeXt-Small a 384×384 es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores; también en CPU.
- Opciones de despliegue: PyTorch (`model.pth`), ONNX Runtime (`model.onnx`), demo en navegador vía Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de clasificación de fondo de ojo ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación, no es un dispositivo médico y no debe usarse para diagnóstico.
- Las probabilidades no están calibradas.
- Las etiquetas son por paciente, no por ojo.
- Los datos provienen de hospitales chinos y no se han validado externamente; el rendimiento puede no generalizar a otras poblaciones.
- Rendimiento bajo en retinopatía hipertensiva (F1 0,19) y moderado en AMD (F1 0,56).
- El preprocesado es parte del contrato del modelo (recorte al círculo, espejado del ojo derecho, round-trip JPEG q95, normalización ImageNet); usarlo de otra forma degrada los resultados.
- Las imágenes de ODIR-5K no se incluyen en el repositorio.
- Licencia MIT permite uso comercial, pero la advertencia de "no dispositivo médico" limita su uso en producción clínica sin validación adicional.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de falsos positivos/negativos en la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sally77/odir5k-dual-eye-convnext
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/sally77/odir5k-dual-eye-demo
- Repositorio GitHub con detalles y limitaciones: https://github.com/sanchita-suni/PAML---Ocular-Disease-Detection
