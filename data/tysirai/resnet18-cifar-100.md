# tysirai/ResNet18-CIFAR-100

## Resumen

`tysirai/ResNet18-CIFAR-100` es un modelo de clasificacion de imagenes publicado por TysirAI como nodo alojado de su libreria `tysirai`. Empaqueta una red ResNet-18 adaptada a imagenes de 32 x 32 pixeles y entrenada sobre el conjunto CIFAR-100 (100 clases, 10.000 imagenes de test). Los pesos no se almacenan en el repositorio: el grafo los carga en tiempo de ejecucion desde `edadaltocg/resnet18_cifar100` en un commit fijado y verifica su SHA-256.

El modelo procede del trabajo original de He et al. (Deep Residual Learning for Image Recognition, CVPR 2016) y de los pesos y codigo de referencia publicados por Eduardo Dadalto (`edadaltocg`), con la modificacion habitual para CIFAR: primera convolucion 3 x 3 con stride 1 y sin max pooling inicial. El repo de Hugging Face indica 0 descargas y 0 likes en la fecha de la ficha, y un tamano de repo de 0.0 GB, coherente con que los pesos se cargan externamente.

Su relevancia actual es acotada: se trata de un modelo de vision clasico, pequeno y bien conocido, util como baseline de clasificacion de imagenes de baja resolucion y como ejemplo de empaquetado reproducible (commit y SHA-256 fijados) dentro del ecosistema TysirAI. No es un modelo generativo ni multimodal: expone logits, probabilidades y etiqueta para un lote de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual ResNet-18 adaptada a 32 x 32 (conv 3 x 3 stride 1, sin max pooling inicial) |
| Parametros totales | no disponible (ResNet-18 estándar ronda 11,7 M, no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada 32 x 32) |
| Tipos de cuantizacion | no disponible (los pesos se cargan como `pytorch_model.bin`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT para los pesos; Apache-2.0 para el codigo; datos de entrenamiento: no indicados |
| Formato de pesos | `pytorch_model.bin` en el repo externo `edadaltocg/resnet18_cifar100` (commit `9aafc08f99538685c54941ee8a54e942e5d8980e`); repo propio en safetensors, sin pesos alojados |

Interfaz declarada: entrada `images` de tipo image; salidas `cls:logits` (Tensor(B, C)), `cls:probs` (opcional) y `cls:label` (opcional, int64). Tolerancias de fidelidad: atol 0,001 y rtol 0 para logits y probabilidades.

## Arquitectura y entrenamiento

ResNet-18 es una red neuronal convolucional con bloques residuales de dos capas y conexiones de identidad. La version para CIFAR-100 sustituye el stem original de 7 x 7 con stride 2 y max pooling por una convolucion 3 x 3 con stride 1 sin max pooling, de modo que la resolucion de 32 x 32 se mantiene hasta las etapas finales. La salida es una capa lineal de 100 clases, correspondiente a las 100 categorias de CIFAR-100.

Los datos de entrenamiento son CIFAR-100 (60.000 imagenes de 32 x 32, 100 clases), referenciado en la ficha como `tysirai/CIFAR-100@v1` para train y validacion. No se documenta en la ficha informacion sobre aumentos, optimizador, numero de epocas ni uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo. El preprocesado indicado en la configuracion original es redimensionado bilineal a 32, recorte central a 32 y normalizacion.

Punto tecnico relevante sobre la evaluacion: segun la propia ficha, el script de entrenamiento del autor valida sobre el split de test de CIFAR-100 y conserva los pesos con mejor precision en ese split. Por tanto, el checkpoint fue seleccionado usando las imagenes de test, y la precision reportada es optimista respecto a una evaluacion estrictamente ciega.

## Capacidades

- Clasificacion de imagenes en 100 clases de CIFAR-100 (objetos, animales, escenas y vehiculos de baja resolucion).
- Salida de logits por clase (`cls:logits`) para post-procesado, umbralado o ensembles.
- Salida opcional de probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`).
- Procesamiento por lotes: las salidas tienen dimension de batch B.
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multilingues, de generacion de texto, razonamiento, codigo, matematicas, audio o vision en resolucion alta.
- Uso de la red desde Python mediante la libreria `tysirai` y el nodo `cls.HubTimmClassifier@1` (disponible en la rama main a partir de v0.1.6).

## Casos de uso

- Baseline para clasificacion de imagenes de baja resolucion: permite fijar una referencia de precision (0,7926 en test bajo el protocolo `cls/cifar-100@v1`) antes de invertir en modelos mas grandes.
- Clasificacion rapida de miniaturas o iconos de 32 x 32 en pipelines de pre-etiquetado, donde un ResNet-18 es suficiente y barato en computo.
- Investigacion sobre metodos de vision: la ficha documenta fidelidad numerica frente a una red construida segun el codigo original (diferencia de 0,0e+00 en 8 imagenes sinteticas de 32 x 32), lo que resulta util para validar reimplementaciones.
- Prototipado docente o de aprendizaje: permite ilustrar el flujo completo de carga de pesos externos con commit fijado y verificacion SHA-256 dentro de una libreria.
- Filtrado de imagenes en conjuntos de datos academicos: descartar o agrupar imagenes de 32 x 32 por clase antes de un etiquetado manual.
- Evaluacion de pipelines de despliegue: al ser un modelo pequeno, sirve para medir latencia y throughput de grafos TysirAI sin consumir GPU de forma significativa.

## Benchmarks y rendimiento

| Benchmark | Valor | Nota |
|---|---|---|
| CIFAR-100 test, protocolo `cls/cifar-100@v1` (10.000 imagenes) | 0,7926 de accuracy | Valor de la model card original; checkpoint seleccionado sobre test, por lo que es optimista |

No se han publicado resultados de benchmarks en la informacion disponible adicionales a esta cifra.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con una ResNet-18 estandar (en torno a 11,7 M de parametros, no confirmado) la inferencia cabria ampliamente en menos de 1 GB.
- GPU recomendadas: no indicadas; cualquier GPU consumer es suficiente para inferencia de baja latencia.
- GPU consumer: cabe previsiblemente en cualquier GPU con pocos cientos de MB de VRAM, aunque no hay cifras medidas en la ficha.
- Opciones de despliegue: la ficha solo documenta la libreria `tysirai` (`tysirai.load("hf://tysirai/ResNet18-CIFAR-100@v1")`) y el nodo `cls.HubTimmClassifier@1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Accuracy CIFAR-100 | Disponibilidad |
|---|---|---|---|---|---|
| `tysirai/ResNet18-CIFAR-100` | no confirmado (ResNet-18 estandar) | 32 x 32 | MIT (pesos), Apache-2.0 (codigo) | 0,7926 (seleccionado sobre test) | Repo HF, pesos cargados de `edadaltocg/resnet18_cifar100` |
| `edadaltocg/resnet18_cifar100` | no disponible | 32 x 32 | MIT | misma precision; es el origen de los pesos | Repo HF, commit `9aafc08f` |
| ResNet-50 para CIFAR-100 | no disponible | 32 x 32 | no disponible | no disponible | no disponible |
| ViT-Small o WideResNet para CIFAR-100 | no disponible | 32 x 32 | no disponible | no disponible | no disponible |

No hay datos de rendimiento en la informacion disponible para los modelos alternativos; la comparativa se limita a licencia, origen de los pesos y disponibilidad.

## Limitaciones y advertencias

- Entrada restringida a imagenes de 32 x 32: cualquier uso con resoluciones mayores requiere redimensionado y recorte central, con la perdida de detalle que ello implica.
- Closure de clases fijado a las 100 categorias de CIFAR-100; no es extensible sin reentrenamiento.
- La precision de 0,7926 es optimista porque el checkpoint se selecciono sobre el split de test de CIFAR-100.
- Sesgos: los heredados de CIFAR-100, con clases definidas de forma gruesa y una distribucion de imagenes de baja resolucion que no representa escenarios reales de produccion.
- Riesgo de alucinacion en sentido generativo no aplica, pero si existe riesgo de falsas clasificaciones con alta confianza en imagenes fuera de dominio, por lo que conviene calibrar y aplicar umbrales.
- No hay informacion sobre idiomas ni sobre datos de entrenamiento mas alla de CIFAR-100.
- Los pesos no estan alojados en el repo; dependen de un repositorio externo y de un commit concreto. Si ese artefacto desaparece o cambia, el modelo deja de cargarse.
- El nodo `cls.HubTimmClassifier@1` solo esta en la libreria `tysirai` a partir de v0.1.6: hasta la siguiente release hay que instalar la rama main.
- Licencias: MIT para pesos y Apache-2.0 para codigo; los datos de entrenamiento no declaran licencia en la ficha, lo que conviene verificar antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/ResNet18-CIFAR-100
- Repositorio de pesos originales: https://huggingface.co/edadaltocg/resnet18_cifar100
- Commit de pesos: https://huggingface.co/edadaltocg/resnet18_cifar100/resolve/9aafc08f99538685c54941ee8a54e942e5d8980e/pytorch_model.bin
- Paper: He et al., Deep Residual Learning for Image Recognition, CVPR 2016: https://arxiv.org/abs/1512.03385
- Codigo original: https://github.com/edadaltocg/detectors
- Dataset: https://huggingface.co/tysirai/CIFAR-100
