# Vaultek/Curymdyk

## Resumen

Curymdyk es un clasificador de imágenes basado en una red neuronal convolucional (CNN) compacta, desarrollado por Vaultek, especializado en el reconocimiento de caracteres cirílicos manuscritos individuales. La entrada es una imagen en escala de grises de 28×28 píxeles y la salida es una distribución de probabilidad sobre 42 clases correspondientes al alfabeto kazajo en cirílico, desde la letra А hasta la Я.

El modelo resuelve un problema acotado pero útil: clasificar una única letra manuscrita, no texto completo. Con aproximadamente 1,2 millones de parámetros, está pensado para prototipos de interfaces de entrada por trazo, proyectos educativos de OCR y tareas de investigación que requieran un componente ligero de clasificación de glifos. Su licencia MIT y su tamaño reducido facilitan la integración en entornos con recursos limitados.

Es relevante ahora porque los modelos multimodales y de OCR generalistas no siempre ofrecen el control ni la ligereza necesarios para tareas de clasificación cerrada con alfabetos específicos. Curymdyk ofrece una alternativa entrenada específicamente sobre corpus cirílicos abiertos, con rendimiento declarado por encima del 98 % en varios conjuntos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (4 capas convolucionales con BatchNorm y activación SiLU, 2 MaxPool, 2 Dropout, Flatten y 2 capas fully connected) |
| Parametros totales | ~1,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imágenes; entrada fija de 28×28 píxeles en escala de grises) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru), bielorruso (be), kazajo (kk) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch (`best.pt`); compatible con safetensors no confirmado |

## Arquitectura y entrenamiento

Curymdyk emplea una arquitectura convolucional sencilla compuesta por cuatro capas convolucionales con normalización por lotes (BatchNorm) y activación SiLU, seguidas de dos operaciones de MaxPool y dos capas de Dropout para regularización. Tras aplanar las características, dos capas fully connected producen los logits sobre las 42 clases del alfabeto kazajo en cirílico. La entrada es una imagen de un canal, 28×28 píxeles, normalizada al intervalo [0, 1].

El entrenamiento se realizó sobre un corpus combinado de tres conjuntos de datos abiertos: Cyrillic-MNIST (`bolattleubayev/cmnist`), CoMNIST (`GregVial/CoMNIST`) y un conjunto de letras manuscritas rusas (`tatianasnwrt/russian-handwritten-letters`). El preprocesamiento de inferencia replica el de entrenamiento e incluye inversión para fondos claros, recorte por caja delimitadora de la tinta, ajuste a 20 píxeles, centrado en 28 y un desenfoque de 0,4. No se especifica en la información disponible si se aplicaron técnicas de RLHF, DPO ni aumento de datos adicional. La mejor época reportada en validación fue la 17.

## Capacidades

- Clasificación de una única letra cirílica manuscrita entre 42 clases del alfabeto kazajo.
- Entrada de imagen en escala de grises de 28×28 píxeles con preprocesamiento integrado.
- Devolución de las tres predicciones más probables con sus probabilidades asociadas.
- Detección de lienzo vacío que devuelve una salida vacía para evitar falsos positivos.
- Uso en modo inferencia con PyTorch (`torch.no_grad`) y compatibilidad potencial con `transformers` mediante `trust_remote_code` una vez adaptado el repositorio.
- Demostración interactiva mediante Gradio con lienzo de dibujo.
- Capacidad de ajuste fino (fine-tuning) sobre dominios específicos.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Prototipos de interfaces de entrada por trazo: integración en un lienzo (Sketchpad) donde el usuario dibuja una letra y el modelo devuelve la clase con mayor probabilidad; su tamaño reducido permite ejecución en tiempo real incluso en CPU.
- Aplicaciones educativas de aprendizaje del alfabeto cirílico: evaluación automática de la caligrafía del alumnado, comparando el trazo dibujado con la letra esperada y ofreciendo retroalimentación inmediata.
- Investigación en OCR de alfabetos cirílicos: como módulo de clasificación de glifos segmentados previamente por un detector, útil en pipelines de reconocimiento de documentos históricos.
- Preprocesamiento en pipelines de digitalización: clasificación rápida de recortes de una sola letra generados automáticamente para filtrar o etiquetar imágenes antes de un modelo mayor.
- Sistemas de verificación de formularios manuscritos: en contextos donde el usuario completa casillas individuales, el modelo puede validar si el carácter dibujado corresponde a la esperada.
- Entornos con recursos limitados o sin GPU: su huella de ~1,2 M de parámetros permite desplegarlo en dispositivos embebidos o navegador (vía exportación a ONNX) para aplicaciones de clasificación aislada.
- Base para fine-tuning específico: punto de partida para adaptar el clasificador a otros alfabetos cirílicos o a un estilo de escritura concreto con un conjunto de datos propio.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Cyrillic-MNIST (validacion, mejor epoca 17) | Accuracy | 0,9863 |
| Cyrillic-MNIST (validacion, mejor epoca 17) | Loss | 0,2244 |
| Cyrillic-MNIST (test) | Accuracy | 0,9851 |
| Cyrillic-MNIST (test) | Macro F1 | 0,9853 |
| Cyrillic-MNIST (test) | Weighted F1 | 0,9851 |
| CoMNIST (evaluacion externa, 8,60 % reservado, seed=42) | Accuracy | 0,9832 |
| CoMNIST (evaluacion externa) | Macro F1 | 0,9832 |
| CoMNIST (evaluacion externa) | Weighted F1 | 0,9832 |
| Russian Handwritten Letters (evaluacion externa, 8,60 % reservado, seed=42) | Accuracy | 0,8866 |
| Russian Handwritten Letters (evaluacion externa) | Macro F1 | 0,8866 |
| Russian Handwritten Letters (evaluacion externa) | Weighted F1 | 0,8864 |

