# oteam/solublempnn-noise020

## Resumen

`oteam/solublempnn-noise020` es una implementación no oficial de ProteinMPNN, un modelo de inverse folding (diseño de secuencia de proteínas condicionado a un backbone fijo) publicado por el equipo OFoldX. La variante "soluble" está orientada a diseñar secuencias de proteínas solubles y se ha entrenado con ruido de coordenadas de 0,20 Å, lo que la hace más robusta frente a imprecisiones en la estructura de entrada. El modelo original procede del trabajo de Dauparas et al. (Science, 2022) del grupo de David Baker.

Técnicamente es una red neuronal de paso de mensajes (message-passing neural network) autorregresiva que representa los residuos como un grafo de vecinos espaciales, codifica la geometría del backbone con bloques de encoder y decodifica los residuos en un orden causal muestreado. Con 1,67 millones de parámetros y 128 dimensiones ocultas, es un modelo muy ligero que puede ejecutarse en CPU, lo que lo hace accesible para pipelines de diseño de proteínas a gran escala.

Su relevancia actual radica en que forma parte de una familia de variantes (con distintos niveles de ruido y modelos CA-only) que permiten elegir el compromiso entre fidelidad estructural y robustez, y en que se integra en la librería `ofoldx` para tareas de diseño y scoring de secuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing neural network) autorregresiva para inverse folding |
| Parametros totales | 1.674.000 (1,674 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el contexto es el grafo de vecinos espaciales: 48 vecinos por residuo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de biología computacional, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Backbone atoms | N, CA, C, O |
| Hidden size | 128 |
| Encoder blocks | 3 |
| Decoder blocks | 3 |
| Neighbors | 48 |
| Libreria | ofoldx |
| Pipeline tag | other |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ProteinMPNN: representa cada residuo como un nodo en un grafo de vecinos espaciales (k=48 vecinos más cercanos), codifica la geometría del backbone (átomos N, CA, C y O) mediante bloques de message-passing en el encoder y decodifica las identidades de los aminoácidos de forma autorregresiva en un orden causal muestreado. La generación admite posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia.

Esta variante concreta ("soluble", con ruido de coordenadas de 0,20 Å durante el entrenamiento) está especializada en el diseño de secuencias para proteínas solubles y se ha entrenado con perturbaciones en las coordenadas del backbone para aumentar la robustez frente a estructuras imprecisas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplica en este dominio). La implementación es no oficial y ha sido realizada por el equipo OFoldX a partir del trabajo original de Dauparas et al.

## Capacidades

- Diseño de secuencias de proteínas condicionado a un backbone fijo (inverse folding).
- Scoring de secuencias: calcula la log-verosimilitud negativa (NLL) global y por residuo en nats por residuo.
- Generación autorregresiva con orden causal muestreado.
- Soporte de posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia.
- Integración con un pipeline de diseño y empaquetado (`ProteinMpnnDesignAndPackPipeline`) para generar coordenadas de cadenas laterales tras el diseño.
- Modelo especializado en proteínas solubles (variante "soluble").
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Diseño de secuencias para proteínas solubles: dado un backbone en formato CIF, el modelo genera secuencias candidatas optimizadas para solubilidad, usando el pipeline `design` de `ofoldx`. Es adecuado porque la variante "soluble" está entrenada específicamente para este objetivo.
- Scoring de secuencias existentes: el pipeline `score` calcula la NLL por residuo, permitiendo evaluar y rankear secuencias candidatas frente a un backbone dado.
- Diseño con restricciones posicionales: en ingeniería de proteínas se pueden fijar residuos clave (sitios activos, interfaz de unión) y dejar que el modelo diseñe el resto, gracias al soporte de posiciones fijas y restricciones por posición.
- Diseño y empaquetado de cadenas laterales: combinando el diseñador con el MPNN Packer se obtienen coordenadas completas de la proteína tras el diseño de secuencia, útil en pipelines de diseño computacional.
- Filtrado en pipelines de diseño de proteínas: al ser un modelo de 1,67 M de parámetros, puede ejecutarse en CPU y usarse para generar y puntuar miles de candidatos en paralelo antes de pasar a validación experimental.
- Robustez frente a estructuras imprecisas: el entrenamiento con ruido de 0,20 Å permite usar el modelo con backbones predichos por herramientas como AlphaFold o estructuras experimentales de baja resolución, sin degradar excesivamente el diseño.
- Selección de variante según tolerancia al ruido: dentro de la familia de variantes (0,02 Å a 0,30 Å), esta versión ofrece un compromiso intermedio-alto de robustez, útil cuando la calidad del backbone de entrada no es perfecta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo de 1,67 M de parámetros en safetensors; el repo ocupa 0,0 GB).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`), que expone pipelines `design` y `score`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Ruido de entrenamiento | Especializacion | Licencia |
|---|---|---|---|---|---|
| oteam/solublempnn-noise020 | 1,674 M | N, CA, C, O | 0,20 Å | Proteínas solubles | AGPL-3.0 |
| oteam/solublempnn | 1,674 M | N, CA, C, O | Sin ruido | Proteínas solubles | AGPL-3.0 |
| oteam/proteinmpnn-noise020 | 1,674 M | N, CA, C, O | 0,20 Å | Backbone completo | AGPL-3.0 |
| oteam/proteinmpnn-ca-only | 1,642 M | CA | 0,20 Å | Backbone CA-only | AGPL-3.0 |

Todas las variantes comparten arquitectura (hidden size 128, 3 bloques de encoder, 3 de decoder, 48 vecinos) y difieren en el conjunto de átomos del backbone, la especialización (soluble vs. estándar) y el nivel de ruido de entrenamiento. La comparativa con implementaciones externas (por ejemplo, el repositorio oficial `dauparas/ProteinMPNN`) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: el equipo original de ProteinMPNN no ha escrito esta model card ni validado esta variante; la responsabilidad de la implementación recae en el equipo OFoldX.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial en productos propietarios puede requerir revisión legal.
- Riesgo de alucinación en el sentido de generar secuencias que no plieguen correctamente o no sean solubles: el modelo diseña secuencias, pero no garantiza que la proteína resultante sea funcional o soluble in vitro; se recomienda validación experimental o filtrado con predictores de estructura.
- Especialización: esta variante está orientada a proteínas solubles; su rendimiento en proteínas de membrana u otras clases puede ser inferior.
- Dependencia de la calidad del backbone: aunque el entrenamiento con ruido de 0,20 Å aporta robustez, backbones muy imprecisos o incompletos pueden degradar el diseño.
- Contexto limitado al grafo de vecinos (48 vecinos por residuo): no es un modelo de lenguaje y no procesa texto ni secuencias largas en el sentido habitual.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluaciones de rendimiento en la información proporcionada.
- El modelo depende de la librería `ofoldx`; no hay formatos alternativos de despliegue documentados.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/solublempnn-noise020
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Código OFoldX (proteinmpnn): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Librería ofoldx: https://ofoldx.valtech.ai/
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Variante soluble sin ruido: https://huggingface.co/oteam/solublempnn
- Variante soluble noise002: https://huggingface.co/oteam/solublempnn-noise002
- Variante soluble noise010: https://huggingface.co/oteam/solublempnn-noise010
- Variante soluble noise030: https://huggingface.co/oteam/solublempnn-noise030
- Variante proteinmpnn estándar: https://huggingface.co/oteam/proteinmpnn
- Variante proteinmpnn-noise020: https://huggingface.co/oteam/proteinmpnn-noise020
- Variante CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
