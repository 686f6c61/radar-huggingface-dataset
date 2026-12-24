# Wuzbak/encryption_expert

## Resumen

`Wuzbak/encryption_expert` es un artefacto de tipo agente publicado por el usuario Wuzbak dentro del proyecto AxiomZero, etiquetado como `axiomzero-agent`, `agent` y `braid`. No se trata de un modelo de lenguaje con pesos entrenados: la propia model card indica explicitamente que es "la definicion de un agente, no pesos entrenados" (charter), de modo que el artefacto versionado es el texto de definicion y no una red neuronal. El dominio declarado es criptografia post-cuantica aplicada a un banco de pruebas de cifrado ("Encryption Testbench") de PsiCat.

El repositorio contiene dos ficheros: `agent.jsonc`, con la definicion literal del agente tal y como la ejecuta su fuente, y `MANIFEST.json`, con su hash SHA-256 para verificar que la copia publicada coincide con la que se ejecuto. No hay informacion sobre arquitectura, numero de parametros, ventana de contexto, cuantizacion ni idiomas, ya que el objeto publicado no es un modelo de pesos.

La relevancia del artefacto es acotada: sirve como ejemplo de empaquetado reproducible de un agente basado en texto (definicion + manifiesto de integridad) y como pieza de un proyecto concreto (AxiomZero / PsiCat), no como modelo evaluable para tareas generales de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de pesos; es una definicion de agente en texto, `agent.jsonc`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (declarada como `license: other`, `license_name: defensive-public-commons`) |
| Formato de pesos | no disponible; los artefactos son `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado. El artefacto es un "charter": un fichero de definicion en formato JSONC (`agent.jsonc`) que describe el comportamiento del agente, acompanado de un `MANIFEST.json` con el SHA-256 del fichero para trazabilidad. La libreria declarada es `axiomzero-agent` y las etiquetas incluyen `axiomzero`, `agent` y `braid`.

El dominio funcional descrito en la model card abarca criptografia post-cuantica leida "desde la evidencia", una biblioteca etiquetada por clase de evidencia, comprobaciones conocidas (known-answer) y de manipulacion (tamper) ejecutadas en navegador, el alcance real de las cadenas de integridad de la propia aplicacion, y la distincion entre un hash rodante (rolling hash) y un cifrado real. No se documentan datos de entrenamiento, tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Definicion de rol de experto de dominio en criptografia post-cuantica y evaluacion de evidencias dentro del banco de pruebas de cifrado de PsiCat.
- Clasificacion de una biblioteca criptografica por clase de evidencia.
- Soporte conceptual para comprobaciones known-answer y de manipulacion (tamper) ejecutadas en el navegador.
- Analisis del alcance de proteccion de las cadenas de integridad de la aplicacion anfitriona.
- Explicacion de por que un hash rodante no constituye cifrado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible (la etiqueta `agent` aparece, pero no se detalla el mecanismo de orquestacion).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Auditoria de evidencias criptograficas: el agente esta definido para leer resultados de criptografia post-cuantica "desde la evidencia", por lo que encaja en flujos donde cada afirmacion debe ir acompanada de la prueba que la respalda.
- Clasificacion de bibliotecas criptograficas: asignar a cada primitiva o implementacion una clase de evidencia dentro de una biblioteca etiquetada, util para inventariar dependencias criptograficas de un proyecto.
- Verificacion de vectores known-answer: ejecutar y contrastar pruebas de respuesta conocida en navegador para validar implementaciones antes de integrarlas.
- Pruebas de manipulacion (tamper): comprobar si una modificacion del artefacto o del dato es detectada por la cadena de integridad y documentar el resultado.
- Revision de la cadena de integridad de una aplicacion web: explicar que protege y que no protege el mecanismo de integridad propio de la aplicacion anfitriona, evitando falsas garantias de seguridad.
- Formacion o divulgacion tecnica: usar la definicion para explicar de forma reproducible por que un rolling hash no es un cifrado y que implicaciones tiene confundirlos.
- Trazabilidad de definiciones de agentes: el par `agent.jsonc` + `MANIFEST.json` permite demostrar que la definicion publicada coincide con la que se ejecuto, un caso de uso de cadena de custodia para despliegues de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto no contiene pesos, por lo que no consume VRAM por si mismo. El consumo dependera del modelo generativo que ejecute el charter, que no se especifica.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible por ausencia de pesos y de modelo base declarado.
- Opciones de despliegue: la libreria declarada es `axiomzero-agent`; se indica que se ejecuta en `https://axiomzerospc.org` y en el Space gemelo `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wuzbak/encryption_expert | Definicion de agente (`agent.jsonc` + `MANIFEST.json`) | no aplica | no disponible | no disponible | defensive-public-commons | Hugging Face, 0 descargas, 0 likes |
| Modelos de criptografia post-cuantica con pesos | Modelo de lenguaje | no disponible | no disponible | no disponible | no disponible | no disponible |
| Agentes basados en prompt/charter (genericos) | Definicion en texto | no aplica | depende del modelo anfitrion | no disponible | variable | variable |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no puede evaluarse con metricas de modelo (perplejidad, MMLU, HumanEval) ni desplegarse como pesos; su comportamiento depende integramente del sistema que interpreta el charter.
- La model card no documenta el modelo base, el orquestador ni las herramientas concretas disponibles, lo que impide estimar su rendimiento real.
- Sin datos de sesgos, alucinacion o cobertura idiomatica; no disponible.
- La licencia `defensive-public-commons` se declara como `other`: no se detallan en la informacion disponible los terminos exactos para uso comercial, redistribucion o modificacion. Debe revisarse el texto licenciatario antes de cualquier uso en produccion.
- El repositorio presenta 0 descargas y 0 likes y fue creado y actualizado el 2026-12-24, por lo que no hay evidencia de uso ni de validacion por terceros.
- El dominio declarado (criptografia post-cuantica, integridad) es sensible: las afirmaciones del agente no deben tomarse como sustituto de una auditoria criptografica formal.
- No hay informacion sobre el pipeline (`Pipeline: no disponible`) ni sobre idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/encryption_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
