# oteam/ligandmpnn-noise030

## Resumen

LigandMPNN es un modelo de diseño inverso de proteínas (inverse folding) que genera secuencias de aminoácidos condicionadas por una estructura tridimensional fija de la cadena principal y por el contexto atómico no proteico presente en el entorno. A diferencia de ProteinMPNN, que solo considera átomos de proteína, LigandMPNN incorpora explícitamente ligandos, ácidos nucleicos, iones metálicos y otros átomos no proteicos, lo que permite diseñar secuencias adaptadas a interfaces de unión y sitios activos.

Esta ficha corresponde a la implementación no oficial publicada por el equipo OFoldX en el Hub, con el checkpoint entrenado con ruido de coordenadas de 0,30 Å. El modelo original fue desarrollado por Justas Dauparas, Gyu Rie Lee, Robert Pecoraro, Linna An, Ivan Anishchenko, Cameron Glasscock y David Baker, y se describe en el artículo publicado en *Nature Methods* (2025). La arquitectura es una red neuronal de paso de mensajes autorregresiva con 2,632 millones de parámetros, tamaño reducido que permite inferencia en CPU y GPU de consumo.

Su relevancia actual radica en que cubre una carencia de los modelos de diseño proteico clásicos: el diseño condicionado por contexto químico local. Esto lo hace útil en ingeniería de enzimas, diseño de biosensores y optimización de sitios de unión, tareas donde la secuencia debe ser compatible con un ligando o cofactor concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing neural network) autorregresiva para diseño de secuencias, con bloques de encoder, atom-context, context y decoder |
| Parametros totales | 2.632.000 (2,632 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre grafos de residuos y átomos vecinos, con 32 vecinos y 25 átomos de contexto por residuo) |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de proteínas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LigandMPNN es una red de paso de mensajes autorregresiva que predice la identidad de cada residuo de forma secuencial, condicionada por la geometría de la cadena principal y por hasta 25 átomos de contexto no proteico por residuo, seleccionados entre los 32 vecinos más cercanos. La configuración por defecto tiene un tamaño oculto de 128, 3 bloques de encoder, 2 bloques de atom-context, 2 bloques de context y 3 bloques de decoder. El coste computacional medido en la API del modelo es de 0,117 GFLOPs y 0,058 GMACs por pasada hacia delante sobre la entrada sintética pequeña de ejemplo.

El entrenamiento se realizó sobre ensamblados proteicos del PDB con fecha de corte del 16 de diciembre de 2022, resueltos por cristalografía de rayos X o crio-EM con resolución mejor que 3,5 Å y menos de 6.000 residuos. Se eliminaron las aguas y los iones Na, Cl, K y Br. Las secuencias se agruparon con MMseqs2 a un 30 % de identidad, y se reservaron conjuntos de test no solapados de 317 contextos de moléculas pequeñas, 74 de nucleótidos y 83 de metales. Los splits de entrenamiento y validación contienen 149.488 y 7.530 identificadores PDB respectivamente.

El objetivo de entrenamiento es entropía cruzada categórica, siguiendo el esquema de ProteinMPNN. Durante el entrenamiento se añadió ruido gaussiano a las coordenadas de los átomos de la cadena principal y del contexto no proteico; el checkpoint publicado con ruido de 0,30 Å es el más agresivo de la familia (existen variantes con 0,05, 0,10 y 0,20 Å). Además, entre el 2 % y el 4 % de los residuos se seleccionaron aleatoriamente y se aportaron sus átomos de cadena lateral como contexto adicional. La optimización usó Adam (β1 = 0,9, β2 = 0,98, ε = 1e-9), lotes de 6.000 tokens y precisión mixta automática.

## Capacidades

