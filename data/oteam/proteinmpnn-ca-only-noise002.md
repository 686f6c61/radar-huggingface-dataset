# oteam/proteinmpnn-ca-only-noise002

## Resumen

ProteinMPNN es un modelo de diseño inverso de secuencias proteicas ("inverse folding"): dado un esqueleto proteico fijo (coordenadas 3D de la cadena principal), predice una secuencia de aminoácidos compatible con esa geometría. Este repositorio concreto, `oteam/proteinmpnn-ca-only-noise002`, es una implementación no oficial desarrollada por el equipo OFoldX, basada en el trabajo original de Justas Dauparas y colaboradores (Baker Lab) publicado en *Science* en 2022.

La variante "CA-only" emplea únicamente los átomos de carbono alfa como entrada geométrica, lo que la hace útil cuando solo se dispone de trazas CA (por ejemplo, modelos de plegamiento de bajo detalle o estructuras simplificadas). El sufijo `noise002` indica que durante el entrenamiento se añadió ruido gaussiano de 0,02 Å a las coordenadas, una técnica de aumento de datos orientada a mejorar la robustez frente a imprecisiones estructurales.

Se trata de un modelo de pequeño tamaño (1,64 millones de parámetros) con arquitectura de red neuronal de paso de mensajes (message-passing neural network) sobre un grafo de vecinos espaciales. Su relevancia radica en que permite generar secuencias diseñadas computacionalmente para estructuras dadas, una tarea central en ingeniería de proteínas y diseño de fármacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) sobre grafo espacial de residuos, encoder-decoder autoregresivo |
| Parametros totales | 1.641.720 (1,642 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del número de residuos y vecinos; 48 vecinos por nodo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo representa cada residuo como un nodo en un grafo de vecinos espaciales más cercanos (48 vecinos por nodo). Las coordenadas del esqueleto se codifican mediante bloques de paso de mensajes (3 bloques de encoder y 3 de decoder, con tamaño oculto de 128). La decodificación es autoregresiva: los residuos se generan en un orden causal muestreado, lo que permite condicionar cada posición a las ya asignadas. En esta variante "CA-only" la entrada geométrica se limita al átomo CA, reduciendo el número de parámetros a 1,642 M frente a los 1,674 M de las variantes de esqueleto completo (N, CA, C, O).

El entrenamiento se realizó añadiendo ruido gaussiano de 0,02 Å a las coordenadas de entrada (variante `noise002`), una estrategia de aumento de datos que busca hacer el modelo más tolerante a estructuras imperfectas o de baja resolución. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio). El modelo soporta posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia durante la generación.

## Capacidades

- Diseño inverso de secuencias proteicas condicionado a un esqueleto fijo.
- Puntuación de secuencias: calcula la log-verosimilitud negativa (NLL) global y por residuo en nats por residuo.
- Generación con restricciones: posiciones fijas, identidades ligadas, restricciones específicas de aminoácidos y perfiles de secuencia.
- Decodificación con múltiples órdenes causales muestreados (parámetro `num_decoding_orders`) para estimar y promediar puntuaciones.
- Integración con pipelines de diseño y empaquetado de cadenas laterales (MPNN Packer) para generar coordenadas completas tras el diseño.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües; es un modelo específico de biología estructural.

## Casos de uso

- Diseño de secuencias para estructuras generadas por modelos de plegamiento: dado un esqueleto predicho (por ejemplo, una traza CA de AlphaFold o ESMFold), el modelo propone secuencias compatibles que pueden sintetizarse y validarse experimentalmente.
- Optimización de estabilidad proteica: rediseñar secuencias sobre estructuras cristalográficas conocidas para explorar variantes con mejor plegamiento, usando las puntuaciones NLL como criterio de selección.
- Ingeniería de enzimas: fijar los residuos del sitio activo mediante restricciones por posición y rediseñar el resto del esqueleto para modular especificidad o solubilidad.
- Filtrado y priorización de candidatos: puntuar bibliotecas de secuencias existentes contra un esqueleto diana para descartar las incompatibles antes de costosos ensayos de laboratorio.
- Diseño de proteínas de novo a partir de esqueletos simplificados: la variante CA-only es adecuada cuando solo se dispone de coordenadas CA, típicas en etapas tempranas de diseño computacional.
- Aumento de datos y benchmarking: generar conjuntos de secuencias diversas para una misma estructura y evaluar la robustez de pipelines de diseño frente a ruido estructural (variante `noise002`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en sí; el consumo real depende del tamaño de la estructura (número de residuos) y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria es suficiente; A100, H100 o RTX 4090 no son necesarias para este modelo, pero aceleran el procesamiento por lotes de muchas estructuras.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1060 o superior, RTX 2060, RTX 3060, etc.).
- Opciones de despliegue: biblioteca `ofoldx` (pip install ofoldx), con pipelines `design`, `score` y `ProteinMpnnDesignAndPackPipeline`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este dominio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn-ca-only-noise002 | 1,642 M | Solo CA | Grafo de 48 vecinos | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn (esqueleto completo) | 1,674 M | N, CA, C, O | Grafo de 48 vecinos | AGPL-3.0 | Hugging Face (oteam) |
| oteam/solublempnn | 1,674 M | N, CA, C, O | Grafo de 48 vecinos | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN original (dauparas) | ~1,7 M | N, CA, C, O | Grafo de 48 vecinos | MIT (repo original) | GitHub (dauparas/ProteinMPNN) |

Las variantes de OFoldX comparten arquitectura y tamaño; difieren en los átomos de entrada (CA-only frente a esqueleto completo), en el sesgo hacia proteínas solubles (solublempnn) y en el nivel de ruido de entrenamiento (0,02 a 0,30 Å). El repositorio original de ProteinMPNN usa licencia MIT, mientras que esta implementación se distribuye bajo AGPL-3.0, lo que supone una diferencia relevante para uso comercial.

## Limitaciones y advertencias

- Es una implementación no oficial: la model card fue redactada por el equipo OFoldX, no por los autores originales de ProteinMPNN.
- Licencia AGPL-3.0: impone obligaciones de compartir código fuente en servicios en red; puede ser incompatible con despliegues comerciales cerrados. Verificar con asesoría legal antes de uso en producción.
- La variante CA-only pierde información geométrica de los átomos N, C y O, lo que puede reducir la precisión del diseño frente a las variantes de esqueleto completo.
- El modelo está entrenado con ruido de 0,02 Å; estructuras con desviaciones muy superiores pueden degradar la calidad del diseño.
- Riesgo de secuencias no plegables o inestables: las predicciones computacionales requieren validación experimental; el modelo no garantiza expresión, solubilidad ni función.
- Sesgos derivados del dataset de entrenamiento (probablemente PDB): puede favorecer motivos y composiciones de aminoácidos sobrerrepresentados en estructuras resueltas experimentalmente.
- No aplica a dominios no proteicos ni a ácidos nucleicos.
- Dependencia de la biblioteca `ofoldx`; no se documentan exportaciones a formatos alternativos (GGUF, ONNX) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/proteinmpnn-ca-only-noise002
- Variante de esqueleto completo: https://huggingface.co/oteam/proteinmpnn
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Código OFoldX (proteinmpnn): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Documentación OFoldX: https://ofoldx.valtech.ai/
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
