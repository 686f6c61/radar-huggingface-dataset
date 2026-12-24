# tysirai/Prov-GigaPath-PCam

## Resumen

Prov-GigaPath-PCam es un clasificador de imágenes de histopatología publicado por tysirai (TysirAI) sobre el encoder Prov-GigaPath, un modelo fundacional de patología digital presentado por Xu et al. en Nature (2024). Resuelve una tarea binaria muy concreta: determinar si el tejido situado en el centro de un parche (patch) de la base de datos PCam contiene tejido metastásico o no.

El modelo se distribuye como un grafo "hosted" de la librería `tysirai`: el encoder Prov-GigaPath permanece congelado y se carga desde su repositorio original (con verificación de SHA-256), mientras que en este repositorio solo se aloja una cabeza lineal de dos clases, ajustada mediante regresión logística de scikit-learn sobre características estandarizadas. El resultado declarado es una precisión de 93,58 % y un AUROC de 98,33 % en el conjunto de test de PCam.

Su relevancia es metodológica: muestra cómo reutilizar un encoder fundacional de patología sin reentrenarlo, añadiendo una sonda lineal ligera con protocolo reproducible. Está orientado a investigación y no a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT (Prov-GigaPath, tipo ViT-B/16) congelado + cabeza de clasificación lineal (regresión logística sobre características estandarizadas) |
| Parametros totales | No disponible (el repo solo aloja la cabeza lineal; los pesos del encoder se cargan externamente) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión por parches; no aplica ventana de texto) |
| Tipos de cuantizacion | No disponible (se menciona ejecución en float16/float32 en el grafo, no cuantizaciones publicadas) |
| Idiomas soportados | No disponibles (tarea de clasificación de imagen, sin salida de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: CC0-1.0 |
| Formato de pesos | safetensors para la cabeza; el encoder externo usa `pytorch_model.bin` desde `prov-gigapath/prov-gigapath` (commit `64f9e26c`) |

## Arquitectura y entrenamiento

El modelo consta de dos piezas. La primera es el encoder `tysirai/Prov-GigaPath@v1`, que reutiliza sin cambios los pesos de `prov-gigapath/prov-gigapath` en el commit `64f9e26c15019f2d4f6d9113c6822f88bb16b01b`; sus pesos no se copian en el repositorio, sino que el grafo los descarga en tiempo de ejecución y comprueba su SHA-256. La segunda es una cabeza lineal de dos clases (tejido metastásico en el centro del parche frente a tejido normal) obtenida con regresión logística de scikit-learn sobre características estandarizadas, con regularización C = 0,0001 y la estandarización plegada dentro de la cabeza.

El entrenamiento de la cabeza se realizó sobre el split de entrenamiento de PCam con 262.144 parches, y la constante C se seleccionó por precisión en el split oficial de validación. El encoder no se actualizó en ningún momento (congelado). El modelo está generado mediante la receta `probe/1` (`src/tysirai/packs/histo/recipes/gigapath-pcam-v1.yaml`), siguiendo el protocolo `histo/pcam@v1`. No consta información sobre campañas de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Clasificación multiclase (en la práctica, binaria de dos etiquetas) de parches de imagen histopatológica.
- Entrada de tipo imagen por lote (tensor de batch B) y salida con logits `Tensor(B, C)`, probabilidades opcionales `Tensor(B, C)` y etiqueta opcional `Tensor(B)` en int64.
- Tarea específica: detección de tejido metastásico en el centro de un parche PCam.
- No soporta generación de texto, razonamiento lingüístico, visión general ni tool calling.
- No dispone de modo de pensamiento ni etiquetas think.
- No es un modelo multilingüe ni procesa lenguaje natural; las salidas son numéricas o etiquetas de clase.

## Casos de uso

- Cribado de parches PCam en investigación: alimentar lotes de parches de 96×96 píxeles y obtener probabilidades de metástasis para estudios epidemiológicos retrospectivos, aprovechando el AUROC declarado de 98,33 %.
- Sonda lineal de referencia en benchmarks de patología: usar el modelo como línea base reproducible al comparar encoders fundacionales de patología sobre el protocolo `histo/pcam@v1`.
- Filtrado previo en pipelines de diapositivas completas: descartar regiones sin sospecha antes de fases más costosas, reduciendo el número de parches que llegan a modelos de mayor resolución.
- Validación de transferibilidad de encoders: comparar la precisión de la cabeza congelada frente a un ajuste fino completo del encoder para justificar o descartar el coste de reentrenamiento.
- Extracción de etiquetas asistidas para curaduría de conjuntos de datos: preetiquetar parches y revisar manualmente los casos de mayor incertidumbre (zona cercana a probabilidad 0,5).
- Análisis de sensibilidad a preprocesado: aplicar variantes de normalización o recorte sobre los mismos parches y medir el impacto en AUROC y balanced accuracy en el split de test.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (procedencia: `tysirai/Histopathology-PCam-Leaderboard-results`, revisión `2026.2`, ejecución `69b7adc00a1d6219`; no verificados por terceros):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| PCam (`tysirai/PatchCamelyon-Cls`, rev. v1) | test | accuracy | 93,58 |
| PCam | test | auroc | 98,33 |
| PCam | test | balanced_accuracy | 93,57 |
| PCam | test | f1_macro | 93,56 |
| histo/pcam@v1 average | revision 2026.2 | accuracy (average) | 93,58 |
| histo/pcam@v1 average | revision 2026.2 | auroc (average) | 98,33 |
| histo/pcam@v1 average | revision 2026.2 | balanced_accuracy (average) | 93,57 |
| histo/pcam@v1 average | revision 2026.2 | f1_macro (average) | 93,56 |

La model card indica un intervalo del 95 % para la precisión entre 0,933 y 0,938. No se han publicado resultados de benchmarks en la información disponible para otros modelos comparados por el autor.

## Requisitos de hardware

- GPU recomendada: el autor señala explícitamente que el modelo está pensado para GPU; no se indican modelos concretos de GPU.
- En CPU, la ejecución en autocast float16 resultó unas diez veces más lenta que en float32 (ViT-B/16 de timm, torch 2.15), y los kernels de precisión reducida de PyTorch han provocado excepciones de instrucción ilegal en algunas CPU (incidencia #403). En CPU hay que fijar el `dtype` del nodo `enc` a float32.
- VRAM estimada: no disponible (no se publican tamaños de pesos en el repositorio; el encoder externo pesa más de cero y se descarga aparte).
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante la librería `tysirai` (`tysirai.load("hf://tysirai/Prov-GigaPath-PCam@v1")`).
- Latencia y throughput: no disponibles, salvo la observación cualitativa de la penalización en CPU descrita arriba.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en PCam | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/Prov-GigaPath-PCam | Clasificador de parches histopatológicos (encoder congelado + sonda lineal) | No disponible | No aplica | accuracy 93,58; AUROC 98,33 (declarado) | Apache-2.0 (pesos y código); datos CC0-1.0 | Hub de Hugging Face, pesos del encoder cargados desde repo con acceso restringido |
| prov-gigapath/prov-gigapath | Encoder fundacional de patología (no clasificador específico de PCam) | No disponible | No aplica | No disponible como clasificador PCam | Apache-2.0 | Repositorio con acceso restringido (requiere aceptar términos y token) |
| Otros clasificadores de PCam | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación; no está destinado a diagnóstico clínico.
- Sesgos conocidos no documentados; el modelo hereda los sesgos de los datos de preentrenamiento no divulgados de Prov-GigaPath y del conjunto PCam.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí hay riesgo de falsos positivos y falsos negativos en la clasificación; el AUROC de 98,33 % no elimina errores en la zona de decisión.
- La métrica declarada procede de una ejecución no verificada por terceros (`verified: false` en la model card).
- La tarea está restringida a parches de PCam con evaluación en el centro del parche; no generaliza sin evaluación a otras resoluciones, tinciones o conjuntos de datos.
- El modelo no procesa texto ni otros idiomas; no dispone de ventana de contexto ni de generación.
- Los pesos del encoder no se alojan en este repositorio: dependen de que `prov-gigapath/prov-gigapath` siga disponible en el commit `64f9e26c` y de aceptar sus términos en el Hub con un token de Hugging Face válido.
- El repositorio tiene un tamaño de 0,0 GB, por lo que solo contiene la cabeza lineal; no se puede usar sin descargar el encoder externo.
- La cuantización no está documentada: no hay pesos GGUF ni versiones cuantizadas para despliegue en consumidor.
- En CPU hay riesgo de fallo por instrucciones ilegales con precisión reducida; hay que forzar float32.

## Enlaces

- Hugging Face: <https://huggingface.co/tysirai/Prov-GigaPath-PCam>
- Dataset de resultados del leaderboard: <https://huggingface.co/datasets/tysirai/Histopathology-PCam-Leaderboard-results/tree/2026.2>
- Dataset de entrenamiento: <https://huggingface.co/datasets/tysirai/PatchCamelyon-Cls>
- Repositorio del encoder original: <https://huggingface.co/prov-gigapath/prov-gigapath>
- Pesos del encoder (commit `64f9e26c`): <https://huggingface.co/prov-gigapath/prov-gigapath/resolve/64f9e26c15019f2d4f6d9113c6822f88bb16b01b/pytorch_model.bin>
- Código original: <https://github.com/prov-gigapath/prov-gigapath>
- Paper: Xu et al., A whole-slide foundation model for digital pathology from real-world data, Nature 2024
- Receta del probe: `src/tysirai/packs/histo/recipes/gigapath-pcam-v1.yaml` (referenciada en la model card, sin URL pública)
