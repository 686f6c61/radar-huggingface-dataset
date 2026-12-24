# Wuzbak/on_device_expert

## Resumen

`Wuzbak/on_device_expert` es un repositorio publicado en Hugging Face que no contiene pesos de un modelo entrenado, sino la definicion de un agente. Segun su propia model card, los agentes de AxiomZero son "charters": el artefacto que los define es texto versionado, no un fichero de parametros. El repositorio incluye `agent.jsonc` con la definicion literal y `MANIFEST.json` con su hash SHA-256 para verificar integridad.

El agente se presenta como un "PsiCat domain expert" especializado en el carril de modelos on-device: modelos open-weight lo bastante pequenos para ejecutarse en una pestana del navegador, almacenes de pesos en el dispositivo, las rutas WebGPU y WASM, el modelo propio del navegador y benchmarks que validen afirmaciones de velocidad. Pertenece al ecosistema AxiomZero y se distribuye bajo la licencia `defensive-public-commons`.

Su relevancia es limitada desde el punto de vista de evaluacion de modelos: no hay arquitectura, parametros, contexto ni resultados de benchmarks, porque no es un modelo de lenguaje entrenado. Es util unicamente como referencia documental de un agente basado en prompt dentro del ecosistema AxiomZero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo entrenado; es una definicion de agente en texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (etiquetada como `license: other`) |
| Formato de pesos | no disponible (el repositorio contiene `agent.jsonc` y `MANIFEST.json`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado. El artefacto versionado es una definicion de agente en formato JSONC (`agent.jsonc`), acompanada de un manifiesto (`MANIFEST.json`) con el SHA-256 del fichero, de modo que la copia publicada pueda contrastarse con la copia que se ejecuto.

La libreria declarada es `axiomzero-agent`, y las etiquetas incluyen `axiomzero`, `agent` y `braid`. El agente se describe como experto de dominio en el carril de modelos on-device: modelos open-weight ejecutables en navegador, almacen de pesos local, rutas WebGPU y WASM, modelo nativo del navegador y benchmarking de velocidad. No se proporciona informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas de inferencia.

## Capacidades

- Definicion de agente en texto versionado, no un modelo con capacidades inferenciales propias.
- Especializacion declarada en modelos on-device: modelos pequenos ejecutables en pestana de navegador.
- Cobertura declarada de almacenes de pesos en dispositivo, rutas WebGPU y WASM y modelo propio del navegador.
- Enfoque declarado en benchmarks para validar afirmaciones de velocidad.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible mas alla de la propia definicion de agente.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Documentacion de referencia de un agente AxiomZero: el repositorio sirve para consultar la definicion exacta de un agente publicado y verificar su integridad mediante el SHA-256 de `MANIFEST.json`.
- Auditoria de reproducibilidad: comparar el `agent.jsonc` publicado con la copia que se ejecuta en produccion para demostrar que coinciden.
- Catalogacion de agentes de dominio: usar la ficha como ejemplo de estructura de charter para agentes especializados en un dominio concreto (aqui, modelos on-device).
- Punto de partida para agentes de evaluacion de modelos pequenos: la especializacion declarada en benchmarks de velocidad y modelos ejecutables en navegador puede orientar la redaccion de un agente propio.
- Integracion en el espacio web de AxiomZero: el repositorio enlaza al espacio `Wuzbak/axiomzero-webspace` como gemelo, por lo que puede servir como fuente de configuracion para ese despliegue.
- Referencia de licenciamiento: el uso de `defensive-public-commons` permite estudiar un modelo de licencia restrictiva para agentes publicados abiertamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica al repositorio en si.
- Opciones de despliegue: no disponible; la libreria declarada es `axiomzero-agent` y el espacio asociado es `Wuzbak/axiomzero-webspace`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/on_device_expert | Definicion de agente (`agent.jsonc`) | no disponible | no disponible | defensive-public-commons | Hugging Face |
| Modelos open-weight on-device (categoria referenciada) | Pesos entrenados | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo entrenado: no puede ejecutarse para generar texto, codigo ni razonamiento.
- No se publican parametros, contexto, idiomas ni cuantizaciones, por lo que no es evaluable como modelo de lenguaje.
- La licencia `defensive-public-commons` esta etiquetada como `other`; conviene revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion.
- La fecha de creacion y actualizacion indicada es 2026-12-24, posterior a la mayoria de referencias del ecosistema; conviene verificar la vigencia del contenido.
- No hay informacion sobre sesgos, alucinacion ni limites de idioma porque no hay modelo subyacente documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/on_device_expert
- Espacio gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
