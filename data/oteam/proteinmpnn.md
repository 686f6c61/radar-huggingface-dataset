# oteam/proteinmpnn

## Resumen

ProteinMPNN es un modelo de diseño inverso de secuencias de proteínas (inverse folding) condicionado a un esqueleto tridimensional fijo. Dado un backbone proteico, el modelo genera secuencias de aminoácidos que son compatibles con esa geometría, representando los residuos como un grafo espacial de vecinos más cercanos y decodificándolos en un orden causal muestreado. Esta ficha corresponde a `oteam/proteinmpnn`, una implementación no oficial del trabajo original de Dauparas et al. (Science, 2022), publicada por el equipo OFoldX bajo licencia AGPL-3.0.

El modelo es relevante para la comunidad de diseño computacional de proteínas porque ofrece una vía práctica de usar ProteinMPNN dentro del ecosistema de la librería `ofoldx`, con soporte para restricciones posicionales, identidades ligadas, perfiles de secuencia y puntuación de secuencias mediante NLL en nats por residuo. Su tamaño es reducido (1.673.592 parámetros, aproximadamente 1,674 M), lo que lo hace viable en hardware modesto.

La familia incluye variantes con ruido de coordenadas en entrenamiento (0,02 Å a 0,30 Å), una variante para proteínas solubles (`solublempnn`) y una variante que solo usa el átomo CA del backbone. La arquitectura es una red neuronal de paso de mensajes con 3 bloques de encoder y 3 de decoder, tamaño oculto de 128 y 48 vecinos por residuo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) autorregresiva sobre grafo espacial de residuos |
| Parámetros totales | 1.673.592 (1,674 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modela grafos de residuos, no secuencias de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Librería | ofoldx |
| Pipeline | other |
| Backbone de entrada | N, CA, C, O (variante estándar) |
| Tamaño oculto | 128 |
| Bloques encoder / decoder | 3 / 3 |
| Vecinos por residuo | 48 |
| Descargas | 10 |
| Likes | 0 |

## Arquitectura y entrenamiento

ProteinMPNN modela cada residuo como un nodo en un grafo de vecinos espaciales (k = 48) y codifica la geometría del backbone mediante bloques de paso de mensajes (3 en el encoder y 3 en el decoder) con un tamaño oculto de 128. La decodificación es autorregresiva: los residuos se generan en un orden causal muestreado, lo que permite condicionar cada posición a las ya decodificadas. El modelo admite posiciones fijas, identidades ligadas, restricciones de aminoácido específicas por posición y perfiles de secuencia.

La variante estándar usa los átomos N, CA, C y O del backbone, mientras que la variante CA-only emplea únicamente el átomo CA (1,642 M de parámetros). La familia incluye versiones entrenadas con ruido de coordenadas de 0,02 Å, 0,10 Å, 0,20 Å y 0,30 Å, además de una variante para proteínas solubles (`solublempnn`). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; estos datos figuran como no disponibles. El modelo se distribuye como implementación no oficial; el repositorio de referencia es `dauparas/ProteinMPNN`.

## Capacidades

- Diseño de secuencias de proteínas condicionado a un backbone fijo (inverse folding).
- Puntuación de secuencias mediante NLL global y por residuo, en nats por residuo.
- Soporte de posiciones fijas durante el diseño.
- Soporte de identidades ligadas (tied identities) entre posiciones.
- Restricciones de aminoácido específicas por posición.
- Uso de perfiles de secuencia como condicionamiento.
- Decodificación con múltiples órdenes causales muestreados (por ejemplo, `num_decoding_orders=8` con semilla configurable).
- Integración con un empaquetador de cadenas laterales (MPNN Packer) para generar coordenadas de side-chain tras el diseño.
- No dispone de capacidades de texto, visión, audio, tool calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Rediseño de secuencias sobre estructuras experimentales: dado un backbone en formato CIF, el pipeline `design` genera candidatos de secuencia compatibles con la geometría observada, útil para estabilizar cristalizaciones o mejorar la expresabilidad de una proteína.
- Puntuación de variantes: el pipeline `score` calcula la NLL por residuo de una secuencia sobre un backbone dado, permitiendo priorizar mutaciones o descartar diseños poco probables antes de sintetizarlos.
- Diseño con restricciones funcionales: el soporte de posiciones fijas y restricciones por posición permite preservar sitios activos o residuos de unión mientras se rediseña el resto de la estructura.
- Diseño de proteínas solubles: la variante `solublempnn` está orientada a generar secuencias con mayor probabilidad de expresarse de forma soluble, adecuada para pipelines de producción recombinante.
- Tolerancia a ruido estructural: las variantes con ruido de 0,02 Å a 0,30 Å permiten diseñar sobre backbones predichos por herramientas de plegamiento con menor precisión, reduciendo la sensibilidad a errores de coordenadas.
- Flujo diseño-empaquetado: combinando `ProteinMpnnDesignAndPackPipeline` con el MPNN Packer se obtienen coordenadas de cadenas laterales tras el diseño, lo que facilita la inspección estructural y la preparación de modelos para simulación.
- Diseño con backbone reducido a CA: la variante `proteinmpnn-ca-only` permite trabajar cuando solo se dispone de trazas CA, por ejemplo en modelos de baja resolución o en etapas tempranas de generación de esqueletos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1,674 M de parámetros, por lo que los pesos ocupan del orden de 3,3 MB en fp32 y alrededor de 1,7 MB en fp16; el consumo real vendrá dominado por el grafo de residuos y el tamaño de la estructura de entrada.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se requiere A100 ni H100 para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior); también es viable en CPU para estructuras de tamaño moderado.
- Opciones de despliegue: la vía soportada es la librería `ofoldx` (`pip install ofoldx`) con los pipelines `design` y `score`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Backbone | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn (esta ficha) | 1,674 M | N, CA, C, O | no aplica | AGPL-3.0 | Hugging Face, librería ofoldx |
| oteam/solublempnn | 1,674 M | N, CA, C, O | no aplica | AGPL-3.0 | Hugging Face, librería ofoldx |
| oteam/proteinmpnn-ca-only | 1,642 M | CA | no aplica | AGPL-3.0 | Hugging Face, librería ofoldx |
| ProteinMPNN original (dauparas/ProteinMPNN) | no disponible en esta ficha | N, CA, C, O | no aplica | no disponible en esta ficha | GitHub |

