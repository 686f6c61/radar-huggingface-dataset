# oteam/ligandmpnn-noise030

## Resumen

LigandMPNN (variante `noise030`) es una implementación no oficial, distribuida por el proyecto OFoldX, del modelo LigandMPNN publicado por Dauparas et al. en *Nature Methods* (2025). Se trata de una red neuronal de paso de mensajes (message-passing neural network) autorregresiva para diseño inverso de proteínas: dado un esqueleto proteico fijo (backbone) y el contexto atómico no proteico que lo rodea (ligandos, ácidos nucleicos, metales y otros átomos), genera y puntúa secuencias de aminoácidos compatibles con esa geometría.

Su rasgo diferencial frente a modelos clásicos de inverse folding como ProteinMPNN es que incorpora explícitamente los átomos del entorno químico local, lo que condiciona la generación de secuencia en interfaces y sitios de unión. Con 2,632 millones de parámetros y una arquitectura compacta (hidden size 128, 3 bloques de encoder, 2 de contexto atómico, 2 de contexto y 3 de decoder), está pensado para ejecutarse en hardware modesto.

La variante `noise030` corresponde a un entrenamiento con perturbación de coordenadas de 0,30 Å, la más agresiva de la familia (frente a 0,05, 0,10 y 0,20 Å), orientada a robustez frente a ruido estructural en el backbone de entrada. Es relevante ahora porque el diseño de proteínas condicionado por ligando es una pieza clave en pipelines de diseño computacional de fármacos y enzimas, y esta implementación abre el uso del modelo fuera del repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes autorregresiva con contexto atómico (encoder + bloques de contexto atómico + bloques de contexto + decoder) |
| Parametros totales | 2.632 millones (2.631.800 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el contexto es geométrico: 32 vecinos y 25 átomos de contexto por residuo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de proteínas, no de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `ofoldx`) |

Parámetros arquitectónicos adicionales declarados en la model card: hidden size 128, 3 bloques de encoder, 2 bloques de contexto atómico, 2 bloques de contexto, 3 bloques de decoder, 32 vecinos y 25 átomos de contexto.

## Arquitectura y entrenamiento

LigandMPNN es una red de paso de mensajes sobre grafos de residuos y átomos. El encoder procesa la geometría del backbone proteico; los bloques de contexto atómico embeben los átomos no proteicos cercanos (ligandos, ácidos nucleicos, metales); los bloques de contexto integran ambas señales; y el decoder genera la secuencia de forma autorregresiva, residuo a residuo, condicionada por el backbone fijo y el entorno químico local. La generación autorregresiva permite además puntuar secuencias mediante verosimilitud negativa (NLL) en nats por residuo.

El entrenamiento se realizó sobre ensamblados proteicos del PDB disponibles hasta el 16 de diciembre de 2022, incluyendo estructuras con ligandos, ácidos nucleicos y metales, con las secuencias agrupadas al 30 % de identidad. El procedimiento es de *sequence recovery* autorregresivo con perturbaciones de coordenadas para mejorar la robustez; en esta variante concreta la perturbación es de 0,30 Å. No se documenta en la información disponible el uso de RLHF, DPO ni número exacto de tokens o estructuras de entrenamiento.

## Capacidades

