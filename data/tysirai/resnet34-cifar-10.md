# tysirai/ResNet34-CIFAR-10

## Resumen

`tysirai/ResNet34-CIFAR-10` es un clasificador de imagenes de 10 clases basado en ResNet-34, publicado por el usuario tysirai como modelo alojado (kind hosted) dentro del ecosistema TysirAI. No es un entrenamiento nuevo: empaqueta los pesos de `edadaltocg/resnet34_cifar10` (entrenados por Eduardo Dadalto) para su ejecucion mediante la libreria `tysirai`, con carga verificada por SHA-256 en el commit `6b8a60a0`.

La arquitectura es la ResNet-34 original (He et al., CVPR 2016, arXiv:1512.03385) adaptada a imagenes de 32 x 32: primera convolucion 3x3 con stride 1 y sin max pooling, seguida de 34 capas residuales y una cabeza de clasificacion de 10 clases. Resuelve clasificacion multiclase sobre el conjunto CIFAR-10 (avion, automovil, ave, gato, ciervo, perro, rana, caballo, barco y camion).

Su relevancia es acotada y de caracter practico: sirve como referencia reproducible de un ResNet-34 pequeno para CIFAR-10 con interfaz declarada (entrada `images`, salidas `cls:logits`, `cls:probs` y `cls:label`) y fidelidad numerica verificada frente al codigo original. No es un modelo generativo ni multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN residual), primera convolucion 3x3 stride 1 sin max pooling |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen) |
| Tipos de cuantizacion | no disponible; pesos en punto flotante (pytorch_model.bin) |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | pesos: MIT; codigo: Apache-2.0; datos de entrenamiento: no especificada |
| Formato de pesos | safetensors en el repositorio; los pesos reales se cargan externamente desde `edadaltocg/resnet34_cifar10` en `pytorch_model.bin` |

## Arquitectura y entrenamiento

ResNet-34 es una red convolucional residual de 34 capas con conexiones de identidad por bloques, disenada originalmente en el paper *Deep Residual Learning for Image Recognition* (He et al., CVPR 2016). En esta adaptacion para CIFAR-10 se reduce la agresividad del stem: convolucion inicial 3x3 con stride 1 y ausencia de max pooling, de modo que la red mantiene resolucion espacial suficiente para entradas de 32 x 32 píxeles.

El entrenamiento fue realizado por Eduardo Dadalto con el codigo del repositorio `edadaltocg/detectors` sobre el conjunto CIFAR-10 (60.000 imagenes de 32 x 32, 10 clases), usando `tysirai/CIFAR-10@v1` como fuente de train y validacion. El script de entrenamiento original valida sobre el split de test de CIFAR-10 y conserva los pesos con mejor exactitud en el, un detalle importante que sesga al alza la metrica reportada. No consta uso de RLHF ni de tecnicas de alineacion, algo esperable en un clasificador discriminativo.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, ave, gato, ciervo, perro, rana, caballo, barco, camion).
- Entrada de imagenes de 32 x 32 píxeles, redimensionadas con interpolacion bilineal y normalizadas segun el `config.json` del repositorio original.
- Salidas por lote: logits (`cls:logits`), probabilidades opcionales (`cls:probs`) e indice de etiqueta opcional (`cls:label`).
- Inferencia en lote (`Tensor(B, C)`) sobre GPU o CPU mediante la libreria `tysirai`.
- Verificacion de integridad de los pesos externos mediante SHA-256 y commit fijado.
- No soporta tool calling, agentes, generacion de texto, vision por lenguaje natural ni capacidades multilingues.

## Casos de uso

