# oteam/rfdiffusion-complex-base

## Resumen

RFdiffusion es un modelo de difusión generativa de esqueletos de proteínas que invierte un proceso de ruido sobre marcos de residuos (frames) mediante un denoiser con arquitectura tipo RoseTTAFold y actualizaciones estructurales SE(3)-equivariantes. La variante `oteam/rfdiffusion-complex-base` corresponde al checkpoint `Complex_base_ckpt.pt`, especializado en el diseño de complejos proteína-proteína y binders condicionados por hotspots, dentro del catálogo de implementaciones no oficiales publicadas por el equipo OFoldX en la librería `ofoldx`.

El modelo genera coordenadas de esqueleto (identidad `UNK` en los residuos generados), por lo que debe combinarse con un modelo de diseño de secuencia como ProteinMPNN para asignar aminoácidos. Con aproximadamente 59,9 millones de parámetros según la especificación arquitectónica del autor (60.894.129 según los metadatos del Hub) y 50 pasos de difusión por defecto, es lo bastante compacto como para ejecutarse en GPU de consumidor, lo que lo hace relevante para flujos de diseño computacional de proteínas en investigación académica y biotecnológica.

Es importante señalar que se trata de una implementación no oficial: la model card ha sido redactada por OFoldX, no por el equipo original de RFdiffusion (David Baker lab / RosettaCommons), y la licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión SE(3)-equivariante sobre frames de residuos con denoiser tipo RoseTTAFold (32 bloques principales, 4 extra, 4 de refinamiento) |
| Parametros totales | 60.894.129 (metadatos Hub); 59,892 M según la tabla de especificación del autor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; MSA de 256 y pair de 128 en la entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `ofoldx`) |

Otros datos de la especificación: 50 pasos de difusión, 0,849 GFLOPs y 0,421 GMACs por forward estimado sobre la entrada sintética pequeña del ejemplo de la API; tamaño del repositorio de 0,5 GB.

## Arquitectura y entrenamiento

RFdiffusion invierte la difusión sobre marcos de residuos proteicos: el sampler combina difusión gaussiana de traslación sobre coordenadas Cα con difusión de rotación IGSO(3). La entrada se condiciona con características de secuencia, MSA, pares, plantillas y timestep. El denoiser sigue un diseño tipo RoseTTAFold con 32 bloques principales, 4 bloques extra y 4 de refinamiento, con MSA de tamaño 256 y pares de tamaño 128. El modelo se inicializa desde los pesos de predicción de estructura de RoseTTAFold y se ajusta finamente para diseño condicional de esqueletos.

El entrenamiento del modelo base empleó estructuras monoméricas del PDB del conjunto de entrenamiento de RoseTTAFold (máximo 384 residuos; 20 % incondicional y 80 % motif scaffolding contiguo). Las variantes afinadas añaden motivos de sitio activo enzimático, complejos proteicos con condicionamiento por hotspots y condicionamiento por estructura secundaria DSSP y adyacencia de bloques. El proceso de ruido directo añade ruido gaussiano a las coordenadas Cα y movimiento browniano sobre SO(3) durante T = 200 timesteps de entrenamiento, con self-conditioning estructural en el 50 % de los ejemplos; la descripción del objetivo base queda truncada en la información disponible (no disponible el detalle completo).

## Capacidades

- Generación de esqueletos de proteínas de novo a partir de especificaciones de colocación (placements).
- Diseño de complejos proteína-proteína con condicionamiento por hotspots (variante complex-base).
- Diseño de binders y scaffolding de motivos estructurales.
- Escaneo condicionado por segmentos generados de longitud e intervalo configurables (`GeneratedSegment`).
- Control por semilla para reproducibilidad del muestreo.
- Integración en pipelines de diseño vía `ofoldx.pipeline("design", ...)`.
- Salida de coordenadas de esqueleto con identidad `UNK`, pensada para acoplarse a un modelo de secuencia como ProteinMPNN.
- No es un modelo de texto: no hay generación de lenguaje, tool calling ni razonamiento simbólico.

## Casos de uso

- Diseño de binders contra una diana terapéutica: se define la diana y los hotspots de interacción con `RfDiffusionPlacements` y se generan esqueletos de binder de longitud fija, por ejemplo 100 residuos, para su posterior filtrado con estructura predicha y diseño de secuencia con ProteinMPNN.
- Scaffolding de motivos funcionales: dado un motivo estructural conocido (un epítopo, una hélice de unión), el modelo genera el resto del esqueleto que lo sostiene, útil para estabilizar péptidos bioactivos.
- Optimización de interfaces de complejos proteicos: la variante complex-base condiciona la generación sobre hotspots del socio de unión, adecuada para rediseñar residuos de interfaz en anticuerpos o enzimas de fusión.
- Generación de librerías de esqueletos para cribado computacional: la compacta huella de memoria (≈60 M parámetros, 0,5 GB de repo) permite generar lotes de candidatos por semilla en una sola GPU y alimentar pipelines de cribado in silico.
- Flujos de diseño en cadena con modelos de plegamiento: el esqueleto generado se evalúa con predictores de estructura (AlphaFold, Boltz o similares) para medir pLDDT e ipAE antes de pasar a diseño de secuencia, reduciendo el espacio de búsqueda.
- Docencia e investigación en métodos generativos sobre SE(3): el modelo sirve como referencia reproducible para estudiar difusión sobre marcos con difusión separada de traslación (Cα gaussiana) y rotación (IGSO(3)).
- Prototipado de diseño de proteínas en laboratorio académico: la disponibilidad de la librería `ofoldx` por pip y de código abierto (AGPL-3.0) facilita reproducir experimentos y adaptar el modelo a especificaciones de placement propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta estimaciones de coste de cómputo por forward (FLOPs de 0,849 G y MACs de 0,421 G para la arquitectura por defecto sobre la entrada sintética pequeña del ejemplo de la API), sin métricas de calidad de diseño, éxito in silico ni comparaciones numéricas frente a otros modelos.

