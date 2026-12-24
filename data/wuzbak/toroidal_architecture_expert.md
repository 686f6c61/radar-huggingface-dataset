# Wuzbak/toroidal_architecture_expert

## Resumen

`Wuzbak/toroidal_architecture_expert` no es un modelo con pesos entrenados, sino un agente definido mediante una carta en texto (charter) que se versiona como artefacto. Lo publica el autor Wuzbak dentro del framework AxiomZero, cuya librería asociada es `axiomzero-agent`, y se describe como un expert de dominio "PsiCat" centrado en la lectura Toroidal Flow: leer todo el webspace como una arquitectura de flujo de información, con cuatro capas separadas, doce piezas de evidencia de código fuente y un plan en el que cada fase nombra su propio revert. El enfoque declarado es análisis, no integración.

El repositorio contiene dos ficheros: `agent.jsonc`, con la definición literal del agente tal como se ejecuta en producción, y `MANIFEST.json`, con su SHA-256 para poder verificar que la copia publicada coincide con la que se ejecutó. La licencia es `defensive-public-commons` (identificador `other`). Con 0 descargas y 0 likes en el momento de la consulta y creado el 24 de diciembre de 2026, se trata de una publicación muy reciente y de un artefacto no convencional frente a los checkpoints habituales.

Su relevancia es conceptual y de evaluación de riesgos: documenta un formato alternativo de distribución de agentes basado en definiciones textuales verificables por hash, en lugar de pesos binarios. Para cualquier uso práctico hay que tener en cuenta que los datos técnicos propios de un modelo (arquitectura, parámetros, contexto, cuantizaciones) no están disponibles en la información publicada, porque el artefacto no los contiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de definición textual de agente, sin pesos entrenados) |
| Parametros totales | no aplica / no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | defensive-public-commons (identificador `other`) |
| Formato de pesos | no disponible; los ficheros publicados son `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de red, datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO. El autor indica explícitamente que el artefacto es "an agent's definition, not trained weights": lo versionado es el texto de la carta del agente, no un checkpoint.

La innovación técnica declarada está en el mecanismo de distribución y verificación: la definición vive en `agent.jsonc` y su integridad se comprueba mediante el SHA-256 registrado en `MANIFEST.json`. El agente se describe con un alcance de dominio propio ("PsiCat", lectura Toroidal Flow) que separa cuatro capas, referencia doce piezas de evidencia de código fuente y planifica por fases con revert explícito por fase. El repositorio se asocia a la librería `axiomzero-agent` y se ejecuta en el espacio web `axiomzerospc.org` junto con su twin en Hugging Face Spaces.

## Capacidades

- Análisis de dominio sobre el "Toroidal Flow": lectura del webspace como arquitectura de flujo de información.
- Separación explícita de cuatro capas de información en su análisis.
- Trazabilidad de evidencia: doce piezas de evidencia de código fuente citadas como soporte.
- Planificación por fases con indicación del revert correspondiente en cada fase.
- Encuadre declarado de "análisis, no integración": el agente no está descrito para ejecutar cambios sobre sistemas.
- Verificación de integridad por hash SHA-256 a través de `MANIFEST.json`.
- Soporte de tool calling, función calling, agentes multi-paso genéricos, capacidades multilingües, modo de razonamiento visible, visión o audio: no disponible en la información publicada.

## Casos de uso

- Auditoría de trazabilidad de documentación técnica: usar `MANIFEST.json` para comprobar que la definición del agente publicada coincide bit a bit con la que se ejecuta en `axiomzerospc.org`, útil en procesos de cumplimiento interno.
- Análisis de arquitecturas de flujo de información: aplicar la lectura Toroidal Flow con cuatro capas separadas a un conjunto de páginas o repositorios para producir un informe estructurado de qué información circula y entre qué capas.
- Revisión de planes de cambio con reversión garantizada: el agente produce planes en los que cada fase nombra su propio revert, adecuado como borrador previo a cambios en entornos con requisito de rollback documentado.
- Recopilación de evidencia fuente: para tareas de investigación interna donde se exige citar doce piezas concretas de código fuente en lugar de afirmaciones sin respaldo.
- Versionado de agentes en pipelines de confirmación continua: al ser una definición textual con hash, `agent.jsonc` se puede validar y diffear como código en un pipeline, sin manejo de artefactos binarios grandes.
- Estudio de formatos de distribución de agentes: como referencia comparada frente a checkpoints tradicionales en trabajos sobre reproducibilidad de agentes y verificación de origen.
- Integración en producción con tool calling o agentes autónomos: no disponible en la información publicada, ya que no se documentan capacidades de invocación de herramientas ni soporte idiomático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El artefacto no incluye pesos; el consumo dependerá del modelo base con el que se ejecute la definición del agente, que no se especifica.
- GPU recomendadas: no disponible. No se documenta ningún modelo base ni requisito de acelerador.
- Cabe en GPU de consumo: no disponible, al no haber pesos ni modelo base declarados.
- Opciones de despliegue: ejecución a través de la librería `axiomzero-agent` y de los espacios web enlazados (`axiomzerospc.org` y el twin en Hugging Face Spaces); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables disponibles en la información proporcionada. La categoría del artefacto (definición textual de agente verificada por hash) no se corresponde con la de checkpoints de parámetros publicados, por lo que no se ofrece comparación con modelos de parámetros o contexto comparables.

| Aspecto | `Wuzbak/toroidal_architecture_expert` | Alternativas comparables |
|---|---|---|
| Tipo de artefacto | Definición de agente en texto (`agent.jsonc`) | No disponible |
| Pesos | No incluye | No disponible |
| Parámetros / contexto | No disponible | No disponible |
| Licencia | defensive-public-commons (`other`) | No disponible |
| Descargas / likes | 0 / 0 | No disponible |

## Limitaciones y advertencias

- No es un modelo desplegable por sí mismo: sin pesos ni modelo base declarado, no se puede inferir con él sin la infraestructura del framework `axiomzero-agent`.
- Ausencia total de especificaciones: no hay datos de arquitectura, parámetros, contexto, cuantizaciones ni idiomas, lo que impide cualquier dimensionamiento de hardware o evaluación de calidad.
- Licencia `defensive-public-commons` con identificador `other`: las condiciones exactas de uso comercial, redistribución y modificación no están disponibles en la información proporcionada; en ausencia de texto de licencia consultable, no debe asumirse uso comercial permitido.
- Riesgo de alucinación: no evaluado ni documentado; el agente declara citar doce piezas de evidencia de código fuente, pero no hay verificación independiente publicada de ese comportamiento.
- Soporte de idiomas no disponible, por lo que no se puede garantizar calidad en castellano ni en otros idiomas.
- Alcance deliberadamente limitado: el propio autor define el agente como análisis y no integración, así que no debe esperarse de él ejecución de cambios sobre sistemas.
- Artefacto recién publicado (24 de diciembre de 2026) con 0 descargas y 0 likes: sin adopción ni validación por la comunidad.
- Sesgos conocidos: no disponible.
- La verificación de integridad por SHA-256 en `MANIFEST.json` solo garantiza coincidencia con el original si el original es de confianza; por sí sola no aporta garantías de seguridad.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/Wuzbak/toroidal_architecture_expert
- Espacio principal: https://axiomzerospc.org
- Twin en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