Todos los resultados son declarados por el autor y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (FP32), dado el tamaño de ~1,2 M de parámetros y la entrada de 28×28 píxeles.
- GPU recomendadas: no requiere GPU; funciona en CPU con latencias del orden de milisegundos por imagen. Cualquier GPU consumer (GTX, RTX) o acelerador (Apple Silicon) es más que suficiente.
- Cabe en cualquier GPU consumer y en dispositivos embebidos; también es viable la ejecución en navegador mediante exportación a ONNX o TensorFlow.js.
- Opciones de despliegue: inferencia directa con PyTorch, servicio con Gradio, exportación a ONNX Runtime o TorchScript; compatible con `transformers` mediante `trust_remote_code` tras adaptación del repositorio. No se proporcionan configuraciones para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles de forma explícita; por la naturaleza del modelo se espera una latencia de pocos milisegundos por imagen en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Clases | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Curymdyk | ~1,2 M | CNN | 42 (cirilico kazajo) | MIT | 98,5 % acc. en Cyrillic-MNIST test |
| LeNet-5 clasico | ~60 K | CNN | 10 (digitos) | Variable | Referencia historica en MNIST |
| Modelos CNN de CMNIST | No disponible | CNN | Variable | Variable | No disponible en la informacion proporcionada |
| OCR multimodal generalista | Millones a miles de millones | Transformer | Vocabulario amplio | Diversa | No comparable en tarea de clasificacion de una letra |

No se dispone de datos publicados de referencia en la informacion proporcionada para una comparativa cuantitativa directa con otros clasificadores cirilicos especificos.

## Limitaciones y advertencias

- El modelo clasifica una única letra individual; no es un OCR de palabras, lineas o documentos completos.
- No soporta alfabetos no cirilicos.
- El rendimiento desciende notablemente en el conjunto de letras manuscritas rusas (88,66 % frente al 98,5 % de Cyrillic-MNIST), lo que indica sensibilidad a la distribucion del dominio y al estilo de escritura.
- Riesgo de alucinacion limitado al ambito de clasificacion: puede asignar una clase con alta confianza a entradas que no son letras o que son ambiguas; el manejo de lienzo vacio solo cubre ese caso concreto.
- Sesgos potenciales derivados de los corpus de entrenamiento (Cyrillic-MNIST, CoMNIST y letras rusas manuscritas), cuya composicion demografica y estilistica no se detalla.
- No debe emplearse en decisiones medicas, legales o forenses, ni para identificacion de personas mediante escritura.
- Los resultados de benchmarks son declarados por el autor y no verificados de forma independiente.
- La integracion con `transformers` requiere adaptar el repositorio a formato HF (`config.json`, `auto_map`, clase `PreTrainedModel`), por lo que no está lista para uso inmediato.
- El uso de `torch.load` debe realizarse siempre con `weights_only=True` para mitigar riesgos de ejecucion de codigo arbitrario en checkpoints manipulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vaultek/Curymdyk
- Dataset Cyrillic-MNIST: https://huggingface.co/datasets/bolattleubayev/cmnist
- Dataset CoMNIST: https://huggingface.co/datasets/GregVial/CoMNIST
- Dataset Russian Handwritten Letters: https://huggingface.co/datasets/tatianasnwrt/russian-handwritten-letters
- Documentacion de PyTorch: https://pytorch.org/
- Licencia MIT: https://opensource.org/licenses/MIT
