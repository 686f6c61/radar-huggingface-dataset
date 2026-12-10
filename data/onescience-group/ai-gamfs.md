# OneScience-Group/AI-GAMFS

## Resumen

AI-GAMFS es un sistema de pronóstico global de aerosoles y meteorología basado en aprendizaje automático, desarrollado por equipos del Instituto de Ciencias Meteorológicas de China, el Centro Meteorológico Nacional de China, la NASA y colaboradores. El modelo genera pronósticos a cinco días con intervalos de tres horas, cubriendo profundidad óptica de aerosoles (AOD), componentes ópticos y concentraciones en superficie, además de variables meteorológicas acopladas.

La arquitectura combina Vision Transformer y U-Net con un esquema de modelos de relevo (relay) a 3, 6, 9 y 12 horas, entrenados sobre 54 variables de aerosoles y meteorología de MERRA-2 para el período 1980-2021. El repositorio de Hugging Face es una reproducción de ingeniería independiente de las especificaciones públicas del sistema original, publicado bajo licencia Apache 2.0, aunque no incluye pesos entrenados listos para usar.

Su relevancia actual reside en el interés creciente por sustituir o complementar los modelos de transporte químico y de circulación atmosférica tradicionales, computacionalmente costosos, con aproximaciones neuronales capaces de producir pronósticos operativos de calidad del aire a escala global. El sistema está orientado a la comunidad de ciencias de la Tierra y a pipelines de validación e inferencia sobre frameworks como PyTorch y OneScience.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer + U-Net con modelos de relevo a 3/6/9/12 horas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana espacio-temporal de pronóstico de 5 días a intervalos de 3 h) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos; el modelo procesa variables físicas, no texto) |
| Licencia | apache-2.0 (repositorio); paper original bajo CC BY-NC-ND 4.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos entrenados en `weight/`) |

## Arquitectura y entrenamiento

El sistema emplea una arquitectura híbrida de Vision Transformer y U-Net para procesar campos globales de variables atmosféricas, junto con cuatro modelos de relevo que cubren horizontes de 3, 6, 9 y 12 horas. Estos modelos se encadenan para producir 40 pasos de pronóstico a intervalos de tres horas, es decir, cinco días completos de simulación. La inferencia genera los 40 pronósticos tridimensionales y un informe de evaluación que calcula RMSE finito y correlación de AOD.

El entrenamiento se realizó con 54 variables de aerosoles y meteorología del reanálisis MERRA-2, abarcando el período 1980-2021. No se especifican en la información disponible el número total de tokens, la composición exacta del dataset más allá de MERRA-2, ni si se aplicaron técnicas de ajuste por refuerzo o preferencias. El repositorio permite entrenamiento multi-GPU mediante `torchrun` y ofrece scripts de datos sintéticos, entrenamiento, inferencia y evaluación de métricas de aerosoles.

## Capacidades

- Pronóstico global de AOD (profundidad óptica de aerosoles) a cinco días con resolución temporal de tres horas.
- Predicción de componentes ópticos de aerosoles y concentraciones en superficie.
- Seguimiento de transporte regional de contaminantes, incluidos eventos de polvo y humo.
- Pronóstico acoplado de aerosoles y variables meteorológicas.
- Generación de 40 pasos de pronóstico por ejecución de inferencia.
- Evaluación integrada de métricas de aerosoles (RMSE y correlación de AOD).
- Ejecución en entornos ModelScope/OneCode para validación de datos, entrenamiento, inferencia y visualización.
- Entrenamiento distribuido multi-GPU y soporte de aceleradores DCU.
- No soporta tool calling, agentes conversacionales ni generación de texto: es un modelo numérico de ciencias de la Tierra.

## Casos de uso

