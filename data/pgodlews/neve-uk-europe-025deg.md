# pgodlews/neve-uk-europe-025deg

## Resumen

Névé UK & Europe 0.25° es un modelo neuronal de predicción meteorológica regional de superficie, desarrollado por el usuario pgodlews y publicado en Hugging Face bajo licencia CC-BY-4.0. Se trata de un modelo de pronóstico determinista a 48 horas sobre una rejilla nativa de 0.25° (aproximadamente 28 km) que cubre Reino Unido, Irlanda, Atlántico Norte, Islandia y Europa occidental, septentrional y central, con una rejilla exacta de 90 × 270 celdas. El modelo predice las 18 variables de superficie de ERA5 a partir de dos estados consecutivos separados 3 horas.

Con 10,72 millones de parámetros y un peso de solo 41 MB en safetensors, el modelo está pensado para ejecutarse en hardware muy modesto: 87 ms por pronóstico de 48 horas en una RTX 3090 y 1,17 s en CPU de portátil. Fue entrenado con 46 años de reanálisis ERA5 (1979-2024, 134.416 marcos cada 3 horas) en una única RTX 3090 durante unas 5 horas, y se evaluó sobre 1.212 rollouts no vistos de 2025 a agosto de 2026.

Su relevancia radica en demostrar que un forecaster regional de superficie puede entrenarse y desplegarse con recursos de consumidor, con un RMSE de 2 m de temperatura a 24 h de ±1,03 °C en el interior de Reino Unido y Europa y un ROC-AUC de 0,86 para ocurrencia de lluvia. Su ámbito honesto es de 3 a 24 horas (útil hasta ~36 h); más allá, la falta de dinámica de niveles superiores y de forzamiento lateral limita la habilidad frente a modelos globales 3D como IFS, UKV o GraphCast.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-ResUNet de 3 niveles con 4 bloques FlashAttention (SDPA) y convoluciones depthwise 7×7 en el cuello de botella |
| Parametros totales | 10.720.403 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 2 estados consecutivos cada 3 h, horizonte de pronóstico de 48 h (16 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo numérico meteorológico, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (model.safetensors, 41 MB) |

## Arquitectura y entrenamiento

El modelo, denominado internamente LeedsUKWeatherNet / RegionalWeatherNet, es una red convolucional tipo U-Net con bloques ConvNeXt y atención. La resolución de entrada es 90 × 270 y se reduce progresivamente a 48 × 136, 24 × 68 y 12 × 34; en el cuello de botella se aplican 4 bloques de FlashAttention (SDPA) junto con convoluciones depthwise 7×7, de modo que los sistemas del Atlántico Norte pueden atender directamente a Reino Unido y Europa en un solo paso. La entrada combina dos estados consecutivos [x_{t-3h}, x_t], la tendencia x_t − x_{t-3h}, campos estáticos (latitud y longitud normalizadas, máscara tierra-mar exacta y un proxy barométrico de orografía que resuelve los Pennines, las Highlands escocesas, Gales, los Alpes y los montes escandinavos) y canales cíclicos de hora UTC y día del año.

La salida tiene dos cabezas: una actualización residual de estado de 18 canales con recorte físico vectorizado (i10fg, tp, sd, tcwv, ssrd, cape y swh ≥ 0; tcc en [0, 1]) y un logit calibrado de ocurrencia de lluvia P(tp > 0). El entrenamiento usó únicamente ERA5 final (sin contaminación de ERA5T) del perfil `fine` del dataset pgodlews/neve-era5, con 134.416 marcos de 1979-01 a 2024-12 y un conjunto de test retenido de 4.864 marcos de 2025-01 a 2026-08. Se realizó en dos etapas en bf16 sobre una RTX 3090: una primera de un paso a 3 h (12 épocas, 149,5 min) y una segunda de ajuste fino autorregresivo multi-paso (6 épocas con rollouts de 2×6 h, 2×12 h y 2×24 h, 157,6 min), con una pérdida espacial con énfasis gaussiano 2× centrado en Leeds y Gran Bretaña.

## Capacidades

- Pronóstico determinista de 18 variables de superficie ERA5 (temperatura a 2 m, presión a nivel del mar, viento y rachas, precipitación total, nieve, cobertura nubosa, radiación, CAPE, altura de ola, entre otras) sobre una rejilla de 0.25°.
- Predicción de ocurrencia de lluvia mediante una cabeza binaria calibrada (ROC-AUC de 0,86).
- Pronóstico autorregresivo de 48 horas en 16 pasos de 3 horas, con decodificación completa en ~87 ms en GPU y ~1,17 s en CPU.
- Acepta tanto lecturas de rango de Névé ERA5/ERA5T como entradas personalizadas con forma (2, 18, 90, 270).
- Cobertura geográfica amplia: de Londres, Leeds, Edimburgo y Dublín hasta París, Ámsterdam, Berlín, Oslo, Estocolmo, Reikiavik y Varsovia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso lingüístico ni capacidades multilingües; es un modelo numérico, no un modelo de lenguaje.

## Casos de uso

- Pronóstico local de corto plazo en el Reino Unido: el modelo genera 48 h de temperatura, viento y precipitación a 0.25° en menos de 2 s en CPU, adecuado para estaciones meteorológicas personales o paneles locales.
- Predicción de ocurrencia de lluvia para logística y eventos: la cabeza binaria calibrada permite umbralizar P(tp > 0) y activar avisos operativos con antelación de 3 a 24 h.
- Investigación y docencia en IA meteorológica: al ser un checkpoint de 41 MB con notebook de reproducción en Colab, sirve para experimentar con arquitecturas ConvNeXt-ResUNet y ajuste autorregresivo sin infraestructura dedicada.
- Despliegue en dispositivos de borde: con ~500 MB de RAM y 1,17 s por pronóstico, puede ejecutarse en una Raspberry Pi 5 o en un VPS barato para servicios de pronóstico embebidos.
- Evaluación comparativa de modelos regionales: su conjunto de test retenido 2025-2026-08 con 1.212 rollouts permite comparar con persistencia y con modelos globales en la misma rejilla.
- Generación de escenarios de precipitación y viento para agricultura o energía eólica a escala regional, usando las variables de racha y radiación incluidas en la salida.
- Análisis de episodios históricos: el modelo reproduce eventos como la tormenta Éowyn y permite estudiar la evolución de sistemas atlánticos en la ventana de 3 a 36 h.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RMSE temperatura a 2 m a 24 h (interior Reino Unido/Europa) | ±1,03 °C |
| RMSE temperatura a 2 m a 24 h (celda de Leeds) | ±1,24 °C |
| RMSE MSLP en Leeds | ±2,68 hPa |
| RMSE racha de viento | ±1,93 m/s |
| ROC-AUC ocurrencia de lluvia | 0,86 |
| MSE de validación etapa 1 (held-out) | 0,04228 (persistencia: 0,19384; −78,2 %) |
| BCE de lluvia etapa 1 | 0,1769 (inicial: 0,2714) |
| Rollouts de evaluación | 1.212 (2025 a 2026-08) |

No se han publicado resultados comparativos con MMLU, HumanEval o GSM8K por tratarse de un modelo meteorológico, no lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: 110 MB en GPU para un pronóstico de 48 h (16 pasos); funciona en cualquier GPU con ≥ 2 GB, incluida una T4 gratuita de Colab o Apple MPS.
- RAM en CPU: ~500 MB para el mismo pronóstico; ejecutable en portátil, VPS barato o Raspberry Pi 5.
- GPU recomendadas: RTX 3090 como referencia de entrenamiento e inferencia (87 ms, 5,4 ms/paso); cualquier GPU consumer moderna es suficiente.
- Cabe en GPU de consumidor: sí, en todas las GPU con ≥ 2 GB de VRAM.
- Opciones de despliegue: PyTorch con el wrapper NeveRegionalForecaster incluido en modeling_neve_regional.py; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 87 ms por pronóstico de 48 h en RTX 3090 y 1,17 s en CPU (73 ms/paso); descarga de 41 MB y ~15 MB adicionales por fecha de inicialización al obtener dos timestamps de Névé o ECMWF.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Névé UK & Europe 0.25° | 10,72 M | 0.25° (~28 km) | 48 h (16 pasos de 3 h) | CC-BY-4.0 | Hugging Face, pesos abiertos |
| GraphCast | no disponible en la informacion | 0.25° | 10 dias | no disponible en la informacion | pesos abiertos (DeepMind) |
| ECMWF IFS | no disponible en la informacion | 0.25° o superior | hasta 10 dias | propietaria/servicio | operativo, no abierto |
| Met Office UKV | no disponible en la informacion | ~2 km sobre Reino Unido | ~5 dias | propietaria | operativo, no abierto |

No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada; la model card solo compara cualitativamente con IFS, UKV y GraphCast, señalando que la habilidad de Névé decae frente a ellos más allá de 30-48 h por la ausencia de dinámica de niveles superiores y de forzamiento lateral.

## Limitaciones y advertencias

- Modelo solo de superficie: no incluye niveles de presión en altura ni forzamiento lateral externo, lo que limita la habilidad más allá de 30-48 h.
- Los sistemas atlánticos rápidos que entran por el oeste de 45°W y la falta de dinámica de la corriente en chorro provocan una pérdida de habilidad frente a modelos globales 3D.
- Ventana útil real de 3 a 24 h (útil hasta ~36 h); no debe usarse como sustituto de NWP operativo en horizontes largos.
- Énfasis gaussiano 2× en la pérdida centrado en Leeds y Gran Bretaña: el rendimiento puede ser desigual fuera de esa región, aunque la model card reporta métricas para el interior de Reino Unido y Europa.
- Riesgo de alucinación no aplica en sentido lingüístico, pero sí de deriva en rollouts autorregresivos largos; la etapa 2 de ajuste mitiga parcialmente este efecto.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se documentan restricciones adicionales.
- Sin datos publicados sobre sesgos geográficos o estacionales más allá del conjunto de test retenido 2025-2026-08.
- No disponible información sobre cuantizaciones, idiomas ni pipeline de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/neve-uk-europe-025deg
- Dataset de entrenamiento: https://huggingface.co/datasets/pgodlews/neve-era5
- Notebook de reproducción en Colab: https://colab.research.google.com/github/pgodlews/neve/blob/main/notebooks/08_leeds_uk_highres_forecaster.ipynb
- Notebook en GitHub: https://github.com/pgodlews/neve/blob/main/notebooks/08_leeds_uk_highres_forecaster.ipynb
- Repositorio GitHub del proyecto: https://github.com/pgodlews/neve
