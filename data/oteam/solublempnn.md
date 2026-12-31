# oteam/solublempnn

## Resumen

SolubleMPNN es una implementación no oficial de ProteinMPNN especializada en el diseño de secuencias de proteínas solubles condicionado a una estructura de backbone fija. Lo publica el equipo OFoldX (oteam) en Hugging Face bajo la librería `ofoldx`, y se basa en el trabajo original de Dauparas et al. publicado en *Science* (2022) junto con la variante SolubleMPNN descrita por el grupo de David Baker.

El modelo resuelve el problema de *inverse folding*: dada una estructura tridimensional de proteína, generar secuencias de aminoácidos que plieguen hacia esa conformación. La variante "soluble" está entrenada específicamente para favorecer la expresión soluble en sistemas bacterianos, lo que la hace especialmente útil en pipelines de diseño de proteínas terapéuticas y enzimáticas donde la solubilidad es un cuello de botella.

Con 1,67 millones de parámetros, es un modelo muy compacto que puede ejecutarse en CPU o en GPUs de consumo. Su relevancia actual radica en que forma parte del ecosistema OFoldX, que ofrece variantes con distintos niveles de ruido en las coordenadas de entrenamiento (0,02 Å a 0,30 Å) y modelos CA-only, permitiendo ajustar el compromiso entre precisión estructural y robustez frente a ruido experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes autorregresiva sobre grafo de vecinos espaciales (encoder-decoder) |
| Parámetros totales | 1.674.000 (1,674 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del número de residuos de la estructura de entrada; vecindad de 48 vecinos por residuo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de biología estructural, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SolubleMPNN es un modelo autorregresivo de *inverse folding* que representa los residuos de la proteína como un grafo de vecinos espaciales más cercanos. La geometría del backbone (átomos N, CA, C y O) se codifica mediante bloques de paso de mensajes (message passing) con un tamaño oculto de 128, tres bloques de encoder y tres de decoder, y una vecindad de 48 vecinos por residuo. La decodificación genera los residuos en un orden causal muestreado, lo que permite condicionar la generación a posiciones fijas, identidades enlazadas, restricciones de aminoácidos por posición y perfiles de secuencia.

La variante Soluble se distingue de la variante estándar (`oteam/proteinmpnn`) por su entrenamiento orientado a proteínas solubles, siguiendo la metodología de SolubleMPNN del grupo Baker. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO (en modelos de este tipo no es habitual). El modelo se distribuye junto con variantes con ruido de coordenadas de 0,02 Å, 0,10 Å, 0,20 Å y 0,30 Å, lo que permite seleccionar el checkpoint más adecuado según la calidad del backbone de entrada.

## Capacidades

- Diseño de secuencias de proteínas condicionado a una estructura de backbone fija (inverse folding).
- Puntuación de secuencias existentes mediante log-verosimilitud negativa, con soporte para múltiples órdenes de decodificación (`num_decoding_orders`) y semilla configurable.
- Generación con posiciones fijas, identidades enlazadas (tied identities), restricciones de aminoácidos específicas por posición y perfiles de secuencia.
- Especialización en proteínas solubles, orientada a mejorar la expresión soluble en sistemas bacterianos.
- Soporte de decodificación autorregresiva en orden causal muestreado, no determinista.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.

## Casos de uso

- Diseño de enzimas industriales: dado un backbone de enzima candidata, SolubleMPNN genera secuencias alternativas optimizadas para solubilidad, reduciendo el riesgo de cuerpos de inclusión durante la expresión en *E. coli*.
- Desarrollo de proteínas terapéuticas: en el diseño de anticuerpos o proteínas de fusión, el modelo propone secuencias compatibles con el pliegue objetivo y con mayor probabilidad de expresión soluble, un requisito crítico para candidatos clínicos.
- Rediseño de superficies proteicas: fijando el núcleo hidrofóbico con posiciones fijas y dejando libres los residuos de superficie, el modelo puede rediseñar la superficie para mejorar solubilidad sin alterar el pliegue.
- Puntuación de librerías de variantes: el pipeline `score` permite evaluar log-verosimilitudes de secuencias generadas por otros métodos o de variantes naturales, filtrando candidatos antes de validación experimental.
- Integración en pipelines de diseño computacional: el modelo se combina habitualmente con herramientas de predicción estructural (AlphaFold, ESMFold, RoseTTAFold) en ciclos iterativos de diseño-validación, donde SolubleMPNN propone secuencias y el predictor estructural verifica el plegamiento.
- Aumento de datos para entrenamiento: generación de secuencias diversas compatibles con un backbone para construir datasets de entrenamiento de otros modelos de proteínas.
- Diseño de proteínas de novo con restricciones: el soporte de perfiles de secuencia y restricciones por posición permite incorporar conocimiento previo (motivos catalíticos, sitios de unión) durante la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (1,674 M de parámetros, aproximadamente 6,7 MB en FP32 y 3,4 MB en FP16), más el grafo de la estructura de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. También es viable en CPU para estructuras de tamaño moderado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx) con pipelines `design` y `score`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Los FLOPs por forward pass en la variante estándar son 0,168 G y los MACs 0,084 G sobre una entrada sintética pequeña, lo que sugiere latencias muy bajas.

