# Wuzbak/safety_security_expert

## Resumen

`safety_security_expert` es un artefacto publicado por el usuario Wuzbak dentro del ecosistema AxiomZero. No se trata de un modelo de lenguaje con pesos entrenados: la propia model card lo define explicitamente como "an agent's definition, not trained weights", es decir, una definicion de agente en forma de charter de texto, versionada como si fuera el modelo. El repositorio contiene un fichero `agent.jsonc` con la definicion literal y un `MANIFEST.json` con su hash SHA-256 para verificar integridad.

El agente se presenta como un "PsiCat domain expert" especializado en superficies de seguridad, inmunidad y defensa: protocolos HILS y recuperacion, deteccion de amenazas y autorreparacion del sistema inmunitario, lecturas de resistencia a inyeccion de prompts y el sandbox de investigacion protegido del Blackcat Navigator. Su relevancia actual es limitada fuera de su ecosistema: no hay pesos, no hay arquitectura de red neuronal declarada, no hay benchmarks y el repositorio registra cero descargas y cero likes en el momento de la consulta.

Al no existir un modelo subyacente identificado en la informacion proporcionada, los campos de arquitectura, parametros, contexto y cuantizacion quedan como no disponibles. La libreria declarada es `axiomzero-agent`, un runtime propietario del proyecto AxiomZero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (definicion de agente en texto, sin pesos entrenados declarados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `defensive-public-commons` (etiqueta `license: other`) |
| Formato de pesos | No disponible; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |
| Libreria / runtime | `axiomzero-agent` |
| Pipeline | No disponible |
| Fecha de creacion | 2026-12-24 |
| Ultima actualizacion | 2026-12-24 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card indica de forma explicita que el artefacto es una definicion de agente ("charter") y no un conjunto de pesos entrenados: lo que se versiona es el texto de la definicion, no un modelo.

Los ficheros publicados son `agent.jsonc`, que contiene la definicion tal cual la ejecuta la fuente original, y `MANIFEST.json`, que almacena el SHA-256 de dicha definicion para poder demostrar que la copia publicada coincide con la que se ejecuto. No se describe ningun mecanismo de entrenamiento, destilacion, cuantizacion ni innovacion tecnica asociada.

## Capacidades

- Definicion de agente orientada a dominios de seguridad, inmunidad y defensa.
- Cobertura declarada de protocolos HILS y procedimientos de recuperacion.
- Deteccion de amenazas y autorreparacion del sistema inmunitario (segun la descripcion del charter).
- Lecturas de resistencia a inyeccion de prompts (injection-resistance readings).
- Integracion con el sandbox de investigacion protegido del Blackcat Navigator.
- Verificabilidad de integridad mediante hash SHA-256 en `MANIFEST.json`.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso mas alla de lo que implique el runtime `axiomzero-agent`.
- No se declaran capacidades multilingues ni idiomas soportados.

## Casos de uso

- Auditoria de integridad de definiciones de agente: el `MANIFEST.json` con SHA-256 permite comprobar que la definicion desplegada coincide bit a bit con la version publicada, util en pipelines de cumplimiento.
- Versionado de charters de seguridad: equipos que gestionan agentes de seguridad pueden tratar el `agent.jsonc` como fuente de verdad y revisar cambios mediante control de versiones.
- Evaluacion de resistencia a inyeccion de prompts: el charter declara lecturas especificas de injection-resistance, aplicables a pruebas de robustez de agentes expuestos a entrada no confiable.
- Simulacion de respuesta y recuperacion (HILS): el agente esta orientado a protocolos de recuperacion, por lo que encaja en ejercicios de tabletop o simulaciones de incidentes dentro del ecosistema AxiomZero.
- Investigacion en sandbox protegido: el Blackcat Navigator actua como entorno aislado para experimentar con el agente sin exponer sistemas productivos.
- Replica del entorno en el Space gemelo: el twin publicado en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`) permite probar el agente en la web de AxiomZero sin despliegue propio.
- Referencia documental para diseno de agentes defensivos: el texto del charter sirve como plantilla de politicas y superficies de actuacion para otros agentes del mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir pesos ni modelo subyacente identificado, no hay metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto no incluye pesos y depende del runtime `axiomzero-agent`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el runtime propietario `axiomzero-agent`; se menciona un despliegue web en `https://axiomzerospc.org` y un twin en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (definiciones de agente en texto versionadas con runtime propio), y el artefacto no es equivalente a un LLM con pesos, por lo que una comparativa con modelos de parametros y contexto comparables no seria homogenea.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos entrenados, por lo que no puede ejecutarse con herramientas estandar de inferencia (transformers, vLLM, llama.cpp).
- Dependencia total del runtime `axiomzero-agent` y del ecosistema AxiomZero; fuera de ese entorno el artefacto es solo texto.
- Ausencia de benchmarks, evaluaciones de seguridad independientes y metricas de rendimiento publicadas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de adopcion ni de revision por terceros.
- Licencia `defensive-public-commons` con etiqueta `license: other`: las condiciones exactas de uso comercial y redistribucion no estan detalladas en la informacion disponible y deben consultarse en la fuente original.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no evaluables sin pesos ni evaluaciones publicadas.
- El contenido del charter (`agent.jsonc`) no se ha inspeccionado en esta ficha; las capacidades descritas provienen de la descripcion del autor y deben verificarse antes de uso en produccion.
- Fecha de creacion y actualizacion en 2026-12-24: artefacto muy reciente y sin historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/safety_security_expert
- Sitio del proyecto AxiomZero: https://axiomzerospc.org
- Space gemelo (twin): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
