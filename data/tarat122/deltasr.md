# tarat122/deltasr

## Resumen

DeltaSR es un modelo de superresolución de vídeo causal (online) con factor de escala ×4, desarrollado por tarat122 (Tarun Tomar), que convierte flujos de 180×320 a 720×1280 píxeles procesando cada fotograma en el momento en que llega, sin acceso a fotogramas futuros. Su rasgo diferencial es que el coste computacional se adapta a la actividad de la escena: emplea neuronas de carga (charge neurons) con umbrales aprendidos por canal y una compuerta de tiles de 4×4 que omiten las regiones que no han cambiado, de modo que un fondo estático reutiliza el resultado anterior.

El modelo tiene solo 1,8 millones de parámetros, con pesos cuantizados a 8 bits y activaciones a 10 bits mediante entrenamiento con cuantización consciente desde el primer paso. Existe una variante, DeltaSR-C, ajustada para flujos H.264 que aprovecha los vectores de movimiento y otras señales ya presentes en el decodificador. Un único parámetro en tiempo de ejecución, la "alertness" τ ∈ [1, 8], permite intercambiar calidad por cómputo sin reentrenar.

Es relevante ahora porque propone una alternativa de bajo coste y latencia determinista para upscaling en tiempo real en cámaras fijas (videollamadas, porteros automáticos, videovigilancia) y para hardware neuromórfico o event-driven, donde solo las neuronas activadas incurren en operaciones de multiplicación-suma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con neuronas de carga (charge neurons) y compuerta de tiles 4×4; superresolución de vídeo causal recurrente |
| Parametros totales | 1,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; estado recurrente con fotogramas t-1, t-2 y t-4) |
| Tipos de cuantizacion | Pesos de 8 bits y activaciones de 10 bits (cuantización consciente desde el primer paso de entrenamiento) |
| Idiomas soportados | No disponible (modelo de visión, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`): `deltasr-130k.pt` y `deltasr-c-140k.pt` |

## Arquitectura y entrenamiento

DeltaSR es un modelo de superresolución de vídeo causal y recurrente. Cada fotograma de salida se genera antes de leer el siguiente fotograma de entrada. Mantiene un banco de características recurrente con los fotogramas t-1, t-2 y t-4, la salida mostrada previamente, el fotograma de baja resolución anterior, los flujos almacenados por fotograma y los estados de las neuronas de carga por capa. La entrada de cada convolución es una neurona de carga entera que solo emite una actualización cuando su valor cambia más que un umbral aprendido por canal; además, una compuerta de tiles de 4×4 omite las regiones sin cambios. El parámetro τ controla el umbral de alertness en tiempo de ejecución, permitiendo ajustar el equilibrio calidad-cómputo sin reentrenar.

La variante DeltaSR-C incorpora señales del decodificador H.264: vectores de movimiento de cuarto de píxel de la lista 0 (que sustituyen a SPyNet en fotogramas P), magnitud del residuo normalizada, mapa de validez de bloques inter/skip y un indicador binario de fotograma I que reinicia la memoria recurrente. Cuando no se proporcionan entradas de códec, DeltaSR-C recurre a flujo óptico SPyNet y refresco de imagen fija. El entrenamiento usa el conjunto REDS (NTIRE 2019) para DeltaSR al 100 % y para el ajuste fino de DeltaSR-C; la model card está truncada en la tabla de datos y licencias, por lo que no se dispone de la composición completa del dataset ni de detalles sobre RLHF/DPO (no aplicables a una tarea de visión). El flujo óptico SPyNet congelado proviene del checkpoint REDS4 de BasicVSR++.

## Capacidades

- Superresolución de vídeo causal ×4 en línea: 180×320 → 720×1280, con salida por fotograma antes de leer el siguiente.
- Cómputo dinámico dependiente de la escena: aproximadamente 5 G de multiplicación-suma por fotograma en una escena vacía, con incremento solo cuando hay movimiento.
- Ajuste de calidad frente a cómputo en tiempo de ejecución mediante τ ∈ [1, 8] (τ=1 máxima calidad; τ=4 o τ=6 menor cómputo de eventos).
- Modo códec-aware (DeltaSR-C) para flujos H.264 comprimidos con vectores de movimiento y priors de códec del decodificador.
- Reutilización de resultados en fondos estáticos gracias al estado recurrente y a la compuerta de tiles.
- Ejecución en hardware neuromórfico o event-driven, donde solo las neuronas activadas realizan trabajo.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo exclusivamente de visión).

## Casos de uso

- Upscaling en tiempo real de videollamadas y webcams de escritorio: el modelo procesa cada fotograma al llegar con latencia determinista y reutiliza el fondo estático, lo que reduce el cómputo en escenas de oficina o habitación.
- Porteros automáticos y videovigilancia de cámara fija: en escenas mayoritariamente estáticas el coste se mantiene cerca de 5 G de multiplicación-suma por fotograma y solo sube cuando entra un objeto en movimiento, adecuado para dispositivos con presupuesto energético limitado.
- Transmisión de vídeo H.264 comprimido: DeltaSR-C aprovecha los vectores de movimiento y la magnitud de residuo del decodificador para mejorar la reconstrucción sin decodificar por completo la señal.
- Despliegue en hardware neuromórfico o event-driven: la arquitectura de neuronas de carga con umbrales aprendidos encaja con plataformas donde solo los eventos (spikes) generan operaciones.
- Integración en pipelines de visión embebida con GPU de consumo: al tener 1,8 M de parámetros y pesos de 8 bits, el modelo cabe en GPUs modestas y permite inferencia en tiempo real con latencia predecible.
- Prototipado de mejora de imagen en aplicaciones de seguridad o domótica: útil cuando se necesita aumentar la resolución de una señal de baja calidad sin acceso a fotogramas futuros ni a restauración offline.

## Benchmarks y rendimiento

La información proporcionada menciona comparativas gráficas (fronteras de calidad frente a cómputo) de DeltaSR-C contra CDA-VSR y otros modelos en vivo sobre vídeo H.264 comprimido (CRF 23) con cámara fija, y de DeltaSR en vídeo limpio con distintos ajustes de alertness, pero no incluye valores numéricos de benchmarks (PSNR, SSIM, etc.) en el texto disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 1,8 M de parámetros en pesos de 8 bits el modelo es muy pequeño, pero no se especifica el consumo exacto.
- GPU recomendadas: no se indica una lista concreta; la model card menciona inferencia en GPU estándar con latencia determinista en tiempo real y objetivos de hardware neuromórfico o event-driven.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del modelo (1,8 M de parámetros), aunque no se detallan modelos concretos.
- Opciones de despliegue: scripts propios del repositorio (`scripts/upscale_video.py`) con PyTorch; requiere el checkpoint de flujo SPyNet de BasicVSR++ (variable `LV_SPYNET`) y, para el modo códec, un FFmpeg 7.1.3 parcheado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponibles; se cita cómputo de aproximadamente 5 G de multiplicación-suma por fotograma en escenas vacías, sin cifras de FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeltaSR / DeltaSR-C | 1,8 M | Causal, estado recurrente (t-1, t-2, t-4) | Superresolución de vídeo causal con neuronas de carga y compuerta de tiles | MIT | Hugging Face y GitHub |
| CDA-VSR | No disponible | No disponible | Modelo de dominio comprimido denso, citado como referencia en la model card | No disponible | No disponible |
| BasicVSR++ (checkpoint REDS4) | No disponible | No disponible | Restauración de vídeo no causal; se usa su SPyNet congelado | No disponible | No disponible |

La model card cita CDA-VSR como modelo comparable en vídeo H.264 comprimido y BasicVSR++ como fuente del flujo óptico, pero no proporciona parámetros, contexto ni licencias de esos modelos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la superresolución reconstruye detalle de alta frecuencia plausible y no puede recuperar información de identidad ausente en la entrada de baja resolución; la model card desaconseja su uso para identificación en seguridad o mejora forense.
- Limitaciones de contexto o idioma: es un modelo de visión sin capacidades de texto ni multilingües; el estado recurrente solo cubre los fotogramas t-1, t-2 y t-4.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: el modelo está entrenado para downsampling bicúbico MATLAB ×4 y H.264 CRF 23; no se recomienda con entradas blur-downsampled (BD) sin reentrenar. En vídeo comprimido de alta movilidad y bitrate ajustado, modelos densos de dominio comprimido como CDA-VSR obtienen mayor PSNR. El modo códec requiere un FFmpeg 7.1.3 parcheado y la entrada debe ser 320×180. No está pensado para restauración offline no causal con contexto bidireccional.

## Enlaces

- Hugging Face: https://huggingface.co/tarat122/deltasr
- Space de demostración: https://huggingface.co/spaces/tarat122/deltasr
- Repositorio GitHub: https://github.com/TarunTomar122/deltasr
- Paper (arXiv): https://arxiv.org/abs/2612.07397
- PDF del paper: https://arxiv.org/pdf/2612.07397
- Resumen de una página: https://taruntomar122.github.io/deltasr/
- Vídeo de demostración: https://huggingface.co/tarat122/deltasr/resolve/main/demos/bear.mp4
