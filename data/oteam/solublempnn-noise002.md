# oteam/solublempnn-noise002

## Resumen

SolubleMPNN-noise002 es una implementación no oficial del modelo ProteinMPNN, publicada por el equipo OFoldX (oteam) en Hugging Face. Se trata de una red neuronal de paso de mensajes (message-passing neural network) de tipo autoregresivo diseñada para el problema de inverse folding: dada una estructura tridimensional de proteína con esqueleto fijo, el modelo genera la secuencia de aminoácidos que probablemente adopte esa conformación. La variante "soluble" está orientada a proteínas solubles, y el sufijo "noise002" indica que se entrenó con una perturbación de coordenadas de 0,02 Å.

El modelo es extremadamente compacto: 1.673.592 parámetros (1,674 M), con un tamaño de representación oculta de 128, tres bloques de encoder y tres de decoder, y un grafo de vecinos espaciales de 48 vecinos por residuo. No es un modelo de lenguaje: no procesa texto ni mantiene una ventana de contexto conversacional, sino que opera sobre geometría de esqueleto proteico (átomos N, CA, C y O).

Su relevancia actual radica en que permite el diseño computacional de secuencias proteicas sobre estructuras dadas, una tarea central en ingeniería de proteínas y diseño de fármacos. La implementación de OFoldX facilita su uso mediante la librería `ofoldx` con pipelines de diseño y puntuación, aunque se trata de un modelo de nicho con muy poca tracción en la plataforma (1 descarga, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) autoregresiva sobre grafo espacial de residuos |
| Parametros totales | 1.673.592 (1,674 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre grafos de residuos, no sobre tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SolubleMPNN representa cada residuo proteico como un nodo de un grafo de vecinos espaciales más cercanos (48 vecinos por residuo). La geometría del esqueleto (átomos N, CA, C y O) se codifica mediante bloques de message-passing (3 bloques de encoder y 3 de decoder, con tamaño oculto de 128), y los residuos se decodifican en un orden causal muestreado, lo que constituye el núcleo del enfoque autoregresivo. La generación admite posiciones fijas, identidades ligadas, restricciones de aminoácidos específicas por posición y perfiles de secuencia.

El entrenamiento sigue el esquema de recuperación de secuencia autoregresiva con perturbaciones de coordenadas para mejorar la robustez. Según la model card, el ejemplo de entrenamiento oficial utiliza ensamblados biológicos del PDB de 2 de agosto de 2021, con cadenas proteicas agrupadas al 30 % de identidad de secuencia. La variante soluble se centra en proteínas solubles. Esta versión concreta se entrenó con un ruido de 0,02 Å. OFoldX proporciona `MpnnSequenceLoss` para entrenamiento y ajuste fino. No se detalla en la información disponible el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Diseño de secuencias proteicas sobre esqueleto fijo (inverse folding) para proteínas solubles.
- Puntuación de secuencias: cálculo de log-verosimilitud negativa (NLL) global y por residuo en nats por residuo, con múltiples órdenes de decodificación.
- Generación con restricciones: posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia.
- Decodificación autoregresiva con orden causal muestreado.
- Integración con un empaquetador MPNN independiente para generar coordenadas de cadenas laterales tras el diseño (pipeline design-and-pack).
- No soporta tool calling, function calling, agentes, razonamiento multi-step, visión, audio ni capacidades multilingües.

## Casos de uso

- Diseño de secuencias para proteínas solubles de interés industrial: dado un esqueleto experimental o predicho, el modelo genera candidatos de secuencia compatibles con la conformación, útil para enzimas y proteínas terapéuticas que requieren alta solubilidad.
- Rediseño de superficies proteicas: mediante restricciones de posiciones fijas, se pueden mantener los residuos del sitio activo y rediseñar solo la superficie para mejorar estabilidad o solubilidad.
- Puntuación de variantes de secuencia: el pipeline de scoring devuelve la NLL por residuo, lo que permite clasificar mutaciones o secuencias candidatas generadas por otros métodos.
- Flujo design-and-pack: combinado con el MPNN Packer de OFoldX, permite pasar de secuencia diseñada a coordenadas completas con cadenas laterales, integrable en pipelines de diseño computacional de proteínas.
- Filtrado en cribados de diseño de novo: usar la NLL como criterio de priorización antes de síntesis y validación experimental, reduciendo el número de candidatos a ensayar.
- Docencia e investigación en inverse folding: al ser una implementación ligera y de código abierto (AGPL-3.0) con solo 1,674 M de parámetros, es adecuada para reproducir experimentos y para ajuste fino con `MpnnSequenceLoss` en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,674 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer (el peso en fp32 ronda los 7 MB).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requieren A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son más que suficientes.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con suficiente memoria para el grafo de residuos y los tensores intermedios.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolubleMPNN-noise002 (este) | 1,674 M | N, CA, C, O | 0,02 Å | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN-noise002 | 1,674 M | N, CA, C, O | 0,02 Å | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN-ca-only-noise002 | 1,642 M | CA | 0,02 Å | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN oficial (dauparas) | no disponible | N, CA, C, O | no disponible | no disponible | GitHub (dauparas/ProteinMPNN) |

Las variantes de OFoldX comparten arquitectura y difieren en el tipo de backbone y en el ruido de entrenamiento; la variante soluble se especializa en proteínas solubles. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una implementación no oficial: la model card la redactó el equipo OFoldX, no los autores originales de ProteinMPNN.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y su uso en servicios en red; conviene revisar las implicaciones antes de un uso comercial.
- El modelo está especializado en proteínas solubles; su rendimiento en proteínas de membrana u otras clases puede ser inferior.
- Riesgo de secuencias no plegables o inestables: el diseño computacional requiere validación experimental posterior.
- No es un modelo de lenguaje: no admite prompts de texto, contexto conversacional, tool calling ni capacidades multilingües.
- Dependencia de la librería `ofoldx` para su uso; no se documentan otros formatos de despliegue.
- Tracción mínima en la plataforma (1 descarga, 0 likes), lo que limita la validación comunitaria.
- No se dispone de información sobre sesgos, datos de evaluación ni métricas de rendimiento en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/solublempnn-noise002
- Variante ProteinMPNN-noise002: https://huggingface.co/oteam/proteinmpnn-noise002
- Variante SolubleMPNN (base): https://huggingface.co/oteam/solublempnn
- Variante ProteinMPNN (base): https://huggingface.co/oteam/proteinmpnn
- Variante CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
- Ejemplo de entrenamiento: https://huggingface.co/oteam/proteinmpnn-training-example
- Código OFoldX (proteinmpnn): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Guía de pipelines OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Paper: https://doi.org/10.1126/science.add2187
- Repositorio oficial ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Documentación de la librería ofoldx: https://ofoldx.valtech.ai/
