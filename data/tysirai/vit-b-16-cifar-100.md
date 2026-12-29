# tysirai/ViT-B-16-CIFAR-100

## Resumen

ViT-B-16-CIFAR-100 es un modelo de clasificación de imágenes ViT-Base con parches de 16x16, publicado por el usuario tysirai dentro de su ecosistema de modelos "hosted" (grafos que referencian pesos alojados en terceros). El modelo es un ViT-B/16 de la librería timm, preentrenado en ImageNet-21k, ajustado en ImageNet-1k y posteriormente afinado sobre las 100 clases del conjunto CIFAR-100. El autor original del entrenamiento y de los pesos es Eduardo Dadalto (edadaltocg en Hugging Face), y tysirai empaqueta un grafo de inferencia que descarga esos pesos desde su repositorio de origen y verifica su integridad mediante SHA-256.

El modelo resuelve la tarea de clasificación de imágenes en 100 categorías con logits, probabilidades y etiqueta predicha. Es relevante como ejemplo reproducible de empaquetado de un backbone ViT clásico (paper arXiv:2010.11929, ICLR 2021) en un runtime declarativo, con verificación de fidelidad numérica frente al código original (logits coincidentes con error 0.0e+00 sobre 8 imágenes sintéticas de 32x32). El repo ocupa 0.0 GB porque no almacena pesos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) |
| Parametros totales | no disponible (ViT-Base estándar: ~86 M, dato no declarado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 px, parches 16x16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (pesos y modelo); Apache-2.0 (código); datos de entrenamiento: no declarados |
| Formato de pesos | pytorch_model.bin (referenciado externamente, no alojado en este repo) |

Parámetros adicionales relevantes de la ficha:

| Parametro | Valor |
|---|---|
| Tarea | image-classification (100 clases) |
| Librería | tysirai |
| Entrada | imagen redimensionada a 248 (bicúbica), recorte central a 224 y normalización |
| Salidas | `cls:logits`, `cls:probs` (opcional), `cls:label` (opcional) |
| Repositorio de pesos | edadaltocg/vit_base_patch16_224_in21k_ft_cifar100 @ 5cc7bb89 |
| Descargas | 254 |
| Likes | 0 |

## Arquitectura y entrenamiento

Se trata de un Vision Transformer estándar del tipo ViT-B/16 de timm: la imagen de entrada se divide en parches de 16x16 que se proyectan linealmente y se procesan con un encoder transformer. El preentrenamiento se realizó en ImageNet-21k, seguido de ajuste en ImageNet-1k, y el afinado final se hizo sobre CIFAR-100 (según la ficha, `tysirai/CIFAR-100@v1` tanto para entrenamiento como para validación). El código original de entrenamiento procede del repositorio `edadaltocg/detectors`.

Un punto técnico importante documentado por el autor: el script de entrenamiento del autor original valida sobre el split de test de CIFAR-100 y selecciona el checkpoint con mejor precisión en test, por lo que la precisión reportada es optimista. La fidelidad del grafo de tysirai está verificada: sobre 8 imágenes sintéticas de 32x32 los logits coinciden con una red construida según el código original con error 0.0e+00; las tolerancias declaradas son atol 0.001 y rtol 0 para `cls:logits` y `cls:probs`.

## Capacidades

- Clasificación de imágenes en 100 clases de CIFAR-100, devolviendo logits, probabilidades y etiqueta.
- Backbone ViT preentrenado en ImageNet-21k / ImageNet-1k y afinado en CIFAR-100.
- Inferencia sobre CPU en el ejemplo documentado (con tysirai 0.1.8), con salida verificada sobre una imagen de leopardo (clase 42, probabilidad 0.9998).
- Carga de pesos desde repositorios externos con verificación SHA-256 e identificación de commit.
- No dispone de generación de texto, tool calling, capacidades de agente, multilingüismo ni modos especiales (thinking, audio, vídeo).

## Casos de uso

- Clasificación automática de imágenes en 100 categorías: el modelo emite logits y probabilidades directas sobre CIFAR-100, útil como referencia de precisión (0.9316 declarada) para pipelines de visión.
- Baseline de investigación en visión: permite reproducir resultados de ViT-B/16 afinado en CIFAR-100 y comparar arquitecturas o métodos de entrenamiento contra este checkpoint.
- Prototipado rápido de clasificadores con el runtime tysirai: el snippet de la ficha carga el modelo en una línea (`tysirai.load("hf://tysirai/ViT-B-16-CIFAR-100@v1")`) y ejecuta inferencia sobre una imagen RGB, útil para pruebas de integración.
- Verificación de fidelidad de graphs: el modelo sirve como caso de prueba de faithfulness (coincidencia de logits con el código original), útil a quienes construyen y validan grafos de inferencia.
- Docencia y demostraciones de ViT: ejemplo autocontenido con salida conocida y reproducible (imagen de leopardo, clase 42) para explicar el pipeline de preprocesado (redimensionado 248 bicúbico, recorte central 224, normalización).
- Selección de modelo en entornos con verificación de licencias: al declarar separadamente licencias de código (Apache-2.0), pesos (MIT) y datos (no declarados), facilita la revisión legal antes de integrar el checkpoint en un producto.
- Etiquetado asistido de conjuntos de imágenes de baja resolución: el modelo acepta entradas redimensionadas a 224 y ha sido entrenado con imágenes CIFAR de 32x32, por lo que es funcional sobre datos de resolución baja.

## Benchmarks y rendimiento

| Dataset | Metrica | Resultado | Nota |
|---|---|---|---|
| CIFAR-100 test (10.000 imágenes, protocolo cls/cifar-100@v1) | Accuracy | 0.9316 | Valor de la model card original; optimista porque el checkpoint se seleccionó sobre el test |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo documentado se ejecutó en CPU con tysirai 0.1.8 y una única imagen. Por el tamaño típico de un ViT-Base (~86 M parámetros, no declarado), la inferencia en FP32 rondaría el rango de 0.5-1 GB de memoria, pero es una estimación no proporcionada por el autor.
- GPU recomendadas: no disponible en la ficha.
- Cabe en GPU de consumo: no se indica; no hay datos de memoria declarados.
- Opciones de despliegue: runtime `tysirai` con `tysirai.load("hf://tysirai/ViT-B-16-CIFAR-100@v1")`; requiere instalación desde la rama main hasta el próximo release, porque el nodo `cls.HubTimmClassifier@1` está disponible en TysirAI a partir de la versión posterior a v0.1.6. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput: no disponibles; solo se conoce un ejemplo de ejecución en CPU sobre una imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-B-16-CIFAR-100 | no declarado (ViT-B/16 timm) | 224x224 px | 0.9316 accuracy en CIFAR-100 (optimista) | MIT (pesos), Apache-2.0 (código) | Repo tysirai + pesos externos |
| edadaltocg/vit_base_patch16_224_in21k_ft_cifar100 | no disponible | 224x224 px | Mismo checkpoint (0.9316 en su model card) | MIT | Hugging Face (origen de los pesos) |
| Otros modelos ViT-B/16 afinados en CIFAR-100 | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa directa es el repositorio original `edadaltocg/vit_base_patch16_224_in21k_ft_cifar100`, del que este modelo usa exactamente los mismos pesos en el commit `5cc7bb89`. No se han identificado en la información disponible otros clasificadores CIFAR-100 comparables con datos verificables.

## Limitaciones y advertencias

- La precisión de 0.9316 en CIFAR-100 es optimista: el checkpoint se seleccionó validando sobre el split de test del conjunto, según documenta la ficha.
- Solo clasifica en las 100 clases de CIFAR-100; fuera de ese dominio el comportamiento no está especificado.
- El preprocesado es estricto (resize bicúbico a 248, center crop 224, normalización según config.json); desviarse de él degrada la salida.
- Los pesos no se alojan en este repositorio: se descargan de `edadaltocg/vit_base_patch16_224_in21k_ft_cifar100` en el commit indicado; si ese repositorio cambia o desaparece, la carga falla salvo que el hash SHA-256 coincida.
- Requiere instalar la rama main de tysirai (nodo `cls.HubTimmClassifier@1` disponible solo después de v0.1.6).
- Licencia de los datos de entrenamiento no declarada ("none stated"): conviene revisar los términos de ImageNet-21k, ImageNet-1k y CIFAR-100 antes de uso comercial.
- No hay resultados de benchmarks en el repositorio más allá de una única imagen de ejemplo; no se debe inferir capacidad general a partir de ese caso.
- Sesgos conocidos y riesgo de alucinación: no disponibles (el modelo no genera texto; el riesgo aplicable es de clasificación errónea, no de alucinación).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/ViT-B-16-CIFAR-100
- Pesos originales (externos): https://huggingface.co/edadaltocg/vit_base_patch16_224_in21k_ft_cifar100
- Commit de los pesos: https://huggingface.co/edadaltocg/vit_base_patch16_224_in21k_ft_cifar100/resolve/5cc7bb891962bc86be8a6a1c4d4235ab6b09e3b7/pytorch_model.bin
- Paper ViT (arXiv:2010.11929): https://arxiv.org/abs/2010.11929
- Código original (detectors): https://github.com/edadaltocg/detectors
- Ejemplo y dataset de muestra: https://github.com/tysirai/examples/blob/samples-v2/samples/README.md
