# TamAko783/anomalies-diffusion-andi-60k

## Resumen

ANDi 60k es un modelo de difusión de denoising en espacio de píxeles entrenado para localizar anomalías en resonancia magnética cerebral (secuencia T2, cortes axiales 2D) sin necesidad de etiquetas de lesión. Lo desarrolla *Experimental Machines* como reimplementación independiente de la idea de Frotscher et al. (arXiv:2312.01904), conocida como Aggregated Normative Diffusion: el mapa de anomalía se obtiene agregando la diferencia entre la media posterior del paso inverso del modelo y la que implica la imagen de entrada, sobre pasos de bajo ruido. El problema que aborda es el de la detección no supervisada de anomalías con una garantía honesta de falsos positivos mediante calibración conformal sobre sujetos sanos.

El modelo es deliberadamente pequeño y de bajo coste: una U-Net de 6,43 M de parámetros, slices de 128x128, ruido gaussiano simple (sin ruido piramidal) y 60.000 pasos de entrenamiento. Se entrenó únicamente con 319 escaneos T2 de sujetos sanos del dataset IXI, con preprocesado N4, HD-BET, registro afín a SRI24 y normalización de intensidad por moda de histograma. Es relevante ahora como baseline reproducible y honesto en un área donde abundan las afirmaciones infladas: el propio autor documenta que el modelo no supera de forma clara a un autoencoder de denoising barato (21 veces más rápido) y que el cambio de dominio entre IXI y MSLUB domina los resultados.

El repositorio tiene 0 descargas y 0 likes, el tamaño es de 0.0 GB y las ponderaciones no son cargables sin el paquete `uadcal`, que no está publicado. Es, por tanto, un artefacto de investigación con reproducibilidad parcial: la arquitectura está especificada para reimplementación y el código se ofrece bajo petición a los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusión en espacio de píxeles (denoising diffusion), v-prediction, schedule log-SNR coseno desplazado |
| Parametros totales | 6,43 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, entrada 128x128 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en (metadatos del repositorio; el modelo no procesa texto) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors (`best_model.safetensors`, 25,8 MB, pesos EMA, paso 60000) |

Detalles adicionales de arquitectura: anchura base 32, multiplicadores de canal (1, 2, 2, 3, 4), 2 bloques residuales por nivel, self-attention en 16x16 y 8x8, dropout 0.1 en niveles de 32x32 y menores. Entrenamiento con AdamW, lr 1e-4 constante, batch 32, EMA 0.9995, autocast bf16.

## Arquitectura y entrenamiento

El modelo es una U-Net de difusión de denoising que opera directamente sobre píxeles de cortes axiales T2 de cerebro a 128x128. Usa predicción de velocidad (v-prediction) con un schedule log-SNR coseno desplazado, y ruido gaussiano simple en lugar del ruido piramidal del trabajo original. La puntuación de anomalía se calcula como la diferencia agregada entre la media posterior del paso inverso del modelo y la implícita por la entrada, evaluada en pasos de bajo ruido cada 10 timesteps. Esta es la formulación Aggregated Normative Diffusion (ANDi).

