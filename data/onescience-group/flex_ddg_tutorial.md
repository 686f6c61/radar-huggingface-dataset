# OneScience-Group/flex_ddG_tutorial

## Resumen

Flex ddG es un *workflow* computacional basado en Rosetta para predecir el efecto de mutaciones en interfaces proteína-proteína, estimando el cambio en la energía libre de unión (ΔΔG de interfaz) antes y después de la mutación. No es un modelo neuronal con pesos entrenados: es un procedimiento que combina el protocolo Backrub de Rosetta para muestrear conformaciones locales de la cadena principal, seguido de repacking de cadenas laterales, minimización estructural y cálculo de energías de interfaz para el tipo salvaje y el mutante.

Lo desarrolla el grupo OneScience y se distribuye como repositorio tutorial en Hugging Face bajo licencia MIT, aunque depende críticamente de Rosetta, cuyo binario `rosetta_scripts` debe instalarse por separado y cuya licencia es independiente (gratuita para uso académico, de pago para uso comercial). El repositorio incluye scripts de ejemplo, datos de entrada (complejo 1JTG) y utilidades para ejecutar el flujo completo.

Su relevancia actual radica en que ofrece una alternativa determinista y físicamente fundamentada a los predictores neuronales de ΔΔG, útil para ingeniería de proteínas, análisis de *hotspots* de interfaz y cribado de mutaciones, con requisitos de hardware modestos (CPU, sin GPU).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Workflow basado en función de energía de Rosetta con muestreo conformacional (Backrub) y repacking de cadenas laterales; no es una red neuronal |
| Parámetros totales | no disponible (no aplica: no hay pesos neuronales) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | en, zh (documentación) |
| Licencia | MIT para el repositorio; Rosetta requiere licencia propia (comercial separada) |
| Formato de pesos | no disponible (no hay pesos; entradas en PDB + resfile/mutfile) |

## Arquitectura y entrenamiento

Flex ddG no entrena ningún modelo. Su núcleo es un pipeline sobre la función de energía de Rosetta: parte de una estructura PDB de un complejo proteína-proteína, define la cadena móvil (`chains_to_move.txt`) y una lista de mutaciones en formato resfile (que debe comenzar obligatoriamente por `NATAA`, no `NATRO`). A continuación ejecuta muestreo Backrub para generar un ensamble de conformaciones locales de la cadena principal, realiza repacking y minimización de cadenas laterales, y calcula las energías de interfaz del tipo salvaje y del mutante para derivar el ΔΔG.

La innovación metodológica está descrita en el artículo asociado (Barlow et al., *J. Phys. Chem. B*, 2018): el uso del ensamble Backrub reduce el sesgo de una única conformación rígida y mejora la correlación con datos experimentales frente a enfoques de minimización simple. El flujo oficial lanza múltiples instancias de Rosetta en paralelo mediante `multiprocessing`, con aproximadamente 2 GB de memoria por instancia, por lo que la concurrencia debe ajustarse a los núcleos y memoria disponibles. No hay datos de entrenamiento, RLHF ni DPO implicados.

## Capacidades

- Predicción del cambio de energía libre de unión (ΔΔG de interfaz) causado por mutaciones en complejos proteína-proteína.
- Análisis de residuos *hotspot* de interfaz: evaluación del impacto de mutaciones en sitios concretos sobre la estabilidad de la unión.
- Escaneo de mutagénesis de saturación en un sitio: generación de las 20 sustituciones de aminoácido estándar y cálculo de ΔΔG para cada una.
- Ingeniería de proteínas y optimización de interfaces: cribado de mutaciones que refuercen o debiliten interacciones.
- Extracción de estructuras PDB desde `struct.db3` mediante el ejecutable `score_jd2` de Rosetta.
- Ejecución en CPU, sin necesidad de GPU/DCU; paralelizable por multiproceso.
- Soporte de documentación en inglés y chino.
- No dispone de tool calling, razonamiento multi-paso tipo agente ni capacidades multimodales.

## Casos de uso

