# ruwwww/lic-tcm-art-antismooth

## Resumen

LIC-TCM Art Anti-Smooth es un checkpoint de la familia LIC-TCM (Learned Image Compression with Transformer-based Context Modeling) especializado en compresión de imágenes de arte digital, anime e ilustración pintada. Lo publica el usuario ruwwww como un ajuste fino de solo decodificador (`g_s`) sobre el modelo base `tcm_n128_005.pth` de LIC-TCM, un códec neuronal de compresión de imagen con arquitectura transformer. El objetivo es corregir el exceso de suavizado que los códecs neuronales introducen en el lineart nítido y las texturas pictóricas.

El ajuste se realizó sobre 17.836 imágenes de arte digital en parches aleatorios de 512×512 durante 1.500 pasos, empleando una pérdida perceptual anti-suavizado que combina Charbonnier L1, DISTS, Focal Frequency Loss y Sobel Edge Loss. La innovación clave es que solo se modifican 21,1M de los 76,6M de parámetros totales: `g_a`, los hiperpriors y los modelos de entropía permanecen congelados, de modo que no hay deriva de bitrate y la compatibilidad de bitstream es total con el códec estándar.

Es relevante porque permite mejorar la calidad perceptual (reducciones de LPIPS del 17%–35% y de DISTS del 39%–50%) sin coste adicional de BPP y sin romper la interoperabilidad del flujo de compresión existente, algo poco habitual en ajustes finos de códecs neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con context modeling (LIC-TCM, atención Swin con window_size=8) |
| Parametros totales | 76,6M (modelo completo) |
| Parametros activos | No aplica (no es MoE); 21,1M ajustados en `g_s` |
| Longitud de contexto | No aplica (modelo de compresión de imagen) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch, state_dict) |
| Configuracion | N=128, M=320, λ=0.05 |
| Tamano del repo | 0,3 GB |
| Entrada | Parches de 512×512 (múltiplos de 512); tileado a 1024×1024 para imágenes >1536 px |
| Hardware de referencia | GPU de 16 GB de VRAM para tileado a 1024×1024 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LIC-TCM: un autoencoder con transformada de análisis (`g_a`) y síntesis (`g_s`) basada en transformer con atención de ventana tipo Swin (window_size=8), más un modelo de hiperprior y modelos de entropía para la codificación aritmética de latentes. La configuración concreta es N=128 (canales latentes) y M=320, con factor de tasa λ=0.05, correspondiente a un punto de la curva rate-distortion orientado a alta compresión.

El ajuste fino se limita al decodificador `g_s` (21,1M de parámetros de los 76,6M totales). El entrenamiento usó 17.836 imágenes de arte digital (anime y pintura) con parches aleatorios de 512×512 y 1.500 pasos, optimizando la pérdida `1.0 * Charbonnier_L1 + 0.15 * DISTS + 1.5 * FocalFrequencyLoss + 0.25 * SobelEdgeLoss`. La combinación de Focal Frequency Loss y Sobel Edge Loss actúa directamente contra el suavizado de alta frecuencia y los bordes, mientras que DISTS aporta una métrica perceptual profunda. No se menciona uso de RLHF ni DPO, lógico al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Compresión y descompresión de imágenes con códec neuronal entrenado de extremo a extremo.
- Decodificación de bitstreams generados por LIC-TCM estándar (N=128, λ=0.05) con compatibilidad bidireccional total.
- Preservación mejorada de lineart nítido y texturas pictóricas gracias a la pérdida anti-suavizado.
- Procesamiento de imágenes de gran resolución mediante tileado (probado hasta 44 MP en 8 imágenes de test).
- Sin fallos NaN documentados en las pruebas de decodificación realizadas por el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un códec de imagen, no un modelo de lenguaje.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Archivado de arte digital: comprimir ilustraciones y pinturas conservando el detalle de línea y textura, donde los códecs neuronales genéricos tienden a emborronar el trazo fino.
- Pipelines de distribución de contenido anime: servir imágenes comprimidas con el códec estándar LIC-TCM y decodificarlas con este checkpoint para mejorar la calidad percibida sin cambiar el bitstream almacenado.
- Migración incremental en infraestructuras existentes: al ser 100% compatible con bitstreams de LIC-TCM, se puede sustituir únicamente el decodificador sin reencodear el archivo histórico.
- Previsualización de alta calidad en plataformas de ilustración: reducir BPP en las miniaturas y vistas previas manteniendo la nitidez del lineart.
- Investigación en compresión perceptual: servir como baseline de ajuste fino de decodificador con pérdidas perceptuales para comparar con otras estrategias (DISTS, LPIPS, FFL).
- Procesamiento por lotes de galerías de arte: tilear imágenes grandes a 1024×1024 en GPUs de 16 GB para comprimir colecciones completas.
- Evaluación de robustez de códecs: usar los resultados del autor (8 imágenes hasta 44 MP, 0 NaN) como punto de partida para pruebas de estrés en resoluciones extremas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (8 imágenes de test retenidas, sin coste adicional de BPP):

