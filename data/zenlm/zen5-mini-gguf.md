# zenlm/zen5-mini-gguf

## Resumen

Zen 5 Mini GGUF es un repositorio de artefactos GGUF publicado por zenlm (Hanzo AI, Inc. y Zoo Labs Foundation) bajo licencia Apache-2.0. Se trata de una release heredada que el propio autor ha marcado como obsoleta ("superseded") y cuyo contenido ha sido retirado: segun la model card, los artefactos GGUF de terceros sin marca asociados a este staging se eliminaron como parte de una auditoria interna denominada "Zen LM Pure Apache-2.0 audit". El repositorio conserva 138,3 GB de datos pese a la retirada declarada.

El modelo no resuelve ningun problema por si mismo en su estado actual: funciona como redireccion documental hacia las releases canonicas verificadas que el autor recomienda en su lugar, concretamente Zen 5, Zen 6 (MLX y nano) y Zen 7 (variantes mini-35b-a3b y 35b-a3b). Es relevante ahora unicamente como aviso para desarrolladores que encuentren enlaces antiguos a este ID y deban migrar a las releases vigentes.

La informacion publica disponible no incluye arquitectura, numero de parametros, longitud de contexto, idiomas ni resultados de evaluacion, por lo que esta ficha documenta el estado real del repositorio y las limitaciones derivadas de esa falta de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (GGUF, segun el nombre del repo; niveles no especificados) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefactos de terceros retirados segun la model card) |

Otros metadatos del repositorio: ID `zenlm/zen5-mini-gguf`, autor `zenlm`, tamano del repo 138,3 GB, 334 descargas, 0 likes, creado el 2026-05-30 y actualizado el 2026-12-24. No se declara pipeline.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF, DPO u otras) en la informacion disponible.

La unica informacion tecnica relevante es de gobernanza del repositorio: el autor lo describe como un staging heredado retirado, cuyos artefactos GGUF "de terceros sin marca" se eliminaron durante una auditoria para garantizar cumplimiento Apache-2.0. Los tags del repositorio incluyen `superseded`, `zenlm` y `hanzo`, lo que confirma que no es una release activa.

## Capacidades

- Generacion de texto: no verificable; no hay documentacion de capacidades en el repositorio.
- Codigo, matematicas, razonamiento: no verificable.
- Vision o audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking con etiquetas think: no disponible.
- Funcion real del repositorio: redireccion documental hacia releases verificadas de Zen LM (Zen 5, Zen 6, Zen 7).

## Casos de uso

- Auditoria de cadena de suministro de modelos: un equipo puede usar este ID como punto de partida para identificar artefactos GGUF retirados de terceros y sustituirlos por las releases Apache-2.0 verificadas (`zenlm/zen5`, `zenlm/zen6-mlx`, `zenlm/zen7-35b-a3b`).
- Migracion de pipelines existentes: si un servicio de inferencia apunta a `zenlm/zen5-mini-gguf`, conviene reescribir la referencia al modelo hacia la release canonica y revalidar el comportamiento antes de desplegar.
- Verificacion de cumplimiento de licencia: el aviso de auditoria permite justificar ante un comite legal por que un artefacto GGUF concreto ha dejado de utilizarse en produccion bajo una politica Apache-2.0 estricta.
- Trazabilidad de releases heredadas: sirve como evidencia de fecha de retirada (la model card documenta la auditoria) en registros de cambio internos de una organizacion.
- Gestion de almacenamiento en infraestructura: con 138,3 GB de repo, los equipos pueden detectar consumo residual en caches o mirrors internos y liberar espacio eliminando copias obsoletas.
- Formacion interna: se puede usar como caso de estudio sobre el riesgo de depender de staging repos sin artefactos firmados ni informes de evaluacion adjuntos, frente a las releases que incluyen `eval_report.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo (138,3 GB) sugiere multiples cuantizaciones GGUF agregadas, pero no hay desglose por archivo ni por nivel de cuantizacion, por lo que no se puede estimar la VRAM de una inferencia concreta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no verificable sin conocer los niveles de cuantizacion presentes.
- Opciones de despliegue: teoricamente cualquier runtime GGUF (llama.cpp, Ollama, vLLM con soporte GGUF), pero al haberse retirado los artefactos no hay pesos validados que cargar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `zenlm/zen5-mini-gguf` | Staging heredado | No disponible | Apache-2.0 | Retirado (superseded) |
| `zenlm/zen5` | Release verificada con `eval_report.json` | No disponible | Apache-2.0 | Canonica, recomendada por el autor |
| `zenlm/zen6-mlx` / `zenlm/zen6-nano` | Releases verificadas | No disponible | Apache-2.0 | Canonicas |
| `zenlm/zen7-mini-35b-a3b-GGUF` / `zenlm/zen7-35b-a3b` | Generacion actual; el nombre indica 35B con 3B activos | No disponible | Apache-2.0 | Canonicas |

Todos los datos de parametros y contexto de la comparativa se toman exclusivamente de los nombres de repositorio y de la model card; el resto de especificaciones no esta disponible publicamente en la informacion suministrada.

## Limitaciones y advertencias

- El repositorio esta marcado como `superseded` y los artefactos GGUF de terceros han sido retirados segun la propia model card: cualquier descarga puede estar incompleta o corresponder a contenido no verificado.
- El repo ocupa 138,3 GB, lo que sugiere la presencia de artefactos legados no documentados; no hay garantia de procedencia ni de integridad de cada archivo.
- Sin idiomas, parametros, contexto ni informe de evaluacion no es posible auditar sesgos, alucinacion, calidad multilingue ni idoneidad para produccion.
- Aunque la licencia declarada es Apache-2.0, el autor retira los artefactos de terceros precisamente por dudas sobre su conformidad con esa licencia; no se recomienda su uso comercial mientras existan las releases canonicas verificadas.
- No se debe integrar este ID en nuevos despliegues; la ruta soportada es `zenlm/zen5`, `zenlm/zen6-mlx`, `zenlm/zen6-nano`, `zenlm/zen7-mini-35b-a3b-GGUF` o `zenlm/zen7-35b-a3b`.

## Enlaces

- Repositorio: https://huggingface.co/zenlm/zen5-mini-gguf
- Zen 5 verificado Apache-2.0: https://huggingface.co/zenlm/zen5
- Zen 6 (MLX): https://huggingface.co/zenlm/zen6-mlx
- Zen 6 (nano): https://huggingface.co/zenlm/zen6-nano
- Zen 7 (GGUF): https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
