# tysirai/ResNet34-CIFAR-10

## Resumen

tysirai/ResNet34-CIFAR-10 es un modelo de clasificación de imágenes basado en una red residual ResNet-34 adaptada para entradas de 32 x 32 píxeles, entrenada sobre el conjunto de datos CIFAR-10. Lo publica TysirAI como modelo "hosted" dentro de su plataforma, pero los pesos no son propios: la ficha carga el checkpoint `pytorch_model.bin` del repositorio `edadaltocg/resnet34_cifar10` (commit `6b8a60a0`), entrenado y publicado originalmente por Eduardo Dadalto. La arquitectura procede del artículo de He et al. "Deep Residual Learning for Image Recognition" (CVPR 2016, arXiv:1512.03385).

El modelo resuelve la tarea de clasificación de imágenes en 10 clases (avión, coche, pájaro, gato, ciervo, perro, rana, caballo, barco y camión) sobre imágenes pequeñas de 32 x 32. Su relevancia actual es limitada como modelo de producción: se trata de una referencia histórica y académica de visión por computador, útil como línea base reproducible y como ejemplo del interfaz `tysirai` para modelos alojados con firma de salidas tipadas.

La información disponible no detalla número de parámetros, longitud de contexto (no aplica a un clasificador) ni datos de entrenamiento más allá de CIFAR-10. El repo ocupa 0,0 GB porque los pesos externos no se copian en él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN residual), primera convolución 3 x 3 con stride 1 y sin max pooling, adaptada a 32 x 32 |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin componente de texto) |
| Licencia | MIT para los pesos; Apache-2.0 para el código; datos de entrenamiento sin licencia declarada |
| Formato de pesos | safetensors en el repo de TysirAI; los pesos reales se cargan como `pytorch_model.bin` desde `edadaltocg/resnet34_cifar10` |
| Tarea (pipeline) | image-classification |
| Entrada | imagen RGB redimensionada a 32 (bilineal), recorte central a 32 y normalizada |
| Salidas | `cls:logits` Tensor(B, C), `cls:probs` Tensor(B, C) opcional, `cls:label` Tensor(B) int64 opcional |
| Librería | tysirai (requiere nodo `cls.HubTimmClassifier@1`, disponible tras v0.1.6) |
| Fecha de creacion / actualizacion | 2026-12-26 / 2026-12-29 |
| Descargas / likes | 249 / 0 |

## Arquitectura y entrenamiento

ResNet-34 es una red neuronal convolucional residual de 34 capas con conexiones de atajo (skip connections) que mitigan el problema del gradiente desvaneciente en redes profundas. En esta variante para CIFAR-10 se reduce el coste inicial respecto a la versión para ImageNet: la primera convolución es de 3 x 3 con stride 1 y se elimina el max pooling, de modo que la red procesa directamente las imágenes de 32 x 32. La cabeza de clasificación produce 10 logits correspondientes a las clases de CIFAR-10.

El entrenamiento se realizó sobre el conjunto de datos CIFAR-10 usando el script de entrenamiento del repositorio `detectors` de `edadaltocg`. Un detalle relevante: ese script valida sobre el split de test de CIFAR-10 y conserva los pesos con mejor precisión en test, por lo que el checkpoint publicado fue seleccionado sobre los mismos datos con los que se evalúa. No se indica si se usó regularización adicional (data augmentation, weight decay), si hubo fases de ajuste fino ni el número de épocas. No hay RLHF/DPO ni datos adicionales declarados; el conjunto de entrenamiento es solo `tysirai/CIFAR-10@v1`.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, coche, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Devuelve logits, probabilidades y la etiqueta predicha (índice entero) a partir de un lote de imágenes.
- Acepta lotes (dimensión B) en la entrada `images`.
- Procesa imágenes de 32 x 32 píxeles RGB; el preprocesado (redimensionado bilineal a 32, recorte central y normalización) lo aplica la propia tubería.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro.
- Sin capacidades multilingües ni multimodales más allá de la entrada visual.
- Salida determinista y verificada: la fidelidad del grafo frente a la implementación original es exacta (diferencia 0,0e+00 en logits sobre 8 imágenes sintéticas de 32 x 32).

## Casos de uso

- Línea base académica para experimentos de visión por computador: permite comparar de forma reproducible nuevas arquitecturas o métodos de aumento de datos frente a un ResNet-34 conocido con 0,9540 de exactitud reportada en CIFAR-10.
- Docencia y tutoriales de aprendizaje profundo: el modelo ilustra el uso de `tysirai` con salidas tipadas (`cls:logits`, `cls:probs`, `cls:label`) sobre un caso clásico de clasificación.
- Prototipado rápido de tuberías de clasificación de imágenes pequeñas: en entornos de demostración o validación interna donde el tamaño de entrada es 32 x 32, se puede integrar con una función `model(images=...)` sin infraestructura GPU.
- Pruebas de integración y verificación de modelos externos: el repo comprueba el SHA-256 del `pytorch_model.bin` de `edadaltocg/resnet34_cifar10`, por lo que sirve como ejemplo de patrón de dependencia de pesos externos con verificación de integridad.
- Aplicaciones con restricciones de cómputo y memoria: al ser un modelo de visión compacto y sin dependencias de texto, puede ejecutarse en CPU (la propia ficha muestra una ejecución en CPU) para tareas de filtrado o clasificación de bajo coste.
- Evaluación de sesgo y robustez en conjuntos de imágenes pequeñas: permite medir el comportamiento de una CNN estándar frente a perturbaciones o distribuciones desplazadas en 32 x 32, como paso previo a modelos más grandes.
- Benchmark de tuberías de despliegue `tysirai`: valida la carga desde `hf://tysirai/ResNet34-CIFAR-10@v1` y el manejo de salidas opcionales, útil para comprobar versiones de la librería.

