# syh0119/oplus-causal-vocal-sep-v5.3c

## Resumen

`oplus-causal-vocal-sep-v5.3c` es un modelo de separación de fuentes de audio (2 stems: voz y acompañamiento) desarrollado por el usuario `syh0119` dentro del proyecto `oplus-causal-training`. Está diseñado específicamente para separación vocal/ instrumental en tiempo real y en dispositivo (móvil), con un pipeline de audio a audio a 48 kHz estéreo y una restricción estricta de causalidad: cero lookahead y bloques de 85,33 ms (8 tramas de STFT con `N_FFT = 2048` y `hop = 512`).

Técnicamente combina un底座 causal congelado de tipo TFC-TDF (1.205.192 parámetros) con una cabeza de mezcla compleja de doble fuente a resolución completa (`FullResComplexMixBandHead_V53`, 677.822 parámetros), para un total de 1.883.014 parámetros. El modelo se distribuye en formato ONNX (Opset-13, 8,0 MB) con 30 entradas y 30 salidas de estado explícitas para inferencia en streaming mediante ONNXRuntime.

Su relevancia radica en que demuestra que es posible alcanzar separación vocal utilizable en CPU y en dispositivos móviles con latencia muy baja (RTF de 0,101 en CPU de escritorio con 2 hilos), sin depender de GPU ni de modelos de gran tamaño. Las descargas registradas en Hugging Face son 0 y el repositorio ocupa 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TFC-TDF causal congelado + cabeza de mezcla compleja de doble fuente a resolución completa (`FullResComplexMixBandHead_V53`) |
| Parametros totales | 1.883.014 (1.205.192底座 + 677.822 cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; ventana causal de 0 frames de lookahead, bloque de 8 frames (4096 muestras, 85,33 ms) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | zh, en (según etiquetas del repositorio; el modelo procesa audio, no texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (Opset-13, `model.onnx`, 8.003.670 bytes) y PyTorch EMA (`band_head_v53c_ortho_vleak_360_ema.pt`) |

Datos adicionales de la model card: frecuencia de muestreo 48.000 Hz, estéreo (2 canales), STFT con `N_FFT = 2048`, `hop = 512` (10,67 ms/frame), ventana Hamming simétrica, 1024 bins retenidos (se descarta el bin Nyquist 1024). El modelo ONNX incluye 30 entradas y 30 salidas de estado explícitas para el bucle de streaming.

## Arquitectura y entrenamiento

La arquitectura se organiza en dos componentes principales. El primero es un底座 causal congelado de tipo TFC-TDF (Time-Frequency Convolution with Time-Distributed Fully-connected) de 1,205 M de parámetros, con 28 buffers de estado de convolución, que produce estimaciones base `v0` (voz) y `b0` (acompañamiento) sobre la STFT estéreo de entrada. El segundo es la cabeza `FullResComplexMixBandHead_V53` (677,8 k parámetros), que aplica pooling en 14 bandas de frecuencia, autoatención entre bandas de 2 capas (dimensión 96), una GRU causal por banda (hidden = 96, 0 lookahead), fusión a resolución completa sobre los 1024 bins (Conv1d en frecuencia, `c_full = 24`) y un mezclador complejo acotado de dos fuentes con cuatro términos: `d_v_real`, `d_v_cplx`, `d_b_rescue` (rescate de voz débil con atenuación cosenoidal por encima de 6 kHz) y conservación de energía mediante `b_out = mix - v_out`.

En la versión v5.3c se incorpora un "escudo" de proyección ortogonal de doble fuente por bandas en ventana corta (16 frames, 170,7 ms, proyección por mínimos cuadrados ortogonales 2x2 con protección de polaridad en B1), sin añadir parámetros ni latencia de inferencia. Según la documentación, esta mejora recupera las cuatro puertas duras que había perdido la versión v5.3b y corrige la polaridad de la banda B1. No se detallan en la información disponible el número de tokens o muestras de audio de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO o algún esquema de refuerzo equivalente.

## Capacidades

- Separación de audio en 2 stems: `vocals` + `background`, con conservación estricta de energía (la suma reconstruye la mezcla).
- Compatibilidad con salidas de 4 stems mediante suma de slots.
- Procesamiento en streaming causal con cero lookahead (0 frames futuros), adecuado para aplicaciones en tiempo real.
- Funcionamiento en CPU y en dispositivos móviles vía ONNXRuntime.
- Audio a 48 kHz estéreo con STFT de 2048 puntos y hop de 512.
- Inferencia por bloques de 85,33 ms (4096 muestras), lo que encaja en pipelines de baja latencia.
- Gestión de estados recurrentes mediante 30 tensores de estado explícitos en el grafo ONNX.
- No es un modelo de texto: no soporta tool calling, function calling, agentes ni razonamiento multi paso en el sentido de un LLM. Las etiquetas de idioma (`zh`, `en`) son metadatos del repositorio y no implican capacidad de generación lingüística.

## Casos de uso

- **Karaoke en aplicaciones móviles**: el modelo separa la voz guía del acompañamiento en tiempo real con bloques de 85,33 ms y RTF de 0,101 en CPU de escritorio, lo que permite reproducir la instrumental mientras se ofrece la pista vocal como referencia.
- **Llamadas y conferencias con supresión de música de fondo**: en un dispositivo móvil, el modelo puede aislar la voz del hablante del fondo musical antes de enviar el flujo al codificador de voz, gracias a su operación causal sin lookahead.
- **Edición de audio en directo para creadores de contenido**: integrar el ONNX en una estación de trabajo o en una app web para separar voz y música de grabaciones en vivo a 48 kHz, con la ventaja de conservación de energía (`b_out = mix - v_out`) para evitar artefactos de reconstrucción.
- **Transcripción y diarización asistida**: usar el canal `vocals` como paso de preprocesado antes de un sistema ASR, reduciendo el impacto de la música de fondo en la precisión del reconocimiento.
- **Procesado de música en chino y estilos tradicionales**: el modelo se ha evaluado específicamente con instrumentos como el guzheng y el erhu (con métricas de fuga documentadas de -17,5 dB y -35,19 dB en host), por lo que resulta relevante en flujos de audio con música tradicional china.
- **Monitorización de calidad en pipelines de producción de audio**: ejecutar el modelo en servidores CPU baratos para detectar si una grabación contiene música que interfiera con la voz y activar de forma automática el canal de rescate en pasarelas de llamadas.
- **Reducción de ruido y mejora de pistas de voz en aplicaciones de accesibilidad**: usar la salida `vocals` para alimentar audífonos o sistemas de amplificación en entornos ruidosos, con la latencia reducida del esquema causal.

## Benchmarks y rendimiento

La model card incluye una evaluación agrupada de 404 casos en desarrollo, agregando por grabación padre y por artista, con TF32 desactivado y muestreo idéntico (360/360). Los resultados reportados son los siguientes (valores seleccionados de la tabla oficial):

| Metrica | V4.24 | V5.3b | V5.3c (este modelo) | Dirección |
|---|---:|---:|---:|---|
| raw_score | 64,3514 | 65,3132 | 64,2788 | mayor mejor |
| host_score | 61,3028 | 61,9302 | 61,1795 | mayor mejor |
| PASS / FAIL / NA (100 puertas duras) | 74 / 18 / 8 | 70 / 22 / 8 | 74 / 18 / 8 | más PASS mejor |
| [00] gain_error raw (diag) | 0,4609 (F) | 0,5549 (P) | 0,5335 (P) | >= 0,50 |
| [18] weak hf_ref_error 2–6k raw | -0,2354 (F) | -0,2182 (F) | -0,1931 (P) | >= -0,20 |
| [22] weak hf_sir 6–12k raw | 0,0365 (P) | 0,2734 (P) | 0,1787 (P) | >= 0,0 |
| [36] weak 伴奏 SIR host vs A | -0,0379 (P) | -0,3492 (F) | -0,1797 (P) | >= -0,20 |
| [38] weak 人声 SI-SDR host vs A | -0,1657 (P) | -0,2174 (F) | -0,1744 (P) | >= -0,20 |
| [39] weak ref_error host vs A | -0,1940 (P) | -0,2365 (F) | -0,2087 (F) | >= -0,20 |
| [48] weak hf_ref_error 2–6k host | -0,1557 (P) | -0,2021 (F) | -0,1774 (P) | >= -0,20 |
| [12]/[42] 弱唱 ±1 dB 命中 (raw/host) | 27/24 | 29/26 | 29/26 | /64 |
| B1 polaridad host (`polarity_positive`) | True | False | True | True |
| Fuga de instrumental pura mediana raw/host (dB) | -48,00/-61,05 | -49,98/-63,63 | -49,19/-62,44 | menor mejor |
| Fuga en primeros 250 ms (arranque en frío) raw/host (dB) | -47,96/-55,59 | -51,87/-57,75 | -50,42/-56,95 | menor mejor |
| Guzheng `dev::96` fuga raw/host (dB) | -16,77/-16,86 | -17,29/-17,88 | -17,00/-17,52 | menor mejor |
| Erhu `intro::175` 250 ms raw/host (dB) | -32,42/-34,31 | -33,46/-35,68 | -33,04/-35,19 | menor mejor |

Rendimiento de inferencia en CPU de escritorio: 8,58 ms por bloque con 2 hilos (RTF = 0,101) y 19,59 ms en mediana con un hilo (RTF = 0,230). Consistencia numérica ONNX frente a PyTorch en 6 bloques: `max_y_err = 1,67e-6` y `max_state_err = 1,81e-4`. No se han publicado resultados comparativos con modelos externos de separación en la información disponible.

## Requisitos de hardware

- **VRAM / memoria**: no requiere GPU. El peso del ONNX es de 8 MB y la inferencia se ejecuta en CPU, por lo que la memoria residente es muy baja (del orden de decenas de MB con los buffers de estado).
- **GPU recomendadas**: no aplica; el modelo está orientado a CPU. Puede ejecutarse en GPU mediante ONNXRuntime si se desea, pero no es su objetivo.
- **Compatibilidad con GPU de consumo**: sí cabe en cualquier GPU de consumo, aunque la ventaja del modelo es que no la necesita.
- **Dispositivos móviles**: la model card indica que se puede ejecutar en tiempo real en CPU de móvil, aunque no se especifican qué modelos de móvil concretos ni el RTF medido en esos dispositivos.
- **Despliegue**: ONNXRuntime (formato distribuido), con soporte de streaming mediante 30 tensores de estado explícitos. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de audio de este tipo).
- **Latencia y throughput**: por bloque de 85,33 ms, inference de 8,58 ms en CPU de escritorio a 2 hilos (RTF 0,101) y 19,59 ms a 1 hilo (RTF 0,230).

## Comparativa con modelos similares

No se proporcionan modelos comparables en la información disponible. La model card se centra en la comparación interna entre versiones del propio proyecto (V4.24, V5.1-A, V5.2-A, V5.3, V5.3b y V5.3c). No se dispone de datos comparativos frente a Demucs, Spleeter, Open-Unmix u otros modelos de separación de fuentes en la documentación disponible.

## Limitaciones y advertencias

- **Techo de capacidad del底座 congelado**: con 1,2 M de parámetros causales y 0 lookahead, la fuga en instrumentos de cuerda y pulsación de alta energía (guzheng, `dev::96` en torno a -17,5 dB) y en voces extremadamente débiles (por debajo de -40 dB) alcanza límites de identificación física, según el propio autor.
- **Compromiso entre fuga y voces débiles**: el autor documenta que, con el底座 congelado, el ajuste fino de la cabeza solo mueve el resultado en el rango raw 64,3–65,3 y PASS 70–74, sin poder superar simultáneamente el P10 de multitrack real (-2,92 dB frente a un umbral de -0,30 dB) y la tasa de acierto en voces débiles.
- **Puerta [39] en estado FAIL**: en la versión v5.3c, la métrica `[39] weak ref_error host vs A` se queda en -0,2087 (FAIL, umbral -0,20) frente a -0,1940 (PASS) de la línea base V4.24. Es una regresión conocida.
- **Voces muy débiles**: la tasa de acierto ±1 dB en voces débiles es de 29/26 sobre 64, lejos del 100 %.
- **Riesgo de artefactos en audio**: al ser un modelo de audio, puede introducir artefactos espectrales, especialmente en música con instrumentos de alta energía y ritmos marcados; no hay evaluación de escucha subjetiva (MOS) en la información disponible.
- **Licencia no disponible**: no se especifica la licencia en el repositorio ni en la model card. No se puede asumir uso comercial sin consultar al autor.
- **Metadatos de idioma engañosos**: las etiquetas `zh` y `en` se refieren probablemente a la documentación y a los datos de evaluación, no a capacidad multilingüe del modelo de audio.
- **Repositorio recién publicado**: 0 descargas, 1 like y actualización inmediata tras la creación (2026-12-27). No hay evidencia de comunidad, soporte ni mantenimiento.
- **Idioma de la documentación**: la model card está íntegramente en chino; se recomienda validar los detalles técnicos antes de llevarlo a producción.
- **Uso en producción**: no hay documentación sobre compatibilidad con versiones concretas de ONNXRuntime, sistemas operativos móviles (Android/iOS) ni endurecimiento de seguridad del grafo ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/syh0119/oplus-causal-vocal-sep-v5.3c
- Repositorio GitHub y release v5.3c-causal-closeout: https://github.com/syh0119/oplus-causal-training/releases/tag/v5.3c-causal-closeout
- Repositorio GitHub (raíz): https://github.com/syh0119/oplus-causal-training
