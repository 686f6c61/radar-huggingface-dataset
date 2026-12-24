# Wuzbak/accessibility_expert

## Resumen

`Wuzbak/accessibility_expert` es un repositorio de Hugging Face que no contiene pesos entrenados de un modelo de lenguaje, sino la definición declarativa de un agente. El autor, Wuzbak, lo describe explicitamente como una "constitucion y carta" del agente: el artefacto que lo define es el archivo de texto `agent.jsonc`, copiado literalmente de la fuente que lo ejecuta, y no un checkpoint.

El agente se presenta como un "PsiCat concern expert for accessibility": recorre paginas web para auditar contraste, visibilidad del foco, alcanzabilidad por teclado, tamano de objetivos tactiles, cumplimiento de motion reducido, texto alternativo y orden de encabezados, e informa del elemento y la clase CSS concretos que fallan. La libreria declarada es `axiomzero-agent` y el marco conceptual es el "braid" de AxiomZero, que evalua una afirmacion mediante cinco hebras con autoridad deliberadamente desigual.

Es relevante ahora por su caracter de registro versionable y verificable: el repositorio incluye `MANIFEST.json` con el SHA-256 de `agent.jsonc` para demostrar que la copia publicada es la que se ejecuto, y se publica para que la existencia del agente no dependa de que el espacio web del autor siga en linea. No se publican datos de arquitectura, parametros, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal: definicion declarativa de agente, archivo `agent.jsonc`) |
| Parametros totales | no disponible (el repositorio no contiene pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (campo `license: other`, `license_name: defensive-public-commons`) |
| Formato de pesos | no aplica: no hay pesos; se publican `agent.jsonc` y `MANIFEST.json` con su SHA-256 |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado. El repositorio contiene la definicion del agente en `agent.jsonc`, copiada literalmente de la fuente en ejecucion, y un `MANIFEST.json` con el hash SHA-256 del archivo para permitir la verificacion de integridad. La libreria asociada es `axiomzero-agent`.

La innovacion tecnica declarada es el modelo de evaluacion "braid" de AxiomZero, que lee una afirmacion a traves de cinco hebras con autoridad deliberadamente desigual: la hebra que fundamenta no puede bloquear y la que bloquea no puede fundamentar; los acuerdos entre hebras se cuentan pero no se acreditan, y la ausencia de una hebra reduce el techo de confianza en lugar de interpretarse como consenso. No se proporcionan datos de entrenamiento, tokens, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Auditoria de accesibilidad web sobre paginas: barrido de contraste, visibilidad del foco, alcanzabilidad por teclado, tamano de objetivos tactiles, cumplimiento de `prefers-reduced-motion`, texto alternativo y orden de encabezados.
- Informe localizado de fallos: indica el elemento concreto y la clase CSS que incumple, no solo un resumen agregado.
- Evaluacion con el mecanismo "braid" de cinco hebras y autoridad asimetrica entre ellas.
- Trazabilidad: cada afirmacion producida en el espacio web o en su gemelo esta sujeta a recibo ("receipt-gated").
- Versionado verificable del agente mediante el manifiesto con SHA-256.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o capacidades de agente autonomo: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de accesibilidad en pipelines de CI/CD: el agente puede incorporarse como paso de revision sobre las paginas generadas y reportar el elemento y la clase que incumplen contraste, foco o texto alternativo, de forma que el fallo se localice sin revision manual.
- Revision de plantillas y componentes de diseño: al informar de la clase CSS implicada, permite corregir el componente de forma sistematica y no solo la instancia concreta.
- Control de regresiones en un design system: el barrido de contraste, orden de encabezados y tamano de objetivos tactiles sirve para detectar cambios que rompen requisitos ya cumplidos entre versiones.
- Cumplimiento de motion reducido: el agente comprueba el respeto a `prefers-reduced-motion`, util en productos con animaciones y requisitos de accesibilidad para usuarios con sensibilidad vestibular.
- Verificacion de alcanzabilidad por teclado en formularios y menus: la comprobacion de foco y orden de tabulacion se aplica antes de publicar flujos de compra, registro o navegacion.
- Trazabilidad de auditorias: gracias al `MANIFEST.json` con SHA-256 de `agent.jsonc`, una organizacion puede demostrar que la version del agente usada en una auditoria es la misma que se ejecuto, lo que encaja en procesos de cumplimiento.
- Versionado de politicas de revision: al tratarse de una definicion en texto, los cambios en los criterios de accesibilidad del agente pueden revisarse mediante diff en un repositorio Git.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos y no ejecuta por si mismo.
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no aplica; no hay pesos que cargar.
- Despliegue: el agente no se ejecuta desde este repositorio. Segun el autor, requiere el espacio web (`https://axiomzerospc.org`) o su gemelo divergente en Hugging Face Spaces (`https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`).
- Latencia y throughput: no disponibles.
- Dependencia de red: la ejecucion depende de que el espacio web o el twin esten en linea; el repositorio se publica precisamente para que el agente tenga una existencia independiente de esa disponibilidad.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria en la informacion disponible, y el artefacto no es comparable en parametros, contexto ni rendimiento con un modelo de lenguaje o un modelo de vision.

## Limitaciones y advertencias

- No es un modelo: el repositorio contiene una definicion de agente, no checkpoints; no puede cargarse con bibliotecas de inferencia habituales (transformers, vLLM, llama.cpp, Ollama).
- No ejecuta: el autor indica explicitamente que el repositorio es un registro y no un servicio, y que ejecutar el agente requiere el espacio web o el gemelo.
- Dependencia de servicios externos: sin acceso a `axiomzerospc.org` o al Space gemelo no hay ejecucion, aunque el registro permanezca disponible.
- Afirmaciones sujetas a recibo: cada afirmacion producida por el agente en el espacio web o el gemelo esta condicionada a recibo, con lo que las salidas fuera de ese entorno pueden no ser verificables.
- Licencia no estandar: `defensive-public-commons` bajo `license: other`; no se detallan en la informacion disponible las condiciones exactas para uso comercial, redistribucion o modificacion, por lo que deben consultarse antes de un uso en produccion.
- Idiomas: no disponibles; no se puede asumir soporte multilingue en los informes de accesibilidad.
- Sesgos: no disponibles; no hay evaluacion publicada de sesgos ni de cobertura de criterios de accesibilidad (por ejemplo, WCAG) mas alla de los enumerados en la descripcion.
- Riesgo de alucinacion en los informes: no evaluado en la informacion disponible; al reportar elementos y clases concretos conviene contrastar con el DOM real antes de actuar.
- Idiomas y contexto del propio artefacto: al no existir ventana de contexto ni parametros, no aplican las metricas habituales de longitud de contexto o degradacion por idioma.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el proyecto no muestra evidencia publica de uso ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/accessibility_expert
- Espacio web del proyecto: https://axiomzerospc.org
- Gemelo divergente (Space): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro duradero (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
