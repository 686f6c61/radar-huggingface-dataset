# sprappcom/katcoder-vision-pqm

## Resumen

`sprappcom/katcoder-vision-pqm` es un repositorio de pesos de un modelo multimodal de tipo image-text-to-text, empaquetado en el formato propietario `.pqm` y publicado por el usuario `sprappcom`. El repositorio se presenta explícitamente como **superseded**: se conserva únicamente por trazabilidad de enlaces y su contenido es idéntico byte a byte (verificado por sha256) al del repositorio canónico `sprappcom/oaica-35b-a3b-malay-vision`, que es el que debe utilizarse en su lugar.

El nombre del artefacto (`kat_malay35b_vision.pqm`) y la nomenclatura del repositorio canónico (`35b-a3b`) sugieren un modelo de mezcla de expertos con aproximadamente 35 000 millones de parámetros totales y unos 3000 millones activos por token, con capacidades de visión. No obstante, la model card no documenta arquitectura, contexto, datos de entrenamiento ni resultados de evaluación, por lo que estos datos deben considerarse no disponibles.

La relevancia de esta ficha es fundamentalmente operativa: sirve para advertir de que el identificador no es el canónico, de que el formato de pesos no es estándar (no hay safetensors ni GGUF) y de que el contenedor y el motor de inferencia son propietarios, lo que condiciona cualquier evaluación o despliegue en producción. El tamaño del repositorio es de 40,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura del repo canónico, `35b-a3b`, sugiere mezcla de expertos; sin confirmar en la model card) |
| Parametros totales | no disponible (inferible del nombre: ~35 000 millones, sin confirmar) |
| Parametros activos | no disponible (inferible del nombre: ~3000 millones, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el único artefacto listado es `kat_malay35b_vision.pqm` en formato propietario `.pqm` |
| Idiomas soportados | no disponible (el nombre del repo canónico menciona "malay") |
| Licencia | compuesta: pesos base bajo Apache-2.0; formato `.oqm`, empaquetado y motor `oaica` propietarios, © 2026 BCZ Singapore Pte Ltd |
| Formato de pesos | `.pqm` (contenedor propietario); el repo canónico añade además una build en bf16 |
| Libreria / motor | `prism-engine` (según metadatos de Hugging Face) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 40,8 GB |
| Descargas / likes | 0 / 0 |
| Estado | superseded, sin mantenimiento |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. Los únicos indicios son indirectos: la etiqueta de pipeline `image-text-to-text` confirma que el modelo acepta imágenes y texto como entrada, y el identificador del repositorio canónico (`oaica-35b-a3b-malay-vision`) apunta a un esquema de mezcla de expertos con 35 000 millones de parámetros totales y 3000 millones activos, además de un sesgo hacia el idioma malayo. Ninguno de estos extremos está verificado documentalmente.

Tampoco hay datos sobre volumen de tokens de entrenamiento, composición del dataset, fases de alineación (RLHF, DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card se limita a describir el estado del repositorio, la tabla de verificación sha256 del artefacto `kat_malay35b_vision.pqm` (prefijo `66843b15e431…`) y el régimen de licencias. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Procesamiento de imagen y texto de forma conjunta, según la etiqueta de pipeline `image-text-to-text`.
- Generación de texto condicionada por imagen (descripción, respuesta a preguntas visuales), presumiblemente, aunque no documentado.
- Capacidades de razonamiento, código y matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Cobertura multilingüe: no disponible; el nombre del repo canónico sugiere foco en malayo, sin confirmar.
- Modo de razonamiento explícito (etiquetas think), audio u otras modalidades: no disponible.

## Casos de uso

- **Archivado y trazabilidad de artefactos**: mantener este repositorio como referencia histórica para que enlaces antiguos sigan resolviendo, dado que su contenido es idéntico al canónico y está verificado por sha256.
- **Auditoría de licencias en pipelines corporativos**: usar la estructura de licencia compuesta (Apache-2.0 para pesos, propietaria para contenedor y motor) como caso de estudio al revisar la cadena de cumplimiento de un despliegue multimodal.
- **Migración de dependencias**: sustituir referencias a este identificador por `sprappcom/oaica-35b-a3b-malay-vision` en scripts de descarga, manifiestos de modelos y configuraciones de CI, evitando fijar versiones obsoletas.
- **Evaluación de motores de inferencia no estándar**: si se necesita ejecutar el artefacto, integrar `prism-engine` en lugar de las pilas habituales (vLLM, TGI, llama.cpp), lo que exige validar previamente el soporte del contenedor `.pqm`.
- **Pruebas de concepto de OCR y respuesta visual en malayo**: solo si se confirma con el repo canónico la competencia lingüística del modelo; el caso de uso sería extracción de información de documentos escaneados y VQA en ese idioma.
- **Verificación de integridad de artefactos grandes**: emplear la tabla sha256 de la model card como ejemplo de control de integridad para repositorios de decenas de gigabytes distribuidos en formatos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia de orden de magnitud, un modelo de ~35 000 millones de parámetros en bf16 requiere del orden de 70 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio ocupa 40,8 GB, lo que sugiere una precisión efectiva inferior a bf16 en el artefacto `.pqm`, pero el dato no está documentado.
- GPU recomendadas: no disponibles. Por tamaño, un despliegue en bf16 exigiría A100 80 GB, H100 80 GB o varias GPU de 48 GB; en consumer GPU solo sería viable con cuantización agresiva, que no está documentada.
- Compatibilidad con GPU de consumo: no confirmada; sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) no puede garantizarse su funcionamiento en RTX 4090 (24 GB) ni en tarjetas de 16 GB.
- Opciones de despliegue: el formato `.pqm` y la librería `prism-engine` son propietarios, por lo que no se puede asumir compatibilidad con vLLM, TGI, llama.cpp, Ollama ni transformers. El repo canónico ofrece además una build en bf16, presumiblemente más portable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables ni ofrece métricas que permitan situar este artefacto frente a alternativas multimodales de tamaño similar. La única comparación documentada es interna: este repositorio frente a su canónico, `sprappcom/oaica-35b-a3b-malay-vision`, que es idéntico en contenido y añade la build en bf16.

| Aspecto | `katcoder-vision-pqm` | `oaica-35b-a3b-malay-vision` |
|---|---|---|
| Estado | superseded, sin actualizaciones | canónico y mantenido |
| Contenido | idéntico (sha256 verificado) | idéntico |
| Build bf16 | no incluida | incluida |
| Licencia | misma estructura compuesta | misma estructura compuesta |
| Uso recomendado | solo trazabilidad | desarrollo y despliegue |

## Limitaciones y advertencias

- **Repositorio obsoleto**: no recibirá actualizaciones; cualquier corrección o nueva build aparecerá solo en el repositorio canónico.
- **Formato propietario**: el contenedor `.pqm` y el motor `oaica` no son Apache-2.0, lo que impide tratarlos como software libre y puede bloquear su uso en organizaciones con políticas de solo componentes open source.
- **Licencia compuesta**: es imprescindible revisar el `NOTICE` del repositorio canónico para conocer la atribución por componente; la licencia Apache-2.0 se aplica a los pesos base, no al empaquetado ni al motor.
- **Ausencia total de documentación técnica**: sin arquitectura, contexto, idiomas, datos de entrenamiento ni evaluaciones, no es posible estimar fiabilidad, sesgos ni riesgo de alucinación.
- **Riesgo de alucinación**: no evaluado; en modelos multimodales sin benchmarks publicados debe asumirse un riesgo no cuantificado, especialmente en OCR y VQA sobre documentos.
- **Sesgos**: no documentados; el posible sesgo hacia el malayo y hacia las culturas del sudeste asiático no está medido.
- **Soporte de idiomas incierto**: el castellano no está confirmado; no debe asumirse calidad en español sin pruebas propias.
- **Sin tracción comunitaria**: 0 descargas y 0 likes implican ausencia de validación independiente, informes de errores o recetas de despliegue.
- **Coste de integración**: adoptar `prism-engine` supone una dependencia de un motor propietario con soporte desconocido, lo que añade riesgo operativo en producción.

## Enlaces

- Repositorio en Hugging Face (este identificador): https://huggingface.co/sprappcom/katcoder-vision-pqm
- Repositorio canónico recomendado: https://huggingface.co/sprappcom/oaica-35b-a3b-malay-vision
- Texto de licencia y atribución (`NOTICE`): https://huggingface.co/sprappcom/oaica-35b-a3b-malay-vision/blob/main/NOTICE
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
