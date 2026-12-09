# OneScience-Group/dl_binder_design

## Resumen

`dl_binder_design` es un pipeline de diseño de proteínas de novo publicado por Bennett et al. y empaquetado por OneScience-Group para su distribución en Hugging Face. No se trata de un modelo neuronal único, sino de una cadena de inferencia compuesta que combina ProteinMPNN para el diseño de secuencias del binder, PyRosetta FastRelax para la optimización estructural opcional y una implementación modificada de AlphaFold2 con soporte de "initial guess" para reevaluar el complejo diseñado. El resultado es un flujo que, partiendo de un backbone proteína-proteína, produce secuencias candidatas y métricas de confianza estructural.

El problema que resuelve es el cuello de botella del diseño computacional de binders: generar secuencias que se plieguen de forma compatible con una interfaz dada y filtrar automáticamente las que no son plausibles. El pipeline reporta pLDDT, PAE, PAE de interacción y RMSD alineado, lo que permite priorizar candidatos antes de validación experimental. Es relevante para grupos de biología estructural y descubrimiento de fármacos que necesitan automatizar el cribado in silico.

El paquete ocupa 0,5 GB e incluye pesos de ProteinMPNN, el fichero `params_model_1_ptm.npz` de AlphaFold2 (aproximadamente 356 MB), diez backbones PDB de ejemplo, salidas de referencia de ProteinMPNN y un fichero silent de Rosetta. Está etiquetado como `protein-design` y `binder-design`, con licencia MIT y documentación en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: ProteinMPNN (encoder-decoder de grafos) + PyRosetta FastRelax + AlphaFold2 con initial guess |
| Parametros totales | no disponible (pesos de ProteinMPNN no cuantificados en la informacion; AlphaFold2 usa `params_model_1_ptm.npz` de ~356 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; limitado a 2 cadenas en la etapa AlphaFold2) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en formato original, sin variantes cuantizadas) |
| Idiomas soportados | en (documentacion); el modelo opera sobre secuencias de aminoacidos, no sobre lenguaje natural |
| Licencia | MIT |
| Formato de pesos | `.npz` (AlphaFold2), pesos de ProteinMPNN en formato PyTorch, ficheros PDB y Rosetta silent como entradas/salidas |
| Framework | PyTorch |
| Tamano del repositorio | 0,5 GB |
| Entradas soportadas | PDB, Rosetta silent file, directorios de PDB, runlists, checkpoints |
| Cadenas maximas en AlphaFold2 | 2 (binder + target) |

## Arquitectura y entrenamiento

El pipeline no entrena un modelo nuevo: reutiliza tres componentes preentrenados. ProteinMPNN es una red neuronal sobre grafos de residuos que, dado un backbone, predice la distribución de aminoácidos en cada posición; en este flujo se usa para generar secuencias del binder condicionadas al complejo. PyRosetta FastRelax actúa como refinamiento físico opcional, minimizando clashes locales y relajando la estructura antes de la validación. La tercera etapa es una implementación de AlphaFold2 modificada para aceptar una conjetura estructural inicial, lo que permite reevaluar el complejo diseñado en lugar de predecirlo desde cero.

