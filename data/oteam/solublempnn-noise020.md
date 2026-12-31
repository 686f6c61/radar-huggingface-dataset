# oteam/solublempnn-noise020

## Resumen

`oteam/solublempnn-noise020` es una implementación no oficial de ProteinMPNN, un modelo de diseño inverso de proteínas (inverse folding) desarrollado originalmente por el grupo de David Baker y publicado en Science en 2022. El modelo resuelve el problema de generar secuencias de aminoácidos compatibles con una estructura tridimensional de backbone proteico fija, una tarea central en diseño computacional de proteínas. La variante "soluble" está orientada a proteínas solubles y se entrenó con ruido coordenado de 0,20 Å en el backbone.

La implementación corre sobre la librería `ofoldx` (OTeam-AI4S) y consta de 1.674 millones de parámetros en una arquitectura de red neuronal de paso de mensajes (message-passing neural network) con 3 bloques de encoder y 3 de decoder, tamaño oculto 128 y 48 vecinos por grafo espacial. No es un modelo de lenguaje: es un modelo biológico especializado de tamaño pequeño, con 0,168 GFLOPs y 0,084 GMACs por forward pass en la entrada sintética por defecto.

Su relevancia actual radica en que permite generar y puntuar secuencias sobre esqueletos proteicos con constraints posicionales (posiciones fijas, identidades ligadas, perfiles de secuencia), y forma parte de una familia de 14 variantes publicadas por el mismo equipo con distintos niveles de ruido y tipos de backbone (full-backbone, soluble y CA-only).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing neural network) autoregresiva sobre grafo espacial de residuos |
| Parametros totales | 1.673.592 (~1,674 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana definida por el grafo de 48 vecinos por residuo, no por tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico; no procesa lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other |
| Backbone atoms | N, CA, C, O |
| Hidden size | 128 |
| Encoder blocks | 3 |
| Decoder blocks | 3 |
| Neighbors | 48 |
| Ruido de entrenamiento | 0,20 Å |
| FLOPs (default) | 0,168 G |
| MACs (default) | 0,084 G |

## Arquitectura y entrenamiento

El modelo representa cada residuo como un nodo en un grafo de vecinos espaciales más cercanos (k=48), codifica la geometría del backbone (átomos N, CA, C y O) mediante bloques de message passing y decodifica los residuos en un orden causal muestreado. Esta decodificación autoregresiva permite imponer restricciones a nivel de posición: posiciones fijas, identidades ligadas entre residuos, restricciones específicas de aminoácido y perfiles de secuencia.

La variante `solublempnn-noise020` corresponde al modelo de proteínas solubles entrenado con ruido coordenado de 0,20 Å en las coordenadas del backbone, lo que lo hace más robusto frente a estructuras imperfectas o predichas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). El modelo original ProteinMPNN se describe en el artículo de Dauparas et al. (Science, 2022).

## Capacidades

- Diseño inverso de proteínas: generación de secuencias de aminoácidos condicionadas a un backbone fijo.
- Puntuación de secuencias: cálculo de log-verosimilitud negativa (NLL) global y por posición para secuencias dadas sobre una estructura.
- Restricciones posicionales: posiciones fijas, identidades ligadas, restricciones específicas de aminoácido y perfiles de secuencia.
- Muestreo de órdenes de decodificación: soporte de `num_decoding_orders` y `seed` para promediar sobre múltiples órdenes causales.
- Diseño orientado a solubilidad: variante entrenada específicamente para proteínas solubles.
- Robustez a ruido estructural: entrenamiento con 0,20 Å de ruido coordenado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Diseño de proteínas solubles de novo: dado un backbone generado por un modelo de difusión estructural (por ejemplo, RFdiffusion), el modelo propone secuencias optimizadas para solubilidad, reduciendo la tendencia a agregación.
- Rediseño de interfaces de unión: fijando las posiciones de contacto y permitiendo que el modelo rediseñe el resto del esqueleto para mejorar la afinidad de un complejo proteína-proteína.
- Puntuación de librerías de variantes: usar el pipeline `score` con múltiples órdenes de decodificación para priorizar variantes de una librería antes de su expresión experimental.
- Humanización de anticuerpos: fijar las regiones determinantes de complementariedad (CDR) y rediseñar el framework con restricciones de identidad ligada para reducir inmunogenicidad.
- Estabilización de enzimas: rediseñar secuencias sobre estructuras cristalográficas con ruido experimental, aprovechando la robustez del entrenamiento con 0,20 Å de ruido.
- Diseño con perfiles de secuencia: incorporar información evolutiva (perfiles MSA) como restricción para guiar la generación hacia regiones funcionalmente plausibles.
- Integración en pipelines de diseño computacional: combinado con AlphaFold o ESMFold para filtrar candidatos por pLDDT y métricas de plegamiento antes de síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,674 M de parámetros, ~6,7 MB de pesos); el cuello de botella es la memoria del grafo espacial, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para estructuras pequeñas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: librería `ofoldx` (instalable vía `pip install ofoldx`), con pipelines `design` y `score`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. Los FLOPs por forward pass son 0,168 G y los MACs 0,084 G en la entrada sintética por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/solublempnn-noise020 | 1,674 M | N, CA, C, O | 0,20 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn | 1,674 M | N, CA, C, O | Sin ruido | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn-noise020 | 1,674 M | N, CA, C, O | 0,20 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn-ca-only-noise020 | 1,642 M | CA | 0,20 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| dauparas/ProteinMPNN (oficial) | ~1,674 M | N, CA, C, O | No especificado | MIT (repo original) | GitHub |

La diferencia principal entre `solublempnn-noise020` y `proteinmpnn-noise020` es el objetivo de entrenamiento (solubilidad frente a diseño general). La variante CA-only reduce el backbone a un único átomo por residuo, con 1,642 M de parámetros. No se dispone de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de ProteinMPNN no escribió esta ficha; puede haber diferencias respecto al modelo oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y servicios en red; revisar compatibilidad antes de uso comercial propietario.
- Riesgo de secuencias no plegables o insolubles: el modelo puntúa compatibilidad con el backbone, no garantiza plegamiento correcto ni solubilidad experimental; se recomienda validación con predictores estructurales y ensayos húmedos.
- Dependencia de la calidad del backbone: aunque el entrenamiento con 0,20 Å de ruido aporta robustez, backbones muy alejados de la distribución de entrenamiento degradan la calidad del diseño.
- Sin benchmarks publicados en la información disponible: no hay métricas cuantitativas de rendimiento para esta variante concreta.
- Sin soporte de lenguaje natural ni capacidades de razonamiento: no es un modelo de propósito general.
- Repositorio con 0,0 GB reportados y 29 descargas: verificar integridad de los pesos antes de uso en producción.
- Sin información sobre sesgos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/solublempnn-noise020
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Código de la implementación (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Librería ofoldx: https://ofoldx.valtech.ai/
- Variante full-backbone sin ruido: https://huggingface.co/oteam/proteinmpnn
- Variante full-backbone con ruido 0,20 Å: https://huggingface.co/oteam/proteinmpnn-noise020
- Variante soluble sin ruido: https://huggingface.co/oteam/solublempnn
- Variante CA-only con ruido 0,20 Å: https://huggingface.co/oteam/proteinmpnn-ca-only-noise020
