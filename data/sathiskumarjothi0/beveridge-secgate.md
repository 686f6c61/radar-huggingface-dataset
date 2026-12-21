# sathiskumarjothi0/Beveridge-SecGate

## Resumen

Beveridge-SecGate es un modelo de decisión calibrado de pequeño tamaño que actúa como puerta de triaje (gate) dentro de un pipeline agéntico de gestión de vulnerabilidades. Desarrollado por el autor sathiskumarjothi0, el modelo recibe la salida de un escáner de seguridad y responde cinco preguntas tipadas con probabilidades calibradas: si el hallazgo es real, si es explotable en contexto, su prioridad, la acción recomendada y si requiere decisión humana. Una regla de enrutamiento basada en umbral de confianza decide qué hallazgos se automatizan y cuáles se escalan.

El repositorio `sathiskumarjothi0/Beveridge-SecGate` es el repositorio complementario del artículo: contiene material de demostración (vídeos y figuras) y ejemplos ejecutables, no los pesos del modelo. Los pesos entrenados se publican por separado en `sathiskumarjothi0/Beveridge-SecGate-L1` bajo licencia Apache-2.0, y el paquete Python se distribuye como `bev-decisions` en PyPI.

Su relevancia radica en el enfoque de predicción selectiva aplicado a la seguridad: según el artículo, con la cola de escalado activa ninguno de los 141 hallazgos marcados como reales y de severidad alta o crítica se descarta en el conjunto de test sellado, mientras que actuar sobre todas las respuestas sin escalado descartaría el 12 % de ellos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión calibrado de pequeño tamaño; no se especifica la arquitectura interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (los pesos se alojan en el repositorio `Beveridge-SecGate-L1`; el formato no se indica) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se describe como un "modelo de decisión calibrado de pequeño tamaño" que responde cinco preguntas tipadas sobre cada hallazgo de escáner: dos binarias (real/no real, alcanzable/explotable), una de puntuación de prioridad con cuatro niveles (low, medium, high, critical), una de elección de acción (fix now, next cycle, accept risk, false positive, escalate) y una binaria de escalado (si debe decidir un humano).

El modelo está entrenado específicamente sobre el formato de preguntas y claves de opción que expone la API (`noul`, `score`, `choice`), por lo que el autor advierte de que la redacción de las preguntas y las claves de opción deben mantenerse estables. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La calibración de probabilidades y la predicción selectiva (umbral de confianza para automatizar frente a escalar) son los elementos técnicos destacados del enfoque.

## Capacidades

- Triaje de hallazgos de escáneres de vulnerabilidades con cinco preguntas tipadas por hallazgo.
- Salida de probabilidades calibradas para cada respuesta, lo que permite aplicar umbrales de confianza.
- Predicción selectiva: enrutamiento automático de respuestas confiables y escalado del resto a revisión humana.
- Clasificación de prioridad en cuatro niveles (low, medium, high, critical).
- Selección de acción recomendada entre cinco opciones (fix now, next cycle, accept risk, false positive, escalate).
- Procesamiento por lotes de ficheros de hallazgos (ejemplo `triage_batch.py` con umbral configurable).
- Ejecución en CPU (el autor indica que "CPU is enough" para cargar el modelo).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni agentes multi-paso más allá de su función como gate dentro de un pipeline agéntico.

## Casos de uso

- Triaje automatizado de hallazgos de escáneres: el modelo procesa la salida de herramientas como Trivy (CVE, versión corregida, severidad, CVSS, EPSS, KEV, contexto del activo) y devuelve probabilidades calibradas para cada pregunta, permitiendo priorizar la cola de trabajo sin revisión manual inicial.
- Enrutamiento con umbral de confianza en pipelines de seguridad: aplicando la regla de enrutamiento del artículo (por ejemplo, umbral 0.85), las respuestas con alta confianza se automatizan y el resto se envía a la cola de escalado, reduciendo el volumen de revisión humana.
- Clasificación de falsos positivos: la pregunta binaria "real/no real" con probabilidad calibrada permite descartar hallazgos no reales solo cuando la confianza es suficiente, evitando descartes erróneos.
- Priorización contextual de vulnerabilidades: la pregunta de prioridad en contexto combina señales del escáner (severidad, CVSS, EPSS, KEV) con el contexto del activo (por ejemplo, dependencia solo de desarrollo, no expuesta a internet) para asignar nivel low/medium/high/critical.
- Recomendación de acción en gestión de parches: la salida de acción (fix now, next cycle, accept risk, false positive, escalate) puede alimentar flujos de trabajo de ticketing o planificación de ciclos de parcheo.
- Detección de casos que requieren criterio humano: la bandera de escalado identifica hallazgos ambiguos o fuera de la distribución conocida (tipos de activo o grupos de vulnerabilidad nuevos) para revisión experta.
- Integración en pipelines CI/CD de seguridad: el paquete `bev-decisions` y los ejemplos ejecutables permiten incorporar el gate como paso de decisión tras el escaneo, con ejecución en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo menciona resultados sobre un conjunto de test sellado: con la cola de escalado activa, ninguno de los 141 hallazgos marcados como reales y de severidad alta o crítica se descarta; actuar sobre todas las respuestas sin escalado descartaría el 12 % de ellos. No se proporcionan métricas adicionales (precisión, recall, F1, calibración) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor indica que la ejecución en CPU es suficiente ("CPU is enough").
- GPU recomendadas: no disponible; no se requiere GPU según la documentación.
- Cabe en GPU de consumo: sí, en la medida en que la ejecución en CPU es suficiente; no se especifican modelos concretos.
- Opciones de despliegue: paquete Python `bev-decisions` (`pip install bev-decisions`), con ejemplos ejecutables (`decide_one_finding.py`, `triage_batch.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión calibrados para triaje de vulnerabilidades) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El modelo está entrenado sobre un formato concreto de preguntas y claves de opción; el autor advierte de que la redacción y las claves deben mantenerse estables.
- El umbral de confianza debe ajustarse con datos de validación del propio entorno; no se garantiza un umbral universal.
- Los hallazgos de tipos de activo desconocidos deben escalarse; el autor indica que en objetivos nuevos y grupos de vulnerabilidad nuevos el modelo no cumple sus objetivos, por lo que la mayoría de hallazgos de objetivos nuevos se escalan.
- El modelo lee la salida del escáner y emite decisiones; no ejecuta ningún ataque.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible; no se especifican idiomas soportados.
- Licencia Apache-2.0 para el código de ejemplo y los pesos (repositorio `Beveridge-SecGate-L1`); el material multimedia y las figuras se proporcionan solo a efectos ilustrativos del artículo.
- El repositorio `Beveridge-SecGate` en sí no contiene los pesos del modelo, sino material de demostración y ejemplos; para usar el modelo hay que cargar `Beveridge-SecGate-L1` o instalar `bev-decisions`.
- Uso responsable: ejecutar escáneres solo contra sistemas propios o con autorización.

## Enlaces

- Repositorio de demostración en Hugging Face: https://huggingface.co/sathiskumarjothi0/Beveridge-SecGate
- Pesos del modelo entrenado: https://huggingface.co/sathiskumarjothi0/Beveridge-SecGate-L1
- Paquete Python en PyPI: https://pypi.org/project/bev-decisions/
- Código y laboratorio aislado (reproducir el estudio): https://github.com/sathiskumarjothi0-oss/beveridge-secgate-public
- Artículo: ver el repositorio de GitHub anterior (no se proporciona enlace directo)
