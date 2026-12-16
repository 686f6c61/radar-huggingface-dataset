# Sakarein/inkling-2-mini-jlens

## Resumen

Sakarein/inkling-2-mini-jlens no es un modelo de lenguaje, sino un conjunto de matrices de una "lente jacobiana" (Jacobian lens) calculadas sobre el modelo `thinkingmachines/Inkling-2-Mini`. Las matrices permiten proyectar el estado oculto intermedio de una visita concreta de capa directamente al espacio de logits del modelo, lo que sirve para interpretar qué token predice el modelo en cada punto de su cómputo interno.

El paquete se publicó para el NDIF Looped Lens Challenge y contiene dos ficheros safetensors en float32 con matrices de 2304x2304, correspondientes a distintos puntos de visita de capa (layer visits) del modelo base. El interés es fundamentalmente de interpretabilidad mecanística: permite estudiar modelos con arquitectura "looped" (capas repetidas), donde un mismo token atraviesa 48 visitas de capa aunque el modelo tenga solo 24 capas.

El repositorio ocupa 0,3 GB, no declara licencia, idiomas ni pipeline, y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; son matrices lineales (lente jacobiana) aplicadas sobre el modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 4 matrices de 2304x2304 en float32 (fichero de 4 visitas) y 9 matrices de 2304x2304 en float32 (fichero de 9 visitas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible; los pesos se publican en float32 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

Las matrices son promedios de la matriz jacobiana `dy/dh`, donde `y` es la salida de la mezcla final del modelo base (el vector previo a la normalización final) y `h` es el estado que entra en una visita de capa concreta. El promedio se calcula sobre 256 secuencias de WikiText-103 (split de entrenamiento, 128 tokens cada una) y sobre las posiciones 16 a 126 de cada secuencia. El gradiente en una posición suma los efectos sobre `y` en todas las posiciones conservadas iguales o posteriores, siguiendo el código de J++ lens (`safety-research/jpp_lens`).

La variante "run B" aplica reglas de detach: los factores de escala de cada RMS norm, los pesos de softmax de cada mezcla, las puertas de mensaje, los pesos del router y las puertas de salida de atención se tratan como constantes, y el producto dentro de la activación de expertos recibe la mitad del gradiente. El modelo base se ejecutó en bfloat16.

El modelo base tiene 24 capas, con las capas 6 a 17 ejecutándose tres veces, de modo que un token atraviesa 48 visitas de capa (0 a 47). El estado que entra en la visita `v` es la salida de la aplicación de capa anterior.

## Capacidades

- Proyección de estados ocultos intermedios a logits: para un estado `h` que entra en una visita y la matriz `M` de esa visita, se calcula `logits = lm_head(norm(M @ h))`, donde `norm` es la normalización final del modelo y `lm_head` su unembedding.
- Cobertura de visitas: el fichero de 4 matrices cubre las visitas 35, 36, 44 y 45; el de 9 matrices cubre las visitas 32, 34, 36, 42, 43, 44, 45, 46 y 47.
- Correspondencia con el modelo base: la visita 35 lee la salida de la capa 10 en la tercera pasada; la 36 la capa 11 en la tercera pasada; la 44 la capa 19; la 45 la capa 20; la 32 la capa 7 en la tercera pasada; la 34 la capa 9 en la tercera pasada; la 42 la capa 17 en la tercera pasada; la 43 la capa 18; la 46 la capa 21; la 47 la capa 22.
- No es un modelo generativo: no tiene capacidades de generación de texto, tool calling, agentes ni multilingüismo propias.

## Casos de uso

- Interpretabilidad mecanística de modelos looped: aplicar `M` a estados intermedios capturados en las visitas cubiertas para observar qué token predice el modelo en cada punto del cómputo, lo que permite estudiar cómo se refina la predicción a lo largo de las tres pasadas de las capas 6 a 17.
- Análisis de trayectorias de razonamiento interno: comparar los logits proyectados en visitas tempranas (32, 34) frente a visitas tardías (46, 47) para detectar en qué momento el modelo "decide" el siguiente token.
- Investigación de circuitos: usar las matrices como aproximación lineal del efecto de una perturbación en una visita sobre la salida final, útil para atribución y localización de componentes.
- Evaluación de la fidelidad de la lente jacobiana: reproducir el ajuste descrito (WikiText-103, 256 secuencias, posiciones 16 a 126) y comparar con la implementación de referencia `jpp_lens`.
- Participación en el NDIF Looped Lens Challenge: el paquete está pensado explícitamente para esa competición, de modo que sirve como envío o como referencia para otros participantes.
- Docencia y divulgación sobre interpretabilidad: ilustrar con un caso real cómo se construye una lente jacobiana promedio y qué significa tratar ciertos parámetros como constantes (run B).
- Depuración de comportamiento del modelo base: inspeccionar qué información está disponible en capas concretas antes de diseñar intervenciones o ediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: las matrices son pequeñas (4 o 9 matrices de 2304x2304 en float32, aproximadamente 85 MB y 191 MB respectivamente); el requisito real lo marca el modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamaño no está disponible en la información proporcionada.
- GPU recomendadas: no disponible; depende del modelo base. Para aplicar únicamente las matrices basta con CPU o una GPU consumer con unos pocos cientos de MB libres.
- Cabe en consumer GPU: sí para las matrices; para el modelo base no se dispone de datos.
- Opciones de despliegue: carga directa con `safetensors` (Python) y aplicación mediante producto matricial; no se indica integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakarein/inkling-2-mini-jlens | Matrices de lente jacobiana | 4 o 9 matrices 2304x2304 float32 | No aplica | No disponible | Hugging Face, 0 descargas |
| `thinkingmachines/Inkling-2-Mini` | Modelo base (24 capas, looped) | No disponible | No disponible | No disponible | Hugging Face |
| `safety-research/jpp_lens` | Código de referencia de la lente J++ | No aplica | No aplica | No disponible | GitHub |

No se dispone de información sobre otros paquetes de lentes jacobianas comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generación, clasificación ni tareas de NLP; solo tiene sentido junto al modelo base `thinkingmachines/Inkling-2-Mini`.
- Las matrices son promedios sobre un corpus concreto (WikiText-103, 256 secuencias de 128 tokens, posiciones 16 a 126); su fidelidad fuera de esa distribución no está garantizada.
- La variante "run B" trata como constantes varios parámetros (escalas de RMS norm, pesos de softmax, puertas de mensaje, pesos del router, puertas de salida de atención) y aplica medio gradiente en la activación de expertos, lo que introduce sesgo respecto al jacobiano exacto.
- Cobertura parcial: solo se publican 10 visitas distintas (32, 34, 35, 36, 42, 43, 44, 45, 46, 47) de las 48 totales; las visitas 0 a 31 y 37 a 41 no están cubiertas.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El repositorio no declara idiomas, pipeline ni metadatos de evaluación; no hay descargas ni likes que permitan inferir validación externa.
- El tamaño del modelo base y sus requisitos de hardware no se detallan, por lo que no se puede planificar el despliegue completo solo con esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sakarein/inkling-2-mini-jlens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Código de referencia de la lente J++: https://github.com/safety-research/jpp_lens