## Comparativa con modelos similares

| Modelo | Parámetros | Backbone | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/solublempnn | 1,674 M | N, CA, C, O | Proteínas solubles | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn | 1,674 M | N, CA, C, O | Propósito general | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn-ca-only | 1,642 M | CA | Backbone reducido (CA) | AGPL-3.0 | Hugging Face (ofoldx) |
| dauparas/ProteinMPNN (oficial) | ~1,7 M | N, CA, C, O | Propósito general y soluble | MIT (repo oficial) | GitHub |

La diferencia principal frente a la variante estándar es la especialización en solubilidad; frente a la CA-only, el uso de los cuatro átomos del backbone en lugar de solo CA. La implementación oficial de ProteinMPNN en GitHub incluye también una variante soluble, pero con licencia MIT y sin empaquetado en safetensors ni integración con `ofoldx`.

## Limitaciones y advertencias

- Es una implementación no oficial: la model card indica explícitamente que el equipo original de ProteinMPNN no la redactó ni la respalda.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial en productos propietarios puede requerir revisión legal, a diferencia de la licencia MIT del repositorio oficial.
- Riesgo de alucinación en sentido biológico: el modelo puede generar secuencias que puntúan alto pero que no plieguen correctamente o no sean expresables; se recomienda validación con predictores estructurales y experimentos húmedos.
- Dependencia de la calidad del backbone: la precisión del diseño depende de la estructura de entrada; las variantes con ruido de coordenadas mitigan parcialmente este problema, pero no lo eliminan.
- Sesgos de entrenamiento: al estar especializado en proteínas solubles, puede penalizar secuencias válidas para proteínas de membrana o proteínas intrínsecamente desordenadas.
- Sin datos de benchmarks publicados en la información disponible, por lo que no es posible comparar cuantitativamente su rendimiento frente a alternativas.
- Requiere la librería `ofoldx` para su uso directo; no se distribuye en formatos estándar como GGUF ni con soporte en frameworks de inferencia genéricos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/solublempnn
- Variante estándar: https://huggingface.co/oteam/proteinmpnn
- Variantes con ruido: https://huggingface.co/oteam/proteinmpnn-noise002, https://huggingface.co/oteam/proteinmpnn-noise010, https://huggingface.co/oteam/proteinmpnn-noise020, https://huggingface.co/oteam/proteinmpnn-noise030
- Variantes solubles con ruido: https://huggingface.co/oteam/solublempnn-noise002, https://huggingface.co/oteam/solublempnn-noise010, https://huggingface.co/oteam/solublempnn-noise020, https://huggingface.co/oteam/solublempnn-noise030
- Variantes CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only, https://huggingface.co/oteam/proteinmpnn-ca-only-noise002, https://huggingface.co/oteam/proteinmpnn-ca-only-noise010
- Checkpoint de ejemplo de entrenamiento: https://huggingface.co/oteam/proteinmpnn-training-example
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Librería OFoldX: https://ofoldx.valtech.ai/