El entrenamiento se realizó sobre 319 escaneos T2 de sujetos sanos de IXI (sitios Guy's, Hammersmith e IOP), con split a nivel de sujeto mediante hash, de modo que ningún sujeto de calibración o test se usó en entrenamiento. El preprocesado incluye corrección de sesgo N4, skull-stripping con HD-BET, registro afín a SRI24, normalización de intensidad por moda de histograma y extracción de cortes axiales centrales a 128x128. Se entrenaron 60.000 pasos continuando desde una ejecución de 20.000 pasos, restaurando red, EMA, optimizador y orden de datos; el RNG de dropout se re-sembró, por lo que no es bit-idéntico a una ejecución ininterrumpida. No se menciona RLHF ni DPO (no aplica a un modelo de difusión de imagen).

La innovación destacable no es arquitectónica sino metodológica: la calibración conformal solo con sujetos sanos para obtener una garantía de tasa de falsos positivos, junto con una auditoría de sesgo por subgrupos. El autor advierte que la implementación es más pequeña que la del paper (128x128 frente a resoluciones mayores, menos pasos, sin ruido piramidal), por lo que los números no son comparables con los publicados.

## Capacidades

- Generación de mapas de anomalía en cortes axiales T2 de RM cerebral preprocesados como los datos de entrenamiento.
- Detección no supervisada: no requiere etiquetas de lesión durante el entrenamiento.
- Localización a nivel de vóxel y de componente de lesión (métricas de AP, AUROC, Dice y recall por componente).
- Calibración conformal con garantía de tasa de falsos positivos sobre población sana (realizada sobre el modelo de 20k, no re-ejecutada para 60k).
- Auditoría de sesgo por subgrupos (sitio, edad, sexo) con metadatos gruesos de IXI.
- Inferencia rápida: 4,86 segundos por volumen en GPU L4.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- No procesa texto ni audio; la etiqueta `en` es solo metadato del repositorio.

## Casos de uso

- Baseline reproducible en investigación de detección de anomalías: sirve como referencia para comparar nuevos detectores no supervisados en RM cerebral T2, con métricas y protocolo de evaluación documentados y código de puntuación disponible bajo petición.
- Estudio de calibración conformal en imagen médica: el modelo y su repositorio de calibración permiten reproducir la metodología de umbral calibrado solo con sanos y medir la tasa real de falsos positivos (0,047 con alpha 0,05 y 0,128 con alpha 0,10 sobre 86 escaneos sanos).
- Análisis coste/beneficio de detectores de difusión: cuantifica el coste computacional (4,86 s/volumen, unas 21 veces más que el autoencoder de denoising) frente a la ganancia marginal en AP y Dice, útil para decidir si merece la pena un detector generativo en un pipeline concreto.
- Auditoría de sesgo y equidad en modelos médicos: el repositorio de calibración incluye el análisis por sitio y grupo demográfico, reutilizable como plantilla metodológica en otros estudios.
- Docencia y formación en difusión aplicada a imagen médica: la arquitectura está completamente especificada (U-Net de 6,43 M de parámetros, multiplicadores de canal, atención, dropout) y el tamaño es manejable para experimentos en hardware modesto.
- Estudio de cambio de dominio entre cohortes: comparar el comportamiento del detector entre IXI (sanos) y MSLUB (lesiones) permite investigar cómo el shift de escáner y población afecta a los mapas de anomalía, un problema central en despliegue clínico real.
- Prototipado de pipelines de segmentación de anomalías: el pipeline declarado es `image-segmentation`, por lo que puede integrarse como etapa de generación de máscaras candidatas en un flujo de investigación, siempre con revisión humana y sin uso clínico.

## Benchmarks y rendimiento

Evaluación sobre 20 escaneos T2 de esclerosis múltiple de MSLUB (Lesjak et al., Neuroinformatics 2017), media sobre escaneos con IC bootstrap del 95% sobre sujetos:

| Metrica | ANDi 60k | ANDi 20k | Baseline DAE | Baseline de intensidad |
|---|---|---|---|---|
| Voxel AP | 0,090 [0,060; 0,123] | 0,084 [0,057; 0,114] | 0,079 [0,036; 0,132] | 0,022 |
| Dice (umbral ajustado en validacion) | 0,125 [0,088; 0,163] | 0,120 [0,084; 0,157] | 0,107 | 0,048 |
| Voxel AUROC | 0,707 | 0,701 | No disponible | 0,655 |
| Recall por componente de lesion | 23,4% | 22,4% | 8,4% | 42,7% |
| Segundos por volumen (GPU L4) | 4,86 | 4,84 | 0,23 | 0,02 |

Comparaciones pareadas documentadas por el autor:

- 60k frente a 20k: AP +0,0056 [+0,0021; +0,0102], Dice +0,0051 [+0,0008; +0,0110]; mejor en 16 y 15 de 20 escaneos respectivamente.
- 60k frente al baseline DAE: AP +0,011 [-0,036; +0,056], Dice +0,018 [-0,032; +0,067] (indistinguible de cero); AUROC a nivel de escaneo +0,107 [+0,067; +0,146]. El modelo de difusión cuesta unas 21 veces más por volumen.
- AP de validación a 10k...60k pasos: 0,070, 0,081, 0,086, 0,087, 0,089, 0,092 (sin plateau).

Calibración conformal (sobre el modelo de 20k, no re-ejecutada para 60k): calibrada en 173 escaneos sanos de IXI y probada en 86 escaneos sanos distintos, tasa de falsos positivos realizada 0,047 (alpha 0,05) y 0,128 (alpha 0,10), ambas dentro de la banda de validez del 99%. Con umbral calibrado en sanos, el detector es casi silencioso en MSLUB (Dice 0,012 con alpha 0,05), probablemente por cambio de dominio, sin testear.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 6,43 M de parámetros y pesos de 25,8 MB, el modelo cabe holgadamente en cualquier GPU consumer; la memoria dominante será la de las activaciones a 128x128, muy inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: el autor reporta 4,86 s por volumen en una GPU L4. Cualquier GPU consumer moderna (RTX 3060 en adelante) debería ser suficiente; no se han publicado mediciones en otras GPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo y la resolución de entrada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusión de imagen). El código de entrenamiento y puntuación (`uadcal`) no está publicado y las ponderaciones no son cargables sin él; el autor ofrece el código bajo petición.
- Latencia y throughput: 4,86 s por volumen en L4 para ANDi 60k; 0,23 s para el baseline DAE y 0,02 s para el baseline de intensidad en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP (voxel) | Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ANDi 60k (este) | 6,43 M | 128x128, T2 axial | 0,090 | 0,125 | CC BY-SA 3.0 | Pesos en HF; codigo bajo peticion |
| ANDi 20k | 6,43 M | 128x128, T2 axial | 0,084 | 0,120 | CC BY-SA 3.0 | Pesos en HF |
| Baseline DAE | No disponible | 128x128, T2 axial | 0,079 | 0,107 | No disponible | Pesos en HF |
| Baseline de intensidad | No aplica | 128x128, T2 axial | 0,022 | 0,048 | No disponible | No disponible |

