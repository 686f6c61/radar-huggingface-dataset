# Super3dMax/htdemucs-whine-hiss_v2

## Resumen

htdemucs-whine-hiss_v2 es un modelo de separación de fuentes de audio desarrollado por el usuario Super3dMax, publicado en Hugging Face bajo licencia MIT. Se trata de una variante personalizada de la arquitectura HTDemucs (hybrid spectrogram + waveform transformer Demucs) entrenada desde cero para separar sonidos sintéticos de motores y maquinaria en dos stems: "whine" (tonos armónicos dinámicos) y "hiss" (ruido de banda ancha). El modelo resuelve un problema muy específico: aislar componentes tonales y de ruido en grabaciones de motores, una tarea relevante para diagnóstico acústico, ingeniería de audio y procesado de señales.

Esta es la variante de alta capacidad, con 110,1 millones de parámetros, aproximadamente 2,6 veces el modelo base de 42 M. El incremento de capacidad se concentra en el cross-transformer, el componente que rastrea armónicos que evolucionan en el tiempo. El modelo se distribuye principalmente en formato GGUF autocontenido (f16 y q8_0) para su uso con audio.cpp, además de un state dict de PyTorch para el repositorio mss-training.

La relevancia actual del modelo radica en su enfoque en datos sintéticos controlados y en su compatibilidad con runtimes de C++ sin modificaciones, lo que facilita su integración en herramientas de escritorio como el plugin de DAW SpectroCraft. No obstante, su dominio de aplicación es muy acotado: no es un modelo de propósito general y está diseñado exclusivamente para la separación de whine y hiss en mezclas sintéticas de motor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HTDemucs (hybrid spectrogram + waveform transformer Demucs) |
| Parámetros totales | 110.108.604 (110,1 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | f16, q8_0 (GGUF); fp32 (state dict PyTorch) |
| Idiomas soportados | no disponible (modelo de audio, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | GGUF (f16, q8_0), PyTorch state dict (.pt, fp32) |

## Arquitectura y entrenamiento

El modelo se basa en HTDemucs, implementado a partir de `models/demucs4ht.py` del repositorio ZFTurbo/Music-Source-Separation-Training. La configuración concreta incluye `channels=48`, `bottom_channels=768` (frente a 512 del modelo base), `t_layers=7` (frente a 5), `t_hidden_scale=4`, `nfft=4096`, representación CaC (complex-as-channels), sin iteraciones de Wiener y embeddings temporales sinusoidales. El aumento de capacidad se concentra en el cross-transformer, que es el componente encargado de rastrear armónicos que evolucionan con el tiempo.

El entrenamiento se realizó desde cero sobre un dataset sintético de 2.048 pistas de entrenamiento por stem y 256 canciones de validación, en WAV estéreo a 44,1 kHz con contenido mono duplicado en L/R (semilla del generador 7331). Cada mezcla es exactamente `whine + hiss`, de modo que el modelo solo debe decidir entre contenido tonal y ruido, pero sobre datos donde el contenido tonal se mueve constantemente. Se entrenó durante 300 épocas × 200 pasos = 60.000 pasos de optimizador, con batch size 2, AMP, Adam a 9e-5, `masked_loss`, EMA con momentum 0,999 (se distribuyen los pesos EMA) y aumento de sonoridad por stem en el rango ×[0,5, 1,5]. El entrenamiento se ejecutó en una única NVIDIA RTX 5070 Ti de 16 GB, con un pico medido de 11,0 GB por paso y aproximadamente 3 minutos por época (unas 15 horas en total).

Una decisión técnica destacable es el uso de `depth=4` en lugar de 5 por compatibilidad con audio.cpp: con `nfft=4096 / stride=4 / kernel_size=8`, un modelo de profundidad 5 fuerza un bloque de frecuencia final vacío que el runtime estándar de audio.cpp no puede cargar, y evitarlo con `kernel_size=7` rompe la simetría de formas entre conv y conv-transpose. La profundidad 4 con un transformer ensanchado es la variante HTDemucs más grande que se convierte a un GGUF funcional sin modificar audio.cpp. Existe un checkpoint de profundidad 5 de este proyecto, pero solo funciona en PyTorch.

## Capacidades

- Separación de fuentes de audio en dos stems: `whine` (contenido tonal) y `hiss` (ruido de banda ancha).
- Separación de whines tonales dinámicos: rampas de aceleración y deceleración rápidas, lentas o escalonadas, saltos de tono casi instantáneos, subidas y bajadas de nivel, sin segmento estable de más de ~2,5 s.
- Separación de tonos de red/AC estables con deriva lenta obligatoria (±2–8 %), pares con batido, pilas armónicas ricas con ratios aleatorios, inarmonicidad y modulación de amplitud por armónico.
- Manejo de variantes "sucias" cuyo ruido es de banda muy estrecha y está bloqueado a las frecuencias armónicas.
- Separación de suelos de ruido de banda ancha (blanco, rosa, marrón), bandas estáticas, barridos de banda y hiss con deriva progresiva cuya frecuencia y nivel siguen al fundamental del whine.
- Inclusión de chasquidos y pops de arco de banda ancha cortos embebidos en el stem de hiss.
- Procesamiento de audio estéreo a 44,1 kHz con salidas de la misma longitud que la entrada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de audio.

## Casos de uso

- Diagnóstico acústico de motores: el modelo permite aislar la componente tonal (whine) del ruido de fondo (hiss) en grabaciones de motor, facilitando el análisis de armónicos y la detección de anomalías mecánicas a partir del contenido tonal dinámico.
- Monitorización de maquinaria industrial: al separar el hiss de banda ancha del whine tonal, se puede evaluar por separado el desgaste (ruido) y el estado de componentes rotativos (tonos), con salidas WAV de la misma duración que la entrada.
- Ingeniería de audio y postproducción: el modelo permite extraer la capa tonal de una grabación de motor para su uso en diseño sonoro, o eliminar el ruido de banda ancha de una pista conservando el contenido armónico.
- Integración en DAW mediante el plugin SpectroCraft: el nodo HTDemucs del plugin utiliza el mismo GGUF, lo que permite a los usuarios de estudio separar stems directamente en el flujo de trabajo de producción musical o de efectos.
- Procesado por lotes en CPU: al funcionar cómodamente en CPU con audio.cpp, el modelo es adecuado para pipelines de separación por lotes en servidores sin GPU, procesando carpetas de WAV estéreo a 44,1 kHz.
- Investigación en separación de fuentes: el modelo sirve como referencia reproducible para experimentos con datos sintéticos controlados, dado que cada mezcla es exactamente whine + hiss y el generador es determinista (semilla 7331).
- Evaluación de técnicas de cuantización: la equivalencia waveform a waveform entre f16 y q8_0 (correlación 1,0000 en una grabación real) lo convierte en un caso de estudio útil para analizar el impacto de la cuantización en modelos de audio pequeños.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| SDR de validación (no scale-invariant, media de ambos stems) | +20,17 dB en la mejor época (época 299) |
| Progresión SDR (época 50) | +16,7 dB |
| Progresión SDR (época 100) | +18,5 dB |
| Progresión SDR (época 160) | +19,4 dB |
| Progresión SDR (época 205) | +19,8 dB |
| Progresión SDR (época 299) | +20,2 dB |
| Energía explicada por ambos stems (grabación real de arranque de motor de 78 s) | 97,9 % (frente a 97,7 % del modelo de 42 M) |
| Correlación con stems del modelo de 42 M (whine) | 0,988 |
| Correlación con stems del modelo de 42 M (hiss) | 0,992 |
| Correlación f16 vs q8_0 (grabación real) | 1,0000 |

No se han publicado resultados de benchmarks estándar (tipo MUSDB18, SiSEC o similares) en la información disponible; las métricas anteriores son de validación interna del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento requirió un pico de 11,0 GB por paso en una RTX 5070 Ti de 16 GB, pero la inferencia en CPU es viable y es el modo recomendado por el autor.
- GPU recomendadas: no se especifican para inferencia; el entrenamiento se realizó en una NVIDIA RTX 5070 Ti (16 GB).
- Cabe en GPU de consumo: sí, el entrenamiento cupo en una RTX 5070 Ti de 16 GB; la inferencia con GGUF f16 (~210 MB) es muy ligera.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli.exe` con `--task sep --family htdemucs`, backend CPU), plugin de DAW SpectroCraft (nodo HTDemucs), PyTorch mediante `inference.py` del repositorio mss-training.
- Latencia y throughput: no disponibles; el autor indica que "funciona cómodamente en CPU" sin cifras concretas.
- Requisito de entrada: WAV estéreo a 44,1 kHz (duplicar mono a L=R si es necesario).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| htdemucs-whine-hiss_v2 (este) | 110,1 M | no aplica (audio) | SDR validación +20,17 dB; 97,9 % energía explicada | MIT | Hugging Face (GGUF + PyTorch) |
| htdemucs-whine-hiss (42 M, modelo base del proyecto) | 42 M | no aplica (audio) | 97,7 % energía explicada en la misma grabación; correlación 0,988/0,992 con v2 | no disponible | no disponible en la información proporcionada |
| HTDemucs estándar (Demucs original) | no disponible | no aplica (audio) | no disponible | MIT (Demucs) | GitHub / PyTorch Hub |

No se dispone de datos de benchmarks comparativos con otros modelos de separación de fuentes en la información proporcionada.

## Limitaciones y advertencias

- Sin separación de transitorios: el modelo no tiene objetivos de click/bump; los transitorios cortos de la entrada se absorben en whine/hiss o se descartan.
- Dominio muy restringido: entrenado exclusivamente con datos sintéticos de motor (whine + hiss); no está pensado para música, voz ni separación de fuentes general.
- Dependencia del dataset sintético: el rendimiento en grabaciones reales fuera de la distribución del generador (semilla 7331) no está caracterizado más allá de la prueba de 78 s reportada.
- El modelo de profundidad 5 existe pero solo funciona en PyTorch; la versión GGUF es de profundidad 4 por compatibilidad con audio.cpp.
- La cuantización q8_0 no aporta ahorro de espacio frente a f16 en este tamaño (las normas y sesgos permanecen en float) y es waveform-equivalente, por lo que el autor recomienda f16.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de separación incorrecta (fuga de contenido tonal al stem de hiss o viceversa) en mezclas que se alejen del patrón sintético entrenado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la procedencia de los datos sintéticos si se redistribuye.
- Requiere entrada estéreo a 44,1 kHz; no se documenta comportamiento con otras frecuencias de muestreo o configuraciones multicanal.
- El repositorio tiene muy poca tracción (75 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la validación por parte de la comunidad es prácticamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Super3dMax/htdemucs-whine-hiss_v2
- Repositorio base de arquitectura y entrenamiento: https://github.com/ZFTurbo/Music-Source-Separation-Training
- Referencia de la arquitectura HTDemucs (Demucs): https://github.com/facebookresearch/demucs
- Runtime audio.cpp (no se proporciona URL en la información disponible)
- Plugin SpectroCraft DAW (no se proporciona URL en la información disponible)
