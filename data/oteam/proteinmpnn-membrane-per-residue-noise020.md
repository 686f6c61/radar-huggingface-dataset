# oteam/proteinmpnn-membrane-per-residue-noise020

## Resumen

MembraneMPNN es un modelo de diseño inverso de plegamiento proteico (inverse folding) especializado en proteinas de membrana, distribuido por el equipo OFoldX bajo el identificador `oteam/proteinmpnn-membrane-per-residue-noise020`. Se trata de una implementacion no oficial de los modelos ProteinMPNN condicionados por membrana publicados junto con LigandMPNN por Justas Dauparas y colaboradores del laboratorio de David Baker. El modelo resuelve el problema de disenar secuencias de aminoacidos compatibles con una estructura tridimensional de esqueleto fija, incorporando etiquetas de entorno membranoso por residuo como condicionamiento adicional.

La arquitectura sigue el esquema de ProteinMPNN: un encoder que representa la geometria del esqueleto (atomos N, CA, C y O) como un grafo espacial de residuos y un decoder autoregresivo basado en message passing que predice las identidades de aminoacidos. En esta variante concreta, cada residuo recibe una etiqueta de membrana (0 para expuesto u otro, 1 para interfaz membranosa y 2 para enterrado en membrana), lo que permite al modelo distinguir regiones solubles de regiones transmembrana durante el diseno.

