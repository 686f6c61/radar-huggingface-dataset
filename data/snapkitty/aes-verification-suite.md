# Snapkitty/aes-verification-suite

## Resumen

El repositorio `Snapkitty/aes-verification-suite`, publicado por el autor Snapkitty (SNAPKITTYWEST), no es un modelo de lenguaje sino un conjunto de herramientas de verificación formal y criptoanálisis algebraico centrado en AES-128. Incluye aritmética de campo GF(2^8), verificación de la S-box, búsqueda de trazas diferenciales mediante programación lineal entera mixta (MILP), cálculo de rango jacobiano sobre GF(2) y demostraciones formales en Lean 4. Su objetivo declarado es aportar evidencia verificada por máquina de que AES-128 resiste el criptoanálisis algebraico a lo largo de sus 10 rondas.

El material se organiza en tres componentes: utilidades en Python (`src/`), pruebas formales en Lean 4 (`lean4/`) y documentación de resultados (`results/`). Según la model card, las pruebas Lean 4 están completamente descargadas ("zero sorry") y el resultado terminal afirma que no existe un operador Q con coste inferior a 2^97 capaz de invertir algebraicamente el cifrado completo.

Es relevante para investigadores en criptografía simétrica y verificación formal, no para tareas de generación de texto, razonamiento general ni inferencia con modelos neuronales. No se dispone de información sobre arquitectura de red neuronal, parámetros, contexto ni capacidades lingüísticas, ya que el artefacto no pertenece a esa categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (suite de verificación formal y criptoanálisis; no es un modelo neuronal) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | snapkitty-tri-license (AGPL-3.0 por defecto, con opciones BSL-1.1 y MPL-2.0; licencia comercial propietaria disponible) |
| Formato de pesos | No aplica; el repositorio contiene código Python y ficheros Lean 4 |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado. La suite implementa componentes algorítmicos y matemáticos: aritmética del campo finito GF(2^8) con multiplicación, potencia e inversa verificadas; la S-box de AES expresada como x^254 más una transformación afín y contrastada contra la tabla estándar; cálculo del jacobiano y análisis de rango sobre F_2 con matrices de 128x128; y una búsqueda de trazas diferenciales MILP corregida para 4 a 8 rondas, en la que el autor afirma haber reparado un error de indexación de ShiftRows en la formulación estándar.

La parte formal se compone de tres ficheros Lean 4: `AES_Trail_Invariants.lean` (cotas de trazas diferenciales, número de rama MDS y monotonicidad), `AES_Algebraic_Structure.lean` (descomposición R_NL y teorema de rango frente a inversión) y `AES_Terminal_Result.lean` (los tres muros: difusión, no linealidad y entrelazado del key schedule). No hay datos de entrenamiento, RLHF ni DPO porque no existe fase de aprendizaje.

## Capacidades

- Verificación de aritmética en GF(2^8): multiplicación, exponenciación e inversa con comprobaciones automáticas.
- Verificación de la S-box de AES frente a la tabla estándar mediante la expresión algebraica x^254 más transformación afín.
- Búsqueda de trazas diferenciales con MILP para 4 a 8 rondas, con recuento de S-boxes activas y peso de traza.
- Cálculo de jacobianos sobre GF(2) y análisis de rango en matrices de 128x128 sobre F_2.
- Demostraciones formales en Lean 4 con Mathlib, declaradas sin `sorry`.
- Documentación del resultado terminal sobre las 10 rondas de AES-128.
- No soporta tool calling, agentes, razonamiento multi-step en lenguaje natural, visión, audio ni capacidades multilingües.

## Casos de uso

- Auditoría criptográfica de AES-128: el investigador ejecuta `python src/verify_all.py` para reproducir las comprobaciones de campo, S-box y jacobiano antes de citar los resultados en un artículo.
- Búsqueda de trazas diferenciales en entornos académicos: `src/trail_search.py` permite recalcular las cotas de S-boxes activas para 4 a 8 rondas y contrastarlas con la literatura (Daemen-Rijmen y trabajos MILP posteriores).
- Verificación formal de cotas de seguridad: las pruebas Lean 4 sirven como base para extender demostraciones sobre invariantes de trazas diferenciales en otros cifrados de bloque.
- Docencia en criptografía simétrica: los módulos de GF(2^8) y S-box permiten ilustrar la construcción algebraica de AES con código ejecutable y verificable.
- Revisión de formulaciones MILP: la corrección del bug de indexación de ShiftRows descrita por el autor puede usarse como referencia al implementar modelos de búsqueda de trazas propios.
- Integración en pipelines de investigación reproducible: al ser código Python con dependencia única (`pulp`) y Lean 4 con Lake, puede incorporarse a flujos de integración continua para validar cambios en implementaciones criptográficas.
- Evaluación de riesgos de linearización: el análisis de rango jacobiano y la prueba de pérdida de información al linealizar sirven para justificar por qué ciertas estrategias de ataque algebraico no escalan.

