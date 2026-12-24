# Wuzbak/roster_census

## Resumen

`Wuzbak/roster_census` no es un modelo de lenguaje con pesos entrenados, sino la definicion en texto de un agente del ecosistema AxiomZero, publicado como "charter" versionado. El artefacto principal es un fichero `agent.jsonc` que contiene la definicion literal del agente, acompanado de un `MANIFEST.json` con su hash SHA-256 para verificar que la copia publicada coincide con la que se ejecuto.

Su funcion declarada es contar el censo de agentes y detectar expertos cuya "superficie" (surface) ya no existe, informando de lo que no pudo leer en lugar de asumir un censo limpio. Se identifica con el slot `Z74[66]` y pertenece a la libreria `axiomzero-agent`, con etiquetas `axiomzero`, `agent` y `braid`.

La relevancia de esta ficha es limitada para evaluacion de modelos: no hay arquitectura de red neuronal, parametros, contexto ni benchmarks. Se documenta como artefacto de definicion de agente, no como modelo inferible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es una definicion de agente en texto, `agent.jsonc`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (campo `license: other` con `license_name: defensive-public-commons`) |
| Formato de pesos | no aplica; artefactos `agent.jsonc` y `MANIFEST.json` (texto y JSON) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado. El autor describe explicitamente el artefacto como "the definition, not trained weights": los agentes de AxiomZero son charters, y lo que se versiona es el texto de la definicion, no un conjunto de pesos.

El paquete consta de dos ficheros: `agent.jsonc`, con la definicion copiada literalmente de la fuente que la ejecuta, y `MANIFEST.json`, con su SHA-256 para trazabilidad entre la copia publicada y la copia en ejecucion. No se documentan datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas de inferencia.

## Capacidades

- Recuento del censo de agentes del ecosistema AxiomZero.
- Deteccion de expertos cuya superficie ya no existe.
- Reporte explicito de elementos que no pudo leer, en lugar de asumir un censo limpio (comportamiento fail-loud).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues mas alla de su propia funcion de censo.

## Casos de uso

- Auditoria de inventario de agentes: ejecutar el charter para obtener el recuento actual del roster y contrastarlo con el estado esperado antes de desplegar cambios en el ecosistema AxiomZero.
- Deteccion de referencias huerfanas: localizar expertos cuya superficie ya no existe para retirarlos o repararlos antes de que provoquen fallos en cadena.
- Verificacion de integridad de despliegue: comparar el SHA-256 de `MANIFEST.json` con el del `agent.jsonc` en ejecucion para confirmar que la version desplegada es la publicada.
- Trazabilidad y reproducibilidad: versionar la definicion del agente como texto permite revisar cambios en control de versiones y reproducir el comportamiento exacto de una ejecucion pasada.
- Diagnostico de cobertura incompleta: cuando el agente no puede leer parte del roster, el reporte de lo no leido sirve como senal de alerta en pipelines de monitorizacion.
- Documentacion de gobierno de agentes: usar el charter como registro formal de que hace cada agente y bajo que slot (`Z74[66]`) opera, integrable en procesos de revision interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto no es un modelo con pesos y no requiere GPU para su lectura.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: el agente se ejecuta en el entorno AxiomZero (https://axiomzerospc.org) y su gemelo en Hugging Face Spaces (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada, dado que el artefacto es una definicion de agente y no un modelo de lenguaje.

| Criterio | Wuzbak/roster_census | Alternativas |
|---|---|---|
| Tipo de artefacto | Definicion de agente (`agent.jsonc`) | no disponible |
| Parametros | no aplica | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | defensive-public-commons | no disponible |

## Limitaciones y advertencias

- No es un modelo entrenado: no puede usarse para generacion de texto, razonamiento ni ninguna tarea de inferencia fuera de su funcion de censo.
- La licencia `defensive-public-commons` es una licencia personalizada (`license: other`); no se detallan en la informacion disponible los terminos exactos para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de cualquier despliegue.
- No se declaran idiomas soportados ni pipeline en los metadatos de Hugging Face.
- El modelo registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni validacion externa.
- El comportamiento "informa de lo que no pudo leer" implica que un roster incompleto puede pasar desapercibido si el consumidor no revisa explicitamente el reporte de errores.
- Depende del ecosistema AxiomZero y de la disponibilidad de su entorno de ejecucion; no hay evidencia de portabilidad a otros frameworks.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/roster_census
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
