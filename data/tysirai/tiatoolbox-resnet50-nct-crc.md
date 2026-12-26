# tysirai/TIAToolbox-ResNet50-NCT-CRC

## Resumen

TIAToolbox-ResNet50-NCT-CRC es un modelo de clasificacion de imagenes histopatologicas, concretamente parches de tejido colorrectal tenido con hematoxilina y eosina (H&E), divididos en nueve clases tisulares. Lo publica tysirai como modelo de tipo "rebuild": reempaqueta los pesos ResNet50 originales de TIAToolbox (TIACentre) en el formato de su propia libreria (tysirai, version v2) para exponerlos con una interfaz unificada de entrada y salida.

El modelo resuelve un problema concreto en patologia computacional: clasificar automaticamente un parche RGB de 224 x 224 pixeles a 0,5 mpp en una de nueve categorias (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM) segun la taxonomia de Kather et al. (2019). Los pesos fueron entrenados por TIAToolbox sobre NCT-CRC-HE-100K-NONORM, el conjunto de 100.000 parches sin normalizacion de color.

Su relevancia es practica para quien ya trabaja con el ecosistema TysirAI: reproduce la salida del pipeline original de TIAToolbox con una fidelidad numerica documentada (diferencia maxima reportada de 0,0e+00 en el conjunto de fidelidad), lo que permite sustituir el cargador original por uno mas ligero sin cambiar los resultados. El repositorio ocupa aproximadamente 0,1 GB y la v2 elimina la copia duplicada de pesos: la primera carga descarga el archivo original desde Hugging Face y genera el mismo `model.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (red neuronal convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224 x 224 a 0,5 mpp) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 para los pesos y los datos de entrenamiento; Apache-2.0 para el codigo |
| Formato de pesos | `model.safetensors` (generado a partir del `.pth` original de TIAToolbox); el repositorio incluye el cargador propio `tysirai` |

Interfaz declarada en la model card:

| Slot | Nombre | Tipo |
|---|---|---|
| Entrada | `images` | image |
| Salida | `cls:logits` | `Tensor(B, C) [cls.logits]` |
| Salida | `cls:probs` | `Tensor(B, C) [cls.probs]` (opcional) |
| Salida | `cls:label` | `Tensor(B) int64 [cls.label]` (opcional) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet50 estandar aplicada a clasificacion multiclase de parches. El modelo original fue entrenado por TIAToolbox y sus pesos se publican en `TIACentre/TIAToolbox_pretrained_weights` (revision `eb2f3115`), descargados originalmente desde el archivo `resnet50-kather100k.pth`. El conjunto de entrenamiento es NCT-CRC-HE-100K-NONORM; la model card precisa que el cargador de TIAToolbox usa el subconjunto `kather100k-train-nonorm-subset-20k` de la version sin normalizacion de color.

El preprocesado es el predefinido de TIAToolbox: parche RGB escalado a [0, 1] mediante ToTensor sin normalizacion posterior; los parches de otro tamano se redimensionan con interpolacion bilineal y se recortan al centro a 224 x 224. Un detalle importante es el orden de clases: las salidas de este reempaquetado siguen el orden de `histo/crc` (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM), mientras que TIAToolbox las entrega como BACK, NORM, DEB, TUM, ADI, MUC, MUS, STR, LYM. No se documenta el numero de epocas, la composicion exacta del dataset ni si se empleo ajuste fino, aumento de datos o tecnicas de regularizacion adicionales.

## Capacidades

- Clasificacion multiclase de parches histopatologicos H&E de tejido colorrectal en nueve clases tisulares.
- Clasificacion por lotes: las salidas `cls:logits` y `cls:probs` tienen forma `(B, C)`, por lo que procesa un batch de imagenes.
- Devolucion de logits, probabilidades (opcionalmente) y etiqueta predicha en una sola llamada.
- Carga remota mediante `tysirai.load("hf://tysirai/TIAToolbox-ResNet50-NCT-CRC@v2")`.
- Equivalencia numerica con el pipeline original de TIAToolbox, documentada con tolerancias `atol=0.0001` para logits y `atol=1e-05` para probabilidades.
- No soporta generacion de texto, tool calling, razonamiento multipaso, agentes ni capacidades multilingues: es unicamente un clasificador de imagenes.

## Casos de uso

- Clasificacion de parches en pipelines de patologia computacional: integracion directa de los logits o probabilidades en un sistema de tiles ya existente para asignar clase tisular a cada parche de 224 x 224 a 0,5 mpp y construir mapas de tejido a nivel de lamina.
- Migracion de pipelines TIAToolbox a TysirAI: sustituir el cargador original por `tysirai.load` manteniendo resultados, ya que la fidelidad documentada es exacta (0,0e+00 en el conjunto de fidelidad) y el formato `model.safetensors` simplifica el empaquetado y la distribucion.
- Investigacion sobre clasificacion de tejido colorrectal: reproducir experimentos de Kather et al. (2019) con pesos ya entrenados y sin necesidad de reentrenar, usando el conjunto de evaluacion CRC-VAL-HE-7K.
- Seleccion de regiones en cohortes grandes: procesar por lotes miles de parches para filtrar tumores, estroma, mucina, musculo liso, debito, linfocitos, adiposo, fondo y normal antes de un analisis morfometrico mas costoso.
- Generacion de etiquetas pseudo-supervisadas: producir probabilidades por parche como entrada para entrenar modelos posteriores (agregadores, modelos a nivel de lamina o clasificadores de subtipos) sin anotacion manual.
- Control de calidad de tinciones: identificar parches de fondo (BACK) o de baja calidad tisular para descartarlos en el preprocesado, aprovechando que el modelo se entreno sobre tejido sin normalizacion cromatica.
- Prototipado en cuadernos de investigacion: el repositorio de 0,1 GB y la API de dos lineas permiten cargar el modelo en entornos ligeros y obtener predicciones sin gestionar manualmente los archivos `.pth`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es de fidelidad frente al pipeline original de TIAToolbox:

| Salida | atol | rtol |
|---|---|---|
| `cls:logits` | 0.0001 | 0 |
| `cls:probs` | 1e-05 | 0 |

La model card indica que las probabilidades coinciden con el pipeline original dentro de 0,0e+00 en el conjunto de fidelidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 0,1 GB y una ResNet50 en precision de 32 bits de coma flotante es un modelo de decenas de millones de parametros; la model card advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por la arquitectura ResNet50 cabria esperar ejecucion en GPU consumer, pero no hay datos publicados que lo confirmen.
- GPU consumer: no disponible.
- Opciones de despliegue: cargador nativo `tysirai` (requiere una release posterior a v0.1.6 para cargar la v2). No se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Datos de entrenamiento | Licencia | Estado |
|---|---|---|---|---|---|
| tysirai/TIAToolbox-ResNet50-NCT-CRC | ResNet50 | 9 (orden histo/crc) | NCT-CRC-HE-100K-NONORM | CC-BY-4.0 (pesos) | Publicado, 435 descargas |
| TIACentre/TIAToolbox_pretrained_weights (resnet50-kather100k) | ResNet50 | 9 (orden TIAToolbox) | NCT-CRC-HE-100K-NONORM | Segun los datos de entrenamiento (CC-BY-4.0) | Pesos originales, formato `.pth` |
| Modelos de clasificacion de parches colorrectales de Kather et al. (2019) | CNN | 9 | NCT-CRC-HE-100K-NONORM | no disponible | Referencia original del benchmark |

La primera opcion es un reempaquetado fiel del segundo: misma arquitectura, mismos pesos y mismas predicciones, con la diferencia del formato (`model.safetensors`) y del orden de las clases. No se dispone de datos para comparar rendimiento frente a terceros.

## Limitaciones y advertencias

- Uso solo para investigacion; la model card declara explicitamente que no es apto para diagnostico.
- Dominio muy estrecho: solo tejido colorrectal tenido con H&E a 0,5 mpp y parches de 224 x 224; cualquier otra modalidad, organo o escala queda fuera del entrenamiento.
- Discrepancia de tincion en evaluacion: el conjunto de prueba CRC-VAL-HE-7K esta normalizado con Macenko, mientras que el entrenamiento usa parches sin normalizacion, de modo que los resultados pueden degradarse por diferencias de tincion.
- Riesgo de desajuste de etiquetas: el orden de salida (histo/crc) no coincide con el de TIAToolbox; intercambiar los indices al interpretar la salida produce errores silenciosos.
- Requiere version de la libreria `tysirai` posterior a v0.1.6 para cargar la v2; las versiones anteriores cargan la v1 y duplican los pesos.
- El recuento de parametros no esta verificado y no debe usarse para estimar el tamano de los pesos.
- Los sesgos conocidos, la tasa de alucinacion (no aplica a clasificacion) y el soporte multilingue no estan documentados; no hay datos publicados de robustez frente a artefactos de escaneo, tejido necrotico o coloraciones atipicas.
- No se documentan requisitos de atribucion mas alla de la licencia CC-BY-4.0; conviene citar tanto a TIAToolbox como a Kather et al. (2019) en cualquier uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet50-NCT-CRC
- Articulo de TIAToolbox (Pocock et al., Communications Medicine, 2022): https://www.nature.com/articles/s43856-022-00186-5
- Codigo original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet50-kather100k.pth
- Documentacion de licencias de pesos de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
