# tysirai/UrFound-RFMiD-Risk

## Resumen

UrFound-RFMiD-Risk es un modelo de clasificación multiclase de imágenes retinales publicado por Tysirai sobre el encoder UrFound, un modelo fundacional de retina presentado por Yu et al. en MICCAI 2024. El modelo combina el encoder preentrenado de UrFound (congelado) con una cabeza lineal de regresión logística ajustada para predecir el riesgo de enfermedad en el conjunto RFMiD (Retinal Fundus Multi-Disease Image Dataset), diferenciando entre imágenes normales y anómalas.

El modelo se distribuye como un grafo alojado en el ecosistema TysirAI: el repositorio contiene únicamente la cabeza lineal, mientras que los pesos del encoder se cargan desde el repositorio original `yyyyk/UrFound` en el commit `44c2700f` y se verifica su SHA-256. La interfaz expone una entrada de imagen y tres salidas opcionales: logits, probabilidades y etiqueta predicha.

Es relevante porque demuestra un patrón de reutilización de modelos fundacionales médicos con cabezas ligeras (sondas lineales) para tareas de cribado con pocos datos de ajuste (1.920 imágenes de entrenamiento). El autor advierte explícitamente de la existencia de solapamiento entre el conjunto de pretraining del encoder y el split de test de RFMiD, por lo que las métricas declaradas no reflejan el rendimiento de un modelo que nunca haya visto las imágenes de test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder UrFound (modelo fundacional de retina con knowledge-guided masked modeling) congelado más cabeza lineal de regresión logística multiclase |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión) |
| Licencia | MIT (código y pesos); datos de entrenamiento con licencias varias (datasets públicos del paper FLAIR; CC-BY-4.0 para RFMiD) |
| Formato de pesos | safetensors (cabeza lineal en el repo); el encoder se carga externamente desde `yyyyk/UrFound` (`urfound_mm.pth` con verificación SHA-256) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes retinales compuesto por dos partes. La primera es el encoder UrFound, un modelo fundacional de retina propuesto en el paper "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling" (MICCAI 2024), que se utiliza congelado y sin modificaciones. La segunda es una cabeza lineal de regresión logística ajustada con scikit-learn sobre características estandarizadas (la estandarización está integrada en la cabeza), con parámetro de regularización C = 0.001.

La cabeza se entrenó con las 1.920 imágenes del split oficial de entrenamiento de RFMiD, y el valor de C se seleccionó maximizando AUROC sobre el split oficial de validación. El encoder fue preentrenado con los datasets públicos del paper FLAIR y con el conjunto `tysirai/RFMiD-Cls@v1`, que se usó en pretraining, entrenamiento y validación. El aviso del autor indica que el encoder se preentrenó con imágenes de RFMiD, incluido el split de test, por lo que las métricas sobre test no corresponden a un modelo sin exposición previa a esas imágenes.

## Capacidades

