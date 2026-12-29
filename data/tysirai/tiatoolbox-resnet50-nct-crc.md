# tysirai/TIAToolbox-ResNet50-NCT-CRC

## Resumen

TIAToolbox-ResNet50-NCT-CRC v2 es un modelo de clasificación de imágenes histopatológicas publicado por TysirAI (usuario `tysirai`) que reconstruye un pipeline de TIAToolbox basado en ResNet-50. Clasifica parches de tejido colorrectal teñido con H&E en nueve clases tisulares (epitelio tumoral, estroma, linfocitos, mucina, músculo, tejido adiposo, fondo, detritos y tejido normal) a 224 x 224 píxeles y 0,5 mpp. Se entrenó con el conjunto NCT-CRC-HE-100K-NONORM (Kather et al., 2019).

El modelo no aporta pesos nuevos: es un paquete de reconstrucción que, en la primera carga, descarga los pesos originales de TIACentre (`resnet50-kather100k.pth`) y genera un `model.safetensors` con idéntico SHA-256. Su interés radica en la reproducibilidad y en la interfaz uniforme de la librería `tysirai` (entrada `images`, salidas `cls:logits`, `cls:probs`, `cls:label`), con fidelidad verificada frente al pipeline original (diferencia de probabilidades de 0,0e+00).

Es relevante para equipos de patología computacional que necesitan un clasificador base de tejido colorrectal rápido de desplegar en CPU, con licencias permisivas (código Apache-2.0, pesos y datos CC-BY-4.0), siempre con fines de investigación y no de diagnóstico clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN de 50 capas con conexiones residuales) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (imagen, entrada 224 x 224 RGB) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 para pesos y datos de entrenamiento; Apache-2.0 para código |
| Formato de pesos | `model.safetensors` (generado al primer carga desde `resnet50-kather100k.pth` original) |

Datos adicionales: tamaño del repositorio 0,1 GB, 716 descargas, pipeline `image-classification`, 9 clases de salida en el orden ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM.

## Arquitectura y entrenamiento

ResNet-50, una red convolucional cuyos bloques con conexiones residuales mediante atajos de identidad permiten entrenar 50 capas sin degradación del gradiente. La cabeza de clasificación produce logits para nueve clases. El preprocesado definido por TIAToolbox escala los píxeles RGB a [0, 1] con `ToTensor` sin normalización; cualquier parche de otra dimensión se redimensiona (bilineal) y se recorta centralmente a 224 x 224.

El entrenamiento emplea NCT-CRC-HE-100K-NONORM (100 000 parches, 224 x 224, 0,5 mpp, sin normalización de tinción); la carga de TIAToolbox usa además una submuestra de 20 000 parches (`kather100k-train-nonorm-subset-20k`). Este modelo no incorpora pesos refinados: v2 elimina la copia local de los pesos originales de v1 y los descarga en la primera carga, produciendo el mismo `model.safetensors` (mismo SHA-256). La fidelidad frente al pipeline de TIAToolbox es exacta: tolerancia `atol` 1e-4 para logits y 1e-5 para probabilidades, con desviación medida de 0,0e+00.

## Capacidades

- Clasificación multiclase de parches histopatológicos H&E de colon y recto en 9 clases tisulares: ADI (adiposo), BACK (fondo), DEB (detritos), LYM (linfocitos), MUC (mucina), MUS (músculo), NORM (tejido normal), STR (estroma) y TUM (epitelio tumoral).
- Entrada de imagen RGB en formato tensor `(B, 3, H, W)`; salida de logits `(B, 9)`, probabilidades opcionales y etiqueta entera opcional.
- Procesamiento por lotes (`batch` en la dimensión B).
- Inferencia en CPU: los probados del autor se ejecutaron con `tysirai` 0.1.8 en CPU.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüe.

## Casos de uso

