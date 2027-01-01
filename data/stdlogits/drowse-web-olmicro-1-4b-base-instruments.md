# stdlogits/drowse-web-olmicro-1.4b-base-instruments

## Resumen

drowse-web-olmicro-1.4b-base-instruments es un paquete de artefactos auxiliares ("instrument packs") publicado por el usuario stdlogits para drowse.ai, una aplicación web que ejecuta modelos de lenguaje en el navegador mediante WebGPU. El paquete no contiene pesos de un modelo de lenguaje en sentido estricto: contiene matrices y estadísticas ajustadas ("lenses") sobre las activaciones del modelo base stdlogits/drowse-web-olmicro-1.4b-base, de 1.400 millones de parámetros según su nombre.

El propósito es de interpretabilidad: el "R lens" lee qué dirección de activación dispone al modelo a decir algo, y el "S lens" indica qué tokens de entrada parece haber leído el modelo. Los lenses se ajustaron sobre el corpus FineWeb-Edu (muestra sample-10BT, revisión 87f09149).

Es relevante como artefacto de reproducibilidad: el autor indica que estos packs se han movido al repositorio del modelo base, bajo `packs/`, y este repositorio se conserva únicamente para copias de drowse.ai abiertas antes del traslado. El tamaño del repositorio es de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete contiene artefactos de interpretabilidad, no pesos del modelo) |
| Parametros totales | no disponible (el modelo base asociado se denomina "1.4b") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (por componente, ver LICENSES.md) |
| Formato de pesos | matrices y estadísticas ajustadas; el digest SHA-256 de cada fichero se verifica en la descarga (formato concreto no disponible) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: el repositorio contiene los "instruments" que drowse.ai carga de forma opcional junto a stdlogits/drowse-web-olmicro-1.4b-base. Según el autor, el R lens y el S lens son ajustes propios de drowse sobre las activaciones del modelo; el R lens lee qué vector dispone al modelo a decir, y el S lens qué tokens de entrada parece haber leído.

Los lenses se ajustaron sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`). Cada pack incluye un `ATTRIBUTION.md` con la atribución del corpus y un manifiesto que registra el corpus exacto y su hash. Los packs contienen matrices ajustadas y estadísticas, no texto del corpus. No se detallan en la información disponible ni la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF/DPO, ni innovaciones técnicas como decodificación especulativa.

## Capacidades

- Los artefactos en sí no generan texto: proporcionan lentes de interpretabilidad (R lens y S lens) para inspeccionar activaciones del modelo base.
- El R lens permite analizar qué dirección de activación dispone al modelo a producir una salida.
- El S lens permite estimar qué tokens de entrada ha "leído" el modelo.
- Ejecución en navegador mediante drowse.ai y WebGPU.
- Los packs se instalan a través del catálogo de drowse.ai, que fija cada descarga a una revisión inmutable y verifica el SHA-256 de cada fichero.
- Soporte de tool calling, agentes, razonamiento multi-paso, multilingüismo o modo de pensamiento: no disponible en la información proporcionada (corresponden al modelo base, no descrito aquí).

## Casos de uso

- Auditoría de comportamiento del modelo en el navegador: cargar los packs en drowse.ai para inspeccionar, con el S lens, qué partes de un prompt está atendiendo realmente el modelo base antes de desplegar una aplicación WebGPU.
- Depuración de respuestas no deseadas: usar el R lens para localizar la dirección de activación asociada a una salida concreta y estudiar si un prompt la está induciendo.
- Investigación en interpretabilidad reproducible: los manifiestos registran el corpus (FineWeb-Edu, sample-10BT, revisión 87f09149) y su hash, lo que permite reproducir los ajustes y comparar lentes entre versiones.
- Verificación de integridad en producción: el catálogo de drowse.ai fija revisiones inmutables y verifica SHA-256 de cada fichero, útil para pipelines que requieran artefactos auditables.
- Compatibilidad con despliegues antiguos: este repositorio existe para copias de drowse.ai abiertas antes del traslado de los packs al repositorio del modelo base, por lo que sirve para mantener funcionando instalaciones existentes.
- Evaluación de riesgo de alucinación: el S lens ayuda a detectar cuándo el modelo no está leyendo los tokens relevantes del contexto proporcionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible (el repositorio no contiene pesos del modelo; los packs de instrumentos ocupan 0,5 GB en disco).
- GPU recomendadas: no disponible; el consumo es en navegador mediante WebGPU, por lo que se requiere un navegador con soporte WebGPU y una GPU compatible.
- Cabe en GPU de consumo: el paquete de 0,5 GB cabe en cualquier equipo con espacio en disco; los requisitos del modelo base no están disponibles.
- Opciones de despliegue: drowse.ai (instalación vía catálogo con verificación SHA-256). vLLM, llama.cpp, Ollama o TGI no son aplicables a este repositorio de artefactos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / paquete | Contenido | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| stdlogits/drowse-web-olmicro-1.4b-base-instruments (este) | Packs R lens y S lens para el modelo base | 0,5 GB | mixed-artifact-licenses | Hugging Face |
| stdlogits/drowse-web-olmicro-1.4b-base | Modelo base y `packs/` (destino actual de los instrumentos) | no disponible | no disponible | Hugging Face |

No se dispone de información sobre otros paquetes de interpretabilidad comparables (por ejemplo, transcoders o sparse autoencoders de terceros) en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos de modelo: no puede usarse para inferencia por sí solo.
- El autor indica que los packs se han movido a stdlogits/drowse-web-olmicro-1.4b-base, bajo `packs/`; este repositorio solo se mantiene para copias antiguas de drowse.ai.
- La licencia es mixta y se aplica por componente (LICENSES.md); es necesario revisar cada componente antes de un uso comercial.
- Los lenses se ajustaron sobre FineWeb-Edu (sample-10BT): su comportamiento fuera de ese dominio no está documentado.
- No se especifican idiomas soportados ni sesgos conocidos.
- No se han publicado benchmarks ni datos de rendimiento.
- La descarga debe hacerse a través del catálogo de drowse.ai para garantizar la verificación de integridad (SHA-256) y la fijación de revisión.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base-instruments
- Modelo base: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base-instruments/blob/main/LICENSES.md
- Aplicación: https://drowse.ai
- Corpus de ajuste: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
