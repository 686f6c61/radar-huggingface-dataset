# wesjos/vggface2-tinyvit-21m-31attr-224

## Resumen

HoneyBear es un modelo compacto de clasificación de atributos faciales desarrollado por el usuario wesjos, basado en el backbone TinyViT-21M (`tiny_vit_21m_224`, 20,94 millones de parámetros). En una sola pasada hacia delante predice 25 salidas: tres grupos softmax mutuamente excluyentes (edad, raza y forma de cara, con cuatro clases cada uno) más 22 atributos binarios mediante activación sigmoide. El modelo se inicializó con pesos destilados de ImageNet-22K y se ajustó de extremo a extremo sobre el conjunto completo de VGGFace2 (3.057.398 imágenes de 8.414 identidades), con anotaciones de atributos de MAAD-Face.

Su relevancia radica en el equilibrio entre tamaño y rendimiento: con apenas 20,94 millones de parámetros y un checkpoint de 160,1 MiB, alcanza un 95,45 % de precisión balanceada macro y un 93,88 % de F1 macro sobre un split de test congelado de 25.401 imágenes, sin ningún atributo por debajo del 80 % de precisión balanceada. No es un modelo de `transformers`: es un checkpoint PyTorch plano que se carga mediante el script `inference.py` incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT-21M (`tiny_vit_21m_224`, timm), transformer de visión con destilación de preentrenamiento |
| Parametros totales | 20.935.458 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`model.pt`, 160,1 MiB) |
| Dimension de caracteristicas | 576 |
| Entrada | RGB redimensionada a 224x224 (BICUBIC), normalización media/std de ImageNet |
| Salidas | 3 cabezas softmax (4 clases cada una) + 22 atributos sigmoide = 25 cabezas |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea como backbone `tiny_vit_21m_224` de la biblioteca timm, un transformer de visión compacto con 576 dimensiones de características. Se inicializó a partir de pesos destilados de ImageNet-22K y se ajustó de extremo a extremo sobre el conjunto completo de VGGFace2, compuesto por 3.057.398 imágenes faciales de 8.414 identidades, con anotaciones de atributos procedentes de MAAD-Face. El entrenamiento se extendió durante 12 épocas, seleccionándose la época 7 como mejor checkpoint en el run de entrenamiento completo.

La cabeza de salida combina tres clasificadores softmax mutuamente excluyentes (edad: Young, Middle_Aged, Senior, OTHER; raza: Asian, White, Black, OTHER; forma de cara: Oval_Face, Square_Face, Round_Face, OTHER) con 22 atributos binarios independientes mediante sigmoide y umbral 0,5 (Beard, Eyeglasses, Obstructed_Forehead, Arched_Eyebrows, Male, Rosy_Cheeks, Wavy_Hair, Receding_Hairline, Bangs, Double_Chin, High_Cheekbones, Chubby, Brown_Eyes, Bags_Under_Eyes, Mouth_Closed, Smiling, Big_Nose, Heavy_Makeup, Wearing_Hat, Wearing_Earrings, Wearing_Necktie, Wearing_Lipstick). El checkpoint almacena tanto el state dict del modelo como el de EMA; el flag `use_ema` está a `False`, por lo que la copia EMA no fue la empleada para la selección del modelo.

## Capacidades

- Clasificación multi-tarea de atributos faciales en una única pasada hacia delante: 3 grupos softmax más 22 atributos binarios.
- Predicción de grupo de edad (Young, Middle_Aged, Senior, OTHER) con vector completo de probabilidades y confianza.
- Predicción de grupo racial (Asian, White, Black, OTHER) con vector completo de probabilidades.
- Predicción de forma de cara (Oval_Face, Square_Face, Round_Face, OTHER).
- Detección de 22 atributos binarios faciales con umbral configurable a 0,5.
- Salida estructurada en JSON con clase predicha, confianza y vector de probabilidades por grupo, así como `present` y `confidence` por atributo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá de las etiquetas en inglés.
- No realiza detección, alineación ni reconocimiento de identidad: es un clasificador de cara única y de imagen única.

## Casos de uso

