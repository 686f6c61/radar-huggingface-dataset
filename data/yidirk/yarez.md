# yidirk/yarez

## Resumen

Yarez es un modelo de predicción probabilística multivariante de series temporales orientado al mantenimiento predictivo de máquinas eléctricas, concretamente motores de inducción. Lo desarrolla el usuario yidirk y se distribuye en Hugging Face bajo licencia MIT. El modelo recibe un histórico de 512 pasos (con muestreo cada 15 minutos, aproximadamente 5,3 días) de cuatro canales objetivo (corriente RMS, temperatura de bobinado, vibración RMS y banda lateral de barra de rotor) junto con covariables conocidas de carga y temperatura ambiente, y produce cuantiles de predicción (q05 a q95) para 64 pasos de horizonte (16 horas).

Su relevancia radica en que combina forecasting probabilístico con evaluación de riesgo de fallo mediante una cabeza de riesgo aprendida y calibración conformal sobre datos propios del usuario. Está inspirado en el enfoque de Mistral AI Timestral y se ejecuta íntegramente en local, sin dependencias de servicios en la nube. La familia incluye cinco tamaños (xs, s, m, l y xl) con 0,15 M, 1,1 M, 4,8 M, 13 M y 32 M de parámetros, respectivamente; el modelo principal es el tamaño m (4,8 M de parámetros). El entrenamiento se realizó exclusivamente sobre datos sintéticos generados por un simulador físico, y la model card advierte explícitamente de que nada ha sido validado sobre máquinas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 4,8 M (tamaño m, modelo principal); familia: 0,15 M (xs), 1,1 M (s), 4,8 M (m), 13 M (l), 32 M (xl) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 512 pasos (~5,3 días con muestreo cada 15 min) |
| Tipos de cuantizacion | int8 (extra de exportacion); exportacion a ONNX |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (con exportacion adicional a ONNX) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo más allá de que se trata de un modelo de forecasting de series temporales multivariante con salida probabilística mediante regresión de cuantiles (9 cuantiles, de q05 a q95) e intervalos de predicción. Incluye una cabeza de riesgo aprendida que estima la probabilidad de fallo, y se complementa con calibración conformal sobre el histórico sano del usuario. El modelo acepta valores faltantes y canales opcionales ausentes, aplica padding en historiales de menos de 512 puntos y normaliza por ventana, por lo que no requiere escalado previo de sensores. La inferencia depende únicamente de `torch`, `numpy` y `safetensors`.

El entrenamiento se realizó íntegramente sobre datos sintéticos generados por un simulador físico. Cada máquina simulada se caracteriza por un tamaño (S, M o L), un régimen operativo (turnos, continuo, ciclos o lotes), un clima y entre 0 y 2 fallos entre rodamiento, barra de rotor, ensuciamiento, aislamiento, desequilibrio y desalineación. El desgaste progresa con la carga acumulada, no solo con el tiempo calendario. La model card no indica el número de tokens ni de trayectorias de entrenamiento, ni si se emplearon técnicas de RLHF o DPO. Los modelos pequeños pueden destilarse a partir de modelos mayores mediante el comando `yarez train --size xs --teacher ...`.

## Capacidades

