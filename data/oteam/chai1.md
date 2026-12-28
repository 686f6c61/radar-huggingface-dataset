# oteam/chai1

## Resumen

Chai-1 es un modelo de prediccion de estructura biomolecular a nivel de todos los atomos, desarrollado originalmente por Chai Discovery y distribuido en este repositorio como una implementacion no oficial a cargo del equipo OFoldX bajo el identificador `oteam/chai1`. Predice coordenadas atomicas de proteinas, acidos nucleicos (ADN y ARN), moleculas pequenas, iones y modificaciones covalentes a partir de sus secuencias e identidades quimicas.

El modelo sigue la arquitectura y la estrategia de entrenamiento de AlphaFold 3: un tronco Pairformer con reciclado de MSA y pares, acondicionado con plantillas y con un codificador de lenguaje de proteinas ESM-2 de 3B parametros, seguido de un modulo de difusion atomica y una cabeza de confianza. Los pesos completos declarados en los metadatos del Hub suman 3.155.513.312 parametros, si bien la tabla de especificacion de la model card desglosa 322,971 millones de parametros para el modelo sin el codificador ESM-2 incluido.

Su relevancia actual radica en que ofrece una alternativa reproducible y con pesos publicos para prediccion de complejos biomoleculares en un unico modelo, con soporte para restricciones de bolsillo, contactos y distancias de acoplamiento. El repositorio ocupa 7,0 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de estructura biomolecular todo-atomo basado en Pairformer, con difusion de coordenadas y cabezas de confianza |
| Parametros totales | 3.155.513.312 (metadatos del Hub, incluye el codificador ESM-2); 322,971 M en el desglose de la model card |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; token crop de 768 y profundidad de MSA de 16.384 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de dominio cientifico, no textual) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La arquitectura consta de una proyeccion de caracteristicas y un codificador local de atomos que construyen representaciones de tokens y atomos; un tronco Pairformer con reciclado de MSA (4 etapas) y 48 bloques, 2 bloques de plantilla y 16384 de profundidad de MSA refina dichas representaciones con acondicionamiento de plantillas y ESM-2; un modulo de difusion con 16 bloques muestrea coordenadas atomicas; y una cabeza de confianza con 4 bloques predice pLDDT, PAE, PDE y bins de distancias atomicas. Los FLOPs y MACs declarados para una pasada hacia delante con la entrada sintetica pequena del ejemplo de la API son de 1,439 G y 0,716 G respectivamente.

El entrenamiento sigue la estrategia de AlphaFold 3 con objetivos de difusion, distograma y confianza. Se emplearon estructuras del PDB con fecha de corte del 12 de enero de 2021 y estructuras de AlphaFoldDB; las plantillas se generaron desde PDB70 con el mismo corte y los MSA se tomaron de OpenProteinSet o se generaron con jackhmmer sobre UniRef90, UniProt, MGnify y BFD reducido. Incorpora una pista de embeddings de un modelo de lenguaje de proteinas ESM-2 de 3B parametros y caracteristicas de restriccion para bolsillos, contactos y distancias de acoplamiento. El modelo se entreno como un unico modelo en 128 GPU NVIDIA A100, con tamano de lote de 128 y una duracion de 30 dias. En inferencia usa 3 reciclados y 5 muestras de difusion por ejecucion.

## Capacidades

- Prediccion de estructura todo-atomo de proteinas, ADN, ARN, moleculas pequenas, iones y modificaciones covalentes.
- Prediccion de complejos biomoleculares multimoleculares en un unico modelo.
- Acondicionamiento con alineamientos multiple secuencia (MSA) y plantillas alineadas.
- Restricciones de usuario para bolsillos, contactos y distancias de acoplamiento.
- Salida de metricas de confianza: pLDDT medio, pTM, pLDDT por atomo, PAE, PDE y distograma.
- Muestreo multiple de estructuras por ejecucion (5 muestras de difusion por defecto) con semilla configurable.
- Generacion de texto, razonamiento conversacional, codigo o vision: no disponibles; es un modelo de prediccion estructural.

## Casos de uso