- Analítica de datasets de imágenes faciales: el modelo permite etiquetar automáticamente grandes colecciones con 25 atributos en una sola pasada, útil para auditorías de sesgo o caracterización de corpus de investigación.
- Filtrado y curación de datos de entrenamiento: en pipelines de preparación de datasets para modelos de visión, se usa para segmentar imágenes por atributos (por ejemplo, separar caras con gafas o sombreros) antes del entrenamiento.
- Sistemas de moderación y etiquetado de contenido: clasificación de atributos presentes en imágenes subidas por usuarios para generar metadatos o aplicar políticas de contenido, siempre como estimación auxiliar.
- Investigación en demografía y sesgo: análisis agregado de distribuciones de edad, raza y forma facial en conjuntos de imágenes para estudios de representación, sin tomar decisiones sobre individuos.
- Indexación y búsqueda por atributos: generación de etiquetas estructuradas para motores de búsqueda de imágenes que permitan filtrar por atributos como barba, gafas o sonrisa.
- Prototipado de aplicaciones de visión en dispositivos con recursos limitados: al tener 20,94 millones de parámetros y un checkpoint de 160,1 MiB, puede ejecutarse en GPU de consumo o CPU para demos y validaciones rápidas.
- Análisis de atributos en estudios de usabilidad o experiencia de usuario: caracterización agregada de imágenes de prueba en experimentos de percepción visual.

## Benchmarks y rendimiento

Evaluación sobre un split de test congelado de 25.401 imágenes nunca vistas durante el entrenamiento, según `metrics.json` del repositorio:

| Metrica | Valor |
|---|---:|
| Precision balanceada macro | 95,45 % |
| F1 macro | 93,88 % |
| Atributo mas debil (precision balanceada) | 88,71 % (`Wearing_Hat`) |
| Atributos por debajo del 60 % de precision balanceada | 0 |
| Atributos por debajo del 80 % de precision balanceada | 0 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20,94 millones de parámetros y checkpoint de 160,1 MiB en precisión completa, la huella en memoria es reducida y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA; el script `inference.py` selecciona `cuda` si está disponible y `cpu` en caso contrario.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (20,94 M de parámetros).
- Opciones de despliegue: carga directa mediante `inference.py` (PyTorch + torchvision + timm + pillow); no es un modelo de `transformers`, por lo que los snippets automáticos de `pipeline()` del Hub no aplican. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, el propio modelo se apoya en el backbone TinyViT-21M de timm (Wu et al., ECCV 2022) y en los conjuntos VGGFace2 y MAAD-Face, pero no se ofrecen cifras de rendimiento de alternativas comparables.

## Limitaciones y advertencias

- Las etiquetas de atributos proceden de anotaciones del dataset (imágenes de VGGFace2 con anotaciones de MAAD-Face); son gruesas, parcialmente ruidosas y la clase `OTHER` absorbe todo lo que queda fuera de las tres clases nombradas.
- VGGFace2 está sesgado hacia celebridades, por lo que las predicciones de edad, raza y forma de cara heredan ese sesgo.
- La precisión cae en caras ocluidas, de muy baja resolución o fuertemente rotadas; el modelo se entrenó con recortes de 224x224.
- Es un clasificador de cara única y de imagen única: no realiza detección, alineación ni reconocimiento de identidad.
- Los atributos demográficos son sensibles: deben tratarse como estimaciones ruidosas para investigación o analítica de datasets, nunca como base para tomar decisiones sobre personas.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, pero el uso de datos de VGGFace2 y MAAD-Face obliga a respetar las licencias de esos conjuntos y a citar sus publicaciones.
- No es un modelo de `transformers`: requiere cargar el checkpoint con el script `inference.py` incluido; los snippets automáticos del Hub no son aplicables.
- El flag `use_ema` del checkpoint está a `False`, por lo que la copia EMA almacenada no fue la empleada para la selección del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/vggface2-tinyvit-21m-31attr-224
- Paper VGGFace2 (Cao et al., FG 2018): https://arxiv.org/abs/1710.08092
- Paper MAAD-Face (Terhorst et al., IEEE TIFS 2021): https://arxiv.org/abs/2102.01831
- Paper TinyViT (Wu et al., ECCV 2022): https://arxiv.org/abs/2207.10666
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