## Benchmarks y rendimiento

La model card presenta resultados de recuento de S-boxes activas y peso de traza, no benchmarks de modelos de lenguaje. Se reproducen a continuación tal como aparecen en la información disponible:

| Rondas | S-boxes activas | Peso de traza | Probabilidad | Estado |
|---|---|---|---|---|
| 4 | 25 | 150 bits | 2^-150 | Cota ajustada (Daemen-Rijmen) |
| 5 | 26 | 156 bits | 2^-156 | Verificado |
| 6 | 30 | 180 bits | 2^-180 | Verificado |
| 7 | 34 | 204 bits | 2^-204 | Verificado |
| 8 | 50 | 300 bits | 2^-300 | Muro de seguridad |

Resultado terminal declarado: AES-128 completo con 10 rondas resiste la inversión algebraica; no existe operador Q con Cost(Q) < 2^97. No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible, ni comparaciones numéricas con otras implementaciones de búsqueda de trazas.

## Requisitos de hardware

- No requiere GPU: es código Python y Lean 4, no un modelo neuronal.
- Dependencia Python: `pulp` para el solver MILP; el resto de módulos usan la biblioteca estándar según la información disponible.
- Para Lean 4 se requiere el toolchain de Lean 4 y Mathlib; la compilación con `lake build` puede consumir varios GB de RAM y tiempo de CPU según la versión de Mathlib.
- El cálculo jacobiano sobre matrices de 128x128 en F_2 es de tamaño reducido y cabe en cualquier máquina convencional.
- La búsqueda MILP para 8 rondas puede ser intensiva en CPU; no se especifican tiempos de ejecución ni latencias en la información proporcionada.
- Opciones de despliegue: ejecución local con Python 3 y Lean 4; no aplican vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Herramienta | Enfoque | Cobertura | Verificación formal | Licencia |
|---|---|---|---|---|
| aes-verification-suite (Snapkitty) | MILP + Lean 4 + GF(2) | 4-10 rondas AES-128 | Lean 4 sin `sorry` (según autor) | Tri-licencia AGPL/BSL/MPL + comercial |
| Herramientas MILP de trazas diferenciales (literatura académica) | MILP | Variable según implementación | Habitualmente no | Variable |
| Pruebas de corrección en Coq/Isabelle para AES | Demostración formal | Variable | Sí | Variable |

No se dispone de datos verificables de rendimiento comparado con alternativas concretas en la información proporcionada; la comparativa anterior es cualitativa y no incluye métricas numéricas.

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje; cualquier uso esperado de generación de texto, código o razonamiento general no está cubierto.
- No hay datos de descargas ni de likes (0 y 0 en el momento de la consulta), lo que impide evaluar adopción o revisión por pares de la comunidad.
- Las afirmaciones de seguridad (por ejemplo, el resultado terminal con cota 2^97) proceden del propio autor y no consta validación independiente en la información disponible.
- La corrección del bug de ShiftRows y las contribuciones novedosas descritas requieren revisión externa antes de citarse como resultados consolidados.
- La licencia es tri-licencia con AGPL-3.0 por defecto; el uso comercial propietario exige licencia adicional de Snapkitty Collective LLC, con obligaciones de compartición de código bajo AGPL en caso contrario.
- No se especifican idiomas soportados ni ámbito geográfico; la documentación está en inglés.
- No se detallan sesgos, tasas de alucinación ni limitaciones de contexto porque no aplican a un artefacto no neuronal.
- El enlace de citación apunta a un repositorio de GitHub distinto del de Hugging Face; conviene verificar su disponibilidad y correspondencia.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/aes-verification-suite
- Licencia: https://huggingface.co/Snapkitty/aes-verification-suite/blob/main/LICENSE
- Repositorio citado: https://github.com/SNAPKITTYWEST/aes-verification-suite
- Política de licencias: https://github.com/SNAPKITTYWEST/license-policy-engine
- Contacto comercial: mailto:A.parr@belespritdaccord.uk
