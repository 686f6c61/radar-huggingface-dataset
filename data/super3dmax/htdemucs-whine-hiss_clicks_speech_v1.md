# Super3dMax/htdemucs-whine-hiss_clicks_speech_v1

## Resumen

HTDemucs Engine V4 es un modelo de separación de fuentes de audio (source separation) entrenado desde cero por el desarrollador independiente Super3dMax, especializado en un dominio poco habitual: el audio de motores y maquinaria. A diferencia de los modelos Demucs convencionales, que separan música en voces, batería, bajo y otros, este modelo divide una grabación de motor en cuatro stems concretos: voz hablada, silbidos tonales (whines), siseo de banda ancha (hiss) y clics o golpes impulsivos (click_bump).

Arquitectónicamente emplea HTDemucs (hybrid spectrogram + waveform transformer Demucs), una arquitectura híbrida que combina procesamiento en el dominio espectral y en el dominio temporal mediante un transformer. La variante elegida es la configuración v1 estándar de aproximadamente 42 millones de parámetros, deliberadamente más pequeña que alternativas como la v3c de 110 M, porque el autor reporta que las variantes mayores no aportaban mejoras de calidad en esta tarea y complicaban la conversión a GGUF.

El modelo es relevante por su enfoque en datos sintéticos: entrena con 2.048 pistas por stem generadas proceduralmente, con voz sintetizada mediante Kokoro-82M TTS en inglés, francés y español, y señales físicamente motivadas para los otros tres stems. Se distribuye en formato GGUF autocontenido compatible con audio.cpp, con licencia MIT, lo que facilita su integración en pipelines de análisis acústico y diagnóstico de maquinaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (hybrid spectrogram + waveform transformer Demucs) |
| Parametros totales | 41.984.456 (~42 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa chunks de audio de 10 s en entrenamiento) |
| Tipos de cuantizacion | f16, q8_0 |
| Idiomas soportados | en, fr, es (solo para el stem de voz; el resto de stems son no linguisticos) |
| Licencia | MIT |
| Formato de pesos | GGUF (f16 y q8_0), PyTorch state dict (fp32) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura HTDemucs implementada en `models/demucs4ht.py` del repositorio ZFTurbo/Music-Source-Separation-Training, en su configuración v1 por defecto: `channels=48`, `bottom_channels=512`, `t_layers=5`, `nfft=4096`, `depth=4` y `kernel_size=8`. Esta configuración produce aproximadamente 42 M de parámetros y, según el autor, se convierte a GGUF estándar de audio.cpp sin incidencias. El entrenamiento se realizó durante 500 épocas de 200 pasos cada una (100.000 pasos de optimizador), con batch size 2 sobre chunks de 10 segundos, precisión mixta (AMP), optimizador Adam con tasa de aprendizaje 9e-5, función de pérdida `masked_loss` y EMA con momentum 0.999; los pesos publicados son los del EMA. Se empleó un scheduler `ReduceLROnPlateau` sobre SDR de validación (patience 10, factor 0.95), con la tasa decayendo unas 7 veces hasta aproximadamente 6.3e-5 en la época 300. Todo el entrenamiento se ejecutó en una única NVIDIA RTX 5070 Ti de 16 GB, a razón de unas 2,5 horas por cada 100 épocas.

El conjunto de datos, denominado `data_4stem_v4_full`, contiene 2.048 pistas de entrenamiento por stem y 256 canciones de validación, en WAV estéreo a 44,1 kHz en float, con un total aproximado de 30 GB. Cada mezcla es la suma exacta en float32 de sus cuatro stems, con anti-clipping a 0,95 de pico. El 50% de las pistas son mono puro (escritas como estéreo con L==R exactos) y el otro 50% son estéreo real con retardos interaurales por stem de 0,2 a 1,2 ms y un pequeño desbalance de nivel en el canal izquierdo (±1 dB). Todos los stems pasan por coloraciones aleatorias de cabina de coche o sala antes de mezclarse: high-shelf de -1 a -6 dB entre 3 y 8 kHz, resonancia media de +1 a +4 dB entre 120 y 450 Hz, y opcionalmente low shelf y comb/echo. El stem de voz se sintetiza con Kokoro-82M TTS: de las 3.875 locuciones totales, 3.477 son en inglés (89,7%), 219 en francés (5,7%) y 179 en español (4,6%), con frases contextualizadas en escenarios de coche y silencios garantizados antes, entre y después de las locuciones.

