# Wuzbak/founding_fathers_expert

## Resumen

Wuzbak/founding_fathers_expert es, segun su propia model card, una definicion de agente y no un modelo de pesos entrenados: el artefacto versionado es un fichero de texto (`agent.jsonc`) que describe una charter de agente, acompanado de un `MANIFEST.json` con su hash SHA-256 para verificar integridad. El autor, Wuzbak, lo publica bajo la libreria y el ecosistema propios `axiomzero-agent`, con las etiquetas `axiomzero`, `agent` y `braid`.

El agente se presenta como un "PsiCat domain expert for the Founding Fathers surface", es decir, un experto de dominio centrado en la biografia cientifica de Theodor Kaluza y Oskar Klein, el origen de la quinta dimension entre 1919 y 1926 y la conexion de esa historia con el framework "Unitary Manifold". Su proposito declarado es separar lo que afirma el registro historico de lo que el framework construyo posteriormente sobre el.

Su relevancia es limitada fuera de ese ecosistema: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, no declara pipeline ni idiomas y no incluye informacion sobre arquitectura, parametros o contexto. Se trata, por tanto, de un artefacto de configuracion de agente cuya utilidad depende por completo del runtime AxiomZero, no de un modelo evaluable en terminos de benchmarks o recursos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de pesos; es una definicion de agente en `agent.jsonc`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (`license: other`) |
| Formato de pesos | no disponible (el artefacto es texto JSONC mas `MANIFEST.json` con SHA-256) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red neuronal, ya que la model card indica explicitamente que se trata de "an agent's definition, not trained weights". El mecanismo declarado es que los agentes de AxiomZero son charters: aquello que los define es el texto, y por eso es el texto lo que se versiona. El repositorio incluye dos ficheros: `agent.jsonc`, con la definicion extraida literalmente de la fuente que la ejecuta, y `MANIFEST.json`, con el hash SHA-256 que permite demostrar que la copia publicada coincide con la que se ejecuto.

No se informa de datos de entrenamiento, numero de tokens, composicion del dataset ni de tecnicas como RLHF o DPO, como corresponde a un artefacto sin pesos. La unica especializacion declarada es de dominio: biografia cientifica de Kaluza y Klein (1919-1926), origen de la quinta dimension y su relacion con el Unitary Manifold, con la restriccion explicita de distinguir el registro historico de las elaboraciones posteriores del framework.

## Capacidades

- Actuacion como experto de dominio en la historia del origen de la quinta dimension (Kaluza, Klein, periodo 1919-1926).
- Separacion explicitada entre lo que afirma el registro historico y lo que anade el framework Unitary Manifold.
- Integracion en el runtime AxiomZero como charter de agente (etiquetas `axiomzero-agent`, `agent`, `braid`).
- Verificabilidad de la definicion mediante el hash SHA-256 publicado en `MANIFEST.json`.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Consulta historica del periodo Kaluza-Klein: el agente puede responder preguntas sobre la genesis de la quinta dimension entre 1919 y 1926 dentro del entorno AxiomZero, con la salvedad declarada de separar historia y elaboracion del framework.
- Auditoria de textos del framework Unitary Manifold: el charter permite contrastar que afirmaciones son atribuibles al registro historico y cuales son constructos posteriores del marco conceptual.
- Verificacion de integridad en despliegue: el `MANIFEST.json` con SHA-256 permite comprobar en un pipeline que la definicion desplegada coincide exactamente con la version publicada en Hugging Face.
- Demostracion de la arquitectura de charters de AxiomZero: sirve como ejemplo versionable de agente sin pesos, util para documentar o ensenar el diseno del sistema a terceros.
- Despliegue web a traves del espacio asociado: el agente esta pensado para ejecutarse en https://axiomzerospc.org o en su gemelo https://huggingface.co/spaces/Wuzbak/axiomzero-webspace, por lo que su uso practico se canaliza por esa interfaz.
- Versionado y trazabilidad de expertos de dominio: el modelo de charter en texto con manifiesto de hash es reutilizable como patron para versionar otros expertos del mismo ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no contiene pesos; solo un fichero `agent.jsonc` y un `MANIFEST.json` de hashes.
- GPU recomendadas: no disponibles.
- Ejecucion en GPU de consumo: no aplica en tanto no haya pesos que cargar; el coste de computo corresponde al modelo subyacente del runtime AxiomZero, que no se documenta en la model card.
- Opciones de despliegue: runtime propietario AxiomZero, servido en https://axiomzerospc.org y en el espacio gemelo de Hugging Face https://huggingface.co/spaces/Wuzbak/axiomzero-webspace. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/founding_fathers_expert | no disponible (definicion de agente sin pesos) | no disponible | no disponible (sin benchmarks) | defensive-public-commons | Hugging Face, 0 descargas, 0 likes |
| Modelos comparables de agentes en formato charter | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado modelos comparables en la informacion disponible; la categoria de artefacto (charter de agente sin pesos publicada bajo un runtime propietario) no tiene equivalentes documentados en los datos proporcionados.

## Limitaciones y advertencias

- No es un modelo de pesos: no puede cargarse ni inferirse de forma autonoma con herramientas convencionales; requiere el runtime AxiomZero.
- No hay datos publicados de arquitectura, parametros, contexto, cuantizacion ni idiomas, lo que impide cualquier evaluacion cuantitativa.
- Ausencia total de benchmarks: no existe evidencia publicada de calidad, latencia o seguridad del comportamiento del agente.
- Dominio muy restringido: la pericia declarada se limita a la biografia cientifica de Kaluza y Klein, el origen de la quinta dimension (1919-1926) y su lectura desde el Unitary Manifold; fuera de ese tema no hay capacidades documentadas.
- Riesgo de confundir registro historico con elaboracion del framework: el propio autor advierte que el agente debe separar ambas cosas, lo que indica un riesgo real de mezcla si el charter no se aplica con rigor.
- Licencia `defensive-public-commons` bajo `license: other`: no se ha publicado el texto completo en la informacion disponible, por lo que las condiciones exactas de uso comercial y redistribucion deben verificarse antes de cualquier despliegue en produccion.
- Sin soporte ni comunidad: 0 descargas, 0 likes y sin pipeline declarado en Hugging Face; no hay historial de mantenimiento que garantice actualizaciones.
- El repositorio no contiene demos, papers ni documentacion adicional; la unica referencia de ejecucion son las dos URL del ecosistema AxiomZero.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/founding_fathers_expert
- Sitio AxiomZero: https://axiomzerospc.org
- Espacio gemelo en Hugging Face: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
