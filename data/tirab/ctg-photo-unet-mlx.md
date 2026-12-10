# tirab/ctg-photo-unet-mlx

## Resumen

TinyCTGUNet v2 es un modelo de segmentación semántica de imágenes muy ligero (1,96 MB) publicado por Avi Barit (Universidad de Witwatersrand, Johannesburgo) bajo licencia Apache 2.0. Su función concreta es convertir fotografías tomadas con un teléfono móvil de tiras de cardiotocografía (CTG) impresas en papel térmico —fabricadas por Edan F3, Philips M1911A y Huntleigh— en trazas digitales rectificadas de frecuencia cardiaca fetal (FHR) y tono uterino (TOCO) muestreadas a 4 Hz. Resuelve un problema de digitalización en entornos clínicos con recursos limitados: permite pasar de una foto improvisada a una señal utilizable sin escáner ni hardware dedicado.

El modelo se distribuye en formato MLX, optimizado para Apple Silicon, y emplea una arquitectura U-Net con cinco clases semánticas (fondo, panel de rejilla FHR, panel de rejilla TOCO, tinta de traza FHR y tinta de traza TOCO). La inferencia declarada por el autor se sitúa en torno a 130–240 ms por imagen. Está pensado para funcionar junto a un intérprete LLM en dispositivo, `tirab/medgemma2-e4b-ctg-mlx-4bit`, que consumiría las señales extraídas.

La relevancia actual radica en su enfoque de despliegue local en hardware de consumo y en su mecanismo explícito de abstención segura: cuando la imagen es irrecuperable (deslumbramiento, desenfoque de movimiento), el sistema devuelve una etiqueta de rechazo en lugar de una lectura errónea, comportamiento verificado formalmente en TLA+ según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (segmentación semántica, 5 clases) |
| Parametros totales | no disponible (peso del repo: 1,96 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato MLX) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (librería `mlx`, orientado a Apple Silicon) |

## Arquitectura y entrenamiento

La model card describe una U-Net de segmentación semántica con cinco clases: fondo (habitación, chasis de impresora, cesta de cables, mano, cuadrados negros en Z), panel de rejilla térmica FHR (rango 50–210 bpm), panel de rejilla térmica TOCO (rango 0–100), tinta de traza FHR y tinta de traza TOCO. La salida se somete a una rectificación de panel curvo para producir las formas de onda a 4 Hz. El modelo está empaquetado con la librería MLX para ejecución en Apple Silicon.

No se especifican en la información disponible el número de parámetros, el volumen de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de segmentación). Tampoco se detalla la función de pérdida ni el esquema de aumento de datos. La validación reportada incluye valores de Dice por clase (0,990 para el panel FHR, 0,984 para el panel TOCO, 0,905 para la tinta FHR y 0,904 para la tinta TOCO), lo que sugiere un ajuste fino supervisado sobre imágenes anotadas.

## Capacidades

- Segmentación semántica de cinco clases sobre fotografías de tiras CTG en papel térmico.
- Rectificación de panel curvo para corregir la perspectiva de la fotografía.
- Extracción de trazas FHR y TOCO a 4 Hz a partir de la imagen segmentada.
- Detección de imágenes no utilizables con abstención segura (etiqueta `ABSTAIN_RETAKE_REQUIRED`).
- Ejecución en dispositivo sobre Apple Silicon mediante MLX, sin dependencia de servidores externos.
- Integración prevista con un LLM intérprete (`tirab/medgemma2-e4b-ctg-mlx-4bit`) para el análisis posterior de las señales.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de segmentación.

## Casos de uso

