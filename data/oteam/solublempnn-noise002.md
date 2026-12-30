# oteam/solublempnn-noise002

## Resumen

`oteam/solublempnn-noise002` es una implementación no oficial de ProteinMPNN orientada al diseño inverso de proteínas solubles: dado un esqueleto proteico fijo, genera secuencias de aminoácidos compatibles con esa geometría. Lo publica el equipo OFoldX (OTeam-AI4S) en Hugging Face y pertenece a la familia de variantes que ellos mantienen, en este caso la versión "soluble" entrenada con ruido de coordenadas de 0,02 Å.

El modelo no es un LLM ni un transformer de texto: es una red neuronal de paso de mensajes (message passing) sobre un grafo espacial de residuos vecinos, con 3 bloques de codificador y 3 de decodificador, tamaño oculto de 128 y 48 vecinos por residuo. El checkpoint tiene 1.673.592 parámetros (aproximadamente 1,67 M), lo que lo hace extremadamente ligero y ejecutable en CPU o en cualquier GPU de consumo.

Es relevante porque las variantes "soluble" de ProteinMPNN están ajustadas para favorecer secuencias de proteínas solubles, y la inclusión de ruido de 0,02 Å en las coordenadas de entrenamiento busca mejorar la robustez frente a esqueletos reales con imprecisión estructural. Se distribuye bajo licencia AGPL-3.0 y depende de la librería `ofoldx` para su carga y uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message passing) autorregresiva sobre grafo espacial de residuos; 3 bloques de codificador y 3 de decodificador, tamaño oculto 128, 48 vecinos |
| Parametros totales | 1.673.592 (aproximadamente 1,674 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre grafos de residuos del esqueleto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Atomo de esqueleto | N, CA, C, O (modelo de esqueleto completo) |
| Variante | Soluble, con ruido de coordenadas de entrenamiento de 0,02 Å |
| Libreria | ofoldx |
| Pipeline | other (diseño inverso de proteínas / scoring) |
| Descargas / likes | 29 descargas, 0 likes (a fecha de actualización 2026-12-28) |
| Tamano del repo | 0.0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

ProteinMPNN es un modelo autorregresivo de diseño inverso de proteínas: representa cada residuo como un nodo de un grafo de vecinos espaciales más cercanos, codifica la geometría del esqueleto mediante bloques de message passing y decodifica los residuos en un orden causal muestreado. La generación admite posiciones fijas, identidades ligadas, restricciones de aminoácido por posición y perfiles de secuencia. En esta variante concreta, el modelo usa los cuatro átomos de esqueleto (N, CA, C, O) y está ajustado para proteínas solubles, con 3 bloques de codificador y 3 de decodificador, tamaño oculto de 128 y 48 vecinos.

El sufijo `noise002` indica que durante el entrenamiento se añadió ruido de 0,02 Å a las coordenadas del esqueleto, una técnica pensada para que el modelo tolere imprecisiones en estructuras reales. No se detalla en la información disponible el número de tokens, la composición del dataset ni si se empleó RLHF o DPO (no aplica en el sentido habitual, al no ser un modelo de lenguaje). Según la model card, el modelo original fue desarrollado por Justas Dauparas y colaboradores (incluido David Baker) y publicado en *Science*; esta implementación es no oficial y la model card la redacta el equipo OFoldX.

## Capacidades

- Diseño inverso de proteínas con esqueleto fijo: genera secuencias de aminoácidos compatibles con una estructura dada.
- Scoring de secuencias: calcula log-verosimilitudes negativas globales y por posición para evaluar secuencias sobre un esqueleto.
- Control de generación: posiciones fijas, identidades ligadas (tied identities), restricciones de aminoácido específicas por posición y perfiles de secuencia.
- Decodificación autorregresiva con orden causal muestreado (múltiples órdenes de decodificación configurables, con semilla).
- Especialización en solubilidad: variante "soluble" orientada a favorecer secuencias de proteínas solubles.
- Robustez estructural: entrenamiento con ruido de coordenadas de 0,02 Å.
- Ámbito biológico, no multilingüe ni conversacional: no soporta tool calling, agentes ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Rediseño de secuencias para estructuras cristalográficas: dado un esqueleto experimental (por ejemplo, un `.cif` leído con `read_structure`), el modelo genera candidatos de secuencia compatibles con esa geometría; el entrenamiento con ruido de 0,02 Å lo hace adecuado para esqueletos reales ligeramente imprecisos.
- Diseño de proteínas solubles: al ser la variante "soluble", se emplea cuando el objetivo es obtener secuencias con mayor probabilidad de expresarse de forma soluble, por ejemplo en bibliotecas de diseño de enzimas o dominios de unión.
- Puntuación y filtrado de bibliotecas de secuencias: el pipeline `score` con `num_decoding_orders` y `seed` permite asignar log-verosimilitudes a candidatos generados por otros métodos y priorizar los más compatibles con el esqueleto.
- Generación con restricciones de diseño: uso de posiciones fijas, identidades ligadas y restricciones por posición para conservar motivos funcionales (sitios activos, residuos de unión) mientras se rediseña el resto de la secuencia.
- Integración en pipelines de diseño de proteínas de novo: al ser un checkpoint de 1,67 M de parámetros, puede ejecutarse en lotes grandes dentro de flujos que combinan generación de esqueletos (por ejemplo, difusión estructural) y evaluación posterior.
- Evaluación comparativa de variantes: la familia OFoldX incluye versiones con distintos niveles de ruido (0,02, 0,10, 0,20, 0,30 Å) y modelos CA-only, lo que permite comparar robustez y calidad de diseño bajo distintas condiciones de ruido estructural.
- Docencia e investigación reproducible: su tamaño reducido y su dependencia única de `ofoldx` permiten reproducir experimentos de diseño inverso en equipos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo aporta estimaciones de coste computacional para la arquitectura estándar: 0,168 GFLOPs y 0,084 GMACs en una pasada forward sobre la entrada sintética pequeña usada en el ejemplo de la API (medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`). Para la variante soluble estos valores figuran como no disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa; con 1,67 M de parámetros los pesos ocupan unos pocos MB (aproximadamente 6,7 MB en FP32). El consumo real vendrá dominado por el grafo de residuos y los tensores intermedios, no por los pesos.
- GPU recomendadas: cualquier GPU, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna; también es viable en CPU.
- Opciones de despliegue: la vía documentada es la librería `ofoldx` (`pip install ofoldx`), con los pipelines `design` y `score`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El coste por forward es de 0,168 GFLOPs y 0,084 GMACs según la medición de la model card para la arquitectura estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Esqueleto | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/solublempnn-noise002 | 1,674 M | N, CA, C, O | 0,02 Å | AGPL-3.0 | Hugging Face (29 descargas) |
| oteam/solublempnn | 1,674 M | N, CA, C, O | Sin ruido | AGPL-3.0 | Hugging Face |
| oteam/proteinmpnn-noise002 | 1,674 M | N, CA, C, O | 0,02 Å | AGPL-3.0 | Hugging Face |
| oteam/proteinmpnn-ca-only-noise002 | 1,642 M | CA | 0,02 Å | AGPL-3.0 | Hugging Face |
| dauparas/ProteinMPNN (oficial) | No disponible en la información | N, CA, C, O | No disponible | No disponible en la información | Repositorio GitHub oficial |

La comparativa se limita a la propia familia OFoldX, ya que la información proporcionada no incluye datos de rendimiento de modelos alternativos de diseño inverso (por ejemplo, LigandMPNN o ESM-IF) que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que el equipo original de ProteinMPNN no la ha escrito ni validado; la mantiene OFoldX.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos o servicios en red puede obligar a liberar el código fuente derivado. Conviene revisar el cumplimiento antes de integrarlo en producción.
- Dependencia de la librería `ofoldx`: el uso requiere instalar esa librería; no se documentan formatos alternativos de carga (GGUF, ONNX u otros).
- Sesgos y calidad: no se documentan análisis de sesgo ni evaluaciones de calidad de secuencias generadas (por ejemplo, tasas de éxito experimental) en la información disponible.
- Ámbito restringido: solo funciona sobre esqueletos proteicos con los átomos N, CA, C y O; no es aplicable a ácidos nucleicos, ligandos ni otras modalidades.
- Robustez limitada al ruido de entrenamiento: el modelo está ajustado a un ruido de 0,02 Å; esqueletos con desviaciones mayores podrían degradar la calidad de las secuencias, y para esos casos la familia ofrece variantes con 0,10, 0,20 y 0,30 Å.
- Ausencia de benchmarks públicos: no hay métricas publicadas de perplejidad, recuperación de secuencia nativa ni tasas de éxito experimental para este checkpoint concreto.
- Repositorio de tamaño 0.0 GB en los metadatos del Hub, lo que puede indicar que los pesos no se reflejan correctamente en el tamaño reportado; conviene verificar la descarga antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/solublempnn-noise002
- Paper original (Science): https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Código de la implementación OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Librería y documentación de OFoldX: https://ofoldx.valtech.ai/
- Variante sin ruido: https://huggingface.co/oteam/solublempnn
- Variante estándar con ruido 0,02 Å: https://huggingface.co/oteam/proteinmpnn-noise002
- Variante CA-only con ruido 0,02 Å: https://huggingface.co/oteam/proteinmpnn-ca-only-noise002
