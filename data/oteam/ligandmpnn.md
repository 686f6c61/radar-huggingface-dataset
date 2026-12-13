# oteam/ligandmpnn

## Resumen

LigandMPNN es un modelo de diseño inverso de plegamiento (inverse folding) para el diseño de secuencias de proteínas condicionado por una estructura tridimensional fija y por el contexto atómico no proteico circundante. Fue desarrollado originalmente por Justas Dauparas, Gyu Rie Lee, Robert Pecoraro, Linna An, Ivan Anishchenko, Cameron Glasscock y David Baker, y publicado en Nature Methods en 2025. La versión que nos ocupa es una implementación no oficial distribuida por el equipo OFoldX bajo el identificador `oteam/ligandmpnn`.

El modelo resuelve un problema concreto: dada una estructura de proteína con ligandos, ácidos nucleicos, metales u otros átomos no proteicos cercanos, generar secuencias de aminoácidos compatibles con esa geometría y con el entorno químico local. A diferencia de los modelos de inverse folding clásicos que solo consideran el backbone proteico, LigandMPNN incorpora explícitamente hasta 25 átomos de contexto no proteico, lo que mejora el diseño en interfaces y sitios de unión.

Arquitectónicamente es una red neuronal de paso de mensajes (message-passing neural network) autorregresiva con un tamaño muy reducido: 2.631.800 parámetros totales, tamaño oculto de 128, tres bloques de encoder, dos bloques de contexto atómico, dos bloques de contexto y tres bloques de decoder, con 32 vecinos considerados. Su relevancia actual radica en que permite el diseño computacional de proteínas que interactúan con moléculas pequeñas, un paso clave en ingeniería de enzimas y diseño de fármacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) autorregresiva para inverse folding con contexto atómico |
| Parametros totales | 2.631.800 (2,632 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre estructuras; vecinos = 32, átomos de contexto = 25) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de biología estructural, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano oculto | 128 |
| Bloques encoder / contexto atomico / contexto / decoder | 3 / 2 / 2 / 3 |
| Libreria | ofoldx |
| Pipeline | other |

## Arquitectura y entrenamiento

LigandMPNN es una red de paso de mensajes autorregresiva que genera secuencias de aminoácidos residuo a residuo. La entrada combina la geometría del backbone proteico con las coordenadas de átomos no proteicos cercanos (ligandos, ácidos nucleicos, metales), que se embeden como contexto local. La red emplea un encoder de 3 bloques, 2 bloques dedicados al contexto atómico, 2 bloques de contexto general y un decoder de 3 bloques, con un tamaño oculto de 128 y 32 vecinos por nodo. El modelo considera hasta 25 átomos de contexto no proteico.

El entrenamiento se realizó sobre ensamblados proteicos del PDB disponibles hasta el 16 de diciembre de 2022, incluyendo estructuras con ligandos, ácidos nucleicos y metales, con secuencias agrupadas al 30 % de identidad. El procedimiento es de recuperación de secuencia autorregresiva con perturbaciones de coordenadas para aumentar la robustez; existen variantes con distintos niveles de ruido de coordenadas en entrenamiento (0,05 Å, 0,10 Å, 0,20 Å y 0,30 Å). No se especifica en la información disponible el número total de tokens ni el uso de RLHF o DPO.

## Capacidades

- Diseño de secuencias de proteínas sobre un backbone fijo (inverse folding).
- Condicionamiento por contexto atómico no proteico: ligandos, ácidos nucleicos, metales y otras moléculas.
- Puntuación (scoring) de secuencias existentes mediante log-verosimilitud negativa (NLL) en nats por residuo.
- Decodificación autorregresiva con múltiples órdenes de decodificación configurables (por ejemplo, `num_decoding_orders=8`).
- Generación de múltiples candidatos de secuencia con puntuaciones nombradas por candidato.
- Combinación con un empaquetador MPNN independiente para generar coordenadas de cadenas laterales tras el diseño (pipeline design-and-pack).
- Soporte de semillas para reproducibilidad (`seed`).
- No soporta tool calling, agentes ni capacidades multilingües: es un modelo especializado en biología estructural.

## Casos de uso