- Diseño inverso de secuencias de proteínas condicionado por un backbone fijo.
- Condicionamiento por contexto atómico no proteico: ligandos, ácidos nucleicos, metales y otros átomos cercanos.
- Puntuación de secuencias (scoring) mediante verosimilitud negativa global y por residuo, con múltiples órdenes de decodificación (`num_decoding_orders`) y semilla configurable.
- Generación autorregresiva con control de orden de decodificación.
- Integración con un *MPNN Packer* independiente para generar coordenadas de cadenas laterales tras el diseño (`LigandMpnnDesignAndPackPipeline`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo específico de biología estructural.

## Casos de uso

- Diseño de secuencias para sitios de unión a ligando: dado un complejo proteína-ligando en formato CIF, el pipeline `design` genera secuencias candidatas cuyos residuos de interfaz están condicionados por los átomos del ligando, algo crítico para mantener la afinidad.
- Rediseño de enzimas con cofactor metálico: los bloques de contexto atómico permiten tener en cuenta iones metálicos cercanos al centro activo al proponer la secuencia.
- Puntuación de variantes en ingeniería de proteínas: el pipeline `score` devuelve NLL por residuo, útil para priorizar mutaciones en librerías de cribado y descartar las que rompen el empaquetamiento.
- Diseño de interfaces proteína-ácido nucleico: al embeber átomos de ácidos nucleicos, el modelo puede rediseñar residuos de contacto en complejos proteína-ADN o proteína-ARN.
- Rediseño de anticuerpos o binders: combinado con un MPNN Packer para reconstruir cadenas laterales, se usa para generar y evaluar secuencias de regiones determinantes de complementariedad sobre un backbone fijo.
- Filtrado en pipelines de diseño de novo: como etapa intermedia entre generación de backbone (p. ej. difusión estructural) y validación con predictores de estructura, usando el scoring para seleccionar candidatos antes de costosas evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de sequence recovery, perplejidad ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,632 M de parámetros, los pesos en precisión completa ocupan aproximadamente 10,5 MB en FP32 y unos 5,3 MB en FP16, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, con amplio margen; el cuello de botella real será el tamaño del complejo estructural de entrada, no los pesos.
- Opciones de despliegue: el modelo depende de la librería `ofoldx` (`pip install ofoldx`), con pipelines `design` y `score`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LigandMPNN (OFoldX, noise030) | 2,632 M | Backbone + 25 átomos de contexto, 32 vecinos | Inverse folding con contexto atómico | AGPL-3.0 | Hugging Face (`oteam/ligandmpnn-noise030`) |
| LigandMPNN (versiones noise005/010/020) | 2,632 M | Igual | Igual, con menor ruido de entrenamiento (0,05-0,20 Å) | AGPL-3.0 | Hugging Face (`oteam/ligandmpnn-*`) |
| LigandMPNN oficial (dauparas/LigandMPNN) | No disponible en la información | Igual (mismo modelo base) | Implementación oficial del paper | No disponible en la información | GitHub `dauparas/LigandMPNN` |
| ProteinMPNN | No disponible en la información | Solo backbone proteico, sin átomos no proteicos | Inverse folding clásico | No disponible en la información | Repositorio oficial de los autores |

Nota: no se dispone de datos numéricos de rendimiento para establecer comparaciones cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo de LigandMPNN no escribió esta ficha y que se trata de una implementación de OFoldX; los resultados pueden diferir del repositorio oficial.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos o servicios en red puede obligar a liberar el código fuente, por lo que conviene revisar las implicaciones legales antes de producción.
- Riesgo de alucinación estructural: como todo modelo generativo de secuencias, puede proponer secuencias que no pleguen correctamente; se recomienda validación posterior con predictores de estructura.
- Dependencia de la calidad del backbone: la variante `noise030` está entrenada con ruido de 0,30 Å, lo que la hace robusta a imprecisión estructural pero puede penalizar ligeramente la precisión en backbones de alta resolución frente a `noise005`.
- Contexto limitado a 25 átomos y 32 vecinos por residuo: entornos con muchos ligandos o iones pueden no representarse por completo.
- Idiomas: no aplica; el modelo no procesa texto.
- No se documentan sesgos específicos ni datos de calibración de la puntuación NLL en la información disponible.
- El repositorio tiene 0,0 GB de tamaño declarado y 10 descargas, lo que sugiere un artefacto recién publicado y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/ligandmpnn-noise030
- Variante noise005: https://huggingface.co/oteam/ligandmpnn-noise005
- Variante noise010 (alias `oteam/ligandmpnn`): https://huggingface.co/oteam/ligandmpnn-noise010 y https://huggingface.co/oteam/ligandmpnn
- Variante noise020: https://huggingface.co/oteam/ligandmpnn-noise020
- Paper (Nature Methods): https://doi.org/10.1038/s41592-025-02626-1
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Código en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/ligandmpnn
- Guía de pipelines OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Librería OFoldX: https://ofoldx.valtech.ai/
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- PDB: https://www.rcsb.org/
