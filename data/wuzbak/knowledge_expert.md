# Wuzbak/knowledge_expert

## Resumen

`Wuzbak/knowledge_expert` no es un modelo de pesos entrenados, sino una definicion de agente publicada dentro del ecosistema AxiomZero por el usuario Wuzbak. El repositorio versiona un fichero de configuracion (`agent.jsonc`) junto con su manifiesto SHA-256 (`MANIFEST.json`), de modo que el artefacto desplegado pueda verificarse frente a la copia que realmente se ejecuta. Su proposito declarado es actuar como experto de dominio PsiCat sobre las superficies de referencia del sistema.

El agente describe su ambito de conocimiento: un centro de conocimiento con un lector de 302 entradas, una monografia con fidelidad de ecuaciones, doce dominios de biblioteca, tres libros, cinco estanterias de referencia de escritorio y tres bases temporales de cronometro. La libreria declarada es `axiomzero-agent` y la licencia es `defensive-public-commons`, registrada en Hugging Face bajo la etiqueta generica `other`.

Es relevante como ejemplo de un patron de publicacion poco habitual: agentes definidos por su carta o constitucion textual en lugar de por pesos, lo que permite auditar y reproducir el comportamiento del agente a partir de un fichero legible. No se dispone de datos sobre arquitectura, tamano, contexto ni rendimiento, por lo que esta ficha se limita a documentar el artefacto realmente publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el artefacto es una definicion de agente en texto, no un modelo de pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | `defensive-public-commons` (registrada en Hugging Face como `other`) |
| Formato de pesos | No aplica; el repositorio contiene `agent.jsonc` y `MANIFEST.json` (JSONC y JSON) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado al repositorio. Segun la model card, los agentes de AxiomZero son cartas o constituciones: el artefacto que determina su comportamiento es el texto de la definicion, y por eso es ese texto el que se versiona. El fichero `agent.jsonc` contiene la definicion copiada verbatim de la fuente que lo ejecuta, mientras que `MANIFEST.json` guarda su hash SHA-256 para demostrar que la copia publicada coincide con la que se puso en produccion.

La libreria declarada es `axiomzero-agent`, con etiquetas `axiomzero`, `agent` y `braid`. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, porque el artefacto no es un modelo entrenado. Cualquier capacidad de generacion proviene del modelo subyacente sobre el que se ejecute la definicion, que no se especifica en la informacion disponible.

## Capacidades

- Actuacion como experto de dominio PsiCat sobre las superficies de referencia de AxiomZero.
- Cobertura de un centro de conocimiento con lector de 302 entradas.
- Manejo de una monografia con fidelidad de ecuaciones.
- Cobertura de doce dominios de biblioteca, tres libros, cinco estanterias de referencia de escritorio y tres bases temporales de cronometro.
- Soporte de tool calling y function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponible.

## Casos de uso

- Definicion de un asistente de consulta documental: el agente puede configurarse para responder preguntas sobre las 302 entradas del centro de conocimiento, limitando las respuestas a su ambito declarado.
- Replicacion de una monografia tecnica con ecuaciones: su descripcion de fidelidad de ecuaciones sugiere su uso como interfaz de consulta sobre formulas, siempre que la implementacion de la libreria `axiomzero-agent` reenvie el contenido al modelo apropiado.
- Navegacion de una biblioteca de doce dominios: el agente puede enrutar consultas a cada dominio segun la configuracion de la carta.
- Auditoria y verificacion de integridad: `MANIFEST.json` permite comprobar por SHA-256 que la definicion desplegada en `axiomzerospc.org` coincide con la publicada en Hugging Face, lo que encaja en flujos de control de cambios y cumplimiento.
- Experimentacion con agentes basados en constitucion textual: util como referencia para investigadores que quieran comparar el patron "agente como carta versionada" frente a agentes basados en pesos.
- Despliegue de referencia en el espacio web AxiomZero: disponible a traves de `axiomzerospc.org` y su gemelo en Hugging Face Spaces.
- Gestion de calculo temporal con tres bases de tiempo: si la carta define las reglas de conversion entre bases, el agente puede aplicarlas como parte de su dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos.
- GPU recomendadas: no disponible. Los requisitos dependeran del modelo subyacente que ejecute el agente dentro de la libreria `axiomzero-agent`, que no se especifica.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria `axiomzero-agent` del ecosistema AxiomZero; el autor indica ejecucion en `https://axiomzerospc.org` y en el Space gemelo `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion publicada no identifica modelos comparables de la misma categoria (definiciones de agente en texto versionado frente a modelos de pesos) ni ofrece metricas que permitan compararlo con alternativas.

## Limitaciones y advertencias

- Es un agente definido por texto, no un modelo de pesos: no puede ejecutarse por si solo en herramientas como vLLM o llama.cpp.
- La model card no documenta el modelo subyacente, por lo que no se conocen sus sesgos, riesgo de alucinacion ni idiomas.
- La licencia `defensive-public-commons` no es una licencia estandar de codigo abierto; antes de cualquier uso comercial debe revisarse el texto completo de la licencia, que no se incluye en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere un artefacto muy reciente o poco validado por la comunidad.
- Los ambitos declarados (302 entradas, doce dominios, tres libros, cinco estanterias, tres bases temporales) no estan documentados en detalle en la model card; su contenido efectivo solo puede verificarse en `agent.jsonc`.
- No se avala con datos publicados la fidelidad de ecuaciones ni la exactitud de las respuestas del agente.
- La disponibilidad depende de `axiomzerospc.org` y del Space gemelo; si estos dejan de funcionar, el artefacto sigue siendo legible pero no ejecutable desde el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/knowledge_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio de ejecucion: https://axiomzerospc.org