Las tres variantes de OFoldX comparten arquitectura y difieren en el backbone de entrada y en el régimen de ruido de entrenamiento. No se dispone de datos de rendimiento comparado con el modelo original ni con alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de ProteinMPNN no escribió esta ficha ni necesariamente respalda esta implementación.
- Licencia AGPL-3.0: el uso comercial implica obligaciones de copyleft sobre el código que integre el modelo; conviene revisar el cumplimiento antes de desplegarlo en producción.
- Dependencia de la librería `ofoldx`: los pesos no están pensados para cargarse con frameworks genéricos; requieren esta librería concreta.
- Sensibilidad a la calidad del backbone: el diseño depende de la precisión de las coordenadas de entrada; para estructuras predichas se recomienda evaluar las variantes con ruido.
- Sesgos: no documentados en la información disponible; en modelos biológicos, el sesgo proviene de la distribución del dataset de entrenamiento (PDB), no detallada aquí.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero los diseños generados pueden no plegarse ni expresarse; deben validarse experimentalmente.
- Idiomas: no aplica; el modelo no procesa texto.
- Datos de entrenamiento, benchmarks y latencia: no disponibles, lo que limita una evaluación cuantitativa previa al despliegue.
- Descargas y adopción muy bajas (10 descargas, 0 likes) en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/proteinmpnn
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Documentación de la librería ofoldx: https://ofoldx.valtech.ai/
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- MPNN Packer en OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Variante CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
- Variante con ruido 0,02 Å: https://huggingface.co/oteam/proteinmpnn-noise002
- Variante con ruido 0,10 Å: https://huggingface.co/oteam/proteinmpnn-noise010
- Variante con ruido 0,20 Å: https://huggingface.co/oteam/proteinmpnn-noise020
- Variante con ruido 0,30 Å: https://huggingface.co/oteam/proteinmpnn-noise030
