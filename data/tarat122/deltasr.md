# tarat122/deltasr

## Resumen

DeltaSR es un modelo de superresolución de vídeo causal (online) con factor de escala x4, desarrollado por el autor independiente tarat122 (Tarun Tomar). Convierte flujos de vídeo de baja resolución de 180x320 píxeles en salida de 720x1280 píxeles, procesando cada fotograma a medida que llega, sin usar fotogramas futuros. Su rasgo diferencial es que el coste computacional se adapta a la actividad de la escena: las regiones estáticas reutilizan resultados previos y solo se recalculan las zonas que cambian.

El modelo emplea una arquitectura de redes neuronales de impulsos (spiking neural networks) con neuronas de carga enteras por canal y compuerta de teselas de 4x4, todo ello con cuantización consciente de 8 bits en pesos y 10 bits en activaciones desde el primer paso de entrenamiento. Con solo 1,8 millones de parámetros, está pensado para hardware event-driven o neuromórfico, aunque también funciona en GPU convencional con latencia en tiempo real determinista.

Existen dos variantes: DeltaSR, el modelo base para vídeo limpio con flujo óptico SPyNet, y DeltaSR-C, un ajuste fino consciente del códec que aprovecha los vectores de movimiento y otras señales del decodificador H.264. Un único parámetro de alerta en tiempo de ejecución (tau, entre 1 y 8) permite intercambiar calidad por cómputo sin reentrenar. Es relevante para escenarios de cámara fija donde la mayor parte de la escena permanece inmóvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (spiking) con neuronas de carga enteras, recurrencia de estado y compuerta de teselas 4x4 |
| Parametros totales | 1,8 M |
| Parametros activos | no disponible (no es MoE; el cómputo es dinámico por eventos) |
| Longitud de contexto | no aplica (modelo de vídeo causal; ventana de entrenamiento de 15 fotogramas) |
| Tipos de cuantizacion | Pesos de 8 bits y activaciones de 10 bits (cuantización consciente desde el primer paso) |
| Idiomas soportados | no aplica (modelo de visión/vídeo) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.pt): deltasr-130k.pt y deltasr-c-140k.pt |
| Resolucion de entrada | 180x320 (RGB, 8 bits, normalizado [0,1]) |
| Resolucion de salida | 720x1280 (x4) |
| Factor de escala | x4 |
| Parametro de alerta | tau en [1, 8], ajustable en tiempo de ejecución |

## Arquitectura y entrenamiento

DeltaSR es un modelo causal de superresolución de vídeo que mantiene un banco de características recurrente con los fotogramas t-1, t-2 y t-4, la salida previa mostrada, el fotograma de baja resolución anterior, los flujos almacenados por fotograma y los estados de las neuronas de carga por capa. Cada entrada de convolución es una neurona de carga entera que solo emite una actualización cuando su valor cambia por encima de un umbral aprendido por canal. Además, una compuerta de teselas de 4x4 omite las regiones que no han cambiado, de modo que el fondo estático reutiliza su último resultado. La variante DeltaSR-C incorpora los vectores de movimiento de cuarto de píxel (lista 0), la magnitud del residual, el mapa de validez de bloques inter/skip y un indicador binario de fotograma I que reinicia la memoria recurrente.

El entrenamiento de DeltaSR se realizó desde cero sobre el conjunto público REDS (NTIRE 2019), con ventanas de 15 fotogramas y recortes de baja resolución de 64x64. DeltaSR-C se ajustó finamente con una mezcla al 50% de REDS y el conjunto Microsoft VCD (31 clips de cabezas parlantes, licencia CDLA-Permissive-2.0), con todos los sujetos y habitaciones de los seis clips de webcam de test excluidos. Los modelos están entrenados para entradas con submuestreo bicúbico de MATLAB x4 y H.264 CRF 23. El flujo óptico SPyNet congelado proviene del checkpoint REDS4 de BasicVSR++. No se detalla en la información disponible si hubo RLHF o DPO, algo poco habitual en tareas de restauración de vídeo.

## Capacidades

- Superresolución de vídeo causal x4 en tiempo real (180x320 a 720x1280) sin usar fotogramas futuros.
- Cómputo dinámico guiado por la actividad de la escena: regiones estáticas no consumen multiplicaciones-suma.
- Ajuste de alerta en tiempo de ejecución mediante tau (1 a 8) para intercambiar calidad por cómputo sin reentrenar.
- Procesamiento de flujos H.264 comprimidos (DeltaSR-C) usando vectores de movimiento y residuales del decodificador.
- Reutilización de estado recurrente entre fotogramas (banco de características de t-1, t-2, t-4).
- Funcionamiento tanto en hardware event-driven/neuromórfico como en GPU estándar con latencia determinista.
- Fallback limpio en DeltaSR-C: sin entradas de códec, usa SPyNet y refresco estático.
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Videollamadas y webcams de escritorio: el modelo reescala en tiempo real el flujo de una cámara fija, reutilizando el fondo estático para reducir el cómputo mientras el rostro del usuario se mueve, con latencia causal determinista.
- Timbre inteligente y cámaras de seguridad: en una escena de puerta vacía el coste baja a unos 5 G de multiplicaciones-suma por fotograma y solo sube cuando un objeto o persona entra en cuadro, lo que encaja con presupuestos energéticos ajustados.
- Despliegue en hardware neuromórfico: las neuronas de carga y la compuerta de teselas permiten que solo las neuronas activadas incurran en trabajo, aprovechando aceleradores event-driven.
- Retransmisión de vídeo H.264 comprimido: DeltaSR-C reutiliza los vectores de movimiento del decodificador FFmpeg 7.1.3 parcheado para reescalar streams ya comprimidos sin decodificación adicional costosa.
- Vigilancia de cámara fija con gran parte del encuadre inmóvil: la recurrencia y el refresco estático mantienen la calidad en el fondo mientras concentran el cómputo en las zonas cambiantes.
- Investigación en eficiencia energética de redes de impulsos: el modelo sirve como banco de pruebas para medir cómo el cómputo sigue a la actividad de la escena con el parámetro tau.
- Prototipado en GPU de consumo con latencia determinista: al tener 1,8 M de parámetros y pesos de 8 bits, es viable en GPUs modestas para experimentación en tiempo real.

