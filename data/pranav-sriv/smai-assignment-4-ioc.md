# Pranav-Sriv/smai-assignment-4-ioc

## Resumen

El modelo `smai-assignment-4-ioc` es un clasificador de imágenes de tipo perceptrón multicapa (MLP) entrenado sobre el conjunto de datos CIFAR-10. Lo publica el usuario Pranav-Sriv en Hugging Face como parte de la asignación 4 de la materia SMAI (Statistical Methods and Applications in AI, por sus siglas). No es un modelo de lenguaje ni un transformer: es una red neuronal densa de tres capas con arquitectura `[3072, 64, 10]`, es decir, una capa de entrada de 3072 dimensiones (32×32×3 píxeles aplanados), una capa oculta de 64 neuronas con activación ELU y una capa de salida de 10 logits correspondientes a las diez clases de CIFAR-10.

El modelo se enmarca en un ejercicio académico sobre "IOC" (presumiblemente *Input-Output Convexity* o una variante de redes con restricciones de convexidad, según indica la model card al señalar que "todos los pesos después de la primera capa son no negativos" y que "la convexidad aplica a los logits"). Se entrenó con las 50.000 imágenes originales de entrenamiento de CIFAR-10 y se evaluó con las 10.000 de test, alcanzando una precisión final de test de 0,4285 (42,85 %) en la época 100.

Su relevancia es limitada fuera del ámbito docente: se trata de un artefacto de asignatura con 4 descargas, sin licencia declarada ni idiomas especificados, y con un rendimiento muy por debajo del estado del arte en CIFAR-10 (que supera el 99 % con redes convolucionales). Resulta útil únicamente como referencia reproducible de un experimento concreto de convexidad restringida en un MLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) denso, arquitectura `[3072, 64, 10]` |
| Parametros totales | 3072×64 + 64 + 64×10 + 10 = 197.258 (calculado a partir de la arquitectura) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de imágenes, entrada fija 32×32×3) |
| Tipos de cuantizacion | No disponible (pesos en float64; `weights.npz` en formato NumPy) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (state dict PyTorch), `weights.npz` (NumPy), `preprocessing.npz`, `config.json` |

## Arquitectura y entrenamiento

La arquitectura es una red totalmente conectada de tres capas: entrada de 3072 unidades (imagen CIFAR-10 aplanada en orden HWC), capa oculta de 64 neuronas con activación ELU y capa de salida de 10 logits con activación Identity. Los pesos se almacenan en `float64`. La peculiaridad del modelo, según la model card, es que todos los pesos posteriores a la primera capa son no negativos, lo que confiere convexidad a la función que mapea la salida de la primera capa con los logits (de ahí la denominación IOC, *Input-Output Convexity* o similar).

El entrenamiento usó las 50.000 imágenes originales de CIFAR-10 y evaluó sobre las 10.000 de test. Los hiperparámetros declarados son: semilla 11023, SGD con tasa de aprendizaje 0,05, tamaño de lote 64 y 100 épocas. No se especifica composición del dataset más allá de CIFAR-10 estándar, ni si hubo aumentación de datos, regularización o ajuste fino con RLHF/DPO (no aplica en clasificación de imágenes). La normalización emplea la media y desviación típica de entrenamiento, guardadas en `preprocessing.npz`.

## Capacidades

- Clasificación de imágenes en las 10 clases de CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión.
- Entrada exclusivamente de imágenes de 32×32 píxeles en orden de canales HWC y tipo uint8 (0-255), normalizadas internamente.
- Salida de 10 logits; la clase predicha es el argmax.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- No es un modelo generativo: no produce texto ni imágenes, solo etiquetas.

## Casos de uso