- Triaje obstétrico en entornos con recursos limitados: un profesional fotografía la tira CTG con su móvil y el modelo extrae las trazas FHR y TOCO en 130–240 ms, permitiendo una revisión rápida sin escáner.
- Digitalización retrospectiva de archivos en papel: conversión por lotes de tiras térmicas almacenadas en historiales clínicos a señales digitales consultables y auditables.
- Segunda lectura asistida: el modelo genera una representación digital de la tira que un LLM en dispositivo puede interpretar según criterios FIGO, como apoyo a la decisión clínica.
- Control de calidad de capturas: el mecanismo de abstención segura descarta automáticamente fotografías con deslumbramiento o desenfoque, evitando lecturas erróneas en producción.
- Formación y docencia: uso en simulaciones donde se comparan lecturas manuales de tiras con la extracción automática para calibrar a residentes.
- Investigación clínica: extracción estandarizada de variables FHR y TOCO a partir de fotografías para construir series temporales en estudios retrospectivos.
- Despliegue en portátiles Apple: al ejecutarse en MLX, puede integrarse en aplicaciones de escritorio o móviles sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 72 fotografías de estrés en sala, tomadas de 12 tiras con cordón umbilical cuarentenadas del conjunto CTU-UHB:

| Escenario | MAE (bpm) | Coincidencia FIGO |
|---|---|---|
| Inclinación de perspectiva + escritorio | 1,83 | 11/12 |
| Sombra + iluminación cálida de sala | 1,67 | 11/12 |
| Rejilla verde GE + tinta desvaída | 1,08 | 11/12 |
| Anotaciones manuscritas de matrona | 1,50 | 11/12 |
| Deslumbramiento severo + desenfoque de movimiento | no aplica | 12/12 abstención segura |

El autor indica que el baseline en el escenario de inclinación y escritorio arrojaba un MAE de 43,08 bpm, frente a los 1,83 bpm del modelo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no proceden para esta tarea.

## Requisitos de hardware

- VRAM estimada: no disponible; el peso del repositorio es de 1,96 MB, por lo que la huella de memoria es mínima.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y posteriores) mediante la librería MLX.
- Cabe holgadamente en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Despliegue: MLX (`mlx`), sin soporte declarado para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia declarada: 130–240 ms por imagen en el hardware del autor.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyCTGUNet v2 (este) | U-Net MLX | 1,96 MB | Segmentación de tiras CTG | Apache 2.0 | Hugging Face |
| Alternativas de segmentación médica genérica (p. ej. nnU-Net) | U-Net / variantes | no disponible | Segmentación médica general | variable | Repositorios académicos |
| Modelos OCR/documento genéricos | no disponible | no disponible | Digitalización de documentos | variable | no disponible |

No se dispone de información sobre modelos directamente comparables para la digitalización de tiras CTG en la documentación proporcionada; la comparativa anterior es orientativa y los datos de las alternativas no están confirmados en esta ficha.

## Limitaciones y advertencias

- Modelo de nicho: solo cubre tiras CTG de los modelos Edan F3, Philips M1911A y Huntleigh; el rendimiento fuera de esos formatos no está documentado.
- Entrenado y validado sobre un conjunto limitado (12 tiras CTU-UHB y 72 fotografías de estrés); la generalización a otras condiciones de iluminación, papel o impresoras no está garantizada.
- Riesgo de alucinación estructural: aunque el modelo incluye abstención segura, una segmentación incorrecta no detectada podría producir trazas erróneas; se recomienda validación humana en contextos clínicos.
- No es un dispositivo médico certificado; su uso en decisiones clínicas requiere supervisión profesional y validación regulatoria adicional.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar las condiciones de los datos de validación (CTU-UHB) para su reutilización.
- Sin soporte multilingüe ni de texto: no puede sustituir a un LLM; depende del modelo intérprete emparejado para el análisis semántico.
- No se especifican sesgos demográficos, pero al tratarse de imágenes de tiras físicas, la variabilidad de impresoras y papel puede introducir sesgos de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/ctg-photo-unet-mlx
- LLM intérprete emparejado (4 bits): https://huggingface.co/tirab/medgemma2-e4b-ctg-mlx-4bit
- LLM intérprete en BF16: https://huggingface.co/tirab/medgemma2-e4b-ctg
- ORCID del autor: https://orcid.org/0009-0007-2967-4825
- Conjunto de datos CTU-UHB (referenciado en la validación): no disponible en la información proporcionada.
