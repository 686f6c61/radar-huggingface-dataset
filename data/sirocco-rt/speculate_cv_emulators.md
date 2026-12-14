# Sirocco-rt/speculate_cv_emulators

## Resumen

`Sirocco-rt/speculate_cv_emulators` es un conjunto de emuladores neuronales publicados por el equipo de SIROCCO (Sirocco-rt) para acelerar la síntesis de espectros de vientos de disco de acreción en variables cataclísmicas (CV, cataclysmic variables). No es un modelo de lenguaje: es un emulador de código de transferencia radiativa que sustituye las simulaciones Monte Carlo de SIROCCO por una red neuronal, reduciendo el coste computacional de generar un espectro sintético de horas a fracciones de segundo. El modelo se distribuye como un repositorio de 0,1 GB con pesos y utilidades de inferencia, y se acompaña de dos rejillas de entrenamiento publicadas como datasets (`speculate_cv_bl_grid_v87f` y `speculate_cv_no-bl_grid_v87f`).

La relevancia del proyecto es práctica: el ajuste de modelos físicos a espectros observados requiere evaluar el modelo directo miles de veces por cada objeto, lo que con SIROCCO completo es prohibitivo. El emulador hace viable el ajuste bayesiano a gran escala de espectros de CV, un caso de uso descrito en el artículo de Wallis et al. (2026) enviado a arXiv (2610.07364). La licencia es GPL-3.0, lo que condiciona su integración en código propietario.

La información disponible en la model card es muy escasa en cuanto a arquitectura, número de parámetros y métricas de error del emulador; esta ficha refleja únicamente lo que el autor publica y marca como "no disponible" todo lo demás.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (emulador neuronal de espectros; red entrenada sobre salidas de SIROCCO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (repositorio de 0,1 GB; formato de los ficheros no especificado en la model card) |

## Arquitectura y entrenamiento

El emulador se entrena sobre rejillas sintéticas generadas con SIROCCO, un código público de ionización y transferencia radiativa Monte Carlo para flujos astrofísicos (Matthews et al. 2024, MNRAS). Las dos rejillas publicadas corresponden a configuraciones con y sin "bl" (bound-free / líneas de recombinación, según la nomenclatura del proyecto), y cubren el espacio de parámetros físicos de vientos de disco en variables cataclísmicas.

La model card no detalla la topología de la red, el número de capas ni el tamaño del conjunto de entrenamiento en número de espectros. Tampoco indica si se usó validación cruzada, función de pérdida concreta ni técnicas de regularización. El paquete se acompaña de infraestructura de ajuste ("emulator and fitting package") descrita en el artículo de Wallis et al. (2026), que es la referencia técnica a consultar para los detalles de arquitectura y precisión.

## Capacidades

- Predicción rápida de espectros sintéticos de vientos de disco de acreción a partir de parámetros físicos, sustituyendo la simulación Monte Carlo completa.
- Dos modos de emulación correspondientes a las dos rejillas publicadas: con y sin componente bl.
- Integración con el paquete de ajuste SPECULATE para inferencia de parámetros sobre espectros observados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Ajuste de parámetros físicos de variables cataclísmicas: el emulador evalúa el modelo directo en milisegundos, permitiendo cadenas MCMC o nested sampling con decenas de miles de evaluaciones por objeto, algo inviable con SIROCCO completo.
- Generación de librerías espectrales sintéticas: producción masiva de espectros sobre rejillas de parámetros para comparar poblaciones de CV o construir plantillas de ajuste.
- Análisis de campañas espectroscópicas: ajuste sistemático de cientos de espectros de sondeos (por ejemplo, SDSS) sin necesidad de un clúster dedicado por objeto.
- Docencia y prototipado: exploración interactiva de cómo cambia el espectro al variar parámetros del viento sin esperar horas de simulación.
- Validación de SIROCCO: comparación rápida entre la salida completa y la emulada para detectar regiones del espacio de parámetros donde el emulador falla.
- Integración en pipelines de reducción y análisis: al ser un paquete Python con licencia GPL-3.0, puede incorporarse en flujos de análisis astronómico abiertos que ya usen el ecosistema SIROCCO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 0,1 GB, por lo que cabe en cualquier disco local.
- VRAM: no disponible; el tamaño del modelo no se especifica, pero por el tamaño del repositorio es probable que quepa en GPU de consumo, aunque esto no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Despliegue: el proyecto se distribuye como paquete Python asociado a SPECULATE (GitHub `sirocco-rt/speculate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la motivación del proyecto es precisamente reducir el coste frente a la simulación Monte Carlo, pero no se publican cifras concretas en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sirocco-rt/speculate_cv_emulators | Emulador de espectros de vientos de disco | no disponible | no aplica | GPL-3.0 | Hugging Face |
| SIROCCO (código original) | Monte Carlo de transferencia radiativa | no aplica | no aplica | ver repositorio | GitHub |
| Emuladores de espectros estelares (por ejemplo, familias tipo "neural spectral emulator") | Redes sobre rejillas sintéticas | variable | no aplica | variable | variable |

No se dispone de una comparación cuantitativa con alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, errores de generalización ni regiones de validez del emulador; hay que consultar el artículo de Wallis et al. (2026) antes de usarlo en producción científica.
- Riesgo de extrapolación: al ser un emulador entrenado sobre rejillas concretas, fuera del espacio de parámetros cubierto por `speculate_cv_bl_grid_v87f` y `speculate_cv_no-bl_grid_v87f` las predicciones pueden ser poco fiables.
- La licencia GPL-3.0 es copyleft fuerte: integrar el código en software propietario obliga a liberar el conjunto bajo la misma licencia.
- El modelo solo está documentado en inglés y orientado a un dominio muy específico (astrofísica de vientos de disco en CV); no es reutilizable fuera de ese ámbito.
- No hay métricas publicadas de error del emulador en la información disponible, por lo que no se puede evaluar su precisión sin acudir al paper.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere una adopción todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Sirocco-rt/speculate_cv_emulators
- Dataset con bl: https://huggingface.co/datasets/Sirocco-rt/speculate_cv_bl_grid_v87f
- Dataset sin bl: https://huggingface.co/datasets/Sirocco-rt/speculate_cv_no-bl_grid_v87f
- Artículo SPECULATE (arXiv): https://arxiv.org/abs/2610.07364v1
- Repositorio SPECULATE: https://github.com/sirocco-rt/speculate
- Artículo SIROCCO (Matthews et al. 2024): https://doi.org/10.1093/mnras/stae2677
- Repositorio SIROCCO: https://github.com/sirocco-rt/sirocco
