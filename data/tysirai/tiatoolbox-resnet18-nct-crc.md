# tysirai/TIAToolbox-ResNet18-NCT-CRC

## Resumen

TIAToolbox-ResNet18-NCT-CRC es un modelo de clasificación multiclase de parches histopatológicos de cáncer colorrectal, publicado por TysirAI bajo el identificador `tysirai/TIAToolbox-ResNet18-NCT-CRC`. Se trata de un ResNet18 entrenado con la librería TIAToolbox sobre el conjunto NCT-CRC-HE-100K-NONORM (Kather et al., 2019) para clasificar parches de tinción hematoxilina-eosina (H&E) de 224 x 224 píxeles a 0,5 mpp en nueve clases de tejido: ADI (adiposo), BACK (fondo), DEB (detritos), LYM (linfocitos), MUC (mucina), MUS (músculo), NORM (tejido normal), STR (estroma) y TUM (epitelio tumoral).

El modelo se distribuye como un modelo "hosted" del ecosistema TysirAI con pesos en formato safetensors y una interfaz de inferencia propia (`tysirai.load(...)`) que expone logits, probabilidades y etiqueta predicha. Su relevancia radica en que reproduce fielmente el pipeline original de TIAToolbox (diferencias de probabilidad inferiores a 1,2e-07 en el conjunto de fidelidad) y permite integrar clasificación de tejido en flujos de análisis de imagen patológica sin depender del stack completo de TIAToolbox.

Es un modelo de propósito muy específico, orientado a investigación en patología computacional, con licencia CC-BY-4.0 en pesos y datos, y Apache-2.0 en el código. No es un modelo de lenguaje ni un modelo multimodal general: es un clasificador de imágenes de dominio médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (red neuronal convolucional residual) |
| Parametros totales | 11.190.729 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224 x 224) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente de lenguaje) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento); Apache-2.0 (código) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ResNet18 estándar, una CNN residual de 18 capas con conexiones de salto, adaptada a clasificación de parches histopatológicos. La entrada es un parche RGB de 224 x 224 píxeles a 0,5 mpp, escalado al rango [0, 1] mediante `ToTensor` y sin normalización adicional, siguiendo el preprocesamiento predefinido de TIAToolbox. Los parches de otro tamaño se redimensionan con interpolación bilineal y se recortan al centro a 224 x 224.

El entrenamiento se realizó con TIAToolbox sobre el conjunto NCT-CRC-HE-100K-NONORM (Kather et al., 2019), en su versión sin normalización de color. El loader de TIAToolbox descarga este conjunto como `kather100k-train-nonorm-subset-20k`. Los pesos originales provienen de `TIACentre/TIAToolbox_pretrained_weights` en el commit `eb2f3115`, y la publicación de TysirAI los reempaqueta en safetensors con una interfaz de inferencia propia. No se documentan detalles sobre número de épocas, función de pérdida, aumentos de datos ni uso de técnicas de regularización más allá de lo que indica la model card.

## Capacidades

- Clasificación multiclase de parches histopatológicos de cáncer colorrectal en nueve clases de tejido (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM).
- Salida de logits (`cls:logits`, tensor de forma B x C), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, entero int64, opcional).
- Procesamiento por lotes de imágenes (dimensión B en la entrada y en las salidas).
- Preprocesamiento integrado: redimensionado bilineal y recorte central a 224 x 224 para parches de tamaño distinto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni generación de texto.

## Casos de uso

- Clasificación de parches de biopsias colorrectales en investigación: el modelo permite etiquetar automáticamente parches H&E de 224 x 224 a 0,5 mpp en las nueve clases de tejido, lo que facilita la construcción de mapas de tejido sobre portaobjetos completos (WSI) en estudios de patología computacional.
- Análisis de composición tumoral en cohortes de investigación: al obtener probabilidades por clase, se puede cuantificar la proporción de epitelio tumoral (TUM) frente a estroma (STR), linfocitos (LYM) o tejido normal (NORM) en secciones de cáncer colorrectal.
- Control de calidad de datasets histopatológicos: el clasificador puede detectar parches de fondo (BACK) o detritos (DEB) para filtrar automáticamente regiones no informativas antes de entrenar otros modelos.
- Reproducción de pipelines TIAToolbox en entornos gestionados: al exponer la misma lógica de clasificación que TIAToolbox con una interfaz `tysirai.load(...)`, permite reproducir resultados de estudios previos sin instalar el stack completo de la librería.
- Integración en flujos de preprocesamiento para modelos de visión de mayor tamaño: las etiquetas por parche generadas por este ResNet18 pueden servir como entrada estructurada (mapas de tejido) para modelos posteriores de segmentación o diagnóstico asistido.
- Docencia y validación de métodos de clasificación de tejido: su tamaño reducido (11,2 M de parámetros) y su licencia permisiva lo hacen adecuado para prácticas de patología computacional y para validar implementaciones propias frente a una referencia conocida.
- Evaluación de robustez frente a variaciones de tinción: dado que el entrenamiento usa datos sin normalización de color y el conjunto de test CRC-VAL-HE-7K está normalizado con Macenko, el modelo puede emplearse para estudiar el impacto de la normalización de tinción en el rendimiento de clasificadores de tejido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad respecto al pipeline original de TIAToolbox:

| Salida | atol | rtol |
|---|---|---|
| `cls:logits` | 0.0001 | 0 |
| `cls:probs` | 1e-05 | 0 |

La model card indica que las probabilidades coinciden con el pipeline original dentro de 1,2e-07 en el conjunto de fidelidad. No se proporcionan métricas de precisión, sensibilidad, especificidad, F1 ni AUC sobre NCT-CRC-HE-100K-NONORM o CRC-VAL-HE-7K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote pequeño, dado que el modelo tiene 11,2 M de parámetros (aproximadamente 45 MB en FP32 y 22 MB en FP16). El consumo real vendrá dominado por los parches de entrada y el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere hardware de gama alta. Una RTX 4090, A100 o H100 están sobradamente dimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la interfaz documentada es `tysirai.load("hf://tysirai/TIAToolbox-ResNet18-NCT-CRC@v1")`. Al estar los pesos en safetensors, también puede cargarse con PyTorch estándar si se reconstruye la arquitectura ResNet18. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles. Al tratarse de un ResNet18, la inferencia por parche es del orden de milisegundos en GPU, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/TIAToolbox-ResNet18-NCT-CRC | 11,2 M | Imagen 224 x 224 | Sin métricas publicadas; fidelidad 1,2e-07 frente a TIAToolbox | CC-BY-4.0 (pesos), Apache-2.0 (código) | Hugging Face |
| TIACentre/TIAToolbox_pretrained_weights (resnet18-kather100k) | 11,2 M (mismo origen) | Imagen 224 x 224 | Referencia original del pipeline | Según licencia de los datos de entrenamiento (CC-BY-4.0) | Hugging Face |
| Otros clasificadores Kather100k (p. ej. ResNet50 o EfficientNet en TIAToolbox) | No disponible en la información proporcionada | Imagen 224 x 224 | No disponible | Según licencia de los datos | TIAToolbox |

La comparativa se limita al ecosistema TIAToolbox porque no se dispone de datos de otros clasificadores de parches histopatológicos en la información proporcionada. El modelo es esencialmente un reempaquetado fiel del ResNet18 de TIAToolbox entrenado sobre Kather100k, por lo que su rendimiento esperado coincide con el de la referencia original.

## Limitaciones y advertencias

- Uso exclusivamente en investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico ni para toma de decisiones médicas.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento sobre NCT-CRC-HE-100K-NONORM sin normalización de color implica que el modelo puede ser sensible a variaciones de tinción entre laboratorios y escáneres.
- Desajuste de dominio en test: el conjunto de test estándar CRC-VAL-HE-7K está normalizado con Macenko, mientras que el entrenamiento usa datos sin normalización, por lo que el rendimiento sobre ese test puede no reflejar el rendimiento en datos del mismo dominio que el entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; sin embargo, el clasificador siempre asigna una de las nueve clases, incluso a parches que no pertenecen a ninguna de ellas, sin mecanismo de rechazo documentado.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: los pesos y los datos de entrenamiento están bajo CC-BY-4.0, lo que exige atribución; el código está bajo Apache-2.0. La model card remite a la política de TIAToolbox sobre licencias de pesos según los datos de entrenamiento.
- Orden de clases: las salidas siguen el orden de `histo/crc` (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM), distinto del orden que usa TIAToolbox (BACK, NORM, DEB, TUM, ADI, MUC, MUS, STR, LYM); es imprescindible mapear correctamente las etiquetas al integrar el modelo.
- Preprocesamiento obligatorio: la entrada debe ser RGB escalada a [0, 1] sin normalización; aplicar normalización adicional alterará las predicciones.
- Sin métricas de rendimiento publicadas: no se han publicado precisión, F1 ni AUC, lo que dificulta evaluar su idoneidad frente a alternativas sin ejecutar una validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet18-NCT-CRC
- Paper de TIAToolbox: Pocock et al., "TIAToolbox as an end-to-end library for advanced tissue image analytics", Communications Medicine, 2022
- Código original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet18-kather100k.pth
- Documentación de pesos preentrenados de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Dataset NCT-CRC-HE-100K-NONORM: Kather et al., 2019 (referenciado en la model card)
