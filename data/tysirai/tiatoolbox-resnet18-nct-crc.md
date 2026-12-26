# tysirai/TIAToolbox-ResNet18-NCT-CRC

## Resumen

TIAToolbox-ResNet18-NCT-CRC es un modelo de clasificación multiclase de parches histopatológicos de tejido colorrectal teñido con hematoxilina y eosina (H&E), publicado por el usuario tysirai dentro de su catálogo TysirAI como modelo de tipo "rebuild". Se trata de una reempaquetado reproducible (formato `tysirai`, versión v2) de los pesos ResNet-18 preentrenados originalmente por TIAToolbox (Pocock et al., *Communications Medicine*, 2022), entrenados sobre el conjunto NCT-CRC-HE-100K-NONORM de Kather et al. (2019).

El modelo resuelve un problema clásico en patología computacional: asignar cada parche de imagen a una de nueve clases de tejido (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM). La relevancia de esta publicación radica en que ofrece una interfaz tipada y reproducible con verificación de fidelidad numérica frente al pipeline original, lo que facilita su integración en pipelines de análisis de imágenes de tejido sin depender directamente del código de TIAToolbox.

El repositorio ocupa 0.0 GB, tiene 440 descargas y ninguna interacción social. La versión v2 elimina la copia redundante de los pesos: la primera carga descarga el fichero original desde Hugging Face y genera el mismo `model.safetensors` con idéntico SHA-256.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual) |
| Parametros totales | no disponible (el dato de recuento del repositorio es 0.0 GB y no se ha verificado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión por parches de 224 x 224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificación de imagen, sin interfaz textual) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento); Apache-2.0 (código) |
| Formato de pesos | safetensors (generado por el loader de TysirAI); los pesos originales están en .pth |
| Tarea | medical/classification/multiclass |
| Entrada | imagen RGB de parche histológico, escalada a [0, 1] sin normalización |
| Salida | `cls:logits` (Tensor B x C), `cls:probs` (opcional), `cls:label` (opcional) |
| Número de clases | 9 (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM) |
| Resolución de entrada | 224 x 224 a 0.5 mpp (parches de otro tamaño se redimensionan bilinealmente y se recortan al centro) |

## Arquitectura y entrenamiento

El modelo es un ResNet-18 estándar, una red convolucional residual con bloques de dos capas y conexiones de salto, adaptada a clasificación de imágenes médicas. Se entrenó sobre NCT-CRC-HE-100K-NONORM, el release sin normalización de color del conjunto NCT-CRC-HE-100K de Kather et al. (2019), que contiene 100.000 parches de H&E de tejido colorrectal etiquetados en nueve clases de tejido. La resolución de los parches es de 224 x 224 píxeles a 0.5 mpp (micrómetros por píxel).

No se dispone de información sobre el número exacto de épocas, la composición del dataset más allá de la fuente, ni sobre el uso de técnicas de regularización o de ajuste fino con RLHF/DPO (no aplicables a un clasificador de visión). El modelo card indica que los pesos siguen la licencia de los datos de entrenamiento (CC-BY-4.0). La fidelidad del pipeline reconstruido se ha verificado numéricamente: las probabilidades coinciden con el pipeline original dentro de una tolerancia de 1.2e-07 en el conjunto de fidelidad, y los logits tienen atol 0.0001 con rtol 0.

## Capacidades

- Clasificación multiclase de parches histopatológicos de H&E en nueve clases de tejido colorrectal (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM).
- Entrada de imagen RGB en rango [0, 1] con preprocesado fijo: redimensionado bilineal y recorte central a 224 x 224.
- Salida tipada con logits, probabilidades (opcional) y etiqueta de clase (opcional).
- Interfaz programática mediante `tysirai.load("hf://tysirai/TIAToolbox-ResNet18-NCT-CRC@v2")` y llamada `model(images=images)`.
- No es un modelo generativo ni multimodal: no soporta texto, tool calling, agentes, razonamiento multistep ni capacidades multilingües.
- Verificación de fidelidad numérica frente al pipeline original de TIAToolbox.