| Metrica | Base LIC-TCM | Art Anti-Smooth | Mejora |
|---|---|---|---|
| LPIPS (8 imágenes) | No disponible el valor absoluto | No disponible el valor absoluto | 17%–35% de reducción |
| DISTS (lineart anime nítido) | 0,0250 | 0,0153 | ~39% de reducción |
| DISTS (ilustración pintada) | 0,0378 | 0,0188 | ~50% de reducción |
| Fallos NaN (8 imágenes, hasta 44 MP) | — | 0 | — |
| Deriva de bitrate | — | 0% | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 16 GB para tileado a 1024×1024 en imágenes de más de 1536 px; imágenes menores pueden procesarse en GPUs con menos memoria ajustando el tile.
- GPU recomendadas: A100, H100 o RTX 4090 para lotes grandes; RTX 3090/4080 viables con tileado a 1024×1024.
- Cabe en GPU de consumo: sí, con tileado; el checkpoint completo ocupa 0,3 GB en disco.
- Opciones de despliegue: PyTorch nativo con el repositorio LIC_TCM; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un códec de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Compatibilidad de bitstream | Licencia |
|---|---|---|---|---|
| LIC-TCM Art Anti-Smooth | 76,6M (21,1M ajustados) | Ajuste fino de decodificador con pérdida anti-suavizado | Total con LIC-TCM N=128 λ=0.05 | MIT |
| LIC-TCM base (tcm_n128_005) | 76,6M | Códec neuronal transformer original | Referencia | No disponible en la información |
| CompressAI (modelos Ballé, Cheng2020) | Variable | Códecs neuronales CNN/transformer | Propia, no intercambiable | No disponible en la información |

No se dispone de datos de otros ajustes finos comparables de LIC-TCM en la información proporcionada.

## Limitaciones y advertencias

- Especializado en arte digital, anime e ilustración; su comportamiento en fotografía natural no está documentado y podría no mejorar respecto al base.
- El ajuste se realizó con solo 1.500 pasos y 17.836 imágenes: posible sobreajuste al dominio artístico.
- Compatibilidad de bitstream garantizada únicamente con la configuración exacta N=128, M=320, λ=0.05; no aplica a otras variantes de LIC-TCM.
- Requiere el código del repositorio jmliu206/LIC_TCM y parchear las entradas a múltiplos de 512 por la atención Swin con window_size=8.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generación de texto; cualquier uso en ese sentido es inválido.
- Licencia MIT permite uso comercial, pero el modelo base LIC-TCM puede tener condiciones propias que conviene verificar.
- Sin métricas absolutas de LPIPS publicadas ni comparación con ground truth PSNR/MS-SSIM, lo que limita la evaluación objetiva.
- Riesgo de artefactos en imágenes fuera de distribución (fotografía, capturas, texto denso) no cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/ruwwww/lic-tcm-art-antismooth
- Repositorio GitHub del ajuste: https://github.com/ruwwww/lic-tcm-art-antismooth
- Repositorio LIC-TCM base: https://github.com/jmliu206/LIC_TCM
