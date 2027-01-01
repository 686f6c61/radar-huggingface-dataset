# oteam/proteinmpnn

## Resumen

ProteinMPNN es un modelo de diseño inverso de proteínas (inverse folding) que genera secuencias de aminoácidos condicionadas a una estructura de esqueleto proteico fija. Se trata de una implementación no oficial publicada por el equipo OFoldX (organización oteam en Hugging Face) del modelo descrito en el paper *Robust deep learning-based protein sequence design using ProteinMPNN* de Justas Dauparas et al. (Science, 2022), desarrollado originalmente por el grupo de David Baker.

El modelo es relevante porque la generación de secuencias compatibles con una estructura 3D dada es una tarea central en el diseño computacional de proteínas, con aplicaciones en ingeniería de enzimas, diseño de anticuerpos, desarrollo de vacunas y diseño de proteínas *de novo*. ProteinMPNN es el estándar de referencia en esta tarea y se utiliza habitualmente dentro de pipelines de diseño que combinan generación de esqueleto (RFdiffusion, etc.) seguida de asignación de secuencia y validación (AlphaFold2, ESMFold).

Con 1,674 millones de parámetros, arquitectura de red neuronal de paso de mensajes sobre grafo espacial y una ventana de contexto definida por el número de vecinos (48 vecinos por residuo), el modelo es lo suficientemente ligero para ejecutarse en GPU de consumo y presenta licencia AGPL-3.0, un factor restrictivo importante para uso comercial cerrado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing neural network) autoregresiva sobre grafo de vecinos espaciales |
| Parámetros totales | 1.674 millones (variante estándar); 1.642 millones (variante CA-only) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la atención se define por un grafo de 48 vecinos por residuo |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors |
| Tamaño oculto | 128 |
| Bloques de encoder | 3 |
| Bloques de decoder | 3 |
| Vecinos por residuo | 48 |
| Átomos de esqueleto | N, CA, C, O (variante estándar); CA (variante CA-only) |
| FLOPs por forward | 0,168 G (variante estándar, entrada sintética pequeña) |
| MACs por forward | 0,084 G (variante estándar, entrada sintética pequeña) |
| Librería | ofoldx |

## Arquitectura y entrenamiento

ProteinMPNN modela los residuos proteicos como un grafo de vecinos espaciales más cercanos. La geometría del esqueleto se codifica mediante bloques de paso de mensajes (tres bloques de encoder y tres de decoder, con tamaño oculto de 128 y 48 vecinos por residuo), y el decoder genera residuos en un orden causal muestreado, lo que permite la generación autoregresiva condicionada a la estructura 3D. El modelo soporta restricciones específicas durante la generación: posiciones fijas, identidades enlazadas (tied identities), restricciones de aminoácidos por posición y perfiles de secuencia.

Los detalles de entrenamiento (número de tokens, composición del dataset, procedimiento de ajuste como RLHF o DPO) no están disponibles en la ficha del modelo. La implementación no oficial proporciona múltiples variantes entrenadas con distintos niveles de ruido en las coordenadas (0,02 Å, 0,10 Å, 0,20 Å y 0,30 Å), así como variantes para proteínas solubles (solubleMPNN) y variantes CA-only que solo utilizan el carbono alfa como información estructural. Estas variantes permiten adaptar el modelo a distintos niveles de resolución o ruido experimental de las estructuras de entrada. No se describe ninguna innovación adicional en decodificación especulativa, atención lineal u otras técnicas en la información proporcionada.

## Capacidades