## Benchmarks y rendimiento

La información proporcionada menciona gráficas comparativas (frontier_h264.png y frontier_clean.png) frente a CDA-VSR y otros modelos en vivo, y un ejemplo de coste computacional de aproximadamente 5 G de multiplicaciones-suma por fotograma en una escena de puerta vacía. Sin embargo, no se incluyen cifras numéricas de PSNR, SSIM ni otros benchmarks en el texto disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado que el modelo tiene 1,8 M de parámetros con pesos de 8 bits (del orden de pocos MB de pesos), más el estado recurrente y los buffers de fotogramas a 720x1280.
- GPU recomendadas: cualquier GPU moderna con soporte PyTorch; el modelo es lo bastante pequeño para GPUs de consumo. Para tiempo real sostenido se recomienda una GPU de gama media o superior.
- Cabe en GPU de consumo: sí, con holgura, al ser un modelo de 1,8 M de parámetros.
- Opciones de despliegue: PyTorch nativo mediante el script scripts/upscale_video.py del repositorio; requiere un decodificador FFmpeg 7.1.3 parcheado para el modo códec de DeltaSR-C y el checkpoint SPyNet de BasicVSR++ para el flujo óptico.
- Latencia y throughput: latencia causal determinista por diseño (cada fotograma se produce antes de leer el siguiente); el coste computacional es de aproximadamente 5 G de multiplicaciones-suma por fotograma en escenas vacías, creciendo con la actividad. No se proporcionan cifras de FPS en la información disponible.
- Hardware event-driven/neuromórfico: objetivo declarado del modelo, aunque no se detallan plataformas concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeltaSR | 1,8 M | Spiking causal x4, cómputo dinámico | Causal (t-1, t-2, t-4) | MIT | Hugging Face y GitHub |
| DeltaSR-C | 1,8 M | Spiking causal x4, consciente de códec H.264 | Causal (t-1, t-2, t-4) | MIT | Hugging Face y GitHub |
| CDA-VSR | no disponible | Modelo denso de dominio comprimido | no disponible | no disponible | no disponible |
| BasicVSR++ (referencia SPyNet) | no disponible | Superresolución de vídeo bidireccional | No causal | no disponible | no disponible |

La información disponible cita CDA-VSR como referencia comparativa en vídeo H.264 comprimido, señalando que los modelos densos de dominio comprimido logran mayor PSNR en vídeo de alto movimiento con bitrate ajustado. No se ofrecen cifras de parámetros, contexto ni licencia de los modelos comparables.

## Limitaciones y advertencias

- El modelo es causal y no aprovecha contexto bidireccional, por lo que en restauración offline con latencia no restringida otros modelos pueden superarlo.
- En vídeo comprimido de alto movimiento y bitrate ajustado, los modelos densos de dominio comprimido (como CDA-VSR) alcanzan mayor PSNR.
- No soporta entradas con submuestreo tipo blur-downsampled (BD) sin reentrenamiento; está entrenado para bicúbico de MATLAB x4 y H.264 CRF 23.
- No debe usarse para identificación en entornos de seguridad crítica ni para mejora forense: la superresolución reconstruye detalle de alta frecuencia plausible y no recupera información de identidad ausente en la entrada de baja resolución.
- Está optimizado para cámaras fijas con escena mayoritariamente estática; su ventaja de cómputo se diluye en escenas con movimiento denso.
- La entrada debe ser de 180x320 píxeles; para otras resoluciones hay que redimensionar previamente (opción --make-lr).
- El modo códec de DeltaSR-C requiere un decodificador FFmpeg 7.1.3 parcheado y acceso a los vectores de movimiento y residuales.
- Riesgo de artefactos y alucinación de detalle en regiones de bajo contraste o movimiento rápido.
- No se han publicado métricas numéricas de sesgo; al ser un modelo de restauración visual, los sesgos potenciales provendrían de los datos de entrenamiento (REDS y VCD).
- Licencia MIT, que permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (REDS y VCD) para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/tarat122/deltasr
- Repositorio GitHub (código, pipeline de entrenamiento y benchmarks): https://github.com/TarunTomar122/deltasr
- Paper (PDF): https://github.com/TarunTomar122/deltasr/blob/main/docs/paper/main.pdf
