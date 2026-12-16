# oteam/solublempnn-noise002

## Resumen

`oteam/solublempnn-noise002` es una implementación no oficial de ProteinMPNN orientada al diseño de secuencias de proteínas sobre un esqueleto fijo (inverse folding), publicada por el equipo OFoldX. Se trata de una red neuronal de paso de mensajes (message-passing neural network) autorregresiva que representa los residuos como un grafo de vecinos espaciales, codifica la geometría del backbone y decodifica los residuos en un orden causal muestreado. La variante "soluble" está entrenada específicamente para proteínas solubles y en esta versión se añadió ruido de coordenadas de 0,02 Å durante el entrenamiento.

El modelo es relevante porque el diseño inverso de proteínas es una pieza central en los flujos de diseño computacional (diseño de esqueletos con herramientas como RFdiffusion seguido de asignación de secuencia). ProteinMPNN, publicado en Science en 2022 por Dauparas et al., se ha convertido en un estándar de facto por su robustez y su coste computacional reducido: con 1,674 millones de parámetros puede ejecutarse en CPU o en GPU de consumo.

Esta ficha cubre la variante concreta `solublempnn-noise002`, que pertenece a una familia de 14 checkpoints publicados por OFoldX que cubren backbone completo, solo CA y distintos niveles de ruido de coordenadas (0,02, 0,10, 0,20 y 0,30 Å).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (MPNN) autorregresiva para diseño de secuencias sobre backbone fijo |
| Parametros totales | 1.674.000 (1,674 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre grafos de residuos; vecinos por residuo: 48) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de biología estructural, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Backbone de entrada | Atomos N, CA, C, O (variante full-backbone) |
| Hidden size | 128 |
| Bloques de encoder / decoder | 3 / 3 |
| Vecinos (k-NN) | 48 |
| Libreria | ofoldx |
| Pipeline | other (diseño y scoring de secuencias) |
| Descargas / likes | 12 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ProteinMPNN original: un encoder de paso de mensajes que construye un grafo k-NN (k=48) sobre los residuos del backbone, con 3 bloques de encoder y 3 de decoder, hidden size de 128 y 1,674 M de parámetros. La decodificación es autorregresiva en un orden causal muestreado, lo que permite generar secuencias condicionadas a la geometría del backbone. El modelo admite restricciones durante la generación: posiciones fijas, identidades ligadas, restricciones de aminoácidos específicas por posición y perfiles de secuencia.

Esta variante concreta ("soluble") está entrenada para proteínas solubles y añade un ruido de coordenadas de 0,02 Å durante el entrenamiento, lo que introduce cierta tolerancia a imprecisiones en el backbone de entrada. La model card no detalla el número de tokens, la composición del dataset ni si se empleó RLHF o DPO (no aplica en este dominio). Tampoco se documenta el esquema de aumento de datos más allá del ruido de coordenadas mencionado. El modelo se distribuye a través de la librería `ofoldx` (pip install ofoldx) y expone pipelines de "design" y "score".

## Capacidades

- Diseño de secuencias de proteínas condicionado a un backbone fijo (inverse folding).
- Puntuación de secuencias: devuelve NLL (log-verosimilitud negativa) global y por residuo en nats por residuo, con soporte para múltiples órdenes de decodificación (`num_decoding_orders`) y semilla configurable.
- Generación con restricciones: posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia.
- Diseño y empaquetado: combinable con un MPNN Packer independiente para generar coordenadas de cadenas laterales tras el diseño.
- Soporte para variantes de backbone completo (N, CA, C, O) y solo CA dentro de la familia.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico ni tool calling, y no tiene capacidades multilingües.

## Casos de uso