- Diseño inverso de proteínas: generación de secuencias de aminoácidos condicionadas a una estructura de esqueleto proteico fija.
- Puntuación de secuencias: evaluación de la probabilidad de una secuencia dada (cálculo de log-verosimilitud negativa global) para una estructura de entrada.
- Generación autoregresiva con orden causal muestreado, lo que permite múltiples órdenes de decodificación para una misma estructura.
- Soporte de posiciones fijas, identidades enlazadas, restricciones por posición de aminoácido y perfiles de secuencia.
- Manejo de variantes de esqueleto: full-backbone (N, CA, C, O), soluble (optimizada para solubilidad) y CA-only (solo carbono alfa).
- Robustez a ruido estructural: variantes con ruido de coordenadas entre 0,02 Å y 0,30 Å para entrenamiento con estructuras experimentales ruidosas.
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Diseño *de novo* de proteínas en pipelines de ingeniería: tras generar un esqueleto proteico con un modelo de difusión (RFdiffusion, etc.), ProteinMPNN asigna una secuencia compatible que posteriormente se valida con AlphaFold2 o ESMFold. Es el flujo estándar de diseño de proteínas en la actualidad.
- Ingeniería de enzimas: rediseño de posiciones dentro de una estructura catalítica conocida, manteniendo los residuos clave mediante restricciones de posición fija y variando el resto mediante muestreo de secuencias para mejorar estabilidad o actividad.
- Diseño de proteínas solubles: uso de la variante `solubleMPNN` para generar secuencias con mayor probabilidad de expresarse de forma soluble en sistemas recombinantes, útil en producción biotecnológica.
- Puntuación de mutantes y screening in silico: cálculo de log-verosimilitud negativa para clasificar mutantes generados por otras herramientas o experimentalmente, priorizando candidatos a ensayar en laboratorio.
- Diseño de anticuerpos y regiones variables: diseño de secuencias de CDR condicionadas a la estructura del esqueleto y restricciones de identidad en los residuos conservados del marco.
- Análisis de estructuras experimentales ruidosas: uso de las variantes con ruido de entrenamiento (0,10–0,30 Å) para trabajar con estructuras de cristalografía o criomicroscopía con resolución limitada, sin que la puntuación se degrade por el ruido.
- Integración en herramientas de diseño interactivo: la librería `ofoldx` permite cargar estructuras en CIF (`read_structure`) y ejecutar pipelines de `design` o `score` en Python, facilitando la integración en scripts de diseño y en cuadernos de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del modelo incluye únicamente estimaciones de cómputo (0,168 GFLOPs y 0,084 GMACs por forward en una entrada sintética pequeña), pero no compara métricas de recuperación de secuencia, perplejidad, ni porcentajes de diseño exitoso frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,674 millones de parámetros en precisión completa (fp32), el peso del modelo ocupa aproximadamente 6,7 GB; en fp16/bf16, alrededor de 3,3 GB. La memoria de activaciones adicional depende del tamaño de la estructura de entrada (número de residuos).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; una RTX 4090 (24 GB) ejecuta el modelo con holgura incluso con estructuras grandes. Para fine-tuning o entrenamiento se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en GPUs con 8–12 GB o más en fp16 (RTX 3060, RTX 4070, RTX 4090). La cuantización a int8 o 4 bits no está documentada en la ficha, pero dado el tamaño del modelo no es estrictamente necesaria.
- Opciones de despliegue: la librería `ofoldx` (instalable con `pip install ofoldx`) es el camino oficial para utilizar este modelo. No se ha documentado soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un LLM y no tiene pesos en formato GGUF.
- Latencia y throughput estimados: no disponibles. Dado que el coste por forward es de 0,168 GFLOPs en una entrada sintética pequeña, la latencia real vendrá dominada por el tamaño de la estructura (número de residuos) y por el número de órdenes de decodificación muestreados (por ejemplo, `num_decoding_orders=8` en el ejemplo de scoring del README).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / vecinos | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn (esta ficha) | 1,674 M | 48 vecinos por residuo | Diseño inverso de proteínas | AGPL-3.0 | Hugging Face, librería ofoldx |
| dauparas/ProteinMPNN (original) | Similar al estándar (~1,7 M en las variantes canónicas) | 48 vecinos por residuo | Diseño inverso de proteínas | MIT (según el repositorio original; verificar) | GitHub |
| oteam/solublempnn | 1,674 M | 48 vecinos por residuo | Diseño inverso con sesgo a solubilidad | AGPL-3.0 | Hugging Face, librería ofoldx |
| oteam/proteinmpnn-ca-only | 1,642 M | 48 vecinos por residuo | Diseño inverso con solo carbono alfa | AGPL-3.0 | Hugging Face, librería ofoldx |

No se dispone de datos de benchmarks comparativos ni de parámetros exactos de modelos alternativos como ESM-IF, ProteinMPNN original en todas sus variantes o LigandMPNN, por lo que la comparativa se limita a las variantes del mismo autor y al repositorio original.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo que publicó ProteinMPNN no escribió esta ficha y que esta implementación es independiente. Conviene validar la equivalencia de pesos y resultados frente al repositorio oficial `dauparas/ProteinMPNN` antes de usarla en producción o en publicaciones.
- Licencia AGPL-3.0: es una licencia copyleft fuerte. Su uso en servicios en red o productos derivados propietarios puede obligar a liberar el código, lo que la hace inadecuada para productos comerciales cerrados sin revisión legal previa.
- Riesgo de sesgos en los datos de entrenamiento: los modelos de ProteinMPNN se entrenan con estructuras del PDB, que están sesgadas hacia familias proteicas sobrerrepresentadas; secuencias y plegamientos raros o de organismos poco estudiados pueden estar peor representados.
- Alucinación en sentido biológico: el modelo puede generar secuencias con alta puntuación que no pleguen correctamente en estructuras reales o que no sean expresables; siempre requieren validación estructural (AlphaFold2/ESMFold) y experimental.
- Dependencia del esqueleto: el modelo no genera estructura, solo secuencia condicionada a una estructura de entrada; la calidad de la secuencia depende críticamente de la calidad y la plausibilidad del esqueleto.
- Limitaciones de idioma: no aplica, pero conviene señalar que no es un modelo de lenguaje y no procesa texto.
- Sin datos de benchmarks ni de cuantización: no hay métricas publicadas en esta ficha que permitan evaluar el rendimiento frente a alternativas; se recomienda ejecutar una evaluación propia (recuperación de secuencia, perplejidad, tasa de éxito de diseño) antes de adoptarlo.
- Fecha de creación reciente (diciembre de 2026) y bajo número de descargas (55): el modelo tiene poca validación comunitaria en el momento de redactar esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/proteinmpnn
- Variante con ruido 0,02 Å: https://huggingface.co/oteam/proteinmpnn-noise002
- Variante con ruido 0,10 Å: https://huggingface.co/oteam/proteinmpnn-noise010
- Variante con ruido 0,20 Å: https://huggingface.co/oteam/proteinmpnn-noise020
- Variante con ruido 0,30 Å: https://huggingface.co/oteam/proteinmpnn-noise030
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Variante CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
- Variante CA-only con ruido 0,02 Å: https://huggingface.co/oteam/proteinmpnn-ca-only-noise002
- Variante CA-only con ruido 0,10 Å: https://huggingface.co/oteam/proteinmpnn-ca-only-noise010
- Variante CA-only con ruido 0,20 Å: https://huggingface.co/oteam/proteinmpnn-ca-only-noise020
- Ejemplo de entrenamiento: https://huggingface.co/oteam/proteinmpnn-training-example
- Code del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Paper: https://doi.org/10.1126/science.add2187
- Librería ofoldx: https://ofoldx.valtech.ai/
