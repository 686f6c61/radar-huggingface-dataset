# tarat122/deltasr

## Resumen

DeltaSR es un modelo de superresolución de vídeo causal (online) con factor de escala ×4, desarrollado por tarat122 (Tarun Tomar) y publicado en Hugging Face bajo licencia MIT. Su particularidad es que el coste computacional se adapta dinámicamente al contenido de la escena: en lugar de procesar todos los píxeles de cada fotograma con la misma carga de cómputo, utiliza neuronas de carga con umbrales aprendidos por canal y compuertas de teselas 4×4 que omiten regiones sin cambios. El modelo escala cada fotograma de 180×320 a 720×1280 en el momento en que llega, sin usar fotogramas futuros.

La arquitectura se basa en redes neuronales de impulsos (spiking neural networks) con un estado recurrente que transporta características y la salida anterior entre fotogramas, de modo que el fondo estático reutiliza su último resultado. Con solo 1,8 millones de parámetros y cuantización de 8 bits en pesos y 10 bits en activaciones desde el primer paso de entrenamiento, está diseñado para inferencia en tiempo real determinista, incluido hardware neuromórfico o event-driven. Existe una variante, DeltaSR-C, ajustada para flujos H.264 que aprovecha los vectores de movimiento y otras señales ya presentes en el decodificador.

El modelo es relevante ahora porque propone un enfoque de eficiencia radical para superresolución en directo: un único parámetro de alertness τ ∈ [1, 8] permite intercambiar calidad por cómputo en tiempo de ejecución sin reentrenar. Está orientado a cámaras fijas (videollamadas, webcams, timbres, vigilancia), donde la mayor parte de la escena permanece estática y el cómputo puede reducirse drásticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (spiking) causal y recurrente con neuronas de carga por canal y compuertas de teselas 4×4 |
| Parametros totales | 1,8 M |
| Parametros activos | no disponible (no es MoE; el cómputo es dinámico por impulsos) |
| Longitud de contexto | no aplica (modelo de vídeo; estado recurrente sobre fotogramas t-1, t-2, t-4) |
| Tipos de cuantizacion | Pesos de 8 bits y activaciones de 10 bits (cuantización consciente desde el primer paso de entrenamiento) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.pt): `deltasr-130k.pt` y `deltasr-c-140k.pt` |

## Arquitectura y entrenamiento

DeltaSR es una red causal de superresolución de vídeo ×4 que procesa cada fotograma antes de leer el siguiente, sin contexto bidireccional. Mantiene un banco de características recurrente con los fotogramas t-1, t-2 y t-4, la salida anterior mostrada, el fotograma de baja resolución previo, los flujos almacenados y el estado de las neuronas de carga por capa. Cada entrada de convolución es una neurona de carga entera que solo emite una actualización cuando su valor cambia por encima de un umbral aprendido por canal; además, una compuerta de teselas 4×4 omite regiones que no han cambiado. El parámetro de alertness τ ∈ [1, 8] controla en tiempo de ejecución cuánto se activan esas neuronas, permitiendo ajustar la calidad frente al cómputo sin reentrenar.

El entrenamiento se realizó sobre el conjunto público REDS (NTIRE 2019), con los clips 240, 245, 250 y 255 reservados como dev (REDS4). DeltaSR se entrenó al 100 % sobre REDS; DeltaSR-C se ajustó con una mezcla del 50 % sobre REDS. Los modelos están entrenados para entradas con downsampling bicúbico de MATLAB ×4 y para H.264 con CRF 23. DeltaSR-C incorpora señales del decodificador H.264 (vectores de movimiento de cuarto de píxel, magnitud de residuo, mapa de validez de bloques inter/skip y flag de fotograma I) exportadas de un FFmpeg 7.1.3 parcheado; cuando no se dispone de ellas, recurre a flujo óptico SPyNet y refresco estático.

## Capacidades

- Superresolución de vídeo causal ×4 en línea (180×320 → 720×1280) sin usar fotogramas futuros.
- Cómputo dinámico guiado por la actividad de la escena: aproximadamente 5 G de multiply-adds por fotograma en escenas vacías, con incremento solo mientras hay movimiento.
- Ajuste de calidad frente a cómputo en tiempo de ejecución mediante el parámetro τ (τ=1 máxima calidad; τ=4 o τ=6 menor cómputo de eventos).
- Procesamiento de flujos H.264 comprimidos (DeltaSR-C) usando vectores de movimiento y priors del códec.
- Reutilización de estado recurrente entre fotogramas para fondos estáticos.
- Orientación a hardware event-driven o neuromórfico, además de GPU estándar con latencia determinista.
- No soporta tool calling, agentes ni capacidades multilingües (es un modelo de visión).