El flujo de datos es: backbone del complejo (PDB o silent) → ProteinMPNN diseña secuencias del binder → FastRelax opcional → AlphaFold2 con initial guess → métricas pLDDT, PAE, `pae_interaction` y RMSD alineado. El pipeline no genera el backbone del binder a partir de la estructura del target; ese paso debe hacerse con herramientas externas como RFdiffusion o aportando un PDB ya preparado. Los detalles de entrenamiento de cada componente (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada y corresponden a los papers originales de ProteinMPNN y AlphaFold2.

Una restricción técnica relevante: la etapa AlphaFold2 admite como máximo dos cadenas, y si detecta numeración de residuos duplicada entre cadenas, el script adaptado las renumera automáticamente. Los residuos del binder que deben permanecer fijos pueden marcarse con la etiqueta `FIXED` en el PDB.

## Capacidades

- Diseño de secuencias de binder: genera secuencias candidatas para un backbone proteína-proteína dado mediante ProteinMPNN.
- Optimización secuencia-estructura: alterna diseño de secuencias con ciclos de FastRelax para reducir clashes locales.
- Validación estructural de complejos: reevalúa el complejo diseñado con AlphaFold2 usando initial guess.
- Filtrado y ranking de candidatos: ordena por pLDDT, PAE, `pae_interaction` y RMSD alineado.
- Procesamiento por lotes: acepta directorios de PDB, runlists, checkpoints y ficheros silent de Rosetta.
- Control de posiciones fijas: permite marcar residuos del binder que no deben rediseñarse mediante la etiqueta `FIXED`.
- Ejecución en CPU y aceleradores: ProteinMPNN corre en CPU o en dispositivos visibles a PyTorch; FastRelax está pensado para CPU multinúcleo; AlphaFold2 requiere GPU o DCU.
- Soporte de entorno DCU (DTK) y GPU mediante paquetes `onescience[bio-dcu]` y `onescience[bio-gpu]`.
- No soporta tool calling, agentes, visión, audio ni generación de lenguaje natural: es una herramienta de biología computacional.

## Casos de uso

- Diseño de secuencias para un backbone dado: partiendo de un complejo binder-target generado con RFdiffusion, se ejecuta `scripts/inference.py mpnn` para obtener secuencias candidatas del binder y se filtran por `pae_interaction` antes de sintetizar.
- Refinamiento de interfaces con clashes: se activan ciclos de FastRelax (`--relax-cycles > 0`) para relajar el backbone y reducir contactos estéricos antes de la validación con AlphaFold2.
- Cribado masivo de candidatos: se lanza el pipeline sobre un directorio de PDB o una runlist y se ordenan los resultados por pLDDT y RMSD para seleccionar las decenas de candidatos que pasan a expresión y ensayo.
- Validación de diseños antes de pedir síntesis: la etapa AlphaFold2 con initial guess actúa como filtro in silico, reduciendo el coste experimental de sintetizar binders mal plegados.
- Diseño con restricciones de interfaz: se marcan residuos clave del binder con la etiqueta `FIXED` para conservar motivos de unión conocidos mientras ProteinMPNN rediseña el resto de la secuencia.
- Integración en flujos AI4S: el paquete se puede ejecutar en el entorno OneCode o instalarse manualmente con `hf download` y `onescience[bio-gpu]`, lo que permite encadenarlo con generadores de backbone y herramientas de análisis posteriores.
- Docencia y reproducibilidad: los diez PDB de ejemplo, las salidas de referencia de ProteinMPNN y el fichero silent incluidos permiten verificar la instalación y comparar resultados entre entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas de pLDDT, tasa de éxito experimental ni métricas frente a otros pipelines; únicamente describe las métricas que el propio pipeline calcula (pLDDT, PAE, `pae_interaction`, RMSD alineado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el consumo de AlphaFold2 crece con la longitud del complejo y el número de reciclajes. ProteinMPNN puede ejecutarse en CPU.
- GPU recomendadas: no se especifican modelos concretos; se indica compatibilidad con GPU y con DCU (DTK) mediante los extras `onescience[bio-gpu]` y `onescience[bio-dcu]`.
- CPU: FastRelax requiere CPU multinúcleo de altas prestaciones; el tiempo depende de la longitud de la estructura, el número de diseños y `relax_cycles`.
- Cabe en GPU de consumo: no confirmado en la información disponible; AlphaFold2 con complejos largos probablemente requiera GPUs de datacenter, pero no se aportan cifras.
- Almacenamiento: se necesitan varios GB libres para `params_model_1_ptm.npz` (~356 MB), pesos de ProteinMPNN, instalación y base de datos de PyRosetta, PDB generados, checkpoints y ficheros de puntuación.
- Opciones de despliegue: ejecución local con Python 3.11 y Conda, paquete `onescience` desde el mirror de OneScience, y entorno online OneCode. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline.
- Latencia y throughput: no disponibles; dependen de la longitud del complejo, el número de secuencias por estructura y los ciclos de relajación.

## Comparativa con modelos similares

| Pipeline | Componentes | Entrada | Métricas de filtrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dl_binder_design (este) | ProteinMPNN + FastRelax + AlphaFold2 con initial guess | Backbone PDB / silent, 2 cadenas | pLDDT, PAE, pae_interaction, RMSD | MIT | Hugging Face, 38 descargas |
| RFdiffusion | Modelo de difusión sobre backbone | Estructura del target | Principalmente métricas posteriores con AF2 | no disponible en la informacion | Pesos públicos, ecosistema separado |
| ProteinMPNN aislado | Red sobre grafo de residuos | Backbone PDB | Score de secuencia | MIT (upstream) | Repositorio original |
| AlphaFold2 estándar | Evoformer + estructura | Secuencia | pLDDT, PAE | no disponible en la informacion | Pesos públicos |

La comparación cuantitativa de rendimiento entre pipelines no está disponible en la información proporcionada; la diferencia principal es que este paquete integra diseño de secuencia, relajación y validación en un único punto de entrada con soporte de initial guess.

## Limitaciones y advertencias

- No genera el backbone del binder: requiere un complejo binder-target previo (por ejemplo, de RFdiffusion) o un PDB preparado manualmente.
- La etapa AlphaFold2 admite como máximo dos cadenas; complejos multiméricos no están soportados por el script actual.
- Las cadenas deben usar preferiblemente numeración de residuos no solapada; si hay duplicados, el script renumera automáticamente, lo que puede alterar referencias externas.
- Requiere átomos de backbone válidos y fronteras de cadena bien definidas; estructuras mal preparadas producen fallos o métricas poco fiables.
- Las métricas pLDDT, PAE y RMSD son predictores in silico: no garantizan éxito experimental de expresión, estabilidad ni afinidad de unión.
- Riesgo de falsos positivos: un candidato con buen pLDDT puede no plegarse ni unir el target; se recomienda validación experimental.
- No es un modelo de lenguaje: no soporta tool calling, agentes, visión, audio ni conversación; las etiquetas de idioma (`en`) se refieren a la documentación.
- Dependencia de PyRosetta: su instalación y base de datos añaden complejidad y requisitos de disco; FastRelax puede ser el cuello de botella en CPU.
- La licencia MIT del paquete no cubre necesariamente las licencias de los componentes upstream (ProteinMPNN, AlphaFold2, PyRosetta); conviene revisarlas para uso comercial, especialmente PyRosetta, que tiene condiciones propias.
- El repositorio tiene 38 descargas y 1 like: comunidad pequeña, menor probabilidad de soporte o corrección de errores.
- No se han publicado benchmarks en la información disponible; el rendimiento real frente a otros pipelines no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/dl_binder_design
- Paper de referencia (Bennett et al., Nature Communications): https://www.nature.com/articles/s41467-023-38328-5
- Entorno online OneCode para AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Mirror de paquetes OneScience: http://mirrors.onescience.ai:3141/pypi/simple/
