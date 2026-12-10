# PierreGtch/eeg-fm-masking_jepa_r9cm_L33

## Resumen

eeg-fm-masking_jepa_r9cm_L33 es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (PierreGtch) como parte de un estudio sistemático sobre geometrías de enmascaramiento en modelos fundacionales de EEG. El modelo forma parte de una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría de la máscara: 5 radios espaciales por 6 longitudes temporales por 2 marcos de aprendizaje autosupervisado. Este checkpoint concreto corresponde al marco JEPA con radio espacial de 9 cm y longitud temporal de 33 parches.

El modelo resuelve el problema de obtener representaciones generales de señales EEG sin etiquetas, de modo que puedan reutilizarse como extractor de características congelado en múltiples tareas downstream (clasificación de patologías, sueño, carga cognitiva, etc.). Con 12,69 millones de parámetros y una arquitectura transformer sobre parches de 1 segundo, es deliberadamente compacto: el objetivo del trabajo es aislar el efecto de la geometría de enmascaramiento, no maximizar el tamaño.

Es relevante ahora porque los modelos fundacionales de EEG están emergiendo como infraestructura para neurotecnología y diagnóstico asistido, y este trabajo aporta evidencia controlada sobre qué estrategia de enmascaramiento conviene. La licencia CC-BY-4.0 permite redistribuir los pesos, algo poco habitual en este dominio, donde los corpus de entrenamiento suelen tener restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre parches (patch tokeniser + encoder), preentrenamiento JEPA con predictor y profesor EMA |
| Parametros totales | 12.692.096 (codificador publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras); longitud total de contexto no especificada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de senal EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (model.safetensors mas subcarpetas epoch_01 a epoch_09) |

## Arquitectura y entrenamiento

El codificador tokeniza la senal EEG en parches de 1 segundo (200 muestras a 200 Hz, con 20 muestras de solapamiento) y los procesa con un transformer. El preentrenamiento sigue el marco JEPA (joint-embedding predictive architecture): un predictor transforma las representaciones del contexto visible para aproximarlas a las embeddings que un profesor EMA genera sobre los parches enmascarados. A diferencia de otros enfoques autosupervisados, JEPA no emplea regularizador de varianza/covarianza. El enmascaramiento de este checkpoint usa radio espacial r = 9 cm, longitud temporal L = 33 parches y pct_unmasked = 0,45.

Los datos de entrenamiento son el subconjunto con licencia abierta del corpus de preentrenamiento REVE (323 grabaciones), elegido para que los pesos puedan redistribuirse. El entrenamiento duró 10 épocas en 2 GPU H100, con batch de 600 por GPU, learning rate 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay de 0,01. El repositorio incluye checkpoints intermedios de las épocas 1 a 9. El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga posición 3D en metros. La entrada debe estar en voltios y sin estandarizar previamente, ya que el wrapper aplica escalado por ventana con recorte a sigma = 15.

## Capacidades

- Extraccion de caracteristicas de senales EEG: genera embeddings contextuales a partir de ventanas multicanal.
- Clasificacion downstream con sonda ridge sobre caracteristicas congeladas (el uso evaluado en el paper).
- Aprendizaje autosupervisado sin etiquetas: no requiere anotaciones para producir representaciones.
- Independencia de montaje: funciona con cualquier numero y disposicion de electrodos con posicion 3D.
- Soporte de fine-tuning completo o congelado mediante el wrapper de OpenEEGBench.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales; no es un modelo de lenguaje.

## Casos de uso

- Deteccion de anomalias epilepticas: el modelo alcanza 0,841 de balanced accuracy en chbmit y 0,936 en tuev con sonda ridge congelada, lo que lo hace util como extractor en pipelines de cribado de EEG clinico.
- Clasificacion de estados de sueno: con 0,720 en isruc-sleep, puede integrarse en sistemas de estadiaje automatico a partir de registros nocturnos.
- Investigacion en biomarcadores de depresion: 0,821 en mdd_mumtaz2016 sugiere utilidad como base para estudios de trastornos del estado de animo.
- Carga cognitiva y BCI: 0,662 en arithmetic_zyma2019 y 0,430 en bcic2a permiten prototipar interfaces cerebro-computadora basadas en imagineria motora o esfuerzo mental.
- Preentrenamiento base para fine-tuning en dominios con pocos datos: al ser un codificador compacto y con licencia permisiva, sirve como inicializacion en laboratorios con datasets pequenos.
- Extraccion de caracteristicas en produccion embebida: con 12,69 M de parametros, cabe en GPU de consumo e incluso en hardware limitado para inferencia en tiempo casi real.
- Estudio metodologico de estrategias de enmascaramiento: los checkpoints intermedios de las epocas 1 a 9 permiten analizar la evolucion del aprendizaje representacional.