## Capacidades

- Separación de audio en cuatro stems específicos de dominio motor: `speech`, `whines`, `hiss` y `click_bump`.
- Procesamiento de audio estéreo a 44,1 kHz (requiere duplicar mono a L=R como preprocesado).
- Identificación de voz hablada sintética en inglés, francés y español dentro de mezclas de ruido de motor.
- Aislamiento de componentes tonales armónicos con movimiento denso de pitch (whines), incluyendo stacks armónicos ricos, inarmonicidad y AM por armónico.
- Separación de ruido de banda ancha (hiss) con componentes de banda limitada y suelo blanco/rosa/marrón.
- Detección de eventos impulsivos (clics y golpes mecánicos de baja frecuencia) en un único stem combinado.
- Inferencia mediante audio.cpp con GGUF autocontenido, sin necesidad de código Python adicional.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso: es exclusivamente un modelo de separación de fuentes.

## Casos de uso

- Diagnóstico acústico de motores en banco de pruebas: el modelo permite aislar el stem de `whines` para analizar componentes tonales asociados a rodamientos o engranajes, y el de `hiss` para evaluar ruido de banda ancha, facilitando la detección temprana de anomalías sin necesidad de instrumentación adicional.
- Monitorización de cabina en automoción: al separar la voz hablada del ruido de motor, se puede evaluar la inteligibilidad de conversaciones o de sistemas de infoentretenimiento en condiciones reales de conducción, usando el stem `speech` como referencia.
- Preprocesado para reconocimiento automático de voz (ASR) en entornos ruidosos: el stem `speech` aislado puede alimentar un pipeline de transcripción en cabinas de vehículo o maquinaria, reduciendo la tasa de error provocada por ruido de motor.
- Análisis de calidad de sonido (NVH, noise-vibration-harshness): los stems `whines`, `hiss` y `click_bump` permiten cuantificar por separado contribuciones tonales, de banda ancha e impulsivas, útil para informes de ingeniería acústica.
- Detección de fallos mecánicos por firma acústica: los clics y golpes aislados en `click_bump` pueden correlacionarse con eventos de impacto o holguras, y los patrones de `whines` con desgaste de componentes rotativos.
- Generación de datasets sintéticos aumentados: dado que el modelo se entrenó con mezclas sintéticas exactas, puede emplearse como referencia o baseline en la creación de nuevos conjuntos de datos de separación para dominios de maquinaria.
- Investigación en separación de fuentes fuera del dominio musical: sirve como punto de partida para experimentos con HTDemucs en dominios no musicales, con la ventaja de estar disponible en GGUF y con licencia MIT.

## Benchmarks y rendimiento

Resultados de validación durante el entrenamiento (SDR no invariante a escala, según el código de validación del repositorio):

| Stem | SDR validacion (dB) |
|---|---|
| speech | 14,75 |
| whines | 13,59 |
| click_bump | 9,53 |
| hiss | 8,22 |
| **promedio** | **11,52** (mejor: 11,70 en época 498) |

Progresión del SDR promedio: época 0 → +1,26; época 100 → ~+8,8; época 200 → ~+10,4; época 300 → +10,56; época 400 → ~+11,2; época 499 → +11,52. El entrenamiento se detuvo por decisión del autor al reducirse las ganancias a ~+0,15 dB por cada 50 épocas.

Verificación in-domain mediante audio.cpp estándar (GGUF f16, pista sintética de validación con ground truth conocido):

| Stem | SI-SDR (dB) | Correlacion |
|---|---|---|
| speech | +19,5 | 0,994 |
| whines | +22,3 | 0,997 |
| click_bump | +12,7 | 0,977 |
| hiss | +8,1 | 0,912 |

