# suryatmodulus/deltasr

## Resumen

DeltaSR es un modelo de superresolución de vídeo causal (online) con factor de escala ×4, desarrollado por el autor suryatmodulus (con el repositorio de código y paper atribuidos a TarunTomar122). Convierte flujos de vídeo de baja resolución de 180×320 píxeles en salida de 720×1280 píxeles, procesando cada fotograma a medida que llega, sin usar fotogramas futuros. Su rasgo distintivo es que el coste computacional se adapta a la actividad de la escena: las regiones estáticas reutilizan el resultado anterior, de modo que el gasto en operaciones decae en escenas con poco movimiento.

La arquitectura se basa en redes neuronales de impulsos (spiking neural networks) con neuronas de carga enteras por canal y compuertas de teselas 4×4 que omiten regiones sin cambios. El modelo tiene 1,8 millones de parámetros, con pesos de 8 bits y activaciones de 10 bits desde el primer paso de entrenamiento (cuantización consciente). Un único umbral de alerta τ, ajustable en tiempo de ejecución entre 1 y 8, permite intercambiar calidad por cómputo sin reentrenar.

Existe una variante, DeltaSR-C, afinada para flujos H.264 que aprovecha los vectores de movimiento y otras señales ya presentes en el decodificador. El modelo está pensado para cámaras fijas (videollamadas, webcams, timbres, cámaras de seguridad) y para hardware neuromórfico o event-driven, aunque también corre en GPU estándar con latencia determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (spiking) con neuronas de carga enteras, recurrencia de estado y compuertas de teselas 4×4 |
| Parametros totales | 1,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo causal, no de texto) |
| Tipos de cuantizacion | Pesos de 8 bits y activaciones de 10 bits (cuantización consciente desde el primer paso) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`): `deltasr-130k.pt` y `deltasr-c-140k.pt` |

## Arquitectura y entrenamiento

DeltaSR es una red de superresolución de vídeo causal que mantiene un banco de características recurrente con los fotogramas t-1, t-2 y t-4, la salida previa mostrada, el fotograma de baja resolución anterior, los flujos almacenados y los estados de las neuronas de carga por capa. Cada entrada de convolución es una neurona de carga entera que solo emite una actualización cuando su valor cambia por encima de un umbral aprendido por canal; además, una compuerta de teselas 4×4 omite regiones que no han cambiado. El resultado es que el cómputo (medido en multiplicaciones-suma) sigue a la actividad de la escena: alrededor de 5 G por fotograma en una escena vacía, aumentando solo mientras hay movimiento.

El entrenamiento se realizó sobre el conjunto público REDS (NTIRE 2019), con los clips 240, 245, 250 y 255 reservados como REDS dev y REDS4 sellado para test. DeltaSR se entrenó al 100% con REDS; DeltaSR-C se afinó con una mezcla del 50% de REDS. Los modelos están entrenados para downsampling bicúbico de MATLAB ×4 y para H.264 con CRF 23. DeltaSR usa flujo óptico SPyNet congelado (proveniente del checkpoint BasicVSR++ REDS4), mientras que DeltaSR-C utiliza vectores de movimiento de un decodificador FFmpeg 7.1.3 parcheado, magnitud de residuo, mapa de validez de bloques inter/skip y flag de fotograma I (que reinicia la memoria recurrente). No se detalla en la información disponible si hubo RLHF/DPO (no aplicable a este tipo de modelo) ni el número exacto de tokens o clips de entrenamiento.

## Capacidades

- Superresolución de vídeo causal ×4 (180×320 → 720×1280) en tiempo real, procesando cada fotograma antes de leer el siguiente.
- Reutilización de estado entre fotogramas: fondos estáticos reutilizan el último resultado, reduciendo el cómputo.
- Ajuste dinámico de calidad/cómputo mediante el umbral de alerta τ ∈ [1, 8] sin reentrenamiento (τ=1 máxima calidad; τ=4 o τ=6 menor cómputo de eventos).
- Modo codec-aware (DeltaSR-C) que aprovecha vectores de movimiento, residuos y flags de decodificador H.264.
- Fallback limpio en DeltaSR-C: con flujo SPyNet y refresco estático cuando no hay entradas de códec.
- Inferencia determinista en GPU estándar y orientación a hardware neuromórfico/event-driven.
- No dispone de tool calling, agentes, capacidades multilingües ni modos de razonamiento (es un modelo puramente visual).

## Casos de uso

- Videollamadas y webcams de escritorio: el modelo escala en tiempo real la señal de una cámara fija, reutilizando el fondo estático para mantener bajo el cómputo y latencia determinista.
- Timbres y cámaras de seguridad: en escenas con gran parte estática, el gasto en operaciones se mantiene cerca de 5 G por fotograma hasta que aparece movimiento, lo que encaja con presupuestos energéticos ajustados.
- Streaming H.264 comprimido: DeltaSR-C emplea los vectores de movimiento del decodificador para mejorar la reconstrucción sin necesidad de flujo óptico adicional.
- Hardware neuromórfico y event-driven: al emitir solo actualizaciones cuando cambia la neurona de carga, el modelo es adecuado para plataformas donde solo las neuronas activadas incurren en multiplicaciones-suma.
- Monitorización remota de bajo consumo: el ajuste de τ permite degradar calidad de forma controlada para reducir cómputo en dispositivos con recursos limitados.
- Investigación en eficiencia computacional: sirve como referencia para estudiar cómputo dinámico guiado por escena y cuantización agresiva (8 bits pesos, 10 bits activaciones) en superresolución de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye gráficas comparativas (frontera de calidad frente a cómputo para vídeo H.264 CRF 23 y vídeo limpio, comparando DeltaSR-C con CDA-VSR y otros modelos en vivo), pero no se proporcionan valores concretos de PSNR u otras métricas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, dado el tamaño de 1,8 M parámetros y pesos de 8 bits; no se especifica cifra exacta en la información disponible.
- GPU recomendadas: no se detallan modelos concretos; el modelo está pensado para inferencia en GPU estándar con latencia determinista y para hardware neuromórfico/event-driven.
- Cabe en cualquier GPU de consumo actual por su reducido tamaño; no se confirma compatibilidad específica con modelos concretos de consumer GPU.
- Opciones de despliegue: scripts PyTorch del repositorio (`scripts/upscale_video.py`), con soporte de modo limpio y modo códec (`--codec`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; la model card afirma latencia determinista en tiempo real pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeltaSR / DeltaSR-C | 1,8 M | Superresolución de vídeo causal ×4 | Frontera calidad-cómputo favorable en escenas fijas; menor PSNR que CDA-VSR en vídeo de alto movimiento a bitrates ajustados | MIT | Hugging Face + GitHub |
| CDA-VSR | no disponible | Superresolución de vídeo en dominio comprimido | Mayor PSNR en vídeo de alto movimiento comprimido a bitrates ajustados (según la model card) | no disponible | no disponible |
| BasicVSR++ | no disponible | Superresolución de vídeo (no causal) | Usado como fuente del flujo SPyNet congelado; no comparable directamente por ser no causal | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: la superresolución reconstruye detalle de alta frecuencia plausible y no puede recuperar información de identidad ausente en la entrada de baja resolución.
- Limitaciones de contexto/idioma: es un modelo de visión; no procesa texto ni tiene capacidades multilingües.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene revisar las licencias de los datasets de entrenamiento (REDS) para usos derivados.
- Fuera de alcance: restauración offline no causal, vídeo de alto movimiento manual con bitrates ajustados, entradas con downsampling tipo blur (BD) sin reentrenar, y aplicaciones de identificación forense o de seguridad crítica.
- En producción: el rendimiento depende de la escena (el cómputo crece con el movimiento) y de la disponibilidad de señales del decodificador para DeltaSR-C; el fallback limpio requiere flujo SPyNet.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/deltasr
- Repositorio de código, pipeline de entrenamiento y benchmarks: https://github.com/TarunTomar122/deltasr
- Paper (PDF): https://github.com/TarunTomar122/deltasr/blob/main/docs/paper/main.pdf
- Resumen de una página: https://taruntomar122.github.io/deltasr/
- Demo de vídeo (oso): https://huggingface.co/tarat122/deltasr/resolve/main/demos/bear.mp4