- Clasificación multiclase de imágenes de fondo de ojo (retinografía) en la tarea de riesgo de enfermedad de RFMiD (normal o anormal y categorías asociadas).
- Inferencia por lotes: la interfaz acepta un tensor `images` de dimensión B (batch) y devuelve logits de forma `Tensor(B, C)`.
- Salidas opcionales de probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`) además de los logits.
- Sin capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo: es un modelo de visión puro orientado a clasificación.
- No dispone de modo de razonamiento (thinking mode), visión extendida ni audio.

## Casos de uso

- Cribado automatizado de retinopatía en programas de salud pública: el modelo puede clasificar imágenes de fondo de ojo por lotes y priorizar revisiones humanas, como paso previo a la lectura por especialistas.
- Investigación en modelos fundacionales médicos: sirve como referencia de sonda lineal sobre UrFound para comparar técnicas de ajuste (probe/1 frente a fine-tuning completo) en tareas retinales.
- Evaluación reproducible en benchmarks: el repositorio incluye el protocolo `retina/rfmid-risk@v1` y el tablero de resultados, útil para reproducir y comparar experimentos en el conjunto RFMiD.
- Prototipado de pipelines de clasificación de retina: la integración mediante `tysirai.load("hf://tysirai/UrFound-RFMiD-Risk@v1")` permite incorporar el modelo en un flujo de preprocesado y clasificación con pocas líneas.
- Docencia y divulgación sobre IA médica: por su licencia MIT y su arquitectura sencilla (encoder congelado más cabeza logística), resulta adecuado para mostrar cómo se construye un clasificador médico a partir de un modelo fundacional.
- Análisis de riesgo en estudios retrospectivos: el modelo puede aplicarse a cohortes de imágenes retinales para generar puntuaciones de riesgo agregadas, siempre con la supervisión de un profesional y únicamente en contexto de investigación.

## Benchmarks y rendimiento

Métricas declaradas por el autor sobre el split de test de RFMiD (protocolo `retina/rfmid-risk@v1`, valores no verificados):

| Métrica | Valor |
|---|---|
| AUROC | 98,28 |
| Accuracy | 94,38 |
| Balanced accuracy | 92,33 |
| F1 macro | 91,64 |

El autor indica que la AUROC es de 0,983 con un intervalo de confianza del 95 % entre 0,974 y 0,990. Los resultados aparecen tanto para el split de test `tysirai/RFMiD-Cls@v1` como para la media del tablero `retina/rfmid-risk@v1 average`, con idénticos valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica el tamaño de los pesos ni el número de parámetros del encoder; el tamaño del repositorio (0,0 GB) solo refleja la cabeza lineal, ya que el encoder se carga desde un repositorio externo.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible, no se puede confirmar sin conocer el tamaño del encoder.
- Opciones de despliegue: el modelo se usa a través de la librería `tysirai` con la llamada `tysirai.load("hf://tysirai/UrFound-RFMiD-Risk@v1")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de visión y no de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/UrFound-RFMiD-Risk | Encoder UrFound congelado más cabeza logística | Clasificación de riesgo en RFMiD | AUROC 98,28 en RFMiD test (no verificado) | MIT | Hugging Face (con encoder externo) |
| yyyyk/UrFound | Encoder fundacional de retina | Pretraining de retinografía (masked modeling) | No disponible | MIT | Hugging Face |
| Alternativas de clasificación retinal sobre RFMiD | No disponible | Clasificación de riesgo en RFMiD | No disponible | No disponible | No disponible |

No se dispone de números comparables de otros clasificadores publicado en la información proporcionada para realizar una comparación cuantitativa.

## Limitaciones y advertencias

- Solapamiento de datos: el encoder se preentrenó con imágenes de RFMiD, incluido el split de test, por lo que las métricas declaradas están infladas respecto a un modelo sin exposición previa. El propio autor lo advierte.
- Uso exclusivamente en investigación: el modelo no está destinado a diagnóstico clínico ni a decisiones médicas en producción.
- Métricas no verificadas: todos los resultados del model-index figuran con `verified: false`; proceden del autor y no han sido auditados por terceros.
- Dependencia externa: el encoder se descarga de `yyyyk/UrFound` en un commit concreto y se comprueba su SHA-256; si el repositorio externo deja de estar disponible, el modelo no funcionará.
- Sesgos conocidos: no disponibles en la información proporcionada. Al entrenarse con RFMiD, heredará los sesgos de composición y etiquetado de ese conjunto.
- Riesgo de alucinación: no aplica a un clasificador de imágenes; el riesgo en este caso es la clasificación errónea (falsos positivos y negativos) en contextos clínicos.
- Limitaciones de idioma o contexto: no aplica, es un modelo de visión sin componente textual.
- Licencia: código y pesos bajo MIT, pero los datos de entrenamiento provienen de datasets públicos del paper FLAIR y de RFMiD (CC-BY-4.0); conviene revisar las condiciones de estos últimos si se redistribuyen derivados.
- El modelo solo contiene la cabeza lineal; cualquier despliegue debe resolver la carga del encoder externo y sus requisitos de hardware, no especificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-RFMiD-Risk
- Encoder original UrFound: https://huggingface.co/yyyyk/UrFound
- Pesos del encoder (commit específico): https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Código original de UrFound: https://github.com/yukkai/UrFound
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Risk-Leaderboard-results/tree/2026.1
- Paper de referencia: Yu et al., UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling, MICCAI 2024 (no se proporciona URL directa en la información disponible)
