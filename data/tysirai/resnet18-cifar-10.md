# tysirai/ResNet18-CIFAR-10

## Resumen

tysirai/ResNet18-CIFAR-10 v1 es un modelo de clasificacion de imagenes publicado por TysirAI en formato "hosted" dentro de su libreria propietaria. Se trata de una implementacion de ResNet-18 adaptada a imagenes de 32 x 32 pixeles y entrenada sobre el dataset CIFAR-10 (10 clases), reproducible mediante la llamada `tysirai.load("hf://tysirai/ResNet18-CIFAR-10@v1")`. Los pesos no residen en este repositorio: el grafo descarga `pytorch_model.bin` del repositorio `edadaltocg/resnet18_cifar10` en un commit fijado y verifica su SHA-256.

La relevancia del modelo es acotada: no es un modelo fundacional ni multimodal, sino un clasificador convolucional pequeno (ResNet-18 clasico, del orden de 11 millones de parametros) pensado para la tarea concreta de clasificar imagenes de 32 x 32 en las 10 categorias de CIFAR-10. Su interes practico reside en servir como ejemplo de empaquetado reproducible en TysirAI, con interfaz tipada (entrada `images`, salidas `cls:logits`, `cls:probs` y `cls:label`) y verificacion de fidelidad numerica frente al codigo original.

