# SZLHOLDINGS/SZLHOLDINGS

## Resumen

La ficha corresponde a la organizacion SZLHOLDINGS en Hugging Face, cuyo repositorio `SZLHOLDINGS/SZLHOLDINGS` no describe un modelo de IA entrenado, sino una tarjeta institucional de infraestructura de procedencia para IA gobernada. Segun la propia model card, la organizacion construye recibos criptograficos de acciones de IA: registros firmados con DSSE y ECDSA-P256, verificables sin conexion, que documentan que hizo un agente autonomo, para que principal, bajo que politica y con que veredicto.

El repositorio se etiqueta como `szl-kind:card-only`, con auditoria `2026-12-21` y licencia Apache 2.0, y no declara pipeline de inferencia ni idiomas soportados. La model card enumera componentes operativos: el stack de recibos en GitHub (`szl-receipts`, `szl-receipt-dsse`, `trace-receipts`, `gate-replay`), la plataforma a11oy (a-11-oy.com, a11oy.net), paquetes PyPI (`szl-receipt`, `szl-governed-norm`, `governed-inference-meter`, `szl-energy-attest`) y el dataset publico de recibos y logs de auditoria `SZLHOLDINGS/wave-logs`.

No se dispone de arquitectura de red neuronal, numero de parametros, ventana de contexto ni datos de entrenamiento. Cualquier intento de usar este repositorio como modelo generativo seria un error de clasificacion: su funcion es documental y de gobernanza, no de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de tipo card-only, sin artefacto de modelo declarado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se declaran pesos; la model card actua como indice de infraestructura) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento documentado. El repositorio se identifica con la etiqueta `szl-kind:card-only`, lo que indica que su contenido es una tarjeta descriptiva y no un conjunto de pesos. No se mencionan tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones del tipo decodificacion especulativa o atencion lineal.

La infraestructura descrita en la tarjeta se centra en recibos criptograficos firmados con DSSE y ECDSA-P256, verificables sin conexion, orientados a auditar acciones de agentes autonomos bajo politicas definidas. Los componentes citados (szl-receipts, szl-receipt-dsse, trace-receipts, gate-replay y los paquetes de PyPI) son herramientas de firma, verificacion y trazabilidad, no capas de un modelo de lenguaje. La tarjeta afirma que las metricas del "estate" se midieron el 2026-12-17: 340 modelos, 212 datasets y 94 spaces, con 135 modelos publicos, 178 datasets publicos y 84 spaces publicos, con trazabilidad en `wave-logs`.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso desde el propio modelo; los recibos descritos estan pensados para auditar acciones de agentes externos.
- No se documentan capacidades multilingues.
- Funcionalidad declarada de tipo gobernanza y auditoria: emision y verificacion de recibos criptograficos de acciones de IA, con firmas DSSE/ECDSA-P256 y verificacion offline.
- Publicacion de un dataset asociado de recibos y logs de auditoria (`SZLHOLDINGS/wave-logs`).

## Casos de uso

- Auditoria de acciones de agentes autonomos: registrar con recibos firmados cada accion ejecutada, el principal responsable, la politica aplicada y el veredicto, de modo que un tercero pueda verificar la traza sin conexion.
- Cumplimiento y trazabilidad regulatoria: archivar recibos verificables de inferencias y decisiones automatizadas para auditorias internas o externas, apoyandose en los paquetes `szl-receipt` y `szl-governed-norm`.
- Verificacion offline en entornos aislados: validar recibos DSSE/ECDSA-P256 sin acceso a red, util en despliegues air-gapped o en instalaciones industriales.
- Replay de politicas y gates: reconstruir decisiones de un gate mediante `gate-replay` para comprobar si el veredicto aplicado coincide con la politica vigente en el momento de la accion.
- Medicion de uso de inferencia: integrar `governed-inference-meter` para contabilizar llamadas y consumo asociado a cada principal y politica.
- Attestacion energetica: emitir recibos de consumo energetico por operacion con `szl-energy-attest` para informes de sostenibilidad o facturacion.
- Analisis de logs publicos: usar el dataset `SZLHOLDINGS/wave-logs` para estudiar patrones de auditoria, incidencias y trazabilidad del estate declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos de modelo.
- GPU recomendadas: no disponibles; no aplica a una tarjeta de infraestructura.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no se declara despliegue de modelo en vLLM, llama.cpp, Ollama ni TGI. Los artefactos citados se distribuyen como repositorios de GitHub y paquetes PyPI (`szl-receipt`, `szl-governed-norm`, `governed-inference-meter`, `szl-energy-attest`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | SZLHOLDINGS/SZLHOLDINGS | Modelo de referencia tipo LLM (p. ej. familia abierta de 7B-8B) | Marco de trazabilidad de agentes |
|---|---|---|---|
| Tipo de artefacto | Tarjeta institucional (card-only) | Pesos del modelo | Bibliotecas y recibos |
| Parametros | No aplica | 7B-8B tipicos | No aplica |
| Contexto | No disponible | 8k-128k tipico | No aplica |
| Inferencia generativa | No | Si | No |
| Licencia | Apache 2.0 | Variable (Apache 2.0, Llama, MIT) | Variable |
| Funcion principal | Recibos firmados y auditoria | Generacion de texto | Registro de acciones de agentes |

No se dispone de modelos comparables directos en la informacion proporcionada; la comparativa con LLM abiertos se incluye solo para aclarar que este repositorio no es un modelo de inferencia.

## Limitaciones y advertencias

- No es un modelo de IA: no se deben esperar pesos, tokenizador, configuracion de inferencia ni pipeline.
- La model card no proporciona datos de arquitectura, parametros, contexto ni idiomas; la ficha refleja esa ausencia de informacion.
- El estado `card-only` y cero descargas y likes en el momento de la consulta indican que el repositorio no se ha validado por la comunidad.
- Las metricas del estate (340 modelos, 212 datasets, 94 spaces) son declaraciones del autor medidas el 2026-12-17, no verificadas de forma independiente en esta ficha.
- Las promesas de verificabilidad offline dependen de la implementacion de DSSE y ECDSA-P256 y de la gestion de claves; no se documenta en la tarjeta el modelo de amenazas ni la rotacion de claves.
- La licencia Apache 2.0 se aplica al repositorio y a la tarjeta; no se especifican condiciones adicionales para los paquetes PyPI ni para los repositorios de GitHub enlazados.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma porque no hay modelo generativo asociado.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZLHOLDINGS
- Dataset asociado: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Organizacion en GitHub: https://github.com/szl-holdings
- Plataforma a11oy: https://a-11-oy.com
- Plataforma a11oy (dominio alternativo): https://a11oy.net