- Clasificación de parches en pipelines de investigación de patología computacional: como paso de segmentación tisular para cuantificar proporciones de estroma, linfocitos o epitelio tumoral en secciones digitalizadas.
- Etiquetado automático de datasets histopatológicos: generar etiquetas preliminares de 9 clases sobre parches H&E para anotación posterior por patólogo humano.
- Control de calidad de preparaciones: identificar clases de fondo (`BACK`) o artefactos/detritos (`DEB`) para descartar parches inválidos antes de análisis aguas abajo.
- Análisis de infiltración inmune: extraer la proporción de parches `LYM` en regiones de interés para estudios correlacionales con biomarcadores.
- Benchmarking y validación de librerías: el modelo sirve como referencia reproducible con grados de tolerancia definidos (atol 1e-4 en logits) para verificar implementaciones de TIAToolbox.
- Prototipado en entornos sin GPU: al ejecutarse en CPU con pesos ligeros descargados bajo demanda, permite demostraciones y pruebas de concepto en portátiles o contenedores sin acelerador.
- Base para fine-tuning: los pesos ResNet-50 preentrenados en NCT-CRC-HE-100K-NONORM pueden ajustarse a tareas histopatológicas adyacentes (por ejemplo, clasificación binaria tumor/no tumor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente documenta una verificación de fidelidad numérica frente al pipeline original de TIAToolbox (coincidencia de probabilidades de 0,0e+00, `atol` 1e-4 en logits y 1e-5 en probabilidades). El ejemplo de la model card sobre una imagen individual no se presenta como evidencia de rendimiento.

## Requisitos de hardware

- Inferencia en CPU: validada por el autor con `tysirai` 0.1.8; viable para lotes pequeños y demostraciones.
- VRAM estimada para GPU: no disponible; el tamaño del repositorio es de 0,1 GB (el contenedor, sin pesos hasta la primera carga) y el recuento de parámetros no está verificado en la información proporcionada.
- GPU recomendadas: no disponibles; dada la arquitectura ResNet-50, cualquier GPU con soporte CUDA debería ejecutar inferencia, aunque no hay datos oficiales de latencia o throughput.
- Opciones de despliegue: librería `tysirai` (carga desde Hugging Face con `tysirai.load("hf://tysirai/TIAToolbox-ResNet50-NCT-CRC@v2")`); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de fichas detalladas de modelos comparables en la información proporcionada, por lo que no es posible construir una tabla comparativa con cifras verificadas. Como referencias de linaje se citan:

| Modelo / referencia | Tipo | Datos de entrenamiento | Licencia | Estado comparativo |
|---|---|---|---|---|
| TIAToolbox-ResNet50-NCT-CRC (este) | Clasificador de tejidos colorrectal, 9 clases | NCT-CRC-HE-100K-NONORM | Pesos CC-BY-4.0, código Apache-2.0 | Modelo base de la comparativa |
| Original TIAToolbox `resnet50-kather100k` | Mismo modelo, pesos originales | NCT-CRC-HE-100K-NONORM | Según licencia de los datos de TIAToolbox | Resultados no disponibles |
| Otros clasificadores sobre NCT-CRC-HE-100K | Arquitecturas variables | NCT-CRC-HE-100K | Variables | No disponibles |

## Limitaciones y advertencias

- Solo para investigación: la propia model card indica "research use only; not for diagnosis". No debe usarse para decisiones clínicas ni diagnóstico.
- Desajuste de tinción en evaluación: el conjunto de entrenamiento no está normalizado (NCT-CRC-HE-100K-NONORM), mientras que el conjunto de validación de referencia de TIAToolbox (CRC-VAL-HE-7K) está normalizado con Macenko; el color difiere entre entrenamiento y prueba.
- Orden de etiquetas distinto: las salidas siguen el orden de `histo/crc` (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM), mientras que TIAToolbox usa BACK, NORM, DEB, TUM, ADI, MUC, MUS, STR, LYM. Integrar el modelo sin remapear produce etiquetas mal interpretadas.
- Preprocesado específico: el input debe escalarse a [0, 1] sin normalización; otros pipelines de normalización (media/desviación) alterarán los resultados.
- Dependencia de descarga externa: v2 no incluye los pesos; la primera carga necesita acceso a Hugging Face para bajar `resnet50-kather100k.pth`. Entornos sin red o con restricciones de descarga quedarán bloqueados (v1 o releases de `tysirai` anteriores a v0.1.6 cargan v1).
- Riesgo de alucinación en contexto clínico: como clasificador estadístico sobre parches aislados, puede producir etiquetas erróneas en artefactos, tinciones atípicas o tejidos fuera de la distribución de entrenamiento; no se documenta calibración ni umbral de confianza.
- Sesgos conocidos: no se documentan en la información disponible; al entrenar solo con colorrectal H&E, el dominio aplicable queda restringido a ese tejido y modalidad.
- Restricciones de licencia: pesos y datos CC-BY-4.0 permiten uso comercial con atribución; el código subyacente de TIAToolbox es Apache-2.0. La restricción de "solo investigación" procede de la model card del autor, no de la licencia CC en sí.
- Sin garantías de rendimiento: no hay métricas publicadas (precisión, F1, AUC) en el conjunto NCT-CRC-HE-100K ni en CRC-VAL-HE-7K.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet50-NCT-CRC
- Paper de TIAToolbox: Pocock et al., "TIAToolbox as an end-to-end library for advanced tissue image analytics", Communications Medicine, 2022.
- Código original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet50-kather100k.pth
- Documentación de licencias de pesos de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Ejemplo de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- README de muestras y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
