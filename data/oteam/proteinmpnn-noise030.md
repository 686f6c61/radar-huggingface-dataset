# oteam/proteinmpnn-noise030

## Resumen

ProteinMPNN es un modelo de diseño inverso de plegamiento proteico (*inverse folding*): dada una estructura tridimensional de esqueleto proteico fija, genera secuencias de aminoácidos compatibles con dicha geometría. La implementación original corre a cargo de Justas Dauparas y colaboradores del laboratorio de David Baker (Universidad de Washington), publicada en *Science* en 2022. Este repositorio concreto, `oteam/proteinmpnn-noise030`, es una reimplementación no oficial del equipo OFoldX (Valtech AI4S) distribuida bajo licencia AGPL-3.0.

El modelo representa cada residuo como un nodo de un grafo de vecinos espaciales y procesa la geometría del esqueleto mediante bloques de paso de mensajes (*message passing*). La decodificación es autorregresiva en un orden causal muestreado, lo que permite condicionar la generación a posiciones fijas, identidades ligadas, restricciones por tipo de aminoácido y perfiles de secuencia. Con 1,674 millones de parámetros, es un modelo extremadamente ligero en comparación con los LLM actuales, pero altamente especializado.

La variante `noise030` se distingue por haberse entrenado con ruido de coordenadas de 0,30 Å sobre el esqueleto completo (átomos N, CA, C y O). Este ruido actúa como regularización y hace al modelo más robusto frente a imprecisiones en las estructuras de entrada, algo relevante cuando los esqueletos provienen de predicciones computacionales (AlphaFold, RoseTTAFold) en lugar de cristalografía experimental de alta resolución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes autorregresiva sobre grafo espacial de residuos (encoder-decoder) |
| Parametros totales | 1.673.592 (1,674 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del número de residuos y vecinos; 48 vecinos por nodo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0.0 GB (pesos de ~6,7 MB en FP32) |
| Biblioteca | ofoldx |
| Atomos de esqueleto | N, CA, C, O |
| Tamano oculto | 128 |
| Bloques encoder / decoder | 3 / 3 |
| Vecinos por nodo | 48 |
| Ruido de entrenamiento | 0,30 Å |

## Arquitectura y entrenamiento

ProteinMPNN es una red de paso de mensajes con arquitectura encoder-decoder. El encoder procesa tres rondas de paso de mensajes sobre un grafo k-NN espacial (48 vecinos por residuo), agregando información geométrica del esqueleto mediante características de distancia, orientación y ángulos diedros. El decoder genera la secuencia de forma autorregresiva siguiendo un orden causal muestreado, con tres bloques que atienden tanto al contexto del encoder como a los residuos ya decodificados. El tamaño oculto es de 128 dimensiones, lo que explica el reducido número de parámetros (1,674 M).

El entrenamiento se realiza sobre estructuras proteicas del PDB con esqueleto fijo, optimizando la verosimilitud de la secuencia nativa. La variante `noise030` introduce ruido gaussiano de 0,30 Å en las coordenadas atómicas de entrada durante el entrenamiento, lo que actúa como aumento de datos y regularización. Esto mejora la robustez frente a esqueletos imperfectos, como los generados por modelos de predicción estructural. La model card no detalla el número exacto de tokens, la composición del dataset ni si se empleó RLHF o DPO (no aplicable en este dominio). El modelo soporta restricciones de diseño: posiciones fijas, identidades ligadas, restricciones por aminoácido y perfiles de secuencia.

## Capacidades

- Diseño de secuencias proteicas condicionado a un esqueleto fijo (*inverse folding*).
- Puntuación de secuencias: cálculo de log-verosimilitud negativa (NLL) global y por residuo en nats por residuo.
- Soporte de posiciones fijas durante el diseño (residuos que no deben mutar).
- Soporte de identidades ligadas (residuos que deben compartir el mismo aminoácido).
- Restricciones específicas por posición (aminoácidos permitidos o prohibidos).
- Condicionamiento mediante perfiles de secuencia.
- Muestreo de múltiples órdenes de decodificación para estimación de puntuaciones.
- Integración con un empaquetador de cadenas laterales (MPNN Packer) para generar coordenadas completas tras el diseño.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo puramente biológico-estructural.

## Casos de uso

- Diseño de proteínas de novo: dado un esqueleto generado por un modelo como RFdiffusion, ProteinMPNN genera secuencias que lo estabilizan; la variante `noise030` es especialmente adecuada porque tolera las imprecisiones típicas de esqueletos predichos.
- Rediseño de superficies para estabilidad: fijando el núcleo hidrofóbico y permitiendo mutaciones en superficie, se optimiza la solubilidad o la estabilidad térmica de una proteína existente.
- Puntuación de variantes: calcular la NLL de una secuencia mutante frente a la nativa permite priorizar mutaciones que no rompan el plegamiento, útil en ingeniería de proteínas.
- Humanización de anticuerpos: fijando las regiones determinantes de complementariedad (CDR) y rediseñando el marco (framework) hacia secuencias humanas, se reduce la inmunogenicidad.
- Diseño de enzimas: combinando un esqueleto con un sitio activo restringido por posición, se generan secuencias que acomodan el bolsillo catalítico.
- Filtrado en pipelines de diseño computacional: usar el modelo como scorer para descartar candidatos con baja verosimilitud antes de pasar a síntesis y ensayo experimental.
- Ingeniería de proteínas de fusión o multímeros: las identidades ligadas permiten imponer simetría o restricciones entre subunidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo pesa aproximadamente 6,7 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. La elección depende más del tamaño de la estructura de entrada que del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU para estructuras pequeñas.
- Opciones de despliegue: biblioteca `ofoldx` (pip install ofoldx); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / vecinos | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn-noise030 | 1,674 M | 48 vecinos | 0,30 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/proteinmpnn (estandar) | 1,674 M | 48 vecinos | sin ruido | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/solublempnn-noise030 | 1,674 M | 48 vecinos | 0,30 Å | AGPL-3.0 | Hugging Face (ofoldx) |
| ProteinMPNN original (dauparas) | ~1,7 M | 48 vecinos | sin ruido | MIT (repo original) | GitHub |

La diferencia principal entre variantes es el nivel de ruido de entrenamiento y el conjunto de entrenamiento (esqueleto completo frente a soluble). El modelo original de Dauparas et al. no incluye ruido de coordenadas y se distribuye con licencia MIT en su repositorio, mientras que esta reimplementación usa AGPL-3.0.

## Limitaciones y advertencias

- Es una implementación no oficial: el equipo original de ProteinMPNN no escribió esta model card ni validó esta variante.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que la integre; para uso comercial en productos propietarios puede ser problemática frente a la licencia MIT del repositorio original.
- El modelo solo diseña secuencias para un esqueleto dado; no genera estructuras ni predice plegamiento.
- Requiere una estructura de esqueleto de entrada (CIF/PDB) con los átomos N, CA, C y O; no funciona con CA-only (para eso existe la variante `proteinmpnn-ca-only`).
- El ruido de 0,30 Å puede ser excesivo para estructuras cristalográficas de muy alta resolución, donde variantes con menos ruido pueden rendir mejor.
- Riesgo de secuencias no expresables o inestables: la verosimilitud alta no garantiza expresión, solubilidad ni función in vivo.
- No hay datos publicados de benchmarks en esta model card; la evaluación debe hacerse empíricamente.
- Sesgos hacia la distribución del PDB: proteínas naturales, sesgo taxonómico y de familias estructurales sobrerrepresentadas.
- Solo 10 descargas y 0 likes en el momento de la consulta: comunidad y validación externa muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/proteinmpnn-noise030
- Variante estándar: https://huggingface.co/oteam/proteinmpnn
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Variante CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
- Código en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Documentación de ofoldx: https://ofoldx.valtech.ai/
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