- Diseño de enzimas: dado el backbone de un sitio activo con un cofactor metálico o un sustrato unido, LigandMPNN genera secuencias compatibles con el entorno químico local, lo que permite proponer variantes catalíticas.
- Rediseño de interfaces proteína-ligando: para complejos cristalográficos con moléculas pequeñas, el modelo condiciona la secuencia a los átomos del ligando y propone residuos que estabilicen la unión.
- Ingeniería de sitios de unión a metales: al embedir iones metálicos como contexto atómico, permite diseñar esferas de coordinación alrededor de zinc, hierro u otros metales.
- Puntuación de variantes: usar el pipeline de scoring para calcular la NLL de secuencias candidatas y priorizar mutaciones que mejor se ajusten a una estructura dada.
- Diseño de proteínas de unión a ácidos nucleicos: el contexto atómico incluye ácidos nucleicos, lo que permite diseñar dominios que reconozcan ADN o ARN sobre una geometría fija.
- Flujos de diseño computacional de fármacos: integrar el modelo en pipelines que combinan generación de backbone, diseño de secuencia y empaquetado de cadenas laterales para proponer candidatos terapéuticos.
- Validación estructural en investigación: puntuar secuencias experimentales contra estructuras resueltas para detectar incompatibilidades entre secuencia y geometría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 2,632 M de parámetros, los pesos ocupan del orden de 5-10 MB en precisión completa; la VRAM real vendrá dominada por las estructuras de entrada y las operaciones de paso de mensajes, no por los pesos.
- GPU recomendadas: cualquier GPU moderna con suficiente memoria para la estructura de entrada; modelos como A100, H100 o RTX 4090 son más que suficientes.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060 y superiores), e incluso es viable en CPU para estructuras de tamaño moderado.
- Opciones de despliegue: la librería `ofoldx` (instalable con `pip install ofoldx`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LigandMPNN (oteam) | 2,632 M | Backbone + 25 atomos de contexto, 32 vecinos | Inverse folding con contexto atómico no proteico | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN | No disponible en la informacion | Backbone proteico | Inverse folding clásico | No disponible en la informacion | Repositorio original de Baker Lab |
| LigandMPNN oficial (dauparas) | No disponible en la informacion | Backbone + contexto atómico | Implementación oficial del paper | No disponible en la informacion | GitHub dauparas/LigandMPNN |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada. La diferencia principal frente a ProteinMPNN es la incorporación explícita de átomos no proteicos como contexto, y frente a la implementación oficial, que esta es una reimplementación no oficial dentro del ecosistema OFoldX.

## Limitaciones y advertencias

- Implementación no oficial: el equipo original de LigandMPNN no escribió esta model card ni necesariamente validó estos pesos; para resultados de referencia conviene contrastar con el repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, incluida la publicación del código fuente de obras derivadas que se distribuyan o se ofrezcan como servicio en red; revisar implicaciones antes de uso comercial.
- Dependencia de la librería `ofoldx`: los pesos requieren esta librería para su uso, lo que limita la portabilidad frente a formatos estándar.
- Especialización estrecha: no es un modelo de lenguaje; no realiza generación de texto, razonamiento general, código ni matemáticas.
- Riesgo de artefactos en el diseño: como todo modelo generativo de secuencias, puede producir secuencias que se ajusten a la estructura pero no sean funcionales o estables in vivo; requiere validación experimental.
- Sesgos de datos: entrenado sobre el PDB hasta diciembre de 2022, con clustering al 30 % de identidad; puede estar sesgado hacia familias proteicas sobrerrepresentadas y no cubrir bien pliegues o ligandos poco representados.
- Sin datos de benchmarks publicados en esta ficha: no es posible cuantificar su rendimiento relativo sin consultar el paper original.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/ligandmpnn
- Variante noise005: https://huggingface.co/oteam/ligandmpnn-noise005
- Variante noise010: https://huggingface.co/oteam/ligandmpnn-noise010
- Variante noise020: https://huggingface.co/oteam/ligandmpnn-noise020
- Variante noise030: https://huggingface.co/oteam/ligandmpnn-noise030
- Paper (Nature Methods): https://doi.org/10.1038/s41592-025-02626-1
- Repositorio oficial: https://github.com/dauparas/LigandMPNN
- Código en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/ligandmpnn
- Documentación OFoldX: https://ofoldx.valtech.ai/
- Issues OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- PDB: https://www.rcsb.org/