Verificación en grabación real de arranque de motor de 78 s (sin voz presente): el modelo enruta el 30,3% de la energía de entrada a `whines` y el 51,7% a `hiss`, con correlaciones de +0,91 y +0,96 respectivamente frente a un modelo de referencia dedicado de dos stems. Aproximadamente el 1,7% se filtra a `speech` y el 0,02% a `click_bump`. El ~16% residual restante está dominado por retumbe de motor de baja frecuencia por debajo de 500 Hz, contenido que no pertenece a ninguna de las cuatro clases sintéticas y que el modelo descarta conservadoramente en lugar de enrutar erróneamente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene ~42 M de parámetros y los pesos f16 ocupan ~80 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una RTX 5070 Ti de 16 GB, pero la inferencia no requiere esa capacidad.
- Cabe en GPU consumer: sí, en cualquier modelo moderno (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para uso no interactivo.
- Opciones de despliegue: audio.cpp con el GGUF f16 recomendado (autocontenido, pesos y configuración embebidos); el state dict PyTorch fp32 (~168 MB) se usa con `inference.py` del repositorio mss-training. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El procesamiento se realiza sobre chunks de audio de 10 segundos en el entrenamiento; se desconoce el rendimiento exacto en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Stems | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| HTDemucs Engine V4 (este) | ~42 M | speech, whines, hiss, click_bump | chunks de 10 s en entrenamiento | MIT | GGUF, PyTorch |
| HTDemucs v1 estándar (Demucs) | ~42 M | vocals, drums, bass, other | no disponible | MIT | PyTorch, GGUF |
| HTDemucs v3c (Demucs) | ~110 M | vocals, drums, bass, other | no disponible | MIT | PyTorch |
| Modelo de referencia whine/hiss del autor | no disponible | whines, hiss (2 stems) | no disponible | no disponible | no disponible |

La comparativa con modelos de separación musical es solo orientativa: este modelo no compite en la tarea estándar de separación musical, sino en un dominio específico de audio de maquinaria. No se dispone de datos de benchmarks comparativos directos con otros modelos de separación de audio de motor en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos sintéticos y puede generalizar de forma limitada a grabaciones reales fuera del dominio de cabina de coche o sala simulado.
- En grabaciones reales, el ~16% de la energía residual (retumbe por debajo de 500 Hz) queda sin asignar; el modelo no está diseñado para separar componentes de baja frecuencia.
- El stem de voz solo cubre locuciones sintéticas de Kokoro-82M en inglés (89,7%), francés (5,7%) y español (4,6%); la voz real, otros idiomas o voces con características acústicas distintas pueden no separarse correctamente.
- Riesgo de filtración cruzada: en la prueba real, ~1,7% de la energía se enrutó erróneamente a `speech` por tonos de motor que se asemejan a voz.
- El modelo no realiza transcripción, reconocimiento de habla ni generación: es exclusivamente un separador de fuentes.
- Requiere entrada estéreo a 44,1 kHz; el mono debe duplicarse a L=R antes de la inferencia.
- Aunque la licencia es MIT, el uso comercial debe evaluar la idoneidad del modelo en dominios distintos al entrenado, dado el carácter sintético de los datos.
- El repositorio tiene muy pocas descargas (102) y ningún like, lo que indica una validación comunitaria escasa.
- La cuantización q8_0 resulta más grande que f16 en este modelo (~94 MB frente a ~80 MB) porque las normas y sesgos permanecen en float; se recomienda f16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Super3dMax/htdemucs-whine-hiss_clicks_speech_v1
- Repositorio de entrenamiento referenciado: https://github.com/ZFTurbo/Music-Source-Separation-Training
- Kokoro-82M TTS (generador del stem de voz): no disponible en la información proporcionada como enlace directo
- audio.cpp (runtime GGUF recomendado): no disponible en la información proporcionada como enlace directo
- Paper de HTDemucs: no disponible en la información proporcionada como enlace directo
