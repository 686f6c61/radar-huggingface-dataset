# tysirai/ResNet50-CIFAR-100

## Resumen

ResNet50-CIFAR-100 es un modelo de clasificacion de imagenes publicado por el usuario tysirai en Hugging Face, dentro de la plataforma TysirAI como modelo de tipo "hosted". No es un modelo de lenguaje, sino una red neuronal convolucional ResNet-50 adaptada al dataset CIFAR-100 (100 clases, imagenes de 32 x 32 pixeles), con alrededor de 23,5 millones de parametros en su configuracion estandar.

El modelo no aporta pesos propios: el grafo de TysirAI carga los pesos de `edadaltocg/resnet50_cifar100` en un commit fijo y verifica su SHA-256. La arquitectura base es la de He et al. (CVPR 2016, arXiv:1512.03385), adaptada para imagenes pequenas mediante una primera convolucion 3 x 3 con stride 1 y sin max pooling.

Su relevancia es limitada: se trata de un checkpoint de clasificacion de imagenes de baja resolucion, con 0 descargas y 0 likes en el momento de la consulta, util como referencia o ejemplo de integracion en el runtime TysirAI mas que como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (residual, convolucional) |
| Parametros totales | no disponible en la ficha (ResNet-50 estandar: ~23,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 32 x 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento: no declarada |
| Formato de pesos | safetensors (externos, alojados en `edadaltocg/resnet50_cifar100`) |

## Arquitectura y entrenamiento

Se trata de una ResNet-50 estandar con modificaciones para CIFAR-100: primera convolucion 3 x 3 con stride 1 y ausencia de max pooling inicial, lo que preserva la resolucion espacial de las imagenes de 32 x 32 pixeles. El modelo fue entrenado y publicado originalmente por Eduardo Dadalto (`edadaltocg` en Hugging Face) usando el repositorio `detectors`.

Los datos de entrenamiento son CIFAR-100 (train y validacion, referenciados como `tysirai/CIFAR-100@v1`), con 100 clases y 10 000 imagenes de test. El pipeline de preprocesado, segun el `config.json` del repositorio original, redimensiona con interpolacion bilineal a 32 x 32, aplica center crop a 32 y normaliza.

Un caveat importante documentado en la propia model card: el script de entrenamiento del autor valida sobre el split de test de CIFAR-100 y selecciona los pesos con mejor accuracy en ese split. Por tanto, la accuracy reportada es optimista y no debe interpretarse como una estimacion imparcial de generalizacion.

## Capacidades

- Clasificacion de imagenes en 100 clases de CIFAR-100.
- Entrada de imagen de 32 x 32 pixeles (tras resize bilineal, center crop y normalizacion).
- Salidas: `cls:logits` (tensor B x C), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no es un modelo de texto).
- No dispone de modo thinking, vision de alta resolucion ni audio.

## Casos de uso

- Clasificacion de miniaturas de 32 x 32 en un pipeline de etiquetado rapido: el modelo devuelve logits y etiquetas por lote (`Tensor(B, C)`), adecuado para procesar lotes de imagenes pequenas en entornos de investigacion.
- Prototipo de integracion con el runtime TysirAI: la model card incluye un ejemplo de carga con `tysirai.load("hf://tysirai/ResNet50-CIFAR-100@v1")`, util para validar el flujo de nodos `cls.HubTimmClassifier@1`.
- Referencia de comparacion en experimentos academicos sobre CIFAR-100: al ser una ResNet-50 estandar adaptada, sirve como baseline reproducible frente a modelos propios.
- Verificacion de fidelidad numerica: la model card reporta coincidencia de logits frente a una red construida segun el codigo original con `atol` de 1e-3, lo que permite usarlo como caso de prueba de implementaciones.
- Filtrado previo de imagenes en conjuntos de datos pequenos: util como primer filtro de 100 clases antes de aplicar modelos mas costosos.
- Docencia y demostracion de clasificacion de imagenes: ejemplo minimo de inferencia con salida de logits, probabilidades y etiqueta.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| CIFAR-100 test (10 000 imagenes, protocolo cls/cifar-100@v1) | Accuracy 0,8093 | Valor de la model card original; seleccion optimista por validar sobre test |

No se han publicado otros resultados de benchmarks en la informacion disponible. La accuracy de 0,8093 debe interpretarse con cautela porque el checkpoint se selecciono sobre el propio split de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; para una ResNet-50 de ~23,5 M de parametros en FP32 el modelo ocupa aproximadamente 90 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna (por ejemplo RTX 3090, RTX 4090) es sobrada para inferencia en lotes.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (ResNet-50 y entrada de 32 x 32).
- Opciones de despliegue: el modelo se carga mediante el runtime TysirAI (`tysirai.load`); no se documentan opciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Accuracy CIFAR-100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/ResNet50-CIFAR-100 | no disponible en la ficha (ResNet-50 estandar: ~23,5 M) | 32 x 32 | no aplica | 0,8093 (seleccion sobre test) | MIT (pesos) | Hugging Face, 0 descargas |
| edadaltocg/resnet50_cifar100 | no disponible | 32 x 32 | no aplica | no disponible en la informacion | MIT | Hugging Face (origen de los pesos) |
| Otras ResNet-50 para CIFAR-100 | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Accuracy optimista: el checkpoint se selecciono validando sobre el split de test de CIFAR-100, por lo que 0,8093 sobrestima el rendimiento real en datos nuevos.
- Entrada muy restrictiva: solo imagenes de 32 x 32 pixeles; no es adecuado para imagenes de alta resolucion sin redimensionar.
- Sesgos conocidos: no disponibles en la informacion proporcionada; CIFAR-100 es un dataset de imagenes de baja resolucion con posibles sesgos de recoleccion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si hay riesgo de clasificacion erronea en clases visualmente parecidas.
- Limitaciones de idioma: no aplica (modelo de vision).
- Restricciones de licencia: pesos bajo MIT y codigo bajo Apache-2.0; los datos de entrenamiento no tienen licencia declarada ("none stated"), lo que conviene revisar antes de un uso comercial.
- Dependencia de pesos externos: los pesos no estan alojados en el repositorio de tysirai, sino que se cargan de `edadaltocg/resnet50_cifar100` en un commit fijo; si ese repositorio cambia o desaparece, la carga puede fallar.
- Dependencia del runtime: el nodo `cls.HubTimmClassifier@1` solo esta disponible en TysirAI a partir de la version posterior a v0.1.6; hasta la siguiente release hay que instalar la rama main.
- Estado del repositorio: 0 descargas, 0 likes y 0,0 GB de tamano en el momento de la consulta; es un artefacto sin adopcion documentada.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ResNet50-CIFAR-100
- Repositorio de pesos original: https://huggingface.co/edadaltocg/resnet50_cifar100
- Commit de los pesos: https://huggingface.co/edadaltocg/resnet50_cifar100/resolve/7e5731e52fe4b764baae5bb4f53d89ae666ebf8d/model.safetensors
- Paper: He et al., Deep Residual Learning for Image Recognition, CVPR 2016: https://arxiv.org/abs/1512.03385
- Codigo original: https://github.com/edadaltocg/detectors