## Benchmarks y rendimiento

| Benchmark | Valor | Conjunto / protocolo | Notas |
|---|---|---|---|
| CIFAR-10 accuracy | 0,9540 | Conjunto de test oficial de CIFAR-10 (10.000 imágenes), protocolo `cls/cifar-10@v1` | Valor tomado de la model card original; es optimista porque el checkpoint se seleccionó sobre el split de test |
| Fidelidad de implementación (logits) | 0,0e+00 de diferencia máxima | 8 imágenes sintéticas de 32 x 32 frente a la implementación original | Tolerancias declaradas: atol 0,001, rtol 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no proceden para un clasificador de imágenes. Tampoco se publican comparativas de precisión con otros modelos en la ficha.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. La ficha muestra una ejecución en CPU con `tysirai 0.1.8`, lo que indica que la inferencia es viable sin GPU.
- Al ser una ResNet-34 para imágenes de 32 x 32, el coste por imagen es reducido; se recomienda comprobar el tamaño real del checkpoint (`pytorch_model.bin` externo) para estimar memoria, dato que no aparece en la ficha.
- GPU recomendadas: no especificadas. No se detalla compatibilidad con A100, H100, RTX 4090 ni otras.
- ¿Cabe en GPU de consumo? Muy probablemente sí por tamaño de modelo pequeño, pero no está documentado en la información disponible; la ejecución de ejemplo se hizo en CPU.
- Opciones de despliegue: la única vía documentada es la librería `tysirai` con la llamada `tysirai.load("hf://tysirai/ResNet34-CIFAR-10@v1")`; requiere la rama `main` de `tysirai` hasta la siguiente release con el nodo `cls.HubTimmClassifier@1`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato de modelo).
- Latencia y throughput: no disponibles. Solo se indica que la ejecución de la muestra (una imagen) se realizó en CPU el 2026-12-29 con `tysirai 0.1.8`, sin cifras de tiempo.
- Dependencias: descarga de pesos externos desde `huggingface.co/edadaltocg/resnet34_cifar10` con verificación SHA-256.

## Comparativa con modelos similares

| Modelo | Arquitectura / tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ResNet34-CIFAR-10 | ResNet-34 para CIFAR-10 (32 x 32), image-classification | no disponible | no aplica | MIT (pesos), Apache-2.0 (código) | Hugging Face + tysirai |
| edadaltocg/resnet34_cifar10 (origen de los pesos) | ResNet-34 para CIFAR-10 | no disponible | no aplica | MIT | Hugging Face |
| ResNet-50 para CIFAR-10 (comparación genérica) | ResNet-50 para CIFAR-10 | no disponible en la información proporcionada | no aplica | no disponible | no disponible |
| ResNet-18 para CIFAR-10 (comparación genérica) | ResNet-18 para CIFAR-10 | no disponible en la información proporcionada | no aplica | no disponible | no disponible |

La comparación con alternativas se limita a señalar que este repositorio reempaqueta los pesos de `edadaltocg/resnet34_cifar10` bajo la interfaz de TysirAI; no se dispone de resultados comparativos de precisión entre distintas variantes de ResNet sobre CIFAR-10 en la información proporcionada.

## Limitaciones y advertencias

- La precisión de 0,9540 en CIFAR-10 es optimista: el script de entrenamiento original evalúa sobre el split de test y selecciona el mejor checkpoint en ese mismo split, por lo que la métrica publicada no es una estimación insesgada generalización.
- No es un modelo de texto: no hay capacidad de razonamiento, generación, tool calling ni multilingüismo. Usarlo fuera de clasificación de imágenes de 32 x 32 no es válido.
- Las imágenes deben preprocesarse exactamente como en la configuración original (redimensionado bilineal a 32, recorte central a 32 y normalización); alterar esta tubería degrada las predicciones.
- Rendimiento no evaluado fuera de la distribución de CIFAR-10: se desconoce su comportamiento con imágenes grandes, dominios distintos o clases fuera de las 10 etiquetas.
- Riesgo de alucinación no aplica, pero sí de sesgos aprendidos en CIFAR-10: el conjunto es de 10 clases fijas y refleja los sesgos de su recolección; no se documentan evaluaciones de robustez o sesgo.
- Restricciones de licencia: los pesos son MIT y el código de TysirAI Apache-2.0, pero los datos de entrenamiento no tienen licencia declarada ("training_data: none stated"), lo que puede ser un riesgo en usos comerciales o regulatorios.
- Dependencia de un recurso externo: los pesos no están copiados en el repositorio de TysirAI, sino que se descargan y verifican por SHA-256 desde `edadaltocg/resnet34_cifar10` en el commit `6b8a60a0`. Si ese repositorio o commit cambian o desaparecen, el modelo deja de cargar.
- Requiere versión de `tysirai` posterior a v0.1.6 (o la rama `main`) para disponer del nodo `cls.HubTimmClassifier@1`; en versiones anteriores la carga falla.
- El repositorio ocupa 0,0 GB: no contiene pesos propios, solo la configuración y el grafo de inferencia.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/tysirai/ResNet34-CIFAR-10
- Hugging Face (pesos originales): https://huggingface.co/edadaltocg/resnet34_cifar10
- Commit de los pesos originales: https://huggingface.co/edadaltocg/resnet34_cifar10/resolve/6b8a60a0df57a4a83b39d101787d63ab544f8680/pytorch_model.bin
- Artículo (paper): He et al., Deep Residual Learning for Image Recognition, CVPR 2016, https://arxiv.org/abs/1512.03385
- Código original: https://github.com/edadaltocg/detectors
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/cifar/cat.jpg
- Fuente y licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