- Docencia y reproducibilidad de experimentos: sirve como referencia exacta de un MLP con restricciones de convexidad entrenado en CIFAR-10, útil para comparar curvas de aprendizaje o estudiar el efecto de la no negatividad de pesos en la precisión final (42,85 %).
- Pruebas de pipelines de clasificación de imágenes de bajo coste: al ser un modelo de 197.258 parámetros en float64 (unos 1,6 MB), puede integrarse en tests unitarios de preprocesado (normalización, orden HWC, reshape a 3072) sin consumir recursos.
- Baseline de comparación en trabajos académicos sobre convexidad en redes: permite contrastar arquitecturas restringidas frente a MLP sin restricción o CNN en CIFAR-10.
- Demostración de inferencia en CPU: el modelo cabe holgadamente en memoria y se ejecuta en CPU con `torch.no_grad()`, por lo que sirve para ejemplos educativos de despliegue mínimo.
- Validación de la lógica de normalización: el par `preprocessing.npz` (media y desviación) puede reutilizarse para verificar que un pipeline de datos reproduce exactamente las predicciones del autor.
- Prototipado de clasificadores de imágenes de muy baja resolución en entornos embebidos o sin GPU, siempre que la precisión del 42,85 % sea aceptable para la tarea.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| CIFAR-10 test accuracy | 0,4285 (42,85 %) | Época 100, conjunto de test oficial de 10.000 imágenes |
| CIFAR-10 train accuracy | No disponible | No se declara en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float64 (197.258 parámetros × 8 bytes ≈ 1,6 MB, más buffers de activación para lotes pequeños). Cabe en cualquier GPU, incluso integradas.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load` y `load_state_dict`), exportación manual a NumPy (`weights.npz`), o conversión a ONNX si se desea. No se proporcionan artefactos para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; por el tamaño, la inferencia en CPU para un lote de 64 imágenes debería completarse en milisegundos, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Precisión CIFAR-10 | Licencia |
|---|---|---|---|---|---|
| `smai-assignment-4-ioc` (este) | MLP `[3072, 64, 10]`, ELU, pesos no negativos tras la primera capa | ~197.258 | Imagen 32×32×3 | 42,85 % | No disponible |
| MLP estándar CIFAR-10 (referencia típica) | MLP 3072-512-10, ReLU | ~1,6 M | Imagen 32×32×3 | ~55 % (valor orientativo habitual, no verificado en esta ficha) | Variable |
| ResNet-18 (CIFAR-10) | CNN residual | ~11,2 M | Imagen 32×32×3 | ~95 % (valor orientativo habitual, no verificado en esta ficha) | MIT / BSD según implementación |

Los valores de los modelos alternativos son orientativos y no proceden de la información proporcionada; se incluyen solo para contextualizar el orden de magnitud. No se dispone de comparativas oficiales publicadas junto al modelo.

## Limitaciones y advertencias

- Rendimiento muy bajo para CIFAR-10: 42,85 % de precisión de test, lejos del estado del arte (>99 % con CNN) y por debajo incluso de un MLP sin restricciones de convexidad.
- Sin licencia declarada: no se especifica permiso de uso comercial, modificación ni redistribución; debe tratarse como no apto para producción hasta aclaración del autor.
- Sin idiomas declarados y sin utilidad fuera de la clasificación de imágenes de 32×32.
- Entrada rígida: solo acepta imágenes CIFAR-10 de 32×32×3 en orden HWC y uint8; cualquier otra resolución o formato requiere preprocesado manual.
- Riesgo de sobreajuste y sesgos del dataset CIFAR-10: las clases son limitadas y el dataset tiene sesgos conocidos de composición y etiquetado; el modelo hereda esos sesgos.
- Sin información sobre calibración de probabilidades: la salida son logits; no se documenta si están calibrados.
- Pesos en float64: mayor coste de memoria y cómputo que float32, aunque irrelevante por el tamaño.
- Naturaleza académica: es un artefacto de asignatura, no un modelo mantenido ni validado para uso real.
- No se documentan limitaciones de contexto ni de idioma porque no aplican, pero tampoco se documenta robustez frente a distribuciones distintas de CIFAR-10.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pranav-Sriv/smai-assignment-4-ioc
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