- Pronóstico operativo de calidad del aire: el sistema produce campos globales de AOD y concentraciones en superficie cada tres horas hasta cinco días, lo que permite alimentar alertas sanitarias y sistemas de información pública sobre contaminación atmosférica.
- Seguimiento de tormentas de polvo: al pronosticar componentes de aerosoles y su transporte regional, permite anticipar episodios de polvo sahariano o asiático con varios días de antelación y coordinar avisos aeronáuticos.
- Monitorización de humo por incendios forestales: la predicción de concentraciones y componentes ópticos facilita estimar la dispersión de penachos de humo y su impacto en la visibilidad y la salud de poblaciones downwind.
- Investigación climática y validación de modelos: los pronósticos acoplados de aerosoles y meteorología sirven para comparar con modelos de transporte químico tradicionales y evaluar sesgos en reanálisis como MERRA-2.
- Integración en pipelines de asimilación de datos: la salida de 40 pasos a intervalos de tres horas puede asimilarse en sistemas operativos de predicción numérica para corregir campos de aerosoles.
- Desarrollo y reproducción científica: el repositorio permite ejecutar entrenamiento multi-GPU con `torchrun`, validar métricas de AOD y reproducir experimentos del paper en entornos GPU o DCU, útil para grupos de investigación que quieran adaptar el sistema a otras regiones o reanálisis.
- Evaluación comparativa de arquitecturas neuronales para ciencias de la Tierra: la combinación Vision Transformer + U-Net con modelos de relevo puede servir como referencia para probar variantes arquitectónicas en pronóstico de campos globales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la inferencia produce un informe con RMSE y correlación de AOD, pero no se proporcionan valores numéricos concretos ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño de los campos globales y de la resolución espacial, no especificados).
- GPU recomendadas: no se detallan modelos concretos; la model card recomienda GPU o DCU y menciona entrenamiento multi-GPU mediante `torchrun --nproc_per_node=2`.
- Aceleradores DCU: soportados con DTK 25.04.2 o versión compatible recomendada por OneScience.
- CPU: válida únicamente para validación de conectividad con la configuración de muestra pequeña por defecto (smoke test).
- Opciones de despliegue: scripts propios del repositorio (`scripts/inference.py`, `scripts/result.py`) sobre PyTorch; entorno OneScience con extras `earth-gpu` o `earth-dcu`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución temporal | Horizonte | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| AI-GAMFS | Vision Transformer + U-Net con modelos de relevo | 3 h | 5 días | Apache 2.0 (repo); paper CC BY-NC-ND 4.0 | No incluidos en el repositorio |
| Modelos de transporte químico tradicionales (p. ej. GEOS-Chem, CAMS) | Físicos deterministas | Variable (típicamente 1-3 h) | Variable | Variable según modelo | Código y datos públicos en muchos casos |
| Otros modelos neuronales de pronóstico atmosférico | Transformer / Graph Neural Network | Variable | Variable | Variable | Variable |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no incluye pesos entrenados: `weight/` está vacío y el paper no proporciona un enlace oficial a pesos precargados, por lo que no es posible usar el modelo directamente sin entrenarlo.
- El repositorio se declara como una reproducción de ingeniería independiente de las especificaciones públicas, no como la implementación oficial del sistema original.
- La licencia del paper original es CC BY-NC-ND 4.0, lo que restringe usos comerciales y obras derivadas del contenido publicado, aunque el repositorio se distribuya bajo Apache 2.0; conviene revisar los términos de cada componente (código, pesos, datos).
- Los datos de entrenamiento provienen de MERRA-2 (1980-2021), por lo que el modelo hereda los sesgos y limitaciones del reanálisis, incluida su resolución espacial y sus incertidumbres en regiones con escasa cobertura observacional.
- No se documentan evaluaciones de sesgo, calibración ni robustez ante eventos extremos.
- El modelo está orientado exclusivamente a variables físicas de ciencias de la Tierra; no procesa texto ni admite interacción conversacional.
- Riesgo de alucinación en el sentido de predicciones no físicamente consistentes fuera del dominio de entrenamiento; no se han publicado análisis de incertidumbre.
- El idioma de la documentación es inglés; no hay soporte multilingüe declarado más allá de la sección en chino de la model card.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OneScience-Group/AI-GAMFS
- Paper: Advancing operational global aerosol forecasting with machine learning: https://doi.org/10.1038/s41586-026-10234-y
- Entorno OneScience (índice de paquetes): http://mirrors.onescience.ai:3141/pypi/simple/
