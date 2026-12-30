# nomikos-project/greek-htr-calamari

## Resumen

greek-htr-calamari (v2) es un checkpoint de reconocimiento de texto manuscrito (HTR) especializado en griego antiguo (código de idioma `grc`), publicado por el proyecto nomikos-project. El modelo transcribe recortes de líneas manuscritas ya segmentadas, con foco en manuscritos griegos y bizantinos en el marco del proyecto BibOCR. La versión v2 sustituye el codificador convolucional plano de la v1 por bloques residuales ResNet con BatchNorm (variante `slim`) y añade una normalización de centrado de tinta obligatoria en la fase de inferencia.

Se distribuye en dos pesos equivalentes: `best.pt` (formato PyTorch `bibocr-pytorch-v1`, compatible con consumidores `calamari-pytorch-v1`) y `best.onnx` (opset 17, ancho dinámico). El modelo es muy ligero, con 2,68 M de parámetros y un tamaño de repositorio de 0,1 GB, y se publica el 2026-09-04 con última actualización el 2026-12-29. Su relevancia radica en la escasez de modelos abiertos para HTR de griego antiguo y en su integración directa en pipelines de digitalización de fondos manuscritos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet encoder (stem conv 3×3 + 3 bloques básicos, anchos 40/60/80, adaptador 1×1 a 60) + 2 LSTM bidireccionales (200, dropout 0.3), cabeza CTC |
| Parámetros totales | 2,68 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no aplica ventana de contexto textual; altura de línea fija de 48 px y ancho dinámico) |
| Tipos de cuantización | no disponible (no se han publicado variantes cuantizadas en la información disponible) |
| Idiomas soportados | Griego antiguo (`grc`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`, formato `bibocr-pytorch-v1` / `calamari-pytorch-v1`), ONNX (`best.onnx`, opset 17, `image: (1, time, 48, 1)` float32) |

Otros detalles relevantes: tamaño del conjunto de caracteres CTC de 247 símbolos; etiquetas de la librería `calamari` y `onnx`; pipeline `image-to-text`.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida CNN-RNN con decodificación CTC. El codificador es un ResNet `slim` compuesto por una convolución 3×3 de stem y tres bloques residuales básicos con BatchNorm, con anchos 40, 60 y 80 canales y un adaptador 1×1 que proyecta a 60 canales. La salida del codificador alimenta dos capas LSTM bidireccionales de 200 unidades con dropout de 0,3, cuyas salidas se decodifican con CTC sobre un vocabulario de 247 símbolos. La entrada exige normalización de centrado por columna de tinta (*center-normalized*), un preprocesado obligatorio en inferencia; según la model card, sin él el modelo degrada en decenas de puntos de CER.

El entrenamiento es en dos fases: preentrenamiento sobre el corpus de preentrenamiento griego y posterior ajuste fino sobre el split de finetuning. Se usó tamaño de lote 16, semilla 1, aumento de datos de 5 copias por línea (2 fáciles, 2 suaves, 1 difícil), EMA con factor 0,99 y parada temprana basada en CER de validación. Los datos son los splits reconstruidos en 2026-11. El entrenamiento está registrado en W&B con el run `greek_arch_resnet60_slim_cn_aug_bs16_finetuning_seed1`. No se detalla en la información disponible la naturaleza exacta del preentrenamiento (como RLHF o DPO, no aplicables en un modelo HTR).

## Capacidades

- Transcripción de texto manuscrito griego a partir de recortes de línea ya segmentados.
- Reconocimiento de variedades de griego antiguo y bizantino (etiqueta `byzantine-greek`).
- Integración con la librería `calamari` y exportación a ONNX con ancho dinámico para despliegue en producción.
- Funcionamiento como componente dentro de pipelines OCR/HTR de digitalización de manuscritos (proyecto BibOCR).
- Compatibilidad de pesos con consumidores de la familia `calamari-pytorch-v1` a través del formato `bibocr-pytorch-v1`.
- No incluye soporte de tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Digitalización de manuscritos griegos antiguos en bibliotecas y archivos: tras segmentar las líneas con un paso de detección de layout, el modelo transcribe cada recorte con un CER de referencia de 15,78 %, adecuado para una primera pasada que reduzca el tiempo de catalogación manual.
- Catalogación de colecciones bizantinas: el modelo está entrenado específicamente para griego bizantino, por lo que puede aplicarse a fondos eclesiásticos y colecciones medievales siempre que las líneas estén precortadas.
- Revisión experta en bucle (*expert-in-the-loop*): la salida se somete a corrección humana en herramientas de transcripción; el CER del 15,78 % fija la carga de revisión esperada y permite estimar el coste de anotación.
- Pipelines de investigación filológica: al integrarse como módulo de un flujo mayor, permite generar transcripciones brutas indexables para búsqueda y análisis textual en textos griegos.
- Despliegue en entornos con recursos limitados: con 2,68 M de parámetros y una exportación ONNX de ancho dinámico, cabe en CPU o en GPU de gama baja dentro de servidores de digitalización.
- Creación de corpus de entrenamiento semilla: las transcripciones generadas, tras validación humana, pueden servir para alimentar modelos HTR posteriores o ampliar corpus etiquetados.
- Verificación de otros motores OCR: comparar las salidas de este checkpoint con transcripciones de referencia en griego antiguo ayuda a detectar huecos de cobertura de otros sistemas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente), evaluados sobre el split de test de 23 líneas:

| Métrica | Valor |
|---|---|
| CER (test) | 0.1578 |
| WER (test) | 0.5434 |
| Exact match (test) | 0.0435 |

No se han publicado más resultados de benchmarks en la información disponible. Cabe señalar que el tamaño del conjunto de test (23 líneas) es muy reducido, por lo que la variabilidad estadística de estas métricas puede ser elevada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma concreta para este checkpoint; con 2,68 M de parámetros, el tamaño de los pesos en fp32 es aproximadamente 10,7 MB, umbral fácilmente inferior a 1 GB de memoria en cualquier GPU o incluso en CPU.
- GPU recomendadas: no se especifica ninguno; por su tamaño, el modelo puede ejecutarse en CPU y en GPU de consumo como RTX 3060 o RTX 4090 sin cuellos de botella por memoria.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo, e incluso en dispositivos sin GPU (CPU).
- Opciones de despliegue: `calamari` (librería indicada por el autor), inferencia con PyTorch (`best.pt`) y `onnxruntime` con `best.onnx` (opset 17). No se menciona compatibilidad con vLLM, Ollama ni TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

La información disponible no incluye otros modelos HTR de griego antiguo como alternativa publicada. No obstante, se puede comparar con la versión anterior del mismo modelo:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| greek-htr-calamari v2 | 2,68 M | no aplica (línea de 48 px, ancho dinámico) | CER 0.1578; WER 0.5434; exact match 0.0435 | no disponible | Hugging Face, pesos PyTorch y ONNX |
| greek-htr-calamari v1 | no disponible | no aplica | no disponible | no disponible | archivado bajo la etiqueta `v1-archived` |

No se dispone de datos cuantitativos de terceros en la información proporcionada para comparar frente a otros sistemas HTR de griego antiguo; por tanto, los modelos comparables concretos son "no disponible".

## Limitaciones y advertencias

- Ámbito restringido: el modelo solo transcribe recortes de línea ya segmentados. No realiza detección de línea ni análisis de layout a nivel de página, y no está pensado para folios sin segmentar.
- Normalización obligatoria: la entrada debe estar normalizada con centrado por columna de tinta; sin este preprocesado el CER empeora en decenas de puntos, según el autor.
- Idiomas: entrenado únicamente para griego antiguo (`grc`); no debe esperarse rendimiento en griego moderno ni en otros alfabetos o escrituras.
- Evaluación muy limitada: el conjunto de test tiene 23 líneas y los resultados no están verificados externamente; pueden no reflejar el comportamiento sobre otros manuscritos o estilos.
- Alto WER (0,5434) y escaso exact match (0,0435): el modelo produce transcripciones útiles pero con un nivel de corrección por palabra bajo, lo que exige revisión humana en usos con exigencia documental.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; es necesario consultar al autor antes de desplegarlo en producción.
- Sesgos: no se han documentado en la información disponible; al estar entrenado con fondos concretos, puede tender a favor de los estilos de escritura presentes en esos datos.
- Riesgo de alucinación en HTR: como todo modelo de transcripción, puede generar grafías plausibles pero incorrectas en trazos ilegibles o dañados; conviene marcar confianza y revisar manualmente las zonas de baja certeza.

## Enlaces

- [Hugging Face: nomikos-project/greek-htr-calamari](https://huggingface.co/nomikos-project/greek-htr-calamari)
- [Etiqueta v1-archived (checkpoint v1 retirado)](https://huggingface.co/nomikos-project/greek-htr-calamari/tree/v1-archived)
- [Repositorio de entrenamiento kkkamur07/nomikos (rama training-pipeline)](https://forge.coreweave.com/personal-space-astha/krrishu-mari/runs/ntj0l62h) (enlace W&B aparecido en la model card)
- [Perfil del autor en Hugging Face](https://huggingface.co/nomikos-project)
