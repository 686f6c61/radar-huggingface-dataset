# PierreGtch/eeg-fm-masking_mae_rall_L8

## Resumen

eeg-fm-masking_mae_rall_L8 es un codificador de electroencefalografía (EEG) preentrenado por Pierre Guetschel (PierreGtch), publicado como parte del estudio *What masking geometry works best for EEG foundation models?* (arXiv:2609.33487). Se trata de un modelo fundacional de EEG entrenado con un esquema de autoencoder enmascarado (MAE): el codificador procesa únicamente los parches no enmascarados y un decodificador ligero reconstruye la señal original de los parches ocultos. El objetivo es aprender representaciones generales de señales EEG que puedan transferirse a tareas downstream mediante un codificador congelado y una sonda simple.

Este checkpoint concreto pertenece a una familia de 58 codificadores entrenados con una receta idéntica en la que solo varía la geometría del enmascaramiento (5 radios espaciales × 6 longitudes temporales × 2 marcos de preentrenamiento). En este caso, el radio espacial es "all" (todos los canales) y la longitud temporal es de 8 parches. El codificador tiene 12,69 millones de parámetros y se distribuye como pesos safetensors del codificador, sin el decodificador MAE, que es lo que se evaluó en el artículo.

La relevancia del modelo es metodológica: permite aislar el efecto de la geometría del enmascaramiento sobre la calidad de las representaciones EEG, un aspecto poco explorado en la literatura de modelos fundacionales para neuroimagen. La licencia CC-BY-4.0 facilita su uso y redistribución, aunque el autor recomienda otras variantes (r = 9 cm, L = 2) por obtener mejores resultados downstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizador de parches (MAE, autoencoder enmascarado) |
| Parámetros totales | 12.692.096 (codificador) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como contexto textual; ventana de entrada de parches de 1 s a 200 Hz (200 muestras, solapamiento de 20 muestras) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de señales EEG, no de texto) |
| Licencia | CC-BY-4.0 (pesos); código MIT |
| Formato de pesos | safetensors (codificador únicamente; checkpoints intermedios en epoch_01/ … epoch_09/) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de autoencoder enmascarado (MAE) adaptado a señales EEG. La señal se divide en parches de 1 segundo (200 muestras a 200 Hz, con un solapamiento de 20 muestras), que se tokenizan y se pasan a un transformer. Durante el preentrenamiento, el codificador solo ve los parches no enmascarados (con `pct_unmasked = 0.45`) y un decodificador ligero reconstruye la señal cruda de los parches ocultos. En este checkpoint, el enmascaramiento abarca todos los canales (r = all) y 8 parches temporales (L = 8). El modelo es agnóstico al montaje: acepta cualquier número y conjunto de canales siempre que cada uno tenga una posición 3D en metros.

El preentrenamiento se realizó sobre el subconjunto de licencia abierta del corpus REVE (323 grabaciones), con 10 épocas en 2 GPUs H100, batch size de 600 por GPU, learning rate de 0,00024 (warm-up de 3080 pasos, valor final 1e-06) y weight decay de 0,01. No se menciona RLHF ni DPO, al no tratarse de un modelo de lenguaje. El repositorio incluye los checkpoints de final de época 1 a 9 en subcarpetas, además del checkpoint final de la época 10 en la raíz.

## Capacidades

- Extracción de características de señales EEG: genera representaciones contextuales a partir de ventanas de señal, pensadas para alimentar sondas downstream (regresión ridge o clasificación).
- Agnóstico al montaje: admite cualquier número y disposición de canales EEG, siempre que cada canal tenga una posición 3D en metros.
- Procesamiento de parches temporales de 1 s con solapamiento, lo que permite modelar dependencias temporales dentro de la ventana de entrada.
- Preentrenamiento autosupervisado: no requiere etiquetas para producir representaciones.
- Compatibilidad con OpenEEGBench: se integra como backbone preentrenado mediante `PretrainedBackbone`.
- No soporta tool calling, function calling, agentes, generación de texto, visión ni audio: es un modelo exclusivamente de representación de EEG.

## Casos de uso

- Clasificación de estados de sueño: el modelo puede usarse como extractor de características congelado sobre registros de isruc-sleep, donde alcanza una precisión balanceada de 0,616 ± 0,002 con una sonda ridge, adecuado para pipelines de análisis de sueño a gran escala.
- Detección de crisis epilépticas: sobre el dataset chbmit obtiene 0,866 ± 0,023 de precisión balanceada, lo que lo hace útil como base para sistemas de alerta temprana en monitorización continua.
- Detección de artefactos y eventos anómalos en EEG: sobre tuev alcanza 0,897 ± 0,044, lo que permite integrarlo en herramientas de control de calidad de registros clínicos.
- Investigación en biomarcadores de depresión: sobre mdd_mumtaz2016 obtiene 0,822 ± 0,013, útil como extractor en estudios que buscan correlatos electrofisiológicos de trastornos del estado de ánimo.
- Análisis de carga cognitiva y aritmética mental: sobre arithmetic_zyma2019 logra 0,667 ± 0,010, aplicable a interfaces cerebro-computador experimentales.
- Evaluación comparativa de geometrías de enmascaramiento: al ser uno de 58 modelos con receta idéntica, sirve como pieza de control en experimentos que aíslan el efecto de r y L sobre la calidad de las representaciones.
- Base para fine-tuning en tareas con pocas etiquetas: el codificador congelado más una sonda lineal o ridge permite prototipar clasificadores EEG con coste computacional bajo.

