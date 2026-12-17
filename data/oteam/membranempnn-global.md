# oteam/membranempnn-global

## Resumen

MembraneMPNN (variante global) es un modelo de diseño de secuencias de proteínas por plegado inverso (inverse folding) condicionado por etiquetas de membrana. Lo desarrolla el equipo de David Baker (Dauparas et al.) como parte del proyecto LigandMPNN, y esta implementación no oficial corre a cargo del equipo OFoldX dentro de su librería `ofoldx`. El modelo parte de la geometría de la columna vertebral (átomos N, CA, C y O) y predice la identidad de los aminoácidos mediante un decodificador autorregresivo de paso de mensajes.

Su relevancia radica en que incorpora una etiqueta global de entorno de membrana (0 para proteínas solubles, 1 para proteínas transmembrana), lo que permite diseñar secuencias adaptadas a entornos hidrofóbicos o hidrofílicos sin reentrenar el modelo base. Con 1,691 millones de parámetros y una arquitectura de grafos de residuos con 48 vecinos, es una herramienta especializada para pipelines de diseño computacional de proteínas de membrana, un dominio donde los modelos generalistas de inverse folding rinden peor.

Es un modelo pequeño (1,69 M de parámetros según metadatos del Hub, 1.691 M según la especificación del autor), de licencia AGPL-3.0 y con dependencia obligada de la librería `ofoldx` para su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos espaciales de residuos con codificador y decodificador de paso de mensajes (message passing), autorregresiva |
| Parámetros totales | 1,691 M (según especificación del autor); 1.690.744 según metadatos del Hub |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de grafos; vecindad de 48 residuos por nodo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MembraneMPNN codifica la geometría de la columna vertebral (átomos N, CA, C y O) como un grafo espacial de residuos, con un tamaño oculto de 128, 3 bloques de codificador, 3 bloques de decodificador y 48 vecinos por residuo. La predicción de aminoácidos se realiza de forma autorregresiva mediante un decodificador de paso de mensajes, condicionado por una etiqueta global de membrana (0 = soluble, 1 = transmembrana) o, en la variante per-residue, por etiquetas por residuo (0 = expuesto/otro, 1 = interfaz de membrana, 2 = enterrado en membrana).

El entrenamiento consiste en recuperar secuencias de proteínas a partir de la geometría de la columna vertebral y las etiquetas de entorno de membrana, usando estructuras proteicas con dichas anotaciones. La arquitectura base proviene de ProteinMPNN y el proyecto de publicación es LigandMPNN. No se dispone de datos sobre número de tokens, composición del dataset, ni si hubo RLHF o DPO (no aplica en un modelo de diseño de proteínas). La generación admite posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y sesgos de logits.

## Capacidades

- Diseño de secuencias de proteínas condicionado por columna vertebral fija (fixed-backbone sequence design).
- Condicionamiento global de membrana: etiqueta 0 para solubles, 1 para transmembrana.
- Puntuación de secuencias (sequence scoring) mediante NLL global y por residuo en nats por residuo.
- Generación autorregresiva con posiciones fijas, identidades ligadas, restricciones de aminoácidos específicas por posición y sesgos de logits.
- Muestreo con múltiples órdenes de decodificación (`num_decoding_orders`) y semilla configurable.
- Integración con un pipeline de diseño y empaquetado (`MembraneMpnnDesignAndPackPipeline`) que genera coordenadas de cadenas laterales usando un MPNN Packer independiente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Diseño de proteínas transmembrana: dado un backbone de proteína de membrana en formato CIF, el modelo genera secuencias compatibles con el entorno hidrofóbico usando `membrane_labels=1`, algo crítico para canales, receptores y transportadores.
- Ingeniería de receptores acoplados a proteínas G (GPCR): rediseño de secuencias de regiones transmembrana manteniendo la geometría del backbone, útil para estabilizar receptores en estudios estructurales.
- Puntuación de variantes en proteínas de membrana: uso del pipeline `score` con `num_decoding_orders=8` para calcular NLL por residuo y priorizar mutaciones que preserven la compatibilidad con el entorno de membrana.
- Diseño de péptidos y proteínas solubles: con `membrane_labels=0` se pueden rediseñar superficies hidrofílicas de proteínas solubles en pipelines de estabilización.
- Diseño y empaquetado combinado: encadenar `MembraneMpnnDesignAndPackPipeline` con un MPNN Packer para obtener coordenadas de cadenas laterales tras el diseño de secuencia, en flujos de diseño computacional de proteínas.
- Filtrado en cribados in silico: puntuar librerías de secuencias candidatas generadas por otros métodos y descartar las incompatibles con el backbone y el entorno de membrana antes de síntesis experimental.
- Restricciones de diseño específicas: fijar posiciones clave (por ejemplo, residuos catalíticos) mediante posiciones fijas, identidades ligadas o restricciones de aminoácidos por posición durante la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 1,69 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna.
- Opciones de despliegue: la librería `ofoldx` (instalable con `pip install ofoldx`) es la vía oficial de uso; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / vecindad | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MembraneMPNN (global) | 1,691 M | 48 vecinos | Etiqueta global de membrana | AGPL-3.0 | Hugging Face (oteam) |
| MembraneMPNN (per-residue) | no disponible | 48 vecinos | Etiquetas por residuo (0/1/2) | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN (base) | no disponible | no disponible | Sin condicionamiento de membrana | no disponible | Repositorio dauparas/ProteinMPNN |
| LigandMPNN | no disponible | no disponible | Contexto atómico (ligandos) | no disponible | Repositorio dauparas/LigandMPNN |

La comparativa se limita a variantes del mismo linaje (ProteinMPNN y LigandMPNN), ya que no se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: el equipo OFoldX escribió esta model card y el modelo no fue publicado por los autores originales; la reproducibilidad respecto al repositorio oficial no está garantizada.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o como servicio en red puede requerir liberar el código fuente derivado. Revisar antes de integrar en producción.
- Dependencia de la librería `ofoldx`: el modelo no funciona con frameworks estándar como transformers; requiere el ecosistema OFoldX.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con estructuras proteicas anotadas, puede heredar sesgos del dataset hacia familias sobrerrepresentadas.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede generar secuencias que no plieguen correctamente; se recomienda validación estructural posterior.
- Limitaciones de contexto o idioma: no aplica (modelo biológico); la ventana de contexto es la vecindad de 48 residuos del grafo.
- Caveat importante para producción: las etiquetas de membrana deben asignarse correctamente; en la variante global, una etiqueta errónea (0 vs 1) produce secuencias inadecuadas para el entorno real. En la variante per-residue, los residuos no especificados reciben etiqueta 0.
- Descargas y adopción muy bajas (9 descargas, 0 likes en el momento de la consulta): ecosistema limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/membranempnn-global
- Variante per-residue: https://huggingface.co/oteam/membranempnn-per-residue
- Código OFoldX (membranempnn): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/membranempnn
- Librería OFoldX: https://ofoldx.valtech.ai/
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Paper base (ProteinMPNN): https://doi.org/10.1126/science.add2187
- Paper de publicación (LigandMPNN): https://doi.org/10.1038/s41592-025-02626-1
- Guía de pipelines OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- README del MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