## Benchmarks y rendimiento

Resultados publicados en la model card: codificador congelado, sonda ridge sobre caracteristicas contextuales aplanadas, 12 datasets y 5 semillas. Balanced accuracy para clasificacion, R² para seed-vig.

| Dataset | Metrica | Resultado (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | balanced acc. | 0,662 ± 0,048 |
| bcic2020-3 | balanced acc. | 0,257 ± 0,018 |
| bcic2a | balanced acc. | 0,430 ± 0,018 |
| chbmit | balanced acc. | 0,841 ± 0,085 |
| faced | balanced acc. | 0,264 ± 0,004 |
| isruc-sleep | balanced acc. | 0,720 ± 0,002 |
| mdd_mumtaz2016 | balanced acc. | 0,821 ± 0,037 |
| physionet | balanced acc. | 0,531 ± 0,018 |
| seed-v | balanced acc. | 0,303 ± 0,001 |
| seed-vig | R² | -0,280 ± 0,050 |
| tuab | balanced acc. | 0,788 ± 0,011 |
| tuev | balanced acc. | 0,936 ± 0,027 |

No se han publicado comparaciones numericas directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (12,69 M de parametros, ~51 MB de pesos en fp32); el repo ocupa 0,5 GB por incluir los checkpoints intermedios.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se hizo en 2 x H100, pero la inferencia no requiere ese hardware.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: PyTorch nativo mediante el wrapper ContextualEncoderBenchmarkWrapper del paquete eeg-fm-masking, o PretrainedBackbone de OpenEEGBench. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo de texto).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Marco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_jepa_r9cm_L33 (este) | 12,69 M | JEPA | parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | 12,69 M (misma receta) | JEPA | parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | 12,69 M (misma receta) | MAE | parches de 1 s a 200 Hz | CC-BY-4.0 | Hugging Face |

Las tres variantes comparten arquitectura y receta de entrenamiento; solo cambian la geometria de enmascaramiento y, en su caso, el marco. El paper recomienda r = 9 cm y L = 2, por lo que las variantes L2 son las preferidas por los autores. No se dispone de comparaciones con modelos fundacionales de EEG de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en varios datasets: bcic2020-3 (0,257), faced (0,264) y seed-v (0,303) estan cerca del azar para clasificacion binaria o multiclase, lo que limita su uso directo en esas tareas.
- R² negativo en seed-vig (-0,280): el modelo no captura la variabilidad de la vigilancia en ese conjunto con la sonda evaluada.
- Este checkpoint concreto (L = 33) no es el recomendado por los autores; el paper favorece L = 2.
- Solo se publica el codificador; el predictor JEPA y el profesor EMA no estan incluidos, por lo que no se puede reanudar el preentrenamiento tal cual.
- Requisitos de entrada estrictos: 200 Hz, unidades en voltios, posiciones de canal en metros y sin estandarizacion previa; un preprocesado incorrecto degrada las representaciones.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Sesgos demograficos y de adquisicion: el corpus REVE puede no representar poblaciones ni equipos fuera de su distribucion; no se documentan analisis de sesgo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de extrapolacion incorrecta en montajes o patologias no vistas.
- Licencia CC-BY-4.0 permite uso comercial con atribucion; el codigo es MIT. Verificar la atribucion requerida en productos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L33
- Paper (arXiv:2609.33487): https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Codigo en GitHub: https://github.com/PierreGtch/eeg-fm-masking
- Coleccion con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Run de entrenamiento en W&B: https://wandb.ai/pierregtch/chan-inv-clf/runs/6pryn4us
- Variante recomendada MAE r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Variante recomendada JEPA r9cm L2: https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
