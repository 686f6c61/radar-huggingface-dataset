# oteam/boltz2

## Resumen

Boltz-2 es un modelo de predicción de estructura biomolecular a nivel de todos los átomos y de afinidad de unión proteína-ligando. La implementación original fue desarrollada por un equipo de investigación liderado por Saro Passaro, Gabriele Corso y Jeremy Wohlwend (MIT, Recursion y colaboradores), y esta ficha corresponde a la implementación no oficial publicada por el equipo OFoldX en el repositorio `oteam/boltz2` de Hugging Face.

El modelo combina un tronco Pairformer con atención a nivel de átomo, codificadores de plantillas y MSA, y difusión de coordenadas EDM para la predicción estructural. Un modelo de afinidad separado añade cabezas de afinidad por pares, con un flujo de trabajo en dos etapas que primero predice y clasifica estructuras y después remuestrea y puntúa el complejo seleccionado. El modelo de estructura tiene 506,762 millones de parámetros, y el scorer de afinidad alcanza los 515,088 millones.

Su relevancia radica en que unifica en un solo marco la predicción de estructura (proteínas, ARN, ADN) y la predicción de afinidad de unión, una tarea tradicionalmente resuelta con herramientas separadas y más lentas. La licencia AGPL-3.0 y el hecho de ser una implementación no oficial son factores críticos a considerar antes de su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con atención a nivel de átomo, codificadores de plantilla y MSA, difusión de coordenadas EDM y cabezas de afinidad por pares |
| Parametros totales | 506,762 M (modelo de estructura); 515,088 M (scorer de afinidad) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Tamano del repositorio | 2.0 GB |
| Pipeline | other (predicción estructural y afinidad) |

## Arquitectura y entrenamiento

Boltz-2 emplea un tronco Pairformer con 64 bloques, 2 bloques de plantilla, 8 bloques de confianza y 4 pasadas de tronco para el modelo de estructura, con tamaños de representación single de 384 y pair de 128. El scorer de afinidad añade 8 + 4 bloques de afinidad y 6 pasadas de tronco. La predicción estructural se realiza mediante difusión de coordenadas EDM a nivel de todos los átomos, mientras que la afinidad se modela con cabezas por pares en un objetivo separado que no propaga gradientes al tronco estructural.

El entrenamiento se realiza en etapas: primero la predicción estructural con recortes progresivamente mayores y supervisión de conjuntos experimentales y simulados mediante distogramas agregados; después la estimación de confianza sobre estructuras del PDB; y finalmente la afinidad con un objetivo independiente. Los datos provienen de estructuras del PDB publicadas antes del 1 de junio de 2023 (incluyendo conjuntos NMR), trayectorias de dinámica molecular, destilación de monómeros de AlphaFold 2 y destilación de complejos de Boltz-1. Los datos de afinidad provienen de PubChem, ChEMBL, BindingDB y fuentes de ensayos filtradas, con generación de señuelos y filtrado por confianza estructural.

## Capacidades

- Predicción de estructura biomolecular a nivel de todos los átomos para proteínas, ARN y ADN.
- Predicción de afinidad de unión proteína-ligando mediante un scorer separado en dos etapas.
- Flujo de trabajo de dos etapas: predicción y clasificación de estructuras, seguido de remuestreo y puntuación del complejo seleccionado.
- Soporte de guiado físico mediante potenciales y guiado de Feynman-Kac durante el muestreo (`use_potentials=True`).
- Acepta contactos, bolsillos y plantillas como entradas estructuradas (`Boltz2Contact`, `Boltz2Pocket`, `Boltz2Template`).
- Método `representations` que devuelve representaciones internas del modelo.
- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones.

## Casos de uso

- Descubrimiento de fármacos: el modelo predice la estructura del complejo proteína-ligando y su afinidad de unión en un solo flujo, lo que permite priorizar candidatos antes de ensayos experimentales.
- Virtual screening: el scorer de afinidad puede puntuar y clasificar complejos generados, reduciendo el número de compuestos que pasan a validación húmeda.
- Predicción de estructura de proteínas: el pipeline `fold` genera estructuras a nivel de todos los átomos con valores de confianza asociados, útil para caracterizar proteínas sin estructura experimental.
- Modelado de ácidos nucleicos: soporta ARN y ADN, lo que permite estudiar interacciones proteína-ácido nucleico y estructuras de ARN funcional.
- Análisis de bolsillos de unión: la aceptación de `Boltz2Pocket` permite focalizar la predicción en regiones de interés del complejo.
- Guiado físico en muestreo: con `use_potentials=True` se pueden incorporar restricciones físicas durante la difusión, útil para refinar estructuras con datos experimentales parciales.
- Destilación y generación de datos sintéticos: las estructuras y afinidades predichas pueden alimentar pipelines de entrenamiento de modelos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 2.0 GB en safetensors, pero el modelo de estructura y el scorer de afinidad se distribuyen por separado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo depende de la librería `ofoldx` (`pip install ofoldx`), con pipelines `fold` y `score`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boltz-2 (OFoldX) | 506,762 M (estructura) / 515,088 M (afinidad) | no disponible | Estructura + afinidad | AGPL-3.0 | Hugging Face (`oteam/boltz2`) |
| Boltz-2 oficial | no disponible | no disponible | Estructura + afinidad | no disponible | GitHub (`jwohlwend/boltz`) |
| AlphaFold 2 | no disponible | no disponible | Estructura de proteínas | no disponible | no disponible |
| Boltz-1 | no disponible | no disponible | Estructura de complejos | no disponible | no disponible |

La comparativa detallada con AlphaFold 2 y Boltz-1 no está disponible en la información proporcionada; solo se confirma que Boltz-2 usa destilación de AlphaFold 2 y de Boltz-1 durante el entrenamiento.

## Limitaciones y advertencias

- Implementación no oficial: el equipo que publicó Boltz-2 no escribió esta model card; fue redactada por el equipo OFoldX. La implementación de referencia es `jwohlwend/boltz`.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden ser incompatibles con uso comercial propietario; revisar antes de integrar en productos cerrados.
- Dependencia de la librería `ofoldx`: el modelo no funciona con frameworks estándar de inferencia; requiere instalar y mantener esa librería.
- Datos de entrenamiento limitados a estructuras del PDB anteriores al 1 de junio de 2023, lo que puede afectar a dianas o familias aparecidas después.
- Riesgo de alucinación estructural: como todo modelo generativo de estructuras, puede producir conformaciones plausibles pero incorrectas; los valores de confianza deben interpretarse con cautela.
- No se han publicado benchmarks en la información disponible, por lo que no es posible verificar el rendimiento frente a alternativas.
- El repositorio tiene solo 14 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No hay información sobre sesgos, cobertura de idiomas ni restricciones adicionales más allá de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/boltz2
- Paper: https://doi.org/10.1101/2025.06.14.659707
- Repositorio oficial de Boltz-2: https://github.com/jwohlwend/boltz
- Código de la implementación OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltz2
- Librería OFoldX: https://ofoldx.valtech.ai/
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- PDB: https://www.rcsb.org/
