# Wuzbak/qubit_ansatz_expert

## Resumen

`Wuzbak/qubit_ansatz_expert` no es un modelo de pesos entrenados, sino la definicion de un agente (un "charter") del ecosistema AxiomZero, publicado por el usuario Wuzbak en Hugging Face. El artefacto versionado es un fichero de definicion en JSONC (`agent.jsonc`) acompanado de un manifiesto con su hash SHA-256 (`MANIFEST.json`), de modo que la copia publicada puede verificarse frente a la que realmente se ejecuta.

El agente se presenta como un "PsiCat domain expert" para el Braided Qubit Ansatz Studio: cubre la exportacion de listas de puertas Ry y CNOT, la resimulacion independiente que las verifica y la interpretacion de que demuestra y que no demuestra un circuito resimulado. La libreria declarada es `axiomzero-agent` y la licencia es `other`, con nombre `defensive-public-commons`.

Su relevancia es acotada: no hay pesos, no hay arquitectura neuronal declarada y no hay datos de rendimiento. Debe tratarse como una definicion de agente reproducible, no como un modelo de lenguaje evaluable con benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (definicion de agente en JSONC; no se declaran pesos ni arquitectura neuronal) |
| Parametros totales | No disponible (no hay pesos entrenados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` — `defensive-public-commons` |
| Formato de pesos | No aplica: `agent.jsonc` (definicion) y `MANIFEST.json` (hash SHA-256) |

## Arquitectura y entrenamiento

La model card indica explicitamente que se trata de "an agent's definition, not trained weights": los agentes de AxiomZero son charters, y el artefacto que los define es el texto de la definicion, que es lo que se versiona. Por tanto, no existe una arquitectura de red neuronal descrita, ni numero de parametros, ni proceso de entrenamiento, ni datos de preentrenamiento, ni fases de ajuste (RLHF, DPO u otras).

El unico mecanismo tecnico documentado es la integridad del artefacto: el repositorio incluye `agent.jsonc` (la definicion, copiada literalmente de la fuente que la ejecuta) y `MANIFEST.json` con su SHA-256, lo que permite comprobar que la copia alojada en Hugging Face coincide con la que se ejecuto. La libreria asociada es `axiomzero-agent`, y el agente se ejecuta en el sitio del proyecto (axiomzerospc.org) con un twin en Hugging Face Spaces.

## Capacidades

- Experto de dominio declarado para el Braided Qubit Ansatz Studio.
- Exportacion de listas de puertas cuanticas Ry y CNOT.
- Resimulacion independiente del circuito exportado para verificarlo.
- Interpretacion del alcance de la evidencia: que establece y que no establece una resimulacion de circuito.
- Etiquetado como agente (`agent`) y con la etiqueta `braid` en los metadatos del repositorio.
- No se declaran capacidades de generacion de texto general, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso fuera del dominio descrito.

## Casos de uso

- Verificacion de exportaciones de circuitos: el agente revisa una lista de puertas Ry y CNOT generada por el estudio y comprueba que la resimulacion independiente produce el resultado esperado, detectando discrepancias entre la exportacion y la simulacion.
- Auditoria de reproducibilidad de agentes: gracias a `MANIFEST.json`, un equipo puede comprobar que la definicion del agente que ejecuta en produccion coincide bit a bit con la version publicada en Hugging Face.
- Documentacion de alcance metodologico: el agente sirve para explicar, en un contexto de investigacion, que una resimulacion de circuito valida la exportacion pero no constituye una validacion fisica del dispositivo cuantico.
- Integracion en el flujo del Braided Qubit Ansatz Studio: el charter actua como pieza de dominio dentro de la plataforma AxiomZero, consumida por la libreria `axiomzero-agent` en lugar de como modelo invocado por API.
- Control de versiones de comportamiento: al ser el texto de la definicion el artefacto versionado, los cambios de comportamiento del agente se revisan como diffs de texto, lo que facilita la trazabilidad en entornos de investigacion.
- Despliegue de referencia en Spaces: el twin alojado en Hugging Face Spaces permite contrastar el comportamiento del agente publicado frente a la instancia principal en axiomzerospc.org.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. Al no existir pesos entrenados, no hay requisito de memoria de GPU asociado al artefacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica al artefacto publicado; el agente se ejecuta en la plataforma AxiomZero (axiomzerospc.org) y en su twin de Hugging Face Spaces, cuyos requisitos no se detallan.
- Opciones de despliegue: ejecucion mediante la libreria `axiomzero-agent` a partir de `agent.jsonc`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una definicion sin pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El artefacto es una definicion de agente en JSONC sin pesos, por lo que no es comparable en parametros, contexto o rendimiento con modelos de lenguaje de la misma categoria. Como referencia del mismo ecosistema solo se cita el twin del proyecto en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`), que no es un modelo alternativo sino un despliegue del mismo proyecto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos, no genera texto de forma autonoma y no puede evaluarse con benchmarks estandar (MMLU, HumanEval, GSM8K u otros).
- Alcance de dominio muy restringido: el charter cubre la exportacion Ry/CNOT, su resimulacion y la interpretacion de esa evidencia; fuera de ese ambito no hay capacidades declaradas.
- La resimulacion de un circuito no equivale a validacion fisica del hardware cuantico; la propia definicion del agente incide en distinguir que establece y que no establece.
- Licencia `defensive-public-commons` (campo `license: other`): no es una licencia OSI estandar, por lo que deben revisarse sus terminos antes de cualquier uso comercial o redistribucion.
- Repositorio sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas declarados.
- Fechas de creacion y actualizacion registradas como 2026-12-24, posteriores a la fecha habitual de consulta; conviene verificar la integridad del repositorio frente a `MANIFEST.json`.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad, al no existir un modelo subyacente descrito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/qubit_ansatz_expert
- Twin del proyecto en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