## Casos de uso

- Clasificación automática de parches de biopsia colorrectal: el modelo asigna cada parche a una de las nueve clases de tejido, permitiendo construir mapas de tejido en imágenes de diapositivas completas (WSI) tras un teselado previo a 0.5 mpp.
- Análisis de carga tumoral: la clase TUM permite cuantificar la proporción de tejido tumoral frente a tejido normal en una muestra, como indicador exploratorio en investigación oncológica.
- Detección de tejido linfático: la clase LYM facilita la localización de agregados linfoides, relevante en estudios de microambiente inmune.
- Caracterización de tejido muscular y mucoso: las clases MUS y MUC permiten segmentar componentes del tejido colorrectal en estudios de arquitectura tisular.
- Detección de necrosis o tejido dañado: la clase DEB permite identificar regiones de tejido degenerado en análisis automatizados de muestras.
- Integración en pipelines de histopatología computacional: el modelo se carga con la biblioteca `tysirai` y puede encadenarse con otros modelos del mismo catálogo para análisis de imágenes de tejido a escala de WSI.
- Validación reproducible de resultados: gracias a la verificación de fidelidad numérica frente al pipeline original, es adecuado para replicar experimentos de TIAToolbox sin modificar el código fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El model card solo reporta tolerancias de fidelidad frente al pipeline original de TIAToolbox (atol de 0.0001 en logits, 1e-05 en probabilidades, y coincidencia dentro de 1.2e-07 en el conjunto de fidelidad), no métricas de precisión o AUC sobre conjuntos de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es 0.0 GB y el recuento de parámetros no está verificado; no debe inferirse a partir de la arquitectura declarada).
- GPU recomendadas: no disponible en la información proporcionada. Por tratarse de un ResNet-18, es esperable que quepa en GPU de consumo, pero este extremo no está confirmado en los datos.
- Despliegue: a través de la biblioteca `tysirai` con `tysirai.load("hf://tysirai/TIAToolbox-ResNet18-NCT-CRC@v2")`; no se documentan otras opciones (vLLM, llama.cpp, Ollama o TGI no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Requisito de versión: para la versión v2 se necesita una release de TysirAI posterior a v0.1.6; las releases anteriores cargan v1.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el model card declara explícitamente "not for diagnosis".
- El conjunto de entrenamiento (NCT-CRC-HE-100K-NONORM) no aplica normalización de color, mientras que el conjunto de test de referencia CRC-VAL-HE-7K está normalizado con Macenko; la tinción difiere entre entrenamiento y evaluación, lo que puede afectar al rendimiento en datos con coloración distinta.
- El orden de las etiquetas de salida sigue el orden de `histo/crc` (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM), que difiere del orden que usa TIAToolbox (BACK, NORM, DEB, TUM, ADI, MUC, MUS, STR, LYM); es necesario mapear correctamente las clases al integrar el modelo.
- El preprocesado es fijo: escalado a [0, 1] sin normalización y redimensionado bilineal con recorte central a 224; parches de otro tamaño se alteran y pueden degradar la precisión.
- Al ser un clasificador de parches, no proporciona localización ni segmentación a nivel de píxel; su uso en WSI requiere un teselado y una agregación posteriores.
- No se documentan sesgos conocidos ni riesgos de alucinación (el modelo no genera texto), pero no se han publicado evaluaciones de robustez ni de generalización a otras cohortes.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el aviso de uso solo para investigación debe respetarse en contextos clínicos.
- La versión v2 depende de una release de TysirAI posterior a v0.1.6 para cargar correctamente; versiones anteriores cargan v1.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet18-NCT-CRC
- Paper de TIAToolbox (Pocock et al., Communications Medicine, 2022): no disponible como URL en la información proporcionada
- Código original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales de TIAToolbox: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights
- Documentación de pesos preentrenados de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