## Casos de uso

- Timbres y cámaras de seguridad con cámara fija: el modelo escala el vídeo en directo y su cómputo cae a unos 5 G de multiply-adds por fotograma cuando la escena está vacía, lo que permite ejecución continua en dispositivos de borde con presupuesto energético limitado.
- Videollamadas y webcams de escritorio: al ser causal y de baja latencia, puede integrarse en el pipeline de captura para entregar 720×1280 en tiempo real sin usar fotogramas futuros.
- Vigilancia con flujos H.264 ya comprimidos: DeltaSR-C aprovecha los vectores de movimiento del decodificador para mejorar la calidad sin un coste adicional de estimación de flujo.
- Despliegue en hardware neuromórfico o event-driven: las neuronas de carga solo generan trabajo cuando emiten impulsos, lo que encaja con aceleradores que solo computan neuronas activas.
- Prototipado e investigación en redes de impulsos: el repositorio incluye pipeline de entrenamiento y benchmarks, útil para estudiar sparsity y cómputo adaptativo en superresolución.
- Sistemas empotrados con GPU de baja gama: con 1,8 M de parámetros y pesos de 8 bits, el modelo cabe holgadamente en memoria reducida y permite latencia determinista en tiempo real.
- Mejora de señal en puertas automáticas o domótica con cámara fija: el refresco estático y el estado recurrente mantienen el fondo nítido mientras solo se recalcula lo que cambia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia gráficas de frontera calidad-cómputo (frontier_h264.png y frontier_clean.png) frente a CDA-VSR y otros modelos live, pero no incluye cifras numéricas de PSNR, SSIM ni otras métricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,8 M de parámetros en 8 bits, el checkpoint ocupa del orden de megabytes y el estado recurrente es reducido, por lo que cabe en GPUs de gama baja e incluso en dispositivos de borde.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente, pero no se especifican modelos concretos.
- Cabe en GPU consumer: sí, por el reducido número de parámetros y la cuantización de 8/10 bits.
- Opciones de despliegue: el repositorio oficial usa PyTorch con scripts de inferencia (`scripts/upscale_video.py`); requiere SPyNet congelado del checkpoint BasicVSR++ REDS4 y, para el modo códec, un FFmpeg 7.1.3 parcheado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible; la model card indica latencia determinista en tiempo real y cómputo de aproximadamente 5 G de multiply-adds por fotograma en escenas vacías, pero sin cifras de FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeltaSR | 1,8 M | Causal ×4, cómputo dinámico por impulsos, τ ajustable | MIT | Hugging Face + GitHub |
| DeltaSR-C | no disponible (fine-tune de DeltaSR) | Causal ×4 con priors H.264 | MIT | Hugging Face + GitHub |
| CDA-VSR | no disponible | Modelo denso de dominio comprimido; mayor PSNR en vídeo de alto movimiento con bitrate ajustado según la model card | no disponible | no disponible |
| BasicVSR++ | no disponible | Superresolución de vídeo bidireccional (no causal); se usa su SPyNet como flujo congelado | no disponible | no disponible |

No se dispone de datos numéricos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la superresolución reconstruye detalle de alta frecuencia plausible y no puede recuperar información de identidad ausente en la entrada de baja resolución; no debe usarse para identificación en seguridad crítica ni para mejora forense.
- Limitaciones de contexto o idioma: es un modelo de visión; no procesa texto ni tiene capacidades multilingües.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene revisar las licencias de los datasets de entrenamiento (REDS) y del checkpoint SPyNet de BasicVSR++ empleado.
- Entradas fuera de alcance: no está entrenado para downsampling bicúbico de tipo blur-downsampled (BD) ni para vídeo portátil de alto movimiento con bitrates ajustados, donde modelos densos como CDA-VSR logran mayor PSNR.
- No apto para restauración offline no causal: está diseñado para latencia baja y no usa contexto bidireccional del clip completo.
- El modo códec requiere un FFmpeg parcheado y señales específicas del decodificador; sin ellas, DeltaSR-C recurre a SPyNet y refresco estático.
- El rendimiento depende del ajuste de τ: valores altos reducen cómputo a costa de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/tarat122/deltasr
- Repositorio GitHub (código, pipeline de entrenamiento y benchmarks): https://github.com/TarunTomar122/deltasr
- Paper arXiv: https://arxiv.org/abs/2612.07397
- PDF del paper: https://arxiv.org/pdf/2612.07397
- Resumen de una página: https://taruntomar122.github.io/deltasr/
