# oteam/proteinmpnn-noise002

## Resumen

ProteinMPNN es un modelo de diseño de secuencias de proteínas condicionado a una estructura tridimensional fija (inverse folding). Dado un esqueleto proteico (backbone), el modelo genera secuencias de aminoácidos compatibles con esa geometría. La implementación original fue publicada por Justas Dauparas y colaboradores en *Science* (2022) dentro del laboratorio de David Baker, y esta versión concreta es una reimplementación no oficial del equipo OFoldX (OTeam-AI4S), distribuida bajo licencia AGPL-3.0.

El checkpoint `oteam/proteinmpnn-noise002` corresponde a la variante de backbone completo (átomos N, CA, C, O) entrenada con un ruido de coordenadas de 0,02 Å. Forma parte de una familia extensa de variantes (estándar, soluble, solo-CA) con distintos niveles de ruido, lo que permite seleccionar el modelo según la calidad esperada de las coordenadas de entrada. El modelo es deliberadamente pequeño: 1.673.592 parámetros, lo que lo hace extremadamente ligero frente a los grandes modelos de lenguaje.

La relevancia actual radica en su uso dentro de pipelines de diseño computacional de proteínas, típicamente combinado con predictores de estructura como AlphaFold o ESMFold. No es un modelo de lenguaje general: es una red neuronal de paso de mensajes sobre grafos espaciales de residuos, orientada exclusivamente a biología estructural y diseño de proteínas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) sobre grafo espacial de residuos, con encoder y decoder autorregresivo |
| Parámetros totales | 1.673.592 (1,674 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del número de residuos y vecinos; 48 vecinos por residuo por defecto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo representa cada residuo como un nodo en un grafo de vecinos espaciales (48 vecinos por defecto) y codifica la geometría del backbone mediante bloques de paso de mensajes. La arquitectura consta de 3 bloques de encoder y 3 bloques de decoder con tamaño oculto de 128. El decoder es autorregresivo: genera los residuos en un orden causal muestreado, lo que permite condicionar cada posición a las ya generadas. Esta formulación admite restricciones como posiciones fijas, identidades ligadas, restricciones específicas por aminoácido y perfiles de secuencia.

La variante `noise002` se entrenó añadiendo un ruido de 0,02 Å a las coordenadas del backbone, una técnica de aumento de datos que mejora la robustez frente a estructuras imperfectas (por ejemplo, modelos predichos por AlphaFold). Los detalles exactos del dataset de entrenamiento (número de estructuras, composición, número de tokens) no están disponibles en la información proporcionada. El modelo original se entrenó sobre estructuras del PDB; no se especifica si hubo RLHF, DPO o ajuste por preferencias (no aplica en este dominio).

## Capacidades

- Diseño de secuencias de proteínas condicionado a un backbone fijo (inverse folding).
- Puntuación de secuencias existentes mediante log-verosimilitud negativa (NLL) en nats por residuo, con múltiples órdenes de decodificación.
- Soporte de posiciones fijas, identidades ligadas y restricciones posición-específicas de aminoácidos.
- Soporte de perfiles de secuencia como condicionamiento.
- Generación de múltiples candidatos de secuencia para una misma estructura.
- Integración con un empaquetador de cadenas laterales (MPNN Packer) para generar coordenadas completas tras el diseño.
- No soporta tool calling, agentes, visión, audio ni capacidades lingüísticas: es un modelo específico de biología estructural.

## Casos de uso

- Rediseño de secuencias para estabilizar proteínas: dado un backbone cristalográfico, el modelo propone secuencias compatibles que pueden mejorar la estabilidad térmica o la expresión, un paso habitual en ingeniería de proteínas.
- Diseño de novo tras generación de backbone: combinado con generadores de estructura (p. ej., RFdiffusion), ProteinMPNN asigna secuencias a los esqueletos generados, completando el pipeline de diseño de proteínas artificiales.
- Puntuación de variantes y mutantes: calcular la NLL de secuencias candidatas permite priorizar mutantes con mayor compatibilidad estructural antes de validación experimental.
- Filtrado de estructuras predichas: puntuar secuencias sobre modelos de AlphaFold o ESMFold para descartar diseños con baja compatibilidad secuencia-estructura.
- Ingeniería de enzimas: rediseño de sitios activos manteniendo posiciones catalíticas fijas mediante restricciones posición-específicas.
- Diseño de proteínas solubles: usando la variante `solublempnn` de la misma familia para favorecer secuencias con mayor solubilidad.
- Docencia e investigación metodológica: al ser un modelo de 1,7 M de parámetros, es viable reproducir experimentos y estudiar el efecto del ruido de entrenamiento en robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en precisión completa; el cuello de botella es la memoria para el grafo de residuos y las estructuras de entrada, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3090, RTX 4090, A100 o H100 son más que suficientes. Incluso CPU es viable para estructuras de tamaño moderado.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1650 o superiores.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx) es la vía oficial de esta implementación; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de residuos y del número de órdenes de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Backbone | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn-noise002 | 1,674 M | N, CA, C, O | 0,02 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn | 1,674 M | N, CA, C, O | Sin ruido | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/solublempnn | 1,674 M | N, CA, C, O | Sin ruido | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn-ca-only | 1,642 M | Solo CA | 0,20 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| ProteinMPNN original (dauparas) | ~1,7 M | N, CA, C, O | Sin ruido | MIT (repo original) | GitHub |

## Limitaciones y advertencias

- Es una implementación no oficial: el equipo original de ProteinMPNN no escribió esta model card ni validó necesariamente esta reimplementación.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes; el uso comercial en productos propietarios requiere revisión legal, a diferencia del repositorio original que usa licencia MIT.
- El modelo depende de la librería `ofoldx`, lo que limita la portabilidad frente a implementaciones basadas en PyTorch estándar.
- Solo diseña secuencias para un backbone dado; no genera estructuras ni pliega proteínas.
- La calidad del diseño depende críticamente de la calidad del backbone de entrada; por eso existen variantes con distintos niveles de ruido.
- Riesgo de secuencias no funcionales o inestables: la compatibilidad estructural no garantiza plegamiento correcto ni función biológica; se requiere validación experimental.
- No dispone de datos publicados de benchmarks en esta ficha, por lo que no se puede comparar cuantitativamente su rendimiento con el modelo original.
- No aplica a dominios lingüísticos ni a tareas generales de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/proteinmpnn-noise002
- Variante estándar: https://huggingface.co/oteam/proteinmpnn
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Variante solo-CA: https://huggingface.co/oteam/proteinmpnn-ca-only
- Código de la implementación: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Librería ofoldx: https://ofoldx.valtech.ai/
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