- Diseño inverso de secuencias proteicas condicionado por estructura de cadena principal fija.
- Condicionamiento por contexto atómico no proteico: ligandos, ácidos nucleicos, iones metálicos y otros átomos.
- Puntuación (scoring) de secuencias existentes mediante log-verosimilitud negativa (NLL) global y por residuo, en nats por residuo.
- Decodificación autorregresiva con orden configurable (`num_decoding_orders`) y semilla para reproducibilidad.
- Generación de múltiples candidatos de secuencia por estructura, con puntuaciones asociadas.
- Integración con el pipeline de diseño y empaquetado de cadenas laterales (`LigandMpnnDesignAndPackPipeline`) junto con un MPNN Packer independiente.
- No dispone de tool calling, modo de razonamiento, visión ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Diseño de enzimas con cofactor o metal: dado un sitio activo con un ion metálico o un cofactor fijado en la estructura, el modelo genera secuencias compatibles con la geometría de coordinación y el entorno químico cercano, algo que ProteinMPNN no puede hacer al no considerar átomos no proteicos.
- Optimización de sitios de unión a fármacos: a partir de un complejo proteína-ligando en formato CIF, se rediseñan los residuos de la interfaz para mejorar la complementariedad estérica y electrostática con el ligando.
- Ingeniería de biosensores: rediseño de bolsillos de unión para adaptar la especificidad hacia una molécula pequeña diana, manteniendo el resto del plegamiento.
- Diseño de proteínas de unión a ácidos nucleicos: el modelo acepta nucleótidos como contexto, lo que permite rediseñar dominios de unión a ADN o ARN con la geometría del ácido nucleico fijada.
- Puntuación y filtrado de bibliotecas de diseño: el pipeline de scoring devuelve la NLL por residuo, útil para priorizar candidatos generados por otros métodos antes de su validación experimental.
- Rediseño de interfaces en complejos multiproteicos con ligandos: combinando el contexto no proteico con la cadena principal de varias cadenas, se pueden generar secuencias para interfaces que incluyan moléculas pequeñas o iones.
- Flujos de diseño y empaquetado completos: encadenando el diseño de secuencia con el MPNN Packer se obtienen coordenadas de cadenas laterales para estructuras diseñadas, listas para evaluación con AlphaFold o para síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas de recuperación de secuencia, NLL ni tasas de éxito experimental para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 2,632 millones de parámetros (aproximadamente 10,5 MB en fp32). El cuello de botella real es la memoria para el grafo de la estructura de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño como para que la GPU no sea limitante.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, y también es viable en CPU para estructuras de tamaño moderado.
- Opciones de despliegue: la librería `ofoldx` (`pip install ofoldx`) con los pipelines `design` y `score`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La model card solo reporta 0,117 GFLOPs y 0,058 GMACs por pasada hacia delante sobre la entrada sintética pequeña de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto atomico no proteico | Licencia | Disponibilidad |
|---|---|---|---|---|
| LigandMPNN (este checkpoint, ruido 0,30 Å) | 2,632 M | Si (hasta 25 atomos por residuo) | AGPL-3.0 | Hugging Face (implementacion no oficial OFoldX) |
| LigandMPNN (variantes 0,05 / 0,10 / 0,20 Å) | 2,632 M | Si | AGPL-3.0 | Hugging Face (mismo repositorio OFoldX) |
| ProteinMPNN | No disponible en la informacion proporcionada | No (solo atomos de proteina) | No disponible | Repositorio oficial de Dauparas |
| MPNN Packer (OFoldX) | No disponible | No aplica (empaquetado de cadenas laterales) | No disponible | Repositorio OFoldX |

La diferencia principal frente a ProteinMPNN es la incorporación explícita de átomos no proteicos como contexto, que habilita el diseño en interfaces con ligandos, nucleótidos y metales. Entre las variantes de LigandMPNN, este checkpoint se distingue por el nivel de ruido de coordenadas más alto (0,30 Å), lo que en principio lo hace más robusto a estructuras experimentales imprecisas, a costa de una menor fidelidad a la geometría exacta.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de LigandMPNN no escribió esta ficha ni publicó este checkpoint; la implementación corre a cargo de OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red, lo que puede ser restrictivo para integración en productos comerciales propietarios.
- Riesgo de alucinación en el sentido de secuencias no viables: el modelo predice secuencias probables según el entrenamiento, pero no garantiza plegamiento correcto, estabilidad ni función; requiere validación experimental o filtrado con predictores de estructura.
- Dependencia de la calidad de la estructura de entrada: el checkpoint con ruido de 0,30 Å está pensado para estructuras imprecisas, pero entradas con coordenadas muy degradadas o con átomos de contexto mal anotados pueden producir diseños de baja calidad.
- Cobertura limitada del contexto: solo se consideran hasta 25 átomos de contexto por residuo entre los 32 vecinos más cercanos; ligandos grandes o interacciones de largo alcance pueden quedar fuera del campo receptivo.
- Sesgos del conjunto de entrenamiento: entrenado con estructuras del PDB hasta diciembre de 2022 con resolución mejor que 3,5 Å y menos de 6.000 residuos, lo que infrapresenta proteínas de membrana de baja resolución, complejos muy grandes y familias poco representadas en el PDB.
- Sin datos de benchmarks publicados para este checkpoint: no hay evidencia cuantitativa en la información disponible sobre su rendimiento frente a las variantes de menor ruido.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni tool calling; la interfaz es exclusivamente estructural (archivos CIF/PDB).

## Enlaces

- Hugging Face: https://huggingface.co/oteam/ligandmpnn-noise030
- Variante ruido 0,05 Å: https://huggingface.co/oteam/ligandmpnn-noise005
- Variante ruido 0,10 Å: https://huggingface.co/oteam/ligandmpnn-noise010
- Variante ruido 0,10 Å (alias): https://huggingface.co/oteam/ligandmpnn
- Variante ruido 0,20 Å: https://huggingface.co/oteam/ligandmpnn-noise020
- Articulo: https://doi.org/10.1038/s41592-025-02626-1
- Repositorio oficial de LigandMPNN: https://github.com/dauparas/LigandMPNN
- Codigo OFoldX (modelo): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/ligandmpnn
- Guia de pipelines OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Libreria ofoldx: https://ofoldx.valtech.ai/
- PDB: https://www.rcsb.org/
