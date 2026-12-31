# omphalos-mc/parnassus-cms2012

## Resumen

Parnassus CMS 2012 es un modelo de simulación rápida basado en flow matching que transforma partículas a nivel de generador en candidatos de particle-flow (PF) reconstruidos, reproduciendo el comportamiento de la simulación y reconstrucción del detector CMS. Lo desarrollan D. Kobylianskii, B. Nachman y E. Gross, y los pesos están publicados por el usuario omphalos-mc en Hugging Face bajo licencia CC-BY-4.0.

El modelo se divide en dos redes independientes: una red de evento (0,47 M de parámetros) que predice el número de partículas PF, H_T, el momento transverso faltante y el vértice primario reconstruido; y una red de partícula (10,0 M de parámetros) que genera momento, parámetros de impacto y clase de cada partícula PF. En total suma aproximadamente 10,47 M de parámetros, por lo que es muy ligero y puede ejecutarse en CPU o en GPU de gama baja.

Es relevante porque sustituye parte del coste computacional de la simulación completa de CMS en estudios de física de altas energías, con 12 M de eventos de entrenamiento procedentes de CMS Open Data a 8 TeV con 22 interacciones de pileup de media. No obstante, no es una simulación oficial de CMS y su validez está restringida a las condiciones de 2012.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (dos redes: red de evento y red de partícula) |
| Parametros totales | 10,47 M (0,47 M red de evento + 10,0 M red de partícula) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de física, no de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (event.safetensors, particle.safetensors) |

## Arquitectura y entrenamiento

El modelo emplea flow matching para muestrear la respuesta del detector a partir de partículas a nivel de generador. La generación se descompone en dos etapas: primero la red de evento determina magnitudes globales del evento (número de partículas PF, H_T, momento transverso faltante y vértice primario reconstruido) y después la red de partícula genera, para cada partícula PF, su momento, parámetros de impacto y clase. Ambos ficheros almacenan la media móvil exponencial (EMA) de los pesos, tras 200 épocas de entrenamiento en la red de evento y 80 épocas en la red de partícula.

El entrenamiento utilizó 12 M de eventos simulados de CMS Open Data: tt̄ (registro 9588), QCD con p_T entre 15 y 3000 GeV (registro 8882) y Drell–Yan (registro 7730), a 8 TeV y con una media de 22 interacciones de pileup. No se indica en la información disponible si hubo ajuste fino con RLHF o DPO, ni se detalla la composición exacta del dataset por proceso.

## Capacidades

- Simulación rápida de la respuesta particle-flow de CMS: convierte partículas a nivel de generador en candidatos PF reconstruidos.
- Predicción de variables globales del evento: número de partículas PF, H_T, momento transverso faltante y vértice primario reconstruido.
- Generación por partícula de momento, parámetros de impacto y clase.
- Integración con el código de inferencia del repositorio omphalos-mc/parnassus-cms2012 mediante un comando de línea de comandos.
- No genera la carga de las partículas.
- No dispone de capacidades de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Generación rápida de muestras para estudios de análisis de física: el modelo produce eventos PF a partir de eventos a nivel de generador, reduciendo el coste frente a la simulación completa de CMS en estudios exploratorios.
- Prototipado de análisis de momento transverso faltante: al predecir esta variable y las partículas PF, permite iterar sobre selecciones de eventos sin esperar a la cadena completa de simulación y reconstrucción.
- Validación de pipelines de análisis: los eventos generados pueden alimentar código de análisis existente para comprobar que las selecciones funcionan antes de producir muestras oficiales.
- Estudios de eficiencia y aceptancia: la red de partícula genera momento y parámetros de impacto por partícula, útiles para evaluar cómo responde la reconstrucción en distintas regiones de p_T y η.
- Docencia y formación en física experimental: con un modelo de ~10,5 M de parámetros y pesos safetensors ligeros, es viable ejecutarlo en portátiles o entornos docentes para ilustrar el flujo generador → detector → reconstrucción.
- Comparación de generadores: al ser un modelo entrenado con muestras concretas de CMS Open Data (tt̄, QCD, Drell–Yan), permite contrastar a nivel estadístico la respuesta simulada frente a la simulación completa siempre que se respeten las condiciones de 2012.
- Experimentos de simulación en CPU: el tamaño reducido de las dos redes permite generar eventos sin GPU dedicada, útil en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo *Fast Simulation of the 2012 CMS Particle-Flow Response with Parnassus* (D. Kobylianskii, B. Nachman, E. Gross) para conocer el grado de acuerdo con la simulación completa; no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~10,47 M de parámetros en precisión de 32 bits los pesos ocupan del orden de 42 MB, aunque el consumo real depende del tamaño de lote y de las estructuras intermedias del repositorio.
- GPU recomendadas: no disponibles; por el tamaño del modelo no se requiere una GPU de datacenter (A100, H100) y es previsible que funcione en GPU de consumo e incluso en CPU.
- Cabe en GPU de consumo: sí, en principio en cualquier GPU con unos pocos cientos de MB de VRAM libre, dado el tamaño de los pesos.
- Opciones de despliegue: el repositorio omphalos-mc/parnassus-cms2012 con pytorch; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parnassus CMS 2012 | 10,47 M | No disponible | No disponible en la información | CC-BY-4.0 | Hugging Face y GitHub (omphalos-mc) |
| Simulación completa de CMS | No disponible | No disponible | No disponible en la información | No disponible | Software oficial de CMS |
| Otros modelos de simulación rápida | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Rango de validez: partículas de verdad con p_T > 0,25 GeV y |η| < 2,7; partículas PF con p_T > 1 GeV. El rendimiento del artículo se midió para |η| < 2,5.
- Límite de cardinalidad: menos de 400 partículas de verdad y menos de 400 partículas PF por evento.
- Condiciones específicas: solo válido para las condiciones de detector y pileup de la simulación de 2012; los vértices de entrada deben estar en el marco de CMS y en cm.
- No genera la carga de las partículas.
- No es una simulación oficial de CMS; el acuerdo con la simulación completa debe consultarse en el artículo.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; al ser un modelo generativo de física, las desviaciones respecto a la simulación completa son el riesgo principal y deben evaluarse en el artículo.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar las condiciones de atribución del artículo y de los datos de CMS Open Data empleados en el entrenamiento.
- El repositorio en Hugging Face figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en la información disponible, lo que sugiere que los pesos podrían no estar completos o ser muy recientes; conviene verificar los ficheros antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/omphalos-mc/parnassus-cms2012
- Código: https://github.com/omphalos-mc/parnassus-cms2012
- Artículo: *Fast Simulation of the 2012 CMS Particle-Flow Response with Parnassus* (D. Kobylianskii, B. Nachman, E. Gross); no se proporciona enlace directo en la información disponible.
- CMS Open Data, tt̄ (registro 9588): https://opendata.cern.ch/record/9588
- CMS Open Data, QCD (registro 8882): https://opendata.cern.ch/record/8882
- CMS Open Data, Drell–Yan (registro 7730): https://opendata.cern.ch/record/7730
