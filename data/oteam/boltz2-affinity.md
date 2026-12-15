# oteam/boltz2-affinity

## Resumen

Boltz2-affinity es un modelo de predicción de estructura biomolecular y afinidad de unión proteína-ligando, distribuido por el equipo OFoldX (oteam) como implementación no oficial de Boltz-2, desarrollado originalmente por Saro Passaro, Gabriele Corso, Jeremy Wohlwend y colaboradores del MIT y Recursion. El modelo combina un predictor de estructura all-atom basado en Pairformer con un cabezal de afinidad que puntúa complejos proteína-ligando en dos etapas: primero predice y ordena estructuras, y después remuestrea y puntúa el complejo seleccionado.

Con 515 millones de parámetros en su variante de afinidad (506,7 M en la de estructura) y un tamaño de repositorio de 4,1 GB en formato safetensors, el modelo se distribuye a través de la librería `ofoldx` bajo licencia AGPL-3.0. Su relevancia actual radica en que aborda una tarea crítica en drug discovery —estimar la afinidad de unión de candidatos a fármaco— con un enfoque de co-diseño estructura-afinidad, lo que permite filtrar compuestos antes de recurrir a métodos experimentales costosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer (attention atomica, encoders de template y MSA, tronco Pairformer con reciclaje, difusion de coordenadas EDM) con cabezales de afinidad pairwise |
| Parametros totales | 515,088 M (variante de afinidad); 506,762 M (variante de estructura) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Boltz-2 emplea una arquitectura Pairformer con 64 bloques en el tronco, 2 bloques de template (0 en la variante de afinidad), 8 bloques de confianza y, en la variante de afinidad, 8 + 4 bloques de afinidad adicionales. El tamaño de representaciones single es de 384 y el de pair de 128, con 4 pasadas de tronco para la variante de estructura y 6 para la de afinidad. La predicción de estructura all-atom se realiza mediante difusión de coordenadas EDM, y el modelo de afinidad añade cabezales pairwise en un flujo de dos etapas que primero predice y ordena estructuras y después remuestrea y puntúa el complejo seleccionado. Soporta guiado por potenciales físicos y Feynman-Kac durante el muestreo mediante `use_potentials=True`.

El entrenamiento se realizó con estructuras del PDB publicadas antes del 1 de junio de 2023 (incluyendo ensamblajes NMR), trayectorias de dinámica molecular, destilación de monómeros de AlphaFold 2 y destilación de complejos de Boltz-1. Los datos de afinidad provienen de PubChem, ChEMBL, BindingDB y fuentes de ensayos filtradas, con generación de decoys y filtrado por confianza estructural. El entrenamiento es por etapas: estructura, estimación de confianza y afinidad, con un objetivo separado para afinidad que no propaga gradientes al tronco de estructura.

## Capacidades

- Predicción de estructura all-atom de proteínas, ARN, ADN y complejos biomoleculares.
- Predicción de afinidad de unión proteína-ligando en dos etapas (predicción, ordenado, remuestreo y puntuación).
- Estimación de confianza de las estructuras predichas.
- Soporte de contactos, pockets y templates como entradas del pipeline (`Boltz2Contact`, `Boltz2Pocket`, `Boltz2Template`).
- Guiado por potenciales físicos y Feynman-Kac durante el muestreo.
- Generación de representaciones internas mediante el método `representations`.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo: es un modelo numérico específico de biología estructural.

## Casos de uso

- Cribado virtual de fármacos: el modelo puntúa la afinidad de complejos proteína-ligando en dos etapas, permitiendo priorizar compuestos de una librería antes de ensayos experimentales.
- Optimización de leads en drug discovery: al combinar predicción de estructura y afinidad, se puede evaluar cómo modificaciones químicas afectan a la unión con la diana.
- Análisis de interacciones proteína-ARN y proteína-ADN: la predicción all-atom cubre ácidos nucleicos, útil para estudiar complejos de regulación génica.
- Predicción de estructura de complejos multiproteicos: el soporte de templates y MSA permite modelar ensamblajes con información homóloga.
- Validación de resultados estructurales: los valores de confianza permiten filtrar predicciones antes de integrarlas en pipelines de análisis.
- Investigación en dinámica conformacional: el guiado por potenciales físicos y Feynman-Kac permite explorar estados alternativos durante el muestreo.
- Integración en pipelines computacionales de biología estructural mediante la librería `ofoldx` y su API de pipeline (`fold` y `score`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 4,1 GB en safetensors, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la única vía documentada es la librería `ofoldx` (instalable con `pip install ofoldx`), que expone pipelines `fold` y `score`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boltz2-affinity (este) | 515,1 M | no disponible | Estructura + afinidad | AGPL-3.0 | Hugging Face (oteam/boltz2-affinity) |
| Boltz-2 oficial (jwohlwend/boltz) | no disponible en la informacion | no disponible | Estructura + afinidad | no disponible en la informacion | GitHub oficial |
| Boltz-1 (destilacion citada) | no disponible en la informacion | no disponible | Estructura de complejos | no disponible en la informacion | no disponible en la informacion |
| AlphaFold 2 (destilacion citada) | no disponible en la informacion | no disponible | Estructura de monomeros | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- Implementación no oficial: el equipo de Boltz-2 no escribió esta model card; el mantenimiento corresponde a OFoldX (OTeam-AI4S), por lo que puede divergir del comportamiento del modelo original.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden restringir el uso comercial cerrado; conviene revisar compatibilidad antes de integrarlo en productos propietarios.
- Datos de entrenamiento con corte temporal: las estructuras del PDB son anteriores al 1 de junio de 2023, lo que puede limitar el rendimiento en dianas o complejos descubiertos con posterioridad.
- Riesgo de predicciones erróneas en complejos sin homología o con ligandos novedosos: los datos de afinidad provienen de fuentes con filtrado y generación de decoys, pero no se documentan métricas de error en la información disponible.
- Dependencia de la librería `ofoldx`: no se documentan formatos alternativos de despliegue ni cuantizaciones, lo que limita la portabilidad.
- No se dispone de información sobre sesgos, idiomas ni comportamiento en dominios fuera de biología estructural.
- El repositorio tiene pocas descargas (11) y ningún like, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/boltz2-affinity
- Paper Boltz-2: https://doi.org/10.1101/2025.06.14.659707
- Repositorio oficial Boltz-2: https://github.com/jwohlwend/boltz
- Código OFoldX (modelo boltz2): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltz2
- Librería OFoldX: https://ofoldx.valtech.ai/
- Issues OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- PDB: https://www.rcsb.org/