## Requisitos de hardware

- Huella de parámetros: ≈60 M parámetros (59,892 M según la especificación del autor); el repositorio ocupa 0,5 GB en safetensors, cómodo en GPU de consumidor.
- VRAM estimada para inferencia: no disponible de forma oficial; con este tamaño de parámetros y 0,85 GFLOPs por forward, el cuello de botella está más en el muestreo (50 timesteps) que en la memoria de pesos, por lo que cabría esperar consumo en el rango de unos pocos GB, aunque la cifra exacta no está publicada.
- GPU recomendadas: no disponible en la model card; por tamaño, cabe en GPUs consumer como RTX 4090, RTX 3090 o incluso gamas inferiores con suficiente VRAM para la librería y los tensores de muestreo.
- Despliegue: está pensado para la librería Python `ofoldx` (`pip install ofoldx`) y `ofoldx.pipeline("design", model=...)`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La estimación de FLOPs/MACs por forward de la model card es de 0,849 G / 0,421 G sobre la entrada sintética pequeña del ejemplo, no sobre diseños reales de proteínas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / condicionamiento | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfdiffusion-complex-base (esta ficha) | ≈60 M (59,892 M en la especificación del autor) | MSA 256 / pair 128; hotspots de complejo y placements | Diseño de complejos y binders | AGPL-3.0 | Hugging Face, implementación no oficial OFoldX |
| oteam/rfdiffusion-base | ≈60 M | Mismo backbone; generación de novo y motif scaffolding | Generación de esqueletos | AGPL-3.0 | Hugging Face, implementación no oficial OFoldX |
| oteam/rfdiffusion-complex-beta | ≈60 M | Condicionamiento por complejo y riqueza en láminas beta | Diseño de binders beta-diversos | AGPL-3.0 | Hugging Face, implementación no oficial OFoldX |
| oteam/rfdiffusion-complex-fold-base | ≈59,893 M | Condicionamiento por plegamiento y complejo | Diseño de complejos condicionado por fold | AGPL-3.0 | Hugging Face, implementación no oficial OFoldX |
| RFdiffusion oficial (RosettaCommons) | No disponible en la información proporcionada | Variantes oficiales complejas y de scaffolding | Diseño de proteínas y binders | No disponible en esta ficha | GitHub RosettaCommons/RFdiffusion |

Las variantes comparadas de OFoldX comparten arquitectura (32 + 4 + 4 bloques, MSA 256, pair 128, 50 timesteps) y solo difieren en el condicionamiento y los datos de ajuste. No se dispone de métricas de rendimiento comparadas entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card está redactada por el equipo OFoldX, no por el equipo original de RFdiffusion; conviene validar la fidelidad respecto al repositorio oficial RosettaCommons/RFdiffusion antes de usarla en flujos de producción o publicación.
- Licencia AGPL-3.0: cualquier uso que implique derivados o servicios en red puede quedar sujeto a obligaciones de liberación de código fuente; revisar los términos antes de uso comercial.
- Los residuos generados tienen identidad `UNK`: el modelo no produce secuencia de aminoácidos y requiere un etapa posterior de diseño de secuencia (ProteinMPNN u otro) y filtrado.
- Riesgo de esqueletos no plausibles: al ser difusión sobre frames sin evaluación in silico, es esperable una fracción de candidatos no plegables; no se reportan en la información disponible tasas de éxito ni métricas de filtrado.
- Longitud y condición de dominio: no se especifica en la ficha el límite máximo de residuos para esta variante; el modelo base se entrenó con hasta 384 residuos por estructura, y el conditioning complejo puede degradar la calidad fuera de ese rango.
- Sesgos del PDB: procede de estructuras del PDB del conjunto de RoseTTAFold, con la sobrerrepresentación habitual de ciertas familias de proteínas y de estructuras solubles; no se documentan análisis de sesgo.
- Entrada no lingüística: idiomas no disponibles porque el modelo no procesa texto; las etiquetas de hub genéricas no deben interpretarse como multilingüismo.
- Datos de hardware y latencia no publicados: cualquier estimación de VRAM o throughput debe medirse localmente.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rfdiffusion-complex-base
- Repositorio de código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Documentación de `ofoldx`: https://ofoldx.valtech.ai/
- Paper de RFdiffusion (DOI): https://doi.org/10.1038/s41586-023-06415-8
- Repositorio oficial RosettaCommons/RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- Variantes relacionadas en Hugging Face:
  - https://huggingface.co/oteam/rfdiffusion-base
  - https://huggingface.co/oteam/rfdiffusion-base-epoch8
  - https://huggingface.co/oteam/rfdiffusion-complex-beta
  - https://huggingface.co/oteam/rfdiffusion-complex-fold-base
  - https://huggingface.co/oteam/rfdiffusion-inpaint-seq
  - https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
  - https://huggingface.co/oteam/rfdiffusion-active-site