- Diseño de secuencias para esqueletos generados por difusión: tras generar un backbone con RFdiffusion u otra herramienta, se usa este modelo para asignar una secuencia compatible con la geometría, con la variante soluble para favorecer la expresión en sistemas bacterianos.
- Optimización de solubilidad de proteínas recombinantes: la variante soluble está entrenada para proteínas solubles, por lo que es adecuada cuando el objetivo es reducir agregación o cuerpos de inclusión en expresión heteróloga.
- Scoring de mutantes y cribado in silico: el pipeline de scoring devuelve NLL por residuo, lo que permite priorizar variantes de una biblioteca antes de sintetizarlas y validarlas experimentalmente.
- Rediseño de regiones específicas: gracias a las restricciones de posiciones fijas e identidades ligadas, se puede mantener el sitio activo o la interfaz de unión y rediseñar solo el resto del esqueleto.
- Diseño de bibliotecas de variantes con perfiles de secuencia: la capacidad de condicionar por perfiles permite sesgar la generación hacia familias de aminoácidos o composiciones concretas.
- Integración en pipelines de diseño de proteínas de unión: el modelo se combina con un MPNN Packer para obtener cadenas laterales y evaluar la compatibilidad estructural antes de pasar a validación experimental.
- Análisis de robustez frente a ruido en el backbone: la variante con 0,02 Å de ruido permite evaluar cómo se degrada el diseño cuando la estructura de entrada proviene de predicciones con incertidumbre (por ejemplo, modelos de predicción estructural).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 1,674 M de parámetros y pesos en safetensors, el modelo ocupa del orden de unos pocos MB en precisión completa (el tamaño del repo figura como 0.0 GB en los metadatos del Hub).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU moderna es suficiente. Se puede ejecutar en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no se documentan requisitos mínimos.
- Opciones de despliegue: la única vía documentada es la librería `ofoldx` (`pip install ofoldx`), con pipelines `design` y `score`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/solublempnn-noise002 | 1,674 M | N, CA, C, O | 0,02 Å | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/solublempnn | 1,674 M | N, CA, C, O | Sin ruido documentado | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/proteinmpnn | 1,674 M | N, CA, C, O | Sin ruido documentado | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/proteinmpnn-ca-only | 1,642 M | Solo CA | 0,20 Å | AGPL-3.0 | Hugging Face (OFoldX) |
| ProteinMPNN oficial (dauparas/ProteinMPNN) | ~1,7 M | N, CA, C, O | No disponible | MIT (repositorio oficial) | GitHub |

La comparativa se limita a la propia familia OFoldX y al repositorio oficial de ProteinMPNN, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de ProteinMPNN no escribió esta ficha ni necesariamente respalda esta implementación. Para resultados de referencia conviene contrastar con el repositorio oficial.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial o la integración en productos propietarios puede requerir revisión legal, a diferencia del repositorio oficial de ProteinMPNN.
- Dominio restringido: el modelo solo diseña secuencias de proteínas sobre un backbone fijo; no es un modelo de lenguaje y no debe usarse para tareas de NLP.
- Dependencia de la librería `ofoldx`: los pesos requieren esta librería para su carga y ejecución; no se documentan formatos alternativos (GGUF, ONNX, etc.).
- Ruido de entrenamiento de 0,02 Å: introduce tolerancia a imprecisiones del backbone, pero puede afectar ligeramente la fidelidad en estructuras de alta resolución; no se publican métricas comparativas entre variantes.
- Sesgos y alucinación: no se documentan sesgos específicos, pero al ser un modelo entrenado sobre estructuras del PDB, hereda los sesgos de composición y plegamiento de ese conjunto de datos.
- Sin datos de benchmarks: no hay métricas publicadas (recuperación de secuencia, RMSD, tasas de éxito experimental) que permitan evaluar su rendimiento frente a otras variantes.
- Contexto e idiomas: no aplica; la "longitud de contexto" se refiere al tamaño del grafo de residuos y no se documenta un límite máximo explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/solublempnn-noise002
- Variante sin ruido: https://huggingface.co/oteam/solublempnn
- Variante full-backbone: https://huggingface.co/oteam/proteinmpnn
- Variante CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Paper: https://doi.org/10.1126/science.add2187
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Librería OFoldX: https://ofoldx.valtech.ai/
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
