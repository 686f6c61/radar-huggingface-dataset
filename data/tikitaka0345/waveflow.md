# tikitaka0345/WaveFlow

## Resumen

WaveFlow es un modelo de flow matching condicional para predicción probabilística de oleaje y nivel del agua sobre mallas no estructuradas. Lo desarrolla el YangLabHKUST (Universidad de Ciencia y Tecnología de Hong Kong) y se publica bajo licencia CC BY 4.0 para los pesos y MIT para el código. El modelo genera ensambles de altura de ola significante (Hs), periodo de pico (Tp), dirección media (Dm) y nivel del agua, condicionados por campos atmosféricos (reanálisis ERA5 en preentrenamiento, pronósticos de ensamble IFS en inferencia) y, opcionalmente, la fase de marea.

La relevancia actual radica en que sustituye o complementa los modelos numéricos de propagación de oleaje (tipo WAVEWATCH III o SWAN) con un surrogate neuronal que produce ensambles probabilísticos en una fracción del coste computacional, operando directamente sobre mallas costeras y globales no estructuradas. Se liberan dos checkpoints: uno regional para aguas de Hong Kong (45,7 M de parámetros) y otro global (966 M de parámetros), ambos con pesos EMA integrados en el `state_dict`.

El repositorio ocupa 7,4 GB e incluye los pesos, los activos de malla y estadísticas de normalización, y casos de forzamiento opcionales. No es un modelo de lenguaje: es un modelo científico de dominio específico para riesgo costero y predicción marina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching condicional sobre malla no estructurada (no disponible el detalle interno del backbone) |
| Parametros totales | 45,7 M (checkpoint regional Hong Kong) / 966 M (checkpoint global) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia textual; opera sobre mallas y campos atmosféricos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (documentación y metadatos); el modelo no procesa lenguaje natural |
| Licencia | Pesos: CC BY 4.0; código: MIT; activos de terceros con sus propias licencias |
| Formato de pesos | PyTorch (`.pt`) con pesos EMA integrados en `model_state_dict` |

## Arquitectura y entrenamiento

WaveFlow es un modelo de flow matching condicional diseñado para predicción probabilística en mallas no estructuradas. La condición de entrada son campos atmosféricos (ERA5 para preentrenamiento, ensamble IFS para predicción) y, opcionalmente, la fase de marea. La salida es un ensamble de cuatro variables: altura de ola significante (Hs), periodo de pico (Tp), dirección media (Dm) y nivel del agua. El detalle exacto del backbone (tipo de red, mecanismo de atención o grafo) no está especificado en la información disponible; el repositorio de GitHub remite a la configuración exacta y al bucle de entrenamiento.

Se publican dos checkpoints finales: `waveflow-hk-4var-ep50.pt` (45,7 M de parámetros, 50 épocas, dominio de aguas de Hong Kong) y `waveflow-global-4var-ep200.pt` (966 M de parámetros, 200 épocas, océano global). Los pesos almacenados son EMA, con los buffers no-EMA preservados; deben cargarse con `training.use_ema=false` y `sampling.use_ema_for_sampling=false`. El número de tokens de entrenamiento no está disponible; el conjunto de datos tiene DOI en Zenodo con metadatos y SHA256. No se menciona RLHF ni DPO, al no ser un modelo de lenguaje.

## Capacidades

