# oteam/ligandmpnn-packer-noise002

## Resumen

`oteam/ligandmpnn-packer-noise002` es un modelo de empaquetamiento de cadenas laterales de proteinas (side-chain packing) publicado en Hugging Face por el equipo OFoldX (OTeam-AI4S). No es un modelo de lenguaje: es una red neuronal de paso de mensajes (message passing) que, dada una estructura proteica con backbone fijo, una secuencia y un contexto atomico local opcional (ligandos, iones, acidos nucleicos), predice las conformaciones de las cadenas laterales mediante una mezcla de von Mises de tres componentes sobre cada angulo chi, seguida de refinamiento iterativo de coordenadas.

Se trata de una implementacion no oficial del side-chain packer publicado junto al articulo LigandMPNN (Dauparas et al., Nature Methods, 2025), cuyo repositorio oficial es `dauparas/LigandMPNN`. La model card advierte explicitamente de que el equipo original no escribio esta ficha, sino el equipo OFoldX. El modelo es muy pequeno (3,59 millones de parametros) y esta orientado a investigacion en diseno computacional de proteinas y complejos proteina-ligando.

Su relevancia radica en que reproduce el enfoque de contexto atomico de LigandMPNN dentro del ecosistema OFoldX, permitiendo empaquetar cadenas laterales condicionadas por ligandos y atomos no proteicos, una capacidad ausente en packers clasicos como Rosetta o ProteinMPNN estandar. El checkpoint concreto `noise002` no aporta informacion adicional sobre su configuracion de entrenamiento en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message passing) para prediccion de torsiones de cadenas laterales, con refinamiento iterativo de coordenadas |
| Parametros totales | 3.591.140 (3,591 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; depende del grafo de vecinos y atomos de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de biologia estructural, sin capacidades linguisticas) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors |

Dimensiones internas declaradas en la model card:

| Hidden size | Encoder blocks | Atom-context blocks | Context blocks | Decoder blocks | Neighbors | Context atoms | Mixture components | Parametros (M) |
|---|---|---|---|---|---|---|---|---|
| 128 | 3 | 2 | 2 | 3 | 32 | 16 | 3 | 3,591 |

## Arquitectura y entrenamiento

El modelo es un predictor de torsion de cadenas laterales basado en paso de mensajes. Toma como entrada un grafo proteico con 32 vecinos por residuo, un backbone fijo, la secuencia y hasta 16 atomos de contexto no proteico por residuo. La red se organiza en tres bloques de encoder, dos bloques de contexto atomico, dos bloques de contexto adicionales y tres bloques de decoder, todos con dimension oculta de 128. La salida es una mezcla de tres componentes de von Mises por cada angulo chi de la cadena lateral, lo que permite modelar distribuciones multimodales de rotameros en lugar de predecir un unico valor puntual. Sobre esa prediccion se aplica un refinamiento iterativo de coordenadas manteniendo fijos el backbone y la secuencia, reconstruyendo unicamente las cadenas laterales seleccionadas.

El entrenamiento se realizo sobre estructuras proteicas con conformaciones de cadenas laterales observadas y, de forma opcional, contexto local de atomos no proteicos (ligandos, iones, acidos nucleicos). La model card no detalla el numero de tokens, el volumen del dataset, la composicion exacta ni si se emplearon tecnicas de RLHF o DPO, que en este dominio no aplican. Tampoco se especifica el significado del sufijo `noise002` ni la diferencia respecto a otros checkpoints del mismo proyecto. La innovacion tecnica destacable es la representacion de contexto atomico local heredada de LigandMPNN, que permite condicionar el empaquetado por atomos ajenos a la cadena proteica.

## Capacidades

