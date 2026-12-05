# robust-distillation/robust-distillation-weights

## Resumen

El repositorio `robust-distillation/robust-distillation-weights` no contiene un modelo de lenguaje, sino un conjunto de pesos entrenados para un estudio experimental sobre destilacion de conocimiento (knowledge distillation) y transferencia de robustez. El autor, identificado como `robust-distillation`, publica los checkpoints resultantes del trabajo titulado "Does Robustness Transfer?", en el que un profesor congelado DINOv2 ViT-B/14 con una cabeza lineal se destila en dos estudiantes de CIFAR-100 de aproximadamente 11 millones de parametros: un ResNet-18 para CIFAR y un ViT pequeno.

El objetivo del experimento es medir si la robustez frente a corrupciones (evaluada sobre CIFAR-100-C) se transfiere del profesor al estudiante mediante destilacion, y comparar ese efecto con lineas base entrenadas desde cero. Cada carpeta del repositorio corresponde a una ejecucion de entrenamiento concreta, con su propia configuracion de learning rate, peso de destilacion (alpha), temperatura (T), semilla y numero de epocas, y su README documenta el commit de codigo exacto que la genero.

Es relevante para investigadores que trabajen en robustez, destilacion y vision por computador a pequena escala, ya que ofrece pesos reproducibles y trazables de decenas de configuraciones, incluyendo barridos de temperatura, alpha, semillas y epocas. No es un modelo generativo ni un modelo de lenguaje: es material experimental de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Profesor: DINOv2 ViT-B/14 (congelado) + cabeza lineal. Estudiantes: CIFAR ResNet-18 y ViT pequeno |
| Parametros totales | Estudiantes de aproximadamente 11 M de parametros; profesor DINOv2 ViT-B/14 (tamano no especificado en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (libreria `pytorch`; repo de 1,9 GB) |

## Arquitectura y entrenamiento

El diseno del experimento parte de un profesor DINOv2 ViT-B/14 congelado al que se anade una cabeza lineal, entrenado durante 30 epocas con learning rate 0,001 y alcanzando un 90,19 % de exactitud en test y un 71,16 % medio en CIFAR-100-C. Sobre ese profesor se aplica destilacion hacia dos arquitecturas estudiantes de unos 11 M de parametros: un ResNet-18 adaptado a CIFAR y un ViT pequeno. La perdida de destilacion combina la senal del profesor con la etiqueta real, ponderada por el coeficiente alpha y suavizada por la temperatura T.

Las ejecuciones documentadas incluyen barridos sistematicos: pesos de destilacion (w) de 0,25 a 1,0, fracciones de datos (f), epocas (50, 100, 200, 300), alpha (0,5 y 0,9), temperatura (2,0 y 4,0) y semillas (0, 1, 2). Tambien se publican lineas base entrenadas sin destilacion (`normal`) con los mismos barridos, lo que permite comparar directamente el efecto de la destilacion. Los resultados se evaluan en exactitud de test sobre CIFAR-100 y en la media de CIFAR-100-C, que mide robustez ante corrupciones.

## Capacidades

- Clasificacion de imagenes en 100 clases de CIFAR-100.
- Evaluacion de robustez frente a corrupciones mediante CIFAR-100-C.
- Reproduccion de experimentos de destilacion de conocimiento con configuraciones trazables por commit.
- Servir como linea base para estudiar transferencia de robustez desde un profesor DINOv2.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No es un modelo conversacional ni un modelo de lenguaje.

## Casos de uso

- Investigacion en destilacion de conocimiento: reutilizar los checkpoints para comparar el efecto de alpha, temperatura y epocas sobre la exactitud y la robustez, sin reentrenar desde cero.
- Estudio de transferencia de robustez: analizar si un profesor robusto como DINOv2 transfiere esa propiedad a estudiantes pequenos y en que condiciones.
- Reproducibilidad de articulos: cada carpeta incluye la configuracion exacta y el commit de codigo, lo que permite replicar resultados en revisiones por pares.
- Docencia y formacion: usar los pesos como ejemplo practico de destilacion con profesor congelado y cabeza lineal en un entorno de vision clasica.
- Comparacion de arquitecturas: contrastar ResNet-18 y ViT pequeno bajo el mismo profesor y presupuesto de parametros en CIFAR-100.
- Analisis de sensibilidad a hiperparametros: explotar los barridos de semilla, temperatura y alpha ya publicados para estudiar varianza y estabilidad del entrenamiento.
- Punto de partida para fine-tuning: inicializar estudiantes en tareas de clasificacion de imagenes de baja resolucion y comparar con lineas base desde cero.

## Benchmarks y rendimiento

Resultados publicados en la model card (exactitud de test en CIFAR-100 y media en CIFAR-100-C):

| Ejecucion | Modelo | Modo | Test acc | C-100-C mean |
|---|---|---|---|---|
| `resnet18_distill_w1.0_f1.0_e200_a0.5_T2.0_s0` | ResNet-18 | distill | 81,43 % | 54,38 % |
| `resnet18_distill_w1.0_f1.0_e200_a0.5_T2.0_s1` | ResNet-18 | distill | 81,68 % | 54,82 % |
| `resnet18_distill_w1.0_f1.0_e200_a0.5_T2.0_s2` | ResNet-18 | distill | 81,50 % | 54,48 % |
| `resnet18_distill_w1.0_f1.0_e200_a0.5_T4.0_s0` | ResNet-18 | distill | 80,89 % | 54,01 % |
| `resnet18_distill_w1.0_f1.0_e200_a0.9_T2.0_s0` | ResNet-18 | distill | 79,57 % | 52,11 % |
| `resnet18_normal_w1.0_f1.0_e200_s0` | ResNet-18 | normal | 78,75 % | 51,93 % |
| `resnet18_normal_w4.0_f1.0_e200_s0` | ResNet-18 | normal | 81,43 % | 53,21 % |
| `teacher_normal_w1.0_f1.0_e30_s0` | DINOv2 ViT-B/14 | normal | 90,19 % | 71,16 % |
| `vit_small_distill_w1.0_f1.0_e100_lr0.000125_a0.5_T2.0_s0` | ViT pequeno | distill | 64,72 % | 46,48 % |

La tabla completa de la model card incluye 30 ejecuciones adicionales con distintos valores de w, f, epocas, alpha, temperatura y semilla. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; los estudiantes tienen aproximadamente 11 M de parametros (decenas de MB en FP32), por lo que caben en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para reentrenar el profesor DINOv2 ViT-B/14 se recomienda una GPU de 16 GB o superior (A100, H100, RTX 4090, RTX 3090).
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna (RTX 3060 en adelante) para los estudiantes.
- Opciones de despliegue: PyTorch nativo; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test acc (CIFAR-100) | C-100-C mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ResNet-18 destilado (este repo) | aprox. 11 M | no aplica | 81,68 % | 54,82 % | no disponible | Hugging Face |
| ResNet-18 desde cero (este repo) | aprox. 11 M | no aplica | 78,75 % | 51,93 % | no disponible | Hugging Face |
| DINOv2 ViT-B/14 profesor | no disponible | no aplica | 90,19 % | 71,16 % | no disponible | Hugging Face |
| ViT pequeno destilado (este repo) | aprox. 11 M | no aplica | 64,72 % | 46,48 % | no disponible | Hugging Face |

No se dispone de datos de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes internas del propio repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no hace codigo ni soporta tool calling.
- Entrenado exclusivamente en CIFAR-100 (32x32, 100 clases); no generaliza a otras tareas de vision sin reentrenamiento.
- La licencia no esta declarada en la model card, lo que impide asumir uso comercial sin consultar al autor.
- Los pesos corresponden a ejecuciones experimentales de investigacion, no a un modelo listo para produccion.
- Riesgo de sobreajuste al benchmark CIFAR-100-C: la robustez medida puede no transferir a otras distribuciones de corrupcion.
- La exactitud del ViT pequeno es baja (64,72 % en test), lo que limita su uso practico fuera de la comparacion experimental.
- Los resultados dependen de la semilla y de hiperparametros como alpha y temperatura; la varianza entre semillas es de decimas de punto porcentual.
- No hay informacion sobre sesgos, datos de entrenamiento mas alla de CIFAR-100, ni sobre el proceso de anotacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robust-distillation/robust-distillation-weights
- Model card del autor (referencia de resultados y configuraciones): incluida en el repositorio anterior
- Script de descarga indicado por el autor: `python push_weights.py pull --repo robust-distillation/robust-distillation-weights [--run NAME]` desde el codigo del proyecto
- Paper "Does Robustness Transfer?": no disponible en la informacion proporcionada
- Repositorio de codigo del proyecto: no disponible en la informacion proporcionada
- DINOv2 (profesor): no disponible en la informacion proporcionada
- CIFAR-100 y CIFAR-100-C (datasets): no disponible en la informacion proporcionada