- Predicción probabilística de ensambles de oleaje y nivel del agua sobre mallas no estructuradas (costeras y globales).
- Generación de ensambles de múltiples miembros (el ejemplo de la model card usa 10 miembros para Hs global).
- Condicionamiento por campos atmosféricos de reanálisis (ERA5) y por pronósticos de ensamble (IFS ENS).
- Condicionamiento opcional por fase de marea.
- Predicción de cuatro variables simultáneas: Hs, Tp, Dm y nivel del agua.
- Soporte de inferencia con forzamiento ERA5 o IFS ENS mediante el flag `sampling.atm_source=ens`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje natural.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Predicción operativa de oleaje en aguas de Hong Kong: el checkpoint regional de 45,7 M de parámetros permite generar ensambles de Hs, Tp, Dm y nivel del agua condicionados por IFS ENS, adecuado para alerta temprana costera con coste computacional reducido frente a modelos numéricos de propagación.
- Evaluación de riesgo costero y diseño de infraestructuras: los ensambles probabilísticos de altura de ola y nivel del agua permiten estimar percentiles y periodos de retorno para dimensionar diques, puertos y defensas costeras.
- Investigación climática y oceanográfica: el checkpoint global de 966 M de parámetros permite estudiar variabilidad de oleaje a escala oceánica condicionada por reanálisis ERA5, con ensambles que capturan incertidumbre.
- Asimilación y comparación con modelos numéricos: el modelo puede usarse como surrogate para generar campos de oleaje en mallas no estructuradas y comparar con salidas de WAVEWATCH III o SWAN en estudios de validación.
- Simulación de eventos extremos: el caso Ragasa incluido en el archivo de forzamiento opcional permite reproducir un evento real de oleaje extremo con miembros IFS ENS, útil para análisis post-evento y calibración de alertas.
- Integración en pipelines de investigación reproducibles: el repositorio incluye `reproduce.py` y `main.py --mode sample`, lo que permite ejecutar recetas de figuras y muestreo con configuraciones versionadas y checksums SHA256 para trazabilidad.
- Reentrenamiento y ajuste fino con hindcasts propios: la documentación `TRAINING.md` describe el entrenamiento sobre datos de hindcast del usuario, útil para adaptar el modelo a dominios costeros específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño de pesos, el checkpoint regional (183,1 MB en disco, 45,7 M de parámetros) cabe holgadamente en GPUs consumer; el checkpoint global (3.883,3 MB en disco, 966 M de parámetros) requiere al menos ~4 GB solo para pesos en precisión de almacenamiento, más memoria para activaciones y ensambles de múltiples miembros.
- GPU recomendadas: no especificadas en la información disponible; el repositorio de GitHub (`WEIGHTS.md`) documenta los requisitos exactos de GPU.
- Cabe en GPU consumer: el checkpoint regional sí; el global depende de la memoria disponible para el número de miembros del ensamble y el tamaño de la malla.
- Opciones de despliegue: inferencia vía PyTorch con `main.py --mode sample` y `reproduce.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible; las alternativas naturales del dominio (modelos numéricos de propagación de oleaje como WAVEWATCH III o SWAN, o surrogates neuronales de oleaje) no se detallan en la model card con métricas comparables.

## Limitaciones y advertencias

- Modelo de dominio específico (oleaje y nivel del agua): no es un modelo de lenguaje ni de propósito general; no debe evaluarse con benchmarks de NLP.
- Riesgo de alucinación en sentido literal no aplica, pero sí existe riesgo de predicciones físicamente inconsistentes fuera del dominio de entrenamiento (mallas, regiones o condiciones atmosféricas no vistas).
- El checkpoint regional está entrenado para aguas de Hong Kong; su uso fuera de ese dominio no está validado.
- El checkpoint global requiere forzamiento atmosférico adecuado (ERA5 o IFS ENS); la calidad de la predicción depende de la calidad del forzamiento.
- Los pesos deben cargarse con `training.use_ema=false` y `sampling.use_ema_for_sampling=false` porque los EMA ya están integrados en `model_state_dict`; cargarlos de otro modo puede producir resultados incorrectos.
- Licencia CC BY 4.0 para los pesos: permite uso comercial con atribución; el código es MIT; los activos de terceros (ERA5, IFS ENS, WeatherBench2) mantienen sus propias licencias y restricciones, detalladas en `THIRD_PARTY.md`.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción comunitaria ni validación independiente publicada.
- No se dispone de información sobre cuantización, latencia ni requisitos exactos de GPU en la model card; deben consultarse en el repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/tikitaka0345/WaveFlow
- GitHub (código, entrenamiento y despliegue): https://github.com/YangLabHKUST/WaveFlow
- Dataset (DOI Zenodo): https://doi.org/10.5281/zenodo.24106732
