# oteam/esmfold2-experimental-fast

## Resumen

ESMFold2 Experimental Fast es una implementacion no oficial de ESMFold2, un modelo de prediccion de estructura de proteinas a nivel atomico desarrollado originalmente por el equipo Biohub (Chan Zuckerberg Initiative). Lo publica el equipo OFoldX bajo el identificador `oteam/esmfold2-experimental-fast` y esta disenado especificamente para la optimizacion de secuencias de binders proteicos mediante gradientes (binder sequence optimization), una tarea de diseno de proteinas que requiere modelos diferenciables.

El modelo combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegamiento recurrente de 24 bloques y una cabeza de difusion que genera coordenadas atomicas. A diferencia de la variante completa, esta version "Fast" no acepta evidencia de alineamiento multiple de secuencias (MSA), lo que simplifica la entrada a una sola secuencia. La variante "Experimental" expone inversion diferenciable para el diseno de secuencias de binders, lo que la hace apta para flujos de trabajo de optimizacion basados en gradientes.

Es relevante en el contexto actual de diseno computacional de proteinas y biologa estructural, donde los modelos de plegamiento se estan convirtiendo en herramientas centrales tanto para prediccion como para diseno generativo. Su licencia AGPL-3.0 y su caracter experimental la sitúan como una opcion de investigacion mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento recurrente todo-atomo condicionado por ESMC, con cabeza de difusion para coordenadas |
| Parametros totales | 6.531.003 M (incluye el codificador ESMC-6B congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de proteinas, no de texto) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 Experimental Fast utiliza un codificador ESMC-6B congelado (checkpoint de MultiMolecule) para producir representaciones de secuencia, que alimentan un tronco de plegamiento recurrente de 24 bloques con 4 pasadas de tronco. Una cabeza de difusion genera las coordenadas atomicas en 14 pasos de muestreo, y cabezas de distograma y confianza puntuan la prediccion. Los tamanos internos de representacion son: single 384, pair 256, atom 128 y token 768. A diferencia de la variante completa de 48 bloques, esta version no acepta condicionamiento por MSA.

El entrenamiento se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB) con fecha de corte en septiembre de 2021, usando objetivos de difusion, distograma y confianza. El proceso consta de tres etapas con contexto creciente; en la etapa final se congelan las capas principales de plegamiento y se entrenan las cabezas de difusion y confianza. La innovacion clave de la variante experimental es la exposicion de inversion diferenciable, que permite optimizar secuencias de binders mediante gradientes y clasificar candidatos con predicciones de plegamiento. La deteccion de anticuerpos y la puntuacion de CDR utilizan ANARCI y requieren el ejecutable `hmmscan` de HMMER en el `PATH`.

## Capacidades

- Prediccion de estructura de proteinas a nivel atomico (todo-atomo) a partir de secuencia.
- Generacion de coordenadas atomicas mediante muestreo por difusion (14 pasos).
- Puntuacion de confianza y distograma de las predicciones.
- Diseno de secuencias de binders proteicos mediante optimizacion por gradientes (variante experimental).
- Clasificacion automatica de candidatos mediante predicciones de plegamiento.
- Deteccion automatica de anticuerpos y puntuacion de CDR (via ANARCI/HMMER).
- Entrada directa de secuencias de proteinas o estructuras en formato CIF.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo biologico, no de lenguaje).

## Casos de uso

- Diseno de binders proteicos: el modelo permite optimizar secuencias de union mediante gradientes y clasificar candidatos con predicciones de plegamiento, lo que acelera el ciclo de diseno in silico antes de la validacion experimental.
- Prediccion de estructura para cribado de variantes: dado un conjunto de secuencias candidatas, se pueden predecir estructuras todo-atomo y usar las puntuaciones de confianza para priorizar cuales llevar a ensayo.
- Ingenieria de anticuerpos: la deteccion automatica de anticuerpos y la puntuacion de CDR permiten evaluar disenos de regiones determinantes de complementariedad en flujos de optimizacion.
- Investigacion en biologa estructural: como implementacion abierta de ESMFold2, sirve para reproducir y extender resultados del paper original en entornos academicos.
- Prototipado de pipelines de diseno generativo: la inversion diferenciable facilita integrar el modelo en bucles de optimizacion basados en gradientes junto con otras funciones objetivo.
- Analisis de interacciones proteina-proteina en contextos de diseno: la puntuacion de confianza sobre complejos predichos ayuda a descartar disenos poco plausibles antes de simulaciones mas costosas.
- Docencia y formacion: al ser una implementacion abierta y ligera (24 bloques, sin MSA), es adecuada para ensenar fundamentos de plegamiento y difusion en proteinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,7 GB en disco y el recuento de parametros incluye el ESMC-6B congelado (6.531.003 M en total), por lo que la inferencia requiere cargar el codificador de 6B junto con el tronco de plegamiento.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del codificador ESMC-6B se espera necesidad de GPU de gama alta (A100/H100) para inferencia comoda, aunque no hay datos confirmados.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: la libreria `ofoldx` (instalable via `pip install ofoldx`), con pipelines `fold` y `design`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Bloques | MSA | Parametros (M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast (este) | 24 | no | 6.531.003 | agpl-3.0 | Hugging Face (oteam) |
| ESMFold2 Experimental | 48 | si | 6.577.468 | agpl-3.0 | Hugging Face (oteam) |
| ESMFold2 Fast | 24 | no | 6.533.862 | agpl-3.0 | Hugging Face (oteam) |
| ESMFold2 | 48 | si | 6.579.881 | agpl-3.0 | Hugging Face (oteam) |

Todas las variantes comparten el codificador ESMC-6B congelado y difieren en el numero de bloques de plegamiento, el soporte de MSA y la exposicion de inversion diferenciable para diseno de binders. No se dispone de comparativas con modelos externos (por ejemplo, AlphaFold) en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo de Biohub no escribio esta ficha y que se trata de una implementacion no oficial de ESMFold2.
- Caracter experimental: la variante esta pensada para optimizacion de secuencias de binders y puede no ser adecuada para prediccion estructural general en produccion.
- Sin soporte de MSA: al ser la variante "Fast", no acepta evidencia de alineamiento multiple, lo que puede reducir la precision en casos donde el MSA aporta informacion.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden restringir el uso comercial cerrado; revisar compatibilidad antes de integrar en productos propietarios.
- Fecha de corte de datos: el entrenamiento usa PDB y AFDB con corte en septiembre de 2021, por lo que estructuras posteriores no estan cubiertas.
- Dependencias externas: la deteccion de anticuerpos y la puntuacion de CDR requieren ANARCI y el ejecutable `hmmscan` de HMMER en el `PATH`; el flujo de diseno requiere el repositorio experimental completo.
- Riesgo de alucinacion estructural: como todo modelo de plegamiento, puede generar coordenadas plausibles pero incorrectas; las puntuaciones de confianza deben interpretarse con cautela.
- Sin datos de benchmarks publicados en la informacion disponible, no es posible cuantificar su rendimiento frente a alternativas.
- Idiomas no disponibles: no es un modelo de texto, por lo que no aplica soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante Fast: https://huggingface.co/oteam/esmfold2-fast
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial Biohub: https://github.com/Biohub/esm
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
