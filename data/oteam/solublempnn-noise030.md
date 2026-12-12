# oteam/solublempnn-noise030

## Resumen

SolubleMPNN-noise030 es una implementación no oficial del modelo ProteinMPNN, desarrollada por el equipo OFoldX (OTeam) para el diseño inverso de secuencias de proteínas sobre un esqueleto fijo (fixed-backbone inverse folding). El modelo original procede del laboratorio de David Baker y se publicó en Science en 2022; esta variante concreta añade ruido de coordenadas de 0,30 Å durante el entrenamiento y está especializada en proteínas solubles. Con 1.673.592 parámetros reales (1,674 M), es un modelo extremadamente compacto que prioriza la eficiencia frente al escalado masivo.

La arquitectura es una red neuronal de paso de mensajes (message-passing neural network) autoregresiva que representa cada residuo como un nodo de un grafo espacial de vecinos más cercanos, codifica la geometría del esqueleto con bloques encoder y decodifica las identidades de los aminoácidos en un orden causal muestreado. Esta variante "noise030" incorpora ruido de 0,30 Å en las coordenadas de entrenamiento, lo que la hace más robusta frente a imprecisiones estructurales típicas de modelos predictivos como AlphaFold.

El modelo es relevante para flujos de diseño computacional de proteínas donde se parte de una estructura backbone (experimental o predicha) y se necesita generar secuencias compatibles. Su tamaño reducido permite ejecutarlo en CPU o GPU de gama baja, y su licencia AGPL-3.0 impone condiciones estrictas para uso comercial. La librería `ofoldx` es el único runtime soportado oficialmente según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) autoregresiva sobre grafo k-NN de residuos |
| Parametros totales | 1.673.592 (1,674 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la longitud la determina el número de residuos de la estructura de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Backbone atoms | N, CA, C, O |
| Hidden size | 128 |
| Encoder blocks | 3 |
| Decoder blocks | 3 |
| Vecinos (k-NN) | 48 |
| Ruido de entrenamiento | 0,30 Å |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ProteinMPNN original: un encoder de paso de mensajes sobre un grafo k-NN (k=48) que captura la geometría local del esqueleto proteico, seguido de un decoder autoregresivo que genera la secuencia en un orden causal muestreado. Tanto encoder como decoder tienen 3 bloques cada uno con un tamaño oculto de 128. La variante soluble está entrenada específicamente sobre proteínas solubles, y la variante noise030 introduce ruido gaussiano de 0,30 Å en las coordenadas durante el entrenamiento para aumentar la tolerancia a estructuras imprecisas.

La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). El modelo soporta posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia durante la generación. La innovación principal respecto al ProteinMPNN estándar es precisamente el barrido de niveles de ruido (0,02, 0,10, 0,20 y 0,30 Å), que permite seleccionar el checkpoint más adecuado según la calidad esperada de la estructura de entrada.

## Capacidades

- Diseño inverso de secuencias de proteínas condicionado a un esqueleto fijo (inverse folding).
- Puntuación de secuencias existentes mediante NLL (negative log-likelihood) en nats por residuo.
- Generación autoregresiva con orden causal muestreado y múltiples órdenes de decodificación para estimar incertidumbre.
- Soporte de posiciones fijas, identidades ligadas y restricciones de aminoácidos posición a posición.
- Soporte de perfiles de secuencia como sesgo en la generación.
- Combinación con un MPNN Packer para generar coordenadas de cadenas laterales tras el diseño.
- No soporta tool calling, agentes, visión, audio ni capacidades lingüísticas: es un modelo puramente biológico.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Diseño de secuencias para estructuras predichas por AlphaFold: gracias al ruido de 0,30 Å, este checkpoint tolera mejor las imprecisiones típicas de modelos predictivos, lo que lo hace adecuado cuando el backbone no proviene de cristalografía.
- Rediseño de proteínas solubles: la variante "soluble" está entrenada sobre proteínas solubles, por lo que es preferible cuando el objetivo es mantener solubilidad en expresión heteróloga.
- Puntuación de variantes y mutantes: el pipeline de scoring devuelve NLL por residuo, útil para priorizar mutaciones en campañas de ingeniería de proteínas.
- Filtrado en pipelines de diseño generativo: tras generar candidatos con un modelo de difusión estructural (p. ej. RFdiffusion), este modelo asigna secuencias y permite filtrar por compatibilidad estructural.
- Diseño con restricciones funcionales: el soporte de posiciones fijas y perfiles de secuencia permite preservar motivos catalíticos o sitios de unión mientras se rediseña el resto de la proteína.
- Enseñanza e investigación en bioinformática: su tamaño (1,674 M parámetros) permite ejecutarlo en portátiles y estudiar el comportamiento de modelos de inverse folding sin grandes recursos.
- Integración en flujos design-and-pack: combinado con el MPNN Packer de OFoldX para obtener cadenas laterales completas tras el diseño de secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como sequence recovery, perplexity ni comparaciones con el ProteinMPNN original.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia, dado el tamaño de 1,674 M parámetros en fp32 (unos 6,7 MB de pesos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3050, GTX 1650, T4, e incluso en CPU.
- Cabe holgadamente en cualquier GPU de consumo actual y en la mayoría de portátiles.
- Opciones de despliegue: la librería `ofoldx` es el runtime oficial según la model card; no se documentan exportaciones a llama.cpp, vLLM, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles en la información proporcionada, aunque por el tamaño cabe esperar tiempos de decodificación muy bajos por estructura.

## Comparativa con modelos similares

| Modelo | Parámetros | Backbone | Ruido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| solublempnn-noise030 (este) | 1,674 M | N, CA, C, O | 0,30 Å | AGPL-3.0 | Hugging Face (oteam) |
| proteinmpnn (estándar) | 1,674 M | N, CA, C, O | 0 Å | AGPL-3.0 | Hugging Face (oteam) |
| proteinmpnn-noise020 | 1,674 M | N, CA, C, O | 0,20 Å | AGPL-3.0 | Hugging Face (oteam) |
| proteinmpnn-ca-only | 1,642 M | CA | 0,20 Å | AGPL-3.0 | Hugging Face (oteam) |

La comparación con el ProteinMPNN oficial (dauparas/ProteinMPNN) no está disponible en términos de benchmarks en la información proporcionada. Las variantes de OFoldX comparten arquitectura y solo difieren en el conjunto de entrenamiento y el nivel de ruido.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de ProteinMPNN no escribió esta ficha ni validó esta implementación.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el código fuente derivado, lo que puede ser incompatible con productos propietarios.
- Sesgo hacia proteínas solubles: al estar entrenada sobre proteínas solubles, puede rendir peor en proteínas de membrana o intrínsecamente desordenadas.
- Dependencia de la calidad del backbone: aunque el ruido de 0,30 Å mejora la robustez, estructuras muy imprecisas pueden degradar la calidad del diseño.
- Riesgo de secuencias no plegables: como todo modelo de inverse folding, no garantiza que la secuencia diseñada adopte realmente la estructura objetivo; se recomienda validación con predictores de estructura.
- Sin datos de benchmarks publicados: no es posible comparar cuantitativamente su rendimiento con alternativas sin ejecutar evaluaciones propias.
- Idiomas: no aplica; el modelo no procesa texto.
- Descargas muy bajas (13) y sin likes: ecosistema de validación limitado, lo que reduce la confianza en su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/solublempnn-noise030
- Repositorio de código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Librería ofoldx: https://ofoldx.valtech.ai/
- Variante estándar: https://huggingface.co/oteam/proteinmpnn
- Variante soluble sin ruido: https://huggingface.co/oteam/solublempnn
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
