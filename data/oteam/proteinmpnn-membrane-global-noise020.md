# oteam/proteinmpnn-membrane-global-noise020

## Resumen

MembraneMPNN es un modelo de diseño inverso de plegamiento proteico (inverse folding) condicionado por etiquetas de membrana, desarrollado originalmente por el equipo de David Baker (Dauparas et al.) y reempaquetado en formato `ofoldx` por el equipo OFoldX. Resuelve el problema de predecir la secuencia de aminoácidos de una proteína dada su estructura tridimensional de esqueleto (N, CA, C, O) junto con información sobre su entorno de membrana, lo que permite diseñar proteínas transmembrana de forma más realista que los modelos genéricos de ProteinMPNN.

El modelo es una implementación no oficial de los pesos publicados con LigandMPNN, con 1,69 millones de parámetros, tamaño oculto de 128, 3 bloques de encoder y 3 de decoder, y 48 vecinos en el grafo espacial de residuos. Su relevancia radica en que incorpora condicionamiento de membrana (global o por residuo), algo poco común en modelos de inverse folding de código abierto, y en que se distribuye con licencia AGPL-3.0 y pesos en safetensors.

Esta variante concreta, `proteinmpnn-membrane-global-noise020`, corresponde al modo de etiqueta global, donde `0` indica proteína soluble y `1` indica proteína transmembrana. Es un modelo especializado y de nicho, pensado para pipelines de diseño de proteínas de membrana más que para tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inverse folding basado en message passing sobre grafo espacial de residuos (encoder-decoder, 3+3 bloques) |
| Parametros totales | 1.690.744 (1,691 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; depende del numero de residuos del esqueleto de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Atomos de esqueleto | N, CA, C, O |
| Tamano oculto | 128 |
| Vecinos en el grafo | 48 |
| Modo de etiqueta de membrana | Global (0 = soluble, 1 = transmembrana) |

## Arquitectura y entrenamiento

MembraneMPNN sigue la arquitectura de ProteinMPNN: codifica la geometría del esqueleto proteico (átomos N, CA, C y O) como un grafo espacial de residuos con 48 vecinos por nodo, y emplea un encoder y un decoder de message passing de 3 bloques cada uno con tamaño oculto de 128. La predicción de identidades de aminoácidos es autorregresiva, con un decoder que genera la secuencia residuo a residuo condicionada por la geometría del esqueleto y por las etiquetas de membrana.

El condicionamiento de membrana se introduce como etiqueta global (esta variante) o por residuo (variante `per-residue`). En el modo global, un escalar `0`/`1` se aplica a todos los residuos retenidos; en el modo por residuo, las etiquetas `0`, `1` y `2` denotan entornos expuesto/otro, interfaz de membrana y enterrado en membrana, respectivamente. El entrenamiento se basa en recuperación de secuencia a partir de estructuras con etiquetas de entorno de membrana, siguiendo el procedimiento descrito en el proyecto LigandMPNN. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica en este dominio).

## Capacidades

- Diseño de secuencias de proteínas de membrana condicionado por esqueleto y etiqueta global de membrana.
- Puntuación (scoring) de secuencias existentes: devuelve log-verosimilitud negativa (NLL) global y por diseño en nats por residuo.
- Generación autorregresiva con soporte de posiciones fijas, identidades ligadas, restricciones de aminoácidos específicas por posición y sesgos de logits.
- Condicionamiento de membrana global (esta variante) o por residuo (variante hermana).
- Integración con un pipeline de diseño y empaquetado (`MembraneMpnnDesignAndPackPipeline`) para generar coordenadas de cadenas laterales tras el diseño.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo biológico especializado.

## Casos de uso

- Diseño de proteínas transmembrana de novo: dado un esqueleto de hélice transmembrana, el modelo genera secuencias compatibles con el entorno de membrana usando `membrane_labels=1`, lo que mejora la plausibilidad frente a modelos sin condicionamiento.
- Rediseño de regiones de una proteína de membrana existente: fijando posiciones críticas y permitiendo que el modelo proponga el resto, útil para estabilizar o humanizar receptores de membrana.
- Puntuación de variantes de secuencia: usar el pipeline `score` con `num_decoding_orders=8` para obtener NLL por residuo y detectar posiciones mal modeladas o mutaciones desestabilizantes.
- Triaje en pipelines de diseño de fármacos: filtrar candidatos de proteínas de membrana generados por otros métodos según su compatibilidad con el esqueleto y el entorno de membrana.
- Diseño condicionado por restricciones: aplicar restricciones de aminoácidos por posición o sesgos de logits para respetar motivos funcionales (sitios de unión, motivos de dimerización) en proteínas de membrana.
- Integración en flujos de diseño y empaquetado: combinar el diseñador con el MPNN Packer para obtener coordenadas de cadenas laterales y preparar estructuras para simulación o modelado posterior.
- Investigación en plegamiento de membranas: comparar etiquetas globales frente a por residuo para estudiar cómo el entorno de membrana influye en la identidad de aminoácidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,69 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32, y del orden de unos cientos de MB en fp16). El cuello de botella real es el tamaño de la estructura de entrada (número de residuos y vecinos), no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Para estructuras grandes, más memoria ayuda.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU para estructuras pequeñas.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx) es la vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del número de residuos y del número de órdenes de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Condicionamiento de membrana | Licencia | Disponibilidad |
|---|---|---|---|---|
| MembraneMPNN (global, esta ficha) | 1,691 M | Global (0/1) | AGPL-3.0 | Hugging Face (oteam) |
| MembraneMPNN (per-residue) | 1,691 M | Por residuo (0/1/2) | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN (base) | ~1,7 M (arquitectura similar) | No | MIT (repositorio original) | GitHub dauparas/ProteinMPNN |
| LigandMPNN | no disponible | Contexto atomico (ligandos), no membrana especifica | no disponible | GitHub dauparas/LigandMPNN |

La comparación con ProteinMPNN y LigandMPNN se basa en la información de la model card; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: los pesos han sido reempaquetados por el equipo OFoldX; la model card la escribió OFoldX, no los autores originales.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el código fuente derivado. Revisar compatibilidad antes de integrar en productos propietarios.
- Modelo especializado: no es un modelo de lenguaje; no soporta texto, código, visión ni tool calling.
- Dependencia de la librería `ofoldx`: los pesos no son utilizables directamente sin esa librería.
- Riesgo de sesgo hacia las distribuciones de estructuras de entrenamiento: puede generar secuencias poco realistas para esqueletos atípicos o fuera de distribución.
- El condicionamiento global es menos granular que el por residuo; para entornos mixtos conviene la variante `per-residue`.
- No se documentan métricas de rendimiento ni validación experimental en la información disponible; evaluar con cuidado antes de usar en producción.
- El número de descargas (11) y likes (0) es muy bajo, lo que sugiere escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/proteinmpnn-membrane-global-noise020
- Variante global: https://huggingface.co/oteam/membranempnn-global
- Variante por residuo: https://huggingface.co/oteam/membranempnn-per-residue
- Código OFoldX (membranempnn): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/membranempnn
- Guía de pipelines OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Paper ProteinMPNN: https://doi.org/10.1126/science.add2187
- Paper LigandMPNN: https://doi.org/10.1038/s41592-025-02626-1
- Documentación de ofoldx: https://ofoldx.valtech.ai/