El modelo reporta una precision de 0,9498 en el conjunto de test de CIFAR-10 (10.000 imagenes), si bien el propio autor advierte que esa cifra es optimista porque el checkpoint se selecciono validando sobre el split de test. El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales; primera convolucion 3 x 3, stride 1, sin max pooling, adaptada a 32 x 32) |
| Parametros totales | no disponible (ResNet-18 estandar: del orden de 11 millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 32 x 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento: no especificada |
| Formato de pesos | safetensors en el repo (0.0 GB); los pesos reales se cargan externamente desde `pytorch_model.bin` de `edadaltocg/resnet18_cifar10` |

## Arquitectura y entrenamiento

Se trata de una ResNet-18 clasica (He et al., CVPR 2016, arXiv:1512.03385) modificada para imagenes de baja resolucion: la primera convolucion es de 3 x 3 con stride 1 y no hay capa de max pooling, de modo que la red preserva la resolucion de 32 x 32 durante las primeras etapas. El preprocesado descrito en el `config.json` del repositorio original consiste en redimensionar a 32 con interpolacion bilineal, recorte central a 32 y normalizacion.

El entrenamiento se realizo sobre CIFAR-10 (train y validacion referenciados como `tysirai/CIFAR-10@v1`) por Eduardo Dadalto (usuario `edadaltocg`). No se indica el numero de tokens ni de pasos, ni si hubo tecnicas de aumento de datos o regularizacion adicionales. Un detalle metodologico relevante: el script de entrenamiento del autor original valida sobre el split de test de CIFAR-10 y guarda los pesos con mejor precision en ese split, por lo que la metrica reportada esta sesgada al alza. La fidelidad numerica se verifico sobre 8 imagenes sinteticas de 32 x 32, con una diferencia maxima en logits de 0,0e+00 y tolerancias de 0,001 en `atol` para logits y probabilidades.

## Capacidades

- Clasificacion de imagenes de 32 x 32 pixeles en las 10 clases de CIFAR-10 (avion, automovil, ave, gato, ciervo, perro, rana, caballo, barco, camion).
- Salida de logits (`cls:logits`, tensor B x C), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`, int64).
- Procesamiento por lotes (eje B en las salidas).
- Interfaz programatica mediante la libreria `tysirai` y carga remota verificada por SHA-256.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Prototipado de pipelines de clasificacion de imagenes de baja resolucion: sirve como baseline rapido para comparar experimentos propios sobre CIFAR-10 sin reentrenar desde cero.
- Docencia y formacion en aprendizaje profundo: ejemplo minimo y reproducible de una CNN residual con interfaz tipada, util para explicar conexiones residuales y preprocesado de imagenes.
- Verificacion de fidelidad de infraestructura de inferencia: al incluir tolerancias numericas y hash de pesos, permite comprobar que un runtime (por ejemplo, un motor propio) reproduce los logits del codigo de referencia.
- Clasificacion de recortes pequenos en aplicaciones embebidas: al ser una ResNet-18 de baja resolucion, el coste computacional es bajo y cabe en CPU o en GPU de gama baja para tareas de demo.
- Filtrado o etiquetado previo en conjuntos de imagenes de 32 x 32: por ejemplo, separar categorias generales antes de aplicar un modelo mayor o un clasificador especifico.
- Pruebas de integracion en CI: el modelo puede usarse en tests de regresion de una plataforma de modelos para validar carga remota, verificacion de hash y forma de las salidas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor | Nota |
|---|---|---|---|
| CIFAR-10 test (10.000 imagenes, protocolo cls/cifar-10@v1) | Accuracy | 0,9498 | Valor de la model card original; optimista porque el checkpoint se selecciono sobre el split de test |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de una ResNet-18 (del orden de 11 millones de parametros, ~45 MB en fp32) la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de VRAM es suficiente, y en la practica el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier modelo actual (GTX 16xx, RTX 20xx/30xx/40xx) e incluso en hardware integrado.
- Opciones de despliegue: la via documentada es la libreria `tysirai` con `tysirai.load("hf://tysirai/ResNet18-CIFAR-10@v1")`; el nodo `cls.HubTimmClassifier@1` requiere instalar la rama principal de TysirAI hasta la siguiente release (posterior a v0.1.6). No se documentan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Accuracy CIFAR-10 |
|---|---|---|---|---|---|
| tysirai/ResNet18-CIFAR-10 | no disponible (~11 M) | 32 x 32, 10 clases | MIT (pesos) | Hugging Face, via libreria tysirai | 0,9498 (optimista) |
| edadaltocg/resnet18_cifar10 (origen) | no disponible (~11 M) | 32 x 32, 10 clases | MIT | Hugging Face, PyTorch | 0,9498 (misma procedencia) |
| Otras ResNet-18 para CIFAR-10 | no disponible | 32 x 32, 10 clases | variable | Hugging Face | no disponible |
| Modelos mas grandes tipo WRN o ResNet-50 para CIFAR-10 | no disponible | 32 x 32, 10 clases | variable | Hugging Face | no disponible |

No se dispone de datos verificados de benchmarks para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La precision reportada (0,9498) es optimista: el checkpoint se selecciono sobre el split de test de CIFAR-10, por lo que la evaluacion no es limpia y no sirve como referencia comparable con protocolos estandar.
- El modelo solo clasifica imagenes de 32 x 32 en las 10 clases de CIFAR-10; no generaliza a otras resoluciones, dominios ni etiquetas.
- Los pesos no se alojan en el repositorio del modelo: se descargan de `edadaltocg/resnet18_cifar10` en un commit concreto y se comprueba su SHA-256. Si el repositorio externo desaparece o cambia, la carga puede fallar.
- Dependencia de la libreria `tysirai`, poco extendida; el nodo `cls.HubTimmClassifier@1` requiere instalar la rama principal hasta la siguiente release (posterior a v0.1.6), lo que implica riesgo para produccion.
- Licencias: pesos bajo MIT y codigo bajo Apache-2.0; la licencia de los datos de entrenamiento (CIFAR-10) no esta declarada en la ficha. Conviene revisar la licencia de CIFAR-10 antes de usos comerciales.
- El repositorio reporta 0.0 GB y 0 descargas; la ficha es de reciente creacion (creada y actualizada el 2026-12-26), por lo que no hay evidencia de uso real.
- No hay informacion sobre cuantizacion, despliegue en formatos alternativos (ONNX, GGUF) ni rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ResNet18-CIFAR-10
- Repositorio de pesos originales: https://huggingface.co/edadaltocg/resnet18_cifar10
- Codigo original: https://github.com/edadaltocg/detectors
- Paper: He et al., Deep Residual Learning for Image Recognition, CVPR 2016: https://arxiv.org/abs/1512.03385
- Pesos (referencia directa en commit fijado): https://huggingface.co/edadaltocg/resnet18_cifar10/resolve/ccacbae365101b9bfa45e1f17f4acac30c2601b2/pytorch_model.bin