Con 1,69 millones de parametros, hidden size de 128, tres bloques de encoder y tres de decoder, y 48 vecinos por nodo, es un modelo muy compacto disenado para integrarse en pipelines de diseno de proteinas. Su relevancia actual radica en que el diseno de proteinas de membrana es un problema notoriamente dificil por la anisotropia del entorno lipidico, y este tipo de condicionamiento por residuo mejora la fidelidad de las secuencias generadas en regiones transmembrana frente a modelos solubles genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ProteinMPNN (encoder-decoder con message passing sobre grafo espacial de residuos) |
| Parametros totales | 1.690.744 (1,691 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de residuos del esqueleto de entrada y del grafo de 48 vecinos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Atomos de esqueleto | N, CA, C, O |
| Hidden size | 128 |
| Bloques de encoder | 3 |
| Bloques de decoder | 3 |
| Vecinos por nodo | 48 |
| Etiquetas de membrana | 0 (expuesto/otro), 1 (interfaz membranosa), 2 (enterrado en membrana) |
| Libreria | ofoldx |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura ProteinMPNN adaptada al condicionamiento por membrana. El encoder construye un grafo espacial de residuos a partir de las coordenadas de los atomos de esqueleto N, CA, C y O, con 48 vecinos por nodo y un hidden size de 128. Tres bloques de encoder procesan el grafo mediante message passing, y tres bloques de decoder generan la secuencia de forma autoregresiva, prediciendo la identidad de cada aminoacido condicionada por la geometria del esqueleto y por las etiquetas de membrana.

El condicionamiento por membrana se introduce como etiqueta por residuo: 0 para entornos expuestos u otros, 1 para interfaz membranosa y 2 para entornos enterrados en la membrana. Esta variante se distingue de la version global (`oteam/membranempnn-global`), donde una unica etiqueta escalar (0 soluble, 1 transmembrana) se aplica a todos los residuos. El entrenamiento se basa en recuperacion de secuencia condicionada por etiquetas de membrana, usando estructuras proteicas anotadas con entornos membranosos. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

Una innovacion destacable es el soporte de restricciones durante la generacion: posiciones fijas, identidades ligadas, restricciones de aminoacidos especificas por posicion y sesgos de logits, lo que permite control fino del diseno. Ademas, el modelo puede combinarse con un MPNN Packer independiente para generar coordenadas de cadenas laterales tras el diseno de secuencia.

## Capacidades

- Diseno inverso de plegamiento proteico: predice secuencias de aminoacidos compatibles con un esqueleto tridimensional fijo.
- Condicionamiento por membrana por residuo: distingue entornos expuestos, de interfaz y enterrados en membrana, lo que mejora el diseno de proteinas transmembrana.
- Puntuacion de secuencias: calcula la log-verosimilitud negativa (NLL) en nats por residuo para secuencias dadas sobre un esqueleto, con soporte para multiples ordenes de decodificacion.
- Generacion con restricciones: permite fijar posiciones, ligar identidades, imponer aminoacidos concretos por posicion y aplicar sesgos de logits.
- Diseno y empaquetado: integracion con un MPNN Packer para generar cadenas laterales tras el diseno.
- Soporte de etiquetas globales o por residuo segun la variante del checkpoint.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales; es un modelo biologico especializado.

## Casos de uso

- Diseno de proteinas transmembrana: el modelo permite disenar secuencias para esqueletos de proteinas de membrana asignando etiquetas por residuo (0, 1, 2) que reflejan el entorno lipidico, lo que es adecuado para receptores, canales y transportadores donde las regiones enterradas requieren aminoacidos hidrofobicos.
- Rediseno de superficies solubles en proteinas de membrana: usando etiquetas 0 en regiones expuestas y 2 en regiones enterradas, se pueden optimizar dominios extracelulares sin alterar el nucleo transmembrana, util en ingenieria de antigenos o de sitios de union.
- Puntuacion de variantes de secuencia: el pipeline de scoring calcula la NLL por residuo para secuencias candidatas sobre un esqueleto, lo que permite priorizar variantes en campanas de evolucion dirigida o cribado computacional.
- Diseno con restricciones funcionales: fijando posiciones cataliticas o sitios de union mediante restricciones de aminoacidos y sesgos de logits, se pueden generar bibliotecas de secuencias que preserven motivos funcionales conocidos.
- Diseno y empaquetado de cadenas laterales: combinando el modelo con un MPNN Packer se obtienen estructuras completas con cadenas laterales, utiles para modelado molecular y preparacion de estructuras para docking.
- Generacion de bibliotecas para cribado experimental: el modelo puede generar multiples candidatos por esqueleto con semillas y ordenes de decodificacion distintos, produciendo bibliotecas diversas para sintesis y ensayo en laboratorio.
- Integracion en pipelines de diseno de farmacos: al ser compacto (1,69 M de parametros) y ejecutarse sobre la libreria ofoldx, puede incorporarse en flujos automatizados de diseno de proteinas terapeuticas o de membranas para nanodiscos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos (1,69 M de parametros en safetensors); el consumo real depende del tamano del grafo de residuos y del numero de vecinos (48 por nodo), que escala con la longitud de la proteina.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en CPU para proteinas de tamano moderado.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: la libreria `ofoldx` (pip install ofoldx) es el unico camino documentado; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo biologico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del numero de residuos y del numero de ordenes de decodificacion configurados.

## Comparativa con modelos similares

| Modelo | Parametros | Condicionamiento | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MembraneMPNN per-residue (este) | 1,691 M | Etiquetas por residuo (0, 1, 2) | Depende del esqueleto | AGPL-3.0 | Hugging Face (oteam) |
| MembraneMPNN global | 1,691 M | Etiqueta global (0 soluble, 1 transmembrana) | Depende del esqueleto | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN original | ~1,7 M | Sin condicionamiento de membrana | Depende del esqueleto | MIT (repo original) | GitHub dauparas/ProteinMPNN |
| LigandMPNN | no disponible | Contexto atomico (ligandos, iones) | Depende del esqueleto | no disponible | GitHub dauparas/LigandMPNN |

La comparativa se limita a variantes del mismo linaje ProteinMPNN, ya que no se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas. La diferencia principal frente a ProteinMPNN original es el condicionamiento por membrana, y frente a LigandMPNN es la especializacion en entornos membranosos en lugar de contexto atomico general.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo que publico MembraneMPNN no escribio esta model card, sino el equipo OFoldX; los pesos pueden diferir de los oficiales.
- Licencia AGPL-3.0: el uso comercial requiere cumplir las obligaciones de copyleft de la AGPL, lo que puede ser restrictivo para productos propietarios.
- Dependencia de la libreria ofoldx: el modelo no es utilizable con frameworks estandar como transformers, vLLM o llama.cpp; requiere la libreria ofoldx y su pipeline especifico.
- Riesgo de sesgo en los datos de entrenamiento: la model card no detalla la composicion del dataset ni la distribucion de proteinas de membrana, por lo que pueden existir sesgos hacia ciertos tipos de plegamiento o familias proteicas.
- Alucinacion en sentido biologico: como modelo generativo, puede producir secuencias que recuperan la geometria del esqueleto pero no son funcionalmente viables; se recomienda validacion experimental o con predictores de estructura independientes.
- Limitaciones de contexto: el modelo opera sobre grafos de residuos con 48 vecinos; proteinas muy grandes o con geometrias atipicas pueden degradar el rendimiento.
- Idiomas: no aplica, pero no dispone de capacidades linguisticas ni multimodales.
- Datos de entrenamiento incompletos: no se especifican el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO, lo que limita la evaluacion de su robustez.
- Sin benchmarks publicados: no hay resultados numericos que permitan comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/proteinmpnn-membrane-per-residue-noise020
- Variante global: https://huggingface.co/oteam/membranempnn-global
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/membranempnn
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper base ProteinMPNN: https://doi.org/10.1126/science.add2187
- Paper LigandMPNN: https://doi.org/10.1038/s41592-025-02626-1
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Guia de pipelines de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