- Prediccion de conformaciones de cadenas laterales (rotameros) sobre un backbone proteico fijo.
- Empaquetamiento condicionado por secuencia: dada una secuencia disenada, reconstruye las cadenas laterales correspondientes.
- Condicionamiento por contexto atomico local opcional: ligandos, iones y otros atomos no proteicos hasta 16 atomos de contexto por residuo.
- Modelado probabilistico de angulos chi mediante mezcla de tres componentes de von Mises, con metricas de log-densidad por angulo chi.
- Refinamiento iterativo de coordenadas tras la prediccion inicial de torsiones.
- Capacidad de empaquetar selectivamente un subconjunto de cadenas laterales manteniendo el resto fijo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Diseno de proteinas con LigandMPNN: tras generar una secuencia candidata con el modelo de diseno, se pasa la secuencia final (`target`) al packer para obtener una estructura completa con cadenas laterales coherentes, necesaria antes de validar con herramientas de prediccion de estructura.
- Modelado de sitios de union a ligandos: el contexto atomico permite empaquetar residuos alrededor de un ligando o ion metalico, util para estudiar compatibilidad esterica y redes de contacto en complejos proteina-ligando.
- Refinamiento de estructuras experimentales: a partir de un backbone de cristalografia o crio-EM con cadenas laterales mal resueltas, el modelo reconstruye rotameros plausibles y devuelve log-densidades utiles para priorizar conformaciones.
- Evaluacion de disenos computacionales: las metricas de log-densidad por angulo chi sirven como criterio cuantitativo para comparar secuencias candidatas y descartar disenos con rotameros improbables.
- Diseno de enzimas y sitios activos: al condicionar por atomos de cofactor o sustrato, el packer ayuda a comprobar si los residuos propuestos pueden adoptar conformaciones compatibles con la catalisis.
- Integracion en pipelines de diseno de proteinas dentro de OFoldX: el modelo se invoca mediante `ofoldx.pipeline("pack", model="oteam/mpnn-packer")`, lo que facilita encadenarlo con otros modulos del ecosistema en flujos automatizados de diseno y filtrado.
- Analisis de interacciones proteina-acido nucleico: el contexto atomico admite atomos de acidos nucleicos, permitiendo empaquetar residuos en interfaces proteina-ADN o proteina-ARN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas, metricas de rotamero recuperado, RMSD ni evaluaciones frente a ProteinMPNN, LigandMPNN oficial u otros packers.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 3,59 millones de parametros (unos 14 MB en fp32 y unos 7 MB en fp16). El consumo real vendra dominado por las estructuras de entrada y las bibliotecas de geometria, no por los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, asi como en A100 o H100 si se procesan lotes grandes de estructuras.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, e incluso es viable en CPU para estructuras pequenas.
- Opciones de despliegue: la via oficial es la libreria `ofoldx` (`pip install ofoldx`), que expone el pipeline `pack`. No se documentan exportaciones a GGUF, llama.cpp, Ollama, vLLM ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/ligandmpnn-packer-noise002 | 3,59 M | Backbone, secuencia y hasta 16 atomos de contexto no proteico por residuo | AGPL-3.0-or-later | Hugging Face, via OFoldX |
| LigandMPNN (oficial, dauparas/LigandMPNN) | No disponible en la informacion | Contexto atomico de ligandos, iones y acidos nucleicos | No disponible en la informacion | GitHub oficial |
| ProteinMPNN | No disponible en la informacion | Backbone y secuencia, sin contexto atomico no proteico | No disponible en la informacion | GitHub |
| Rosetta side-chain packing | No aplica (metodo fisico) | Backbone y secuencia, con opciones limitadas de ligandos | Licencia propia de Rosetta | Distribucion academica/comercial |

La comparativa se limita a categorias conocidas del dominio; no se dispone de datos de parametros, contexto ni rendimiento de las alternativas en la informacion proporcionada, por lo que no se pueden establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo de LigandMPNN no escribio esta ficha ni respalda este checkpoint; el repositorio oficial es `dauparas/LigandMPNN`.
- Licencia AGPL-3.0-or-later: es una licencia copyleft fuerte que impone obligaciones de distribucion del codigo fuente, incluso para uso en red. Para uso comercial en productos propietarios conviene revisar la License FAQ del proyecto o contactar con los autores.
- Backbone y secuencia fijos: el modelo no rediseña la columna vertebral ni la secuencia, solo las cadenas laterales; no sustituye a un modelo de diseno de secuencia.
- Dependencia de la libreria `ofoldx`: los pesos no son directamente utilizables sin esa libreria, lo que limita la portabilidad frente a implementaciones en PyTorch puro.
- Riesgo de rotameros improbables: como cualquier predictor probabilistico, puede asignar densidad a conformaciones no observadas experimentalmente; las metricas de log-densidad deben interpretarse con cautela.
- Sin informacion sobre sesgos del dataset de entrenamiento: no se documenta la composicion del conjunto de entrenamiento ni su cobertura taxonomica, por lo que el rendimiento en familias proteicas poco representadas es incierto.
- Checkpoint `noise002` sin documentacion especifica: se desconoce en que difiere de otros checkpoints del proyecto y si incorpora ruido durante el entrenamiento o la inferencia.
- Sin benchmarks publicados: no hay evidencia cuantitativa en la informacion disponible sobre su precision frente a LigandMPNN oficial o ProteinMPNN.
- Uso previsto en investigacion: el pipeline es `other` y el modelo esta orientado a biologia estructural; no debe emplearse en aplicaciones clinicas o de produccion sin validacion experimental.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/ligandmpnn-packer-noise002
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/mpnn_packer
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Web de OFoldX: https://ofoldx.valtech.ai/
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Articulo LigandMPNN (Nature Methods, 2025): https://doi.org/10.1038/s41592-025-02626-1
- Repositorio oficial de LigandMPNN: https://github.com/dauparas/LigandMPNN
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
