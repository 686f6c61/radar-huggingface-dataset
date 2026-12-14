# Snapkitty/bio-semantics

## Resumen

`Snapkitty/bio-semantics` es un repositorio alojado en Hugging Face que, a pesar de su identificador y de las etiquetas propias de un modelo, no contiene pesos de un modelo de lenguaje. Se trata de una canalización de software para el modelado semántico de la expresión génica, desarrollada por Ahmad Ali Parr y Jessica L. Williams bajo el paraguas de SNAPKITTYWEST. El artefacto combina un validador de datos en Python, un modelo bayesiano escrito en Stan, un modelo de razonamiento con restricciones en MiniZinc y un visor HTML de ocho paneles para informes semánticos.

El objetivo declarado es transformar observaciones biológicas en cDNA en un resultado computacional trazable, preservando la procedencia inmutable de cada artefacto. La canalización define siete tipos de cantidades (observado, inferido, derivado, predicho, restringido, codificado y ejecutado) y diez reglas de validación que impiden, por ejemplo, etiquetar un valor inferido como observado o reclamar una ingesta verificada sin los bytes de origen.

La relevancia de esta ficha es fundamentalmente aclaratoria: el repositorio no debe evaluarse como un modelo generativo. No hay arquitectura transformer, ni parámetros, ni ventana de contexto, ni benchmarks de lenguaje. Lo que sí aporta es una especificación de contratos, pruebas unitarias y plantillas de integración para sistemas IBM i (RPG y JCL), lo que lo sitúa en el terreno de la ingeniería de datos científicos y la trazabilidad reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; canalización Python + Stan + MiniZinc + visor HTML |
| Parametros totales | No aplica (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles (la documentación mezcla inglés, chino, árabe y japonés) |
| Licencia | Tri-licencia: BSL-1.1, AGPL-3.0 o MPL-2.0, a elección del usuario |
| Formato de pesos | No disponible; el repositorio contiene código fuente Python, TypeScript, RPG y JCL |

## Arquitectura y entrenamiento

La canalización sigue un flujo lineal de cinco etapas: datos de expresión de cDNA, validación con `semantics.py` (diez reglas), inferencia bayesiana en Stan (priors, verosimilitud y posterior), razonamiento con restricciones en MiniZinc (restricciones y optimización) y renderizado en un visor HTML de ocho paneles. La estructura del repositorio incluye `src/semantics.py`, `src/test_semantics.py` con seis clases de prueba, `src/dashboard.html`, definiciones de tipos TypeScript bajo la versión de esquema `bio-semantics/1.0.0`, un contrato de integración de la puerta 1, una especificación de prompt de sistema para agentes y dos plantillas de integración empresarial: `workflow.rpgle` para IBM i y `vault.jcl` para archivado en JCL.

No existe entrenamiento de un modelo en el sentido habitual: no se documentan tokens, composición de dataset ni fases de RLHF o DPO. La innovación técnica destacable es el protocolo `ptm-bit-parity/1`, una máquina de Turing que cuenta la paridad de bits de la entrada con exactamente n+1 transiciones y almacenamiento auxiliar constante, con estados `q_even`, `q_odd` y `q_accept`. El proyecto se organiza en tres puertas: contrato (lista para revisión), motor (Stan, MiniZinc y Quipper, no iniciada) e integración (paneles renderizados y WORM cargado, no iniciada).

## Capacidades

- Validación semántica de datos de expresión génica mediante diez reglas explícitas, incluyendo rechazo de versiones no soportadas, discriminantes desconocidos e identificadores duplicados.
- Distinción formal entre siete tipos de cantidades (observado, inferido, derivado, predicho, restringido, codificado y ejecutado) con referencias de procedencia asociadas.
- Inferencia bayesiana mediante Stan para obtener estados posteriores con incertidumbre.
- Razonamiento con restricciones y optimización mediante MiniZinc.
- Verificación de paridad de bits con la especificación de máquina de Turing `ptm-bit-parity/1`.
- Visualización de informes semánticos en un panel HTML de ocho secciones.
- Plantillas de coordinación de flujos de trabajo en RPG para IBM i y de archivado en JCL.
- Definición de contratos de integración y de prompt de sistema para agentes.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Trazabilidad de experimentos de expresión génica: la canalización registra la procedencia de cada cantidad observada, inferida o derivada, lo que permite auditar un análisis completo desde los datos de cDNA hasta el resultado computacional.
- Validación previa a la ingesta de datos de secuenciación: las diez reglas de `semantics.py` rechazan recuentos en formato no canónico, cantidades decimales con NaN o infinito, referencias a muestras o genes inexistentes y filas excluidas sin mapa de inclusión explícito.
- Modelado bayesiano de expresión diferencial: los bloques de priors, verosimilitud y posterior en Stan permiten estimar estados posteriores con intervalos de incertidumbre sobre datos de cDNA.
- Planificación con restricciones en biología de sistemas: MiniZinc se emplea para declarar relaciones entre genes o muestras y resolver problemas de optimización sujetos a esas restricciones.
- Integración en entornos IBM i: las plantillas `workflow.rpgle` y `vault.jcl` permiten coordinar el flujo y archivar artefactos en instalaciones que ya operan sobre esta plataforma.
- Generación de informes reproducibles: el visor `dashboard.html` de ocho paneles presenta el estado semántico del análisis para revisión humana, con propagación de origen sintético en todos los descendientes.
- Docencia y revisión metodológica: las pruebas unitarias de seis clases y el contrato de la puerta 1 sirven como material de referencia sobre validación estricta y procedencia inmutable en pipelines científicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta métricas de precisión, latencia ni throughput, y al no tratarse de un modelo de lenguaje no existen resultados comparables de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No se requiere VRAM: no hay pesos de modelo que cargar en GPU.
- El cómputo depende de Stan y MiniZinc, que se ejecutan en CPU; no se documentan requisitos mínimos de CPU ni de memoria.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) porque la carga de trabajo no es de inferencia neuronal.
- El entorno declarado es Python 3.10 o superior, con Stan y MiniZinc como dependencias externas.
- Opciones de despliegue: ejecución local del código Python y del visor HTML; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje y no se han identificado en la información proporcionada alternativas equivalentes de canalización semántica para expresión génica con las que establecer una comparación de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: no debe citarse como modelo generativo ni evaluarse con métricas de NLP.
- Las puertas 2 (motor) y 3 (integración) figuran como no iniciadas, por lo que la canalización completa no está operativa según la propia documentación.
- La licencia es tri-licencia (BSL-1.1, AGPL-3.0 o MPL-2.0); las tres prohíben la redistribución como SaaS en la nube sin divulgación del código fuente, lo que condiciona el uso comercial en servicios gestionados.
- La model card mezcla varios idiomas (inglés, chino, árabe y japonés) sin declarar idiomas soportados de forma oficial, lo que puede dificultar la localización.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad científica del pipeline; la validez de los resultados bayesianos dependerá de los priors y del modelo Stan concretos que se implementen.
- El uso en producción biológica o clínica exigiría validación independiente: el propio diseño insiste en no reclamar ingesta verificada sin los bytes de origen y en no crear resultados de modelo solo porque un proceso se haya programado.
- No hay descargas registradas ni pipeline declarado en Hugging Face, lo que sugiere un proyecto en fase temprana y sin adopción verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/bio-semantics
- Código fuente en GitHub: https://github.com/SNAPKITTYWEST/bio-semantics
- Licencia BSL-1.1: https://opensource.org/licenses/BSL-1.0
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0
- Licencia MPL-2.0: https://www.mozilla.org/en-US/MPL/2.0/
- Stan: https://mc-stan.org
- MiniZinc: https://www.minizinc.org
- Python: https://python.org