## Benchmarks y rendimiento

Resultados con codificador congelado y sonda ridge sobre 12 datasets de OpenEEGBench (5 semillas; precisión balanceada para clasificación y R² para seed-vig):

| Dataset | Métrica | Resultado (media ± sd) |
|---|---|---|
| arithmetic_zyma2019 | precisión balanceada | 0,667 ± 0,010 |
| bcic2020-3 | precisión balanceada | 0,282 ± 0,009 |
| bcic2a | precisión balanceada | 0,380 ± 0,008 |
| chbmit | precisión balanceada | 0,866 ± 0,023 |
| faced | precisión balanceada | 0,285 ± 0,005 |
| isruc-sleep | precisión balanceada | 0,616 ± 0,002 |
| mdd_mumtaz2016 | precisión balanceada | 0,822 ± 0,013 |
| physionet | precisión balanceada | 0,529 ± 0,005 |
| seed-v | precisión balanceada | 0,270 ± 0,003 |
| seed-vig | R² | -0,341 ± 0,013 |
| tuab | precisión balanceada | 0,754 ± 0,013 |
| tuev | precisión balanceada | 0,897 ± 0,044 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos fundacionales de EEG en estos mismos datasets; el artículo original es la referencia para dicha comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: el codificador tiene 12,69 M de parámetros; en fp32 ocupa aproximadamente 51 MB de pesos, y en fp16 unos 25 MB. La VRAM real depende del tamaño del lote y de la longitud de la señal de entrada, pero es holgada en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia; para preentrenamiento o fine-tuning se usaron 2 × H100 con batch de 600 por GPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares, incluso con lotes grandes.
- Opciones de despliegue: al ser un modelo PyTorch con safetensors, se carga con `safetensors.torch.load_file` y el wrapper `ContextualEncoderBenchmarkWrapper` del paquete `eeg-fm-masking`; también es compatible con OpenEEGBench como backbone. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Marco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eeg-fm-masking_mae_rall_L8 | 12,69 M | Parches de 1 s a 200 Hz | MAE, r = all, L = 8 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_mae_r9cm_L2 | no disponible | Parches de 1 s a 200 Hz | MAE, r = 9 cm, L = 2 | CC-BY-4.0 | Hugging Face |
| eeg-fm-masking_jepa_r9cm_L2 | no disponible | Parches de 1 s a 200 Hz | JEPA, r = 9 cm, L = 2 | CC-BY-4.0 | Hugging Face |

Las dos alternativas pertenecen a la misma familia de 58 modelos y comparten receta de entrenamiento; el artículo recomienda las variantes con r = 9 cm y L = 2 por su mejor rendimiento downstream. No se dispone en la información proporcionada de comparaciones con modelos fundacionales de EEG de otros autores.

## Limitaciones y advertencias

- Este checkpoint concreto no es el recomendado por el autor: el artículo sugiere las variantes r = 9 cm, L = 2, que obtienen mejores resultados downstream.
- Los pesos publicados incluyen solo el codificador; el decodificador MAE no se distribuye, por lo que no es posible reproducir la tarea de reconstrucción directamente con estos pesos.
- El rendimiento en varios datasets es bajo: bcic2020-3 (0,282), faced (0,285) y seed-v (0,270) están cerca del azar, y seed-vig presenta un R² negativo (-0,341), lo que indica que las representaciones no capturan bien esa tarea.
- Requisitos de entrada estrictos: muestreo a 200 Hz, unidades en voltios (el wrapper aplica factor 1e+06 y escalado `median_std_clip` con clip en σ = 15) y posiciones de canal en metros. No debe estandarizarse la señal antes de pasarla al wrapper.
- El modelo es agnóstico al montaje, pero exige que todos los canales tengan posición 3D; canales sin localización no pueden procesarse.
- Riesgo de sesgo: el preentrenamiento usa el subconjunto abierto del corpus REVE (323 grabaciones), por lo que la cobertura de poblaciones, dispositivos y patologías es limitada y puede no generalizar a dominios clínicos distintos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el código asociado es MIT. No se documentan restricciones adicionales de uso.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PierreGtch/eeg-fm-masking_mae_rall_L8
- Artículo: https://arxiv.org/abs/2609.33487
- Sitio web del proyecto: https://pierregtch.github.io/eeg-fm-masking
- Código: https://github.com/PierreGtch/eeg-fm-masking
- Colección con los 58 modelos: https://huggingface.co/collections/PierreGtch/eeg-fm-masking-6ab912b6a03bba1348fc7366
- Variante recomendada MAE (r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_mae_r9cm_L2
- Variante recomendada JEPA (r = 9 cm, L = 2): https://huggingface.co/PierreGtch/eeg-fm-masking_jepa_r9cm_L2
- Registro de entrenamiento (W&B): https://wandb.ai/pierregtch/chan-inv-clf/runs/c9pyckaw