- Predicción de ΔΔG en interfaces proteína-proteína: dado un complejo PDB y un resfile de mutaciones, el flujo devuelve la estimación de cambio de afinidad, adecuado para priorizar variantes antes de validación experimental.
- Análisis de hotspots de unión: se mutan sistemáticamente residuos de la interfaz para identificar los que contribuyen más a la energía de unión, guiando el diseño de inhibidores o de mutantes de menor afinidad.
- Escaneo de mutagénesis de saturación: el script `run_example_2_saturation.py` genera todas las sustituciones en un sitio y calcula ΔΔG para cada una, útil para mapas de tolerancia a mutación.
- Ingeniería de anticuerpos y afinidad: evaluación de mutaciones en la interfaz antígeno-anticuerpo para seleccionar candidatos con mayor afinidad antes de expresarlos y medirlos.
- Estabilización de complejos terapéuticos: cribado de mutaciones que refuercen la asociación de subunidades en proteínas multiméricas de interés farmacéutico.
- Docencia y validación de pipelines: el repositorio incluye el ejemplo 1JTG con entradas completas, lo que permite verificar la instalación de Rosetta y el flujo completo antes de escalar a cálculos de producción.
- Integración en entornos AI4S: ejecución desde el entorno online OneCode para prototipado rápido sin montar infraestructura local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU: no necesaria; el flujo estándar se ejecuta íntegramente en CPU mediante programas de Rosetta.
- Memoria: aproximadamente 2 GB por instancia de Rosetta; el nivel de concurrencia debe fijarse según núcleos de CPU y memoria del nodo.
- Almacenamiento: repositorio de 0.0 GB; el consumo real proviene de la instalación de Rosetta y de los ficheros de salida generados.
- Dependencias: Rosetta instalado por separado, con al menos `rosetta_scripts` y `score_jd2` disponibles y sus rutas configuradas en los scripts.
- Entorno: Python 3.11 con `onescience[bio]` (instalación vía pip con el índice de OneScience); soporte declarado para entorno DCU con DTK y Conda.
- Despliegue: ejecución directa con `python scripts/run_example_1.py`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del tamaño del complejo, del número de mutaciones y del nivel de paralelismo configurado.

## Comparativa con modelos similares

| Herramienta | Enfoque | Requiere GPU | Licencia | Disponibilidad |
|---|---|---|---|---|
| Flex ddG | Rosetta + Backrub ensemble | No | MIT (repo) + licencia Rosetta | Hugging Face (OneScience-Group) |
| Rosetta ddG_monomer | Rosetta, minimización simple | No | Licencia Rosetta | RosettaCommons |
| Predictores neuronales de ΔΔG | Redes entrenadas con datos experimentales | Sí (habitualmente) | Variable | Repositorios académicos |

No se dispone de datos comparativos de rendimiento (correlación con ΔΔG experimental) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de IA con pesos: no admite prompts, generación de texto ni inferencia neuronal; cualquier expectativa en ese sentido es incorrecta.
- Dependencia obligatoria de Rosetta: sin `rosetta_scripts` instalado y con licencia válida, el flujo no funciona; la licencia MIT del repositorio no cubre Rosetta.
- Uso comercial de Rosetta: requiere licencia comercial separada de RosettaCommons; la licencia académica no es válida para producción comercial.
- El resfile debe comenzar por `NATAA`; sustituirlo por `NATRO` altera el comportamiento del repacking y invalida el flujo previsto.
- Los parámetros por defecto de los ejemplos están pensados para verificación funcional rápida, no para cálculos científicos de producción.
- Precisión limitada por la física de la función de energía de Rosetta: puede desviarse en mutaciones que induzcan cambios conformacionales grandes, cambios de plegamiento o efectos de solvente no capturados por el ensamble Backrub.
- Requiere estructuras PDB de calidad: una estructura de partida deficiente (resolución baja, huecos, ligandos mal modelados) degrada las predicciones.
- Consumo de memoria y tiempo escalable con el número de mutaciones y el tamaño del ensamble; no apto para cribados masivos sin planificación de recursos.
- Documentación solo en inglés y chino; no hay material oficial en castellano.
- Repositorio con muy baja adopción (20 descargas, 0 likes) en el momento de la consulta: menor soporte comunitario y menos validación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OneScience-Group/flex_ddG_tutorial
- Artículo de referencia (Flex ddG, J. Phys. Chem. B): https://doi.org/10.1021/acs.jpcb.7b11367
- Software y licencias de Rosetta: https://www.rosettacommons.org/software
- Entorno online OneCode para AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