- Clasificacion rapida de miniaturas 32 x 32 en pipelines de datos: el modelo acepta lotes y devuelve logits y probabilidades, util para etiquetar automaticamente imagenes de baja resolucion en conjuntos de investigacion.
- Validacion de infraestructura de despliegue: al tener interfaz declarada y fidelidad numerica verificada (0.0e+00 en logits sobre 8 imagenes sinteticas), sirve como test de humo para comprobar que un entorno `tysirai` carga y ejecuta correctamente.
- Referencia academica reproducida: util en cursos y articulos que necesitan una linea base ResNet-34 sobre CIFAR-10 con pesos publicos y trazables a un commit concreto.
- Prototipado de clasificadores en aplicaciones de camara de baja resolucion o sensores IoT, donde 32 x 32 píxeles es suficiente y el coste computacional debe ser minimo.
- Deteccion previa de contenido en conjuntos propios: usar las probabilidades por clase como señal auxiliar para filtrar imagenes antes de un modelo mayor.
- Benchmark de latencia y comparacion con otras CNN pequenas en entornos de produccion, dado que la licencia MIT permite uso comercial sin restricciones del autor original.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Nota |
|---|---|---|---|
| CIFAR-10 test (10.000 imagenes, protocolo cls/cifar-10@v1) | Accuracy | 0.9540 | Valor de la model card original; seleccion de checkpoint sobre el propio test, por lo que es optimista |
| Fidelidad numerica vs. red del codigo original (8 imagenes sinteticas 32x32) | Diferencia maxima de logits | 0.0e+00 | Tolerancias declaradas: atol 0.001, rtol 0 |
| MMLU, HumanEval, GSM8K | no aplica | no disponible | Modelo de clasificacion de imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por la arquitectura (ResNet-34 con entradas de 32 x 32), el consumo es de unos pocos cientos de MB en punto flotante de 32 bits, aunque no consta medicion oficial.
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluidas tarjetas consumer de gama baja; el modelo es apto para RTX 3060, RTX 4090, A100, H100 y similares, sin requisitos minimos documentados.
- Cabe en GPU consumer: si, en practicamente cualquier GPU actual y tambien en CPU por su reducido coste.
- Opciones de despliegue: la via documentada es la libreria `tysirai`, cargando `hf://tysirai/ResNet34-CIFAR-10@v1`. El nodo `cls.HubTimmClassifier@1` solo esta disponible en la rama principal de TysirAI a partir de la version v0.1.6. No consta conversion a GGUF, ONNX ni despliegue via vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ResNet34-CIFAR-10 (este) | no disponible (ResNet-34) | 32x32 | Clasificacion CIFAR-10 | MIT (pesos) / Apache-2.0 (codigo) | Hugging Face, via TysirAI |
| edadaltocg/resnet34_cifar10 | no disponible | 32x32 | Clasificacion CIFAR-10 | MIT | Hugging Face (origen de los pesos) |
| Otras CNN para CIFAR-10 | no disponible | 32x32 | Clasificacion CIFAR-10 | no disponible | no disponible |

## Limitaciones y advertencias

- La exactitud reportada (0.9540) es optimista: el checkpoint se selecciono validando sobre el split de test de CIFAR-10, por lo que la metrica esta sesgada al alza respecto a una evaluacion limpia.
- El modelo solo clasifica imagenes de 32 x 32 píxeles en las 10 clases de CIFAR-10; no generaliza a otras resoluciones, dominios ni etiquetas sin reentrenamiento.
- Sesgos conocidos: no consta analisis de sesgo en la informacion proporcionada; CIFAR-10 es un conjunto de baja resolucion con clases cerradas y estereotipadas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de asignar una de las 10 clases con alta confianza a imagenes fuera de dominio.
- Los pesos no se alojan en este repositorio: la carga depende de `edadaltocg/resnet34_cifar10` en el commit `6b8a60a0`; si el repositorio externo se modifica o desaparece, el modelo no puede cargarse.
- Requiere la rama principal de TysirAI hasta que se publique la version posterior a v0.1.6, lo que complica la reproducibilidad en entornos fijados a una release.
- Restriccion de licencia: los pesos son MIT y el codigo Apache-2.0, por lo que el uso comercial esta permitido con atribucion; los datos de entrenamiento no tienen licencia declarada en la informacion proporcionada.
- Solo se han publicado avisos de fidelidad numerica frente a la implementacion original; aun asi, el momento de ejecucion real no se ha reportado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/ResNet34-CIFAR-10
- Repositorio de los pesos originales: https://huggingface.co/edadaltocg/resnet34_cifar10
- Codigo original: https://github.com/edadaltocg/detectors
- Paper de referencia: https://arxiv.org/abs/1512.03385
- Pesos externos (archivo directo): https://huggingface.co/edadaltocg/resnet34_cifar10/resolve/6b8a60a0df57a4a83b39d101787d63ab544f8680/pytorch_model.bin