- Prediccion de estructura de proteinas individuales: a partir de una secuencia y un MSA se obtiene un modelo todo-atomo con valores de pLDDT y PAE para evaluar la fiabilidad local antes de disenar experimentos.
- Modelado de complejos proteina-proteina: el modelo procesa multiples cadenas en una misma entrada y puede usar restricciones de contacto o distancias de acoplamiento para guiar el ensamblado de interfaces.
- Prediccion de interacciones proteina-ligando: la inclusion de moleculas pequenas e iones en la entrada permite modelar sitios de union y bolsillos, con restricciones de bolsillo para enfocar la prediccion.
- Modelado de acidos nucleicos y complejos proteina-ADN o proteina-ARN: al aceptar ADN y ARN junto con proteinas, es adecuado para estudiar factores de transcripcion o ribonucleoproteinas.
- Analisis de modificaciones covalentes: la entrada admite modificaciones covalentas, util para estudiar variantes postraduccionales con efecto estructural.
- Priorizacion en descubrimiento de farmacos: la generacion de 5 muestras de difusion con metricas de confianza (PAE, PDE, distograma) permite clasificar poses candidatas antes de validacion experimental.
- Generacion de conjuntos de estructuras para entrenamiento o benchmarking interno: el muestreo con semilla configurable facilita reproducir y comparar predicciones sistematicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas de metricas (RMSD, DockQ, lDDT-Calpha u otras) frente a AlphaFold 3, Boltz u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el repositorio ocupa 7,0 GB y los pesos completos declarados son 3.155.513.312 parametros, lo que situa el peso en precision de 16 bits en torno a 6,3 GB solo de pesos, sin contar activaciones del tronco Pairformer ni del MSA de profundidad 16.384.
- GPU recomendadas: el entrenamiento se realizo en 128 GPU NVIDIA A100; para inferencia no se especifican modelos concretos en la informacion disponible. A100 y H100 son las plataformas razonables dado el uso de difusion y el acondicionamiento con ESM-2.
- Comportamiento en GPU de consumo: no disponible. El tamano de pesos y la profundidad de MSA hacen poco probable su ejecucion comoda en GPU de consumo sin cuantizacion o recorte, pero no hay datos publicados al respecto.
- Opciones de despliegue: la unica via documentada es la libreria Python `ofoldx` (`pip install ofoldx`) con `ofoldx.pipeline("fold", model="oteam/chai1")`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El ejemplo de la model card mide FLOPs y MACs sobre una entrada sintetica pequena, no tiempos de pared reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / profundidad MSA | Tipo de prediccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/chai1 (esta ficha) | 3.155.513.312 (Hub); 322,971 M sin ESM-2 segun model card | MSA de 16.384; token crop 768 | Todo-atomo, biomolecular complejo | AGPL-3.0-or-later | Hugging Face (OfoldX) |
| Chai-1 oficial (chaidiscovery/chai-lab) | No disponible en la informacion | No disponible | Todo-atomo, biomolecular complejo | No disponible en la informacion | Repositorio GitHub oficial |
| AlphaFold 3 | No disponible en la informacion | No disponible | Todo-atomo, biomolecular complejo | No disponible en la informacion | No disponible en la informacion |

La informacion proporcionada no incluye datos cuantitativos de los modelos comparables, por lo que la comparativa se limita a parametros, disponibilidad y licencia.

## Limitaciones y advertencias

- Implementacion no oficial: el repositorio es una implementacion no oficial de Chai-1 realizada por el equipo OFoldX, no escrita por Chai Discovery; el comportamiento puede diferir del modelo oficial.
- Licencia AGPL-3.0-or-later: el uso comercial y la distribucion de obras derivadas estan sujetos a obligaciones de copyleft y a la publicacion del codigo fuente; revisar la FAQ de licencia del proyecto antes de integrarlo en productos.
- Riesgo de alucinacion estructural: como todo modelo de difusion para estructuras, puede generar conformaciones plausibles pero incorrectas; es necesario contrastar pLDDT, PAE y PDE antes de usar las predicciones.
- Dependencia de MSA y plantillas: la calidad de la prediccion depende de alineamientos y plantillas; sin MSA de calidad o con proteinas huerfanas el rendimiento puede degradarse.
- Restricciones de datos de entrenamiento: corte del PDB en enero de 2021; estructuras publicadas despues de esa fecha pueden sufrir sesgo de distribucion.
- Idiomas: no aplica ni se documenta soporte multilingue; no es un modelo de texto.
- Despliegue: solo se documenta la libreria `ofoldx`; no hay instrucciones para otros motores de inferencia ni datos de latencia o VRAM.
- Adopcion limitada: el repositorio presenta 0 descargas y 0 valoraciones en el momento de la consulta, sin senales de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/chai1
- Paper Chai-1: https://www.biorxiv.org/content/10.1101/2024.10.10.615955
- Repositorio oficial Chai-1: https://github.com/chaidiscovery/chai-lab
- Codigo OFoldX para Chai-1: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/chai1
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Web OFoldX: https://ofoldx.valtech.ai/
- Incidencias OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