- Generación de pronósticos probabilísticos multivariantes: cuantiles q05 a q95 para 4 canales objetivo (corriente RMS, temperatura de bobinado, vibración RMS y banda lateral de barra de rotor) a 64 pasos de horizonte (16 horas).
- Intervalos de predicción por canal y nivel de confianza (`interval(0.90, "t_wind")`).
- Evaluación de riesgo de umbral: probabilidad de superar límites definidos por el usuario dentro del horizonte (`risk("vib_rms", 7.0)`).
- Probabilidad de fallo a partir de una cabeza de riesgo aprendida (`failure_probability_within(8)`).
- Estado legible con diagnósticos: `OK`, `ATTENTION`, `ALERT` o `INSUFFICIENT_DATA`, con razones detalladas (probabilidades, umbrales y canales sin datos).
- Calibración conformal sobre el histórico sano del usuario.
- Soporte de covariables conocidas a futuro (`load` y `t_amb`, obligatorias) y covariables solo pasadas (`v_supply`).
- Tolerancia a valores faltantes y a canales opcionales ausentes; padding automático para historiales cortos y normalización por ventana sin escalado externo.
- Conversión de CSV en bruto mediante `yarez prepare` (mapeo de columnas, remuestreo a 15 minutos y conversión de unidades).
- Capacidades multilingües limitadas al inglés (`en`) según los metadatos; la interfaz y la documentación están en inglés.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Mantenimiento predictivo de motores de inducción en planta: el modelo pronostica vibración, temperatura de bobinado y corriente RMS a 16 horas con intervalos de confianza, lo que permite programar intervenciones antes de que se superen umbrales operativos.
- Monitorización de condición con alertas graduadas: mediante `assess` y una `AlertPolicy` configurable, se obtiene un estado `OK`/`ATTENTION`/`ALERT` que puede integrarse en un panel de operaciones para priorizar revisiones.
- Detección temprana de fallos en barras de rotor: el canal `sideband_db` y su pronóstico probabilístico permiten vigilar la evolución de bandas laterales asociadas a daños en barras de rotor.
- Planificación de mantenimiento basada en carga: al aceptar un plan futuro de carga y temperatura ambiente (`future=plan`), el modelo puede evaluar escenarios de producción intensiva y estimar el riesgo asociado antes de ejecutarlos.
- Integración en pipelines de datos industriales: la conversión de CSV con `yarez prepare` y la exportación a ONNX o int8 facilitan el despliegue en sistemas de adquisición existentes con remuestreo a 15 minutos.
- Investigación y evaluación de métodos probabilísticos: al incluir calibración conformal y regresión de cuantiles, sirve como referencia reproducible para comparar enfoques de forecasting probabilístico en series industriales.
- Despliegue en dispositivos con recursos limitados: las variantes xs (0,15 M) y s (1,1 M) permiten ejecución en CPU o hardware embebido para monitorización local, aunque en el caso de xs no debe usarse la probabilidad de fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,8 M de parámetros en el tamaño m, el peso en fp32 ronda los 19 MB, por lo que la huella es mínima; la model card no publica cifras de VRAM.
- GPU recomendadas: no disponible. La model card solo indica que es posible ejecutar sin GPU instalando primero PyTorch para CPU (`pip install torch --index-url https://download.pytorch.org/whl/cpu`).
- Cabe en GPU de consumo: sí, por el tamaño reducido (4,8 M de parámetros en el modelo principal y hasta 32 M en el tamaño xl), aunque no se especifican modelos concretos de GPU.
- Opciones de despliegue: inferencia local con `torch`, `numpy` y `safetensors`; exportación a ONNX e int8 mediante el extra `export`; instalación con `pip install "yarez[hub,data]"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; la model card únicamente cita como inspiración a Mistral AI Timestral, sin ofrecer datos comparativos de parámetros, contexto ni rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yarez (m) | 4,8 M | 512 pasos (15 min) | Sin benchmarks publicados | MIT | Hugging Face (`yidirk/yarez`) |
| Mistral AI Timestral | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre un simulador físico: nada ha sido validado sobre máquinas reales. La model card recomienda hacer backtest y calibrar con datos propios antes de tomar cualquier decisión.
- Las reglas de alerta por defecto (probabilidad de fallo ≥ 10 % para ATTENTION y ≥ 30 % para ALERT a 8 horas; probabilidad de superar umbral ≥ 20 % y ≥ 50 %) son puntos de partida arbitrarios y deben ajustarse a la tasa de falsas alarmas deseada y ser aprobadas por personal de mantenimiento.
- Los umbrales de ejemplo (7 mm/s de vibración y 130 °C de temperatura) son valores de demostración, no límites normativos; deben sustituirse por los estándares y la clase de aislamiento aplicables.
- El tiempo hasta umbral reportado no es una estimación de vida útil remanente.
- Con el tamaño xs deben ignorarse `failure_probability`, `failure_probability_within` y cualquier estado o razón derivados de `assess`; está pensado solo para objetivos embebidos.
- El tamaño xl no está recomendado por el momento.
- Si no se proporciona un plan de carga, el modelo asume que la carga futura y la temperatura ambiente son iguales a las de 24 horas antes, lo que puede degradar la precisión en regimenes variables.
- Menos de 1 día de histórico produce `INSUFFICIENT_DATA` salvo que ya exista una alerta; un canal con umbral sin mediciones durante más de 1 día genera al menos `ATTENTION`.
- Idiomas soportados limitados al inglés; no hay soporte multilingüe declarado.
- No se detallan sesgos conocidos ni tasas de alucinación (el modelo no es generativo de texto).
- Licencia MIT: permisiva para uso comercial, sin restricciones adicionales conocidas.
- Escaso respaldo comunitario: 0 descargas y 1 like en el momento de la consulta, lo que reduce la evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yidirk/yarez
- Modelo en subcarpetas: `yarez-xs/`, `yarez-s/`, `yarez-m/`, `yarez-l/`, `yarez-xl/`, `yarez-xs-distilled/` dentro del repositorio anterior
- PyTorch CPU: https://download.pytorch.org/whl/cpu
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