No se dispone de comparación con otros detectores de anomalía publicados (por ejemplo, el modelo original de Frotscher et al.) en la información proporcionada; el propio autor advierte que sus números no son comparables con los del paper por las diferencias de arquitectura, resolución y pasos de entrenamiento.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico, no está validado para uso clínico y no debe guiar la atención al paciente.
- El cambio de dominio domina los resultados: entrenamiento y calibración en IXI y evaluación en MSLUB, con escáneres y poblaciones distintos; las puntuaciones mezclan shift de dominio con lesiones.
- Evaluación pequeña y estrecha: 20 escaneos de test, una sola enfermedad (esclerosis múltiple) y una sola cohorte de lesiones; la selección de checkpoint sobre 10 escaneos es ruidosa.
- No es evidencia confirmatoria pre-registrada: los resultados se vieron antes de la auditoría de calibración.
- Equidad no establecida: IXI tiene tres sitios (uno con 7 escaneos de test) y metadatos de edad y sexo gruesos; la auditoría no encontró disparidad confirmada, pero una asociación nominal (edad 40-59 frente a menores de 40, ANDi con alpha 0,10, p = 0,009) es exploratoria y no corregida por comparaciones múltiples.
- No supera de forma clara al baseline DAE y cuesta unas 21 veces más por volumen; el recall por componente de lesión es bajo (23,4%) y el baseline de intensidad lo supera en esa métrica (42,7%).
- Fuera de alcance: diagnóstico, triaje, cribado o cualquier decisión clínica; otras secuencias (T1, FLAIR), otras partes del cuerpo, población pediátrica o escaneos con preprocesado distinto.
- No debe interpretarse una región marcada como lesión ni un escaneo no marcado como sano.
- Reproducibilidad parcial: el paquete `uadcal` no está publicado y los pesos no son cargables sin él; la calibración conformal se hizo sobre el modelo de 20k y no se re-ejecutó para 60k.
- Licencia CC BY-SA 3.0: permite uso comercial con atribución y compartir igual, pero el autor restringe explícitamente el uso a investigación y prohíbe aplicaciones clínicas; conviene revisar la compatibilidad con proyectos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TamAko783/anomalies-diffusion-andi-60k
- Modelo ANDi 20k: https://huggingface.co/TamAko783/anomalies-diffusion-andi
- Baseline DAE: https://huggingface.co/TamAko783/anomalies-diffusion-dae-baseline
- Calibración conformal y auditoría de sesgo: https://huggingface.co/TamAko783/anomalies-diffusion-calibration
- Paper de referencia (Frotscher et al.): https://arxiv.org/abs/2312.01904
- Dataset IXI: https://brain-development.org/ixi-dataset/
- Referencia de MSLUB: Lesjak et al., Neuroinformatics 2017 (CC-BY); no se proporciona URL directa en la información disponible.
