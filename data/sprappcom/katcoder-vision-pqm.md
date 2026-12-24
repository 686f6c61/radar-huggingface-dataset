# sprappcom/katcoder-vision-pqm

## Resumen
`sprappcom/katcoder-vision-pqm` es un repositorio de pesos publicado por sprappcom que actúa como copia de procedencia del modelo multimodal `oaica/oaica-35b-a3b-malay-vision`. El identificador está marcado como obsoleto (tag `superseded`): su contenido es idéntico byte a byte al repositorio canónico, que además incluye la versión en bf16 que este ID no ofrece. La pipeline declarada es image-text-to-text, por lo que el modelo procesa imagen y texto como entrada y genera texto.

Según la nomenclatura del repositorio canónico (35b-a3b), se trata de un modelo Mixture of Experts de aproximadamente 35 000 millones de parámetros totales con unos 3 000 millones activos por token, especializado en contenido en malayo y con capacidad de visión. El formato de pesos es un contenedor propietario `.pqm`/`.oqm` asociado al motor de inferencia `oaica`, no un formato abierto como safetensors o GGUF.

El repositorio tiene 81,5 GB de tamaño total, 0 descargas y 0 likes en el momento de la consulta. No conviene referenciar este ID en proyectos nuevos: debe usarse el repositorio canónico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere Mixture of Experts por el sufijo "35b-a3b", sin detalle en la model card) |
| Parametros totales | Aproximadamente 35 000 millones (inferido del identificador canónico; no confirmado en la ficha) |
| Parametros activos | Aproximadamente 3 000 millones (inferido del identificador canónico; no confirmado en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuye contenedor propietario `.pqm`; el canónico añade bf16) |
| Idiomas soportados | No disponible en los metadatos; el nombre del repo canónico indica malayo |
| Licencia | `other` (`biztransit-proprietary`); pesos base Apache-2.0, formato `.oqm` y motor `oaica` propietarios, © 2026 BizTransit Sdn Bhd |
| Formato de pesos | Contenedor propietario `.pqm` (archivo `kat_malay35b_vision.pqm`, sha256 `66843b15e431…`) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni si hubo ajuste por refuerzo (RLHF/DPO). Lo único determinable es la modalidad declarada por la pipeline de Hugging Face (image-text-to-text), es decir, un modelo de visión y lenguaje que acepta imagen y texto y produce texto. El sufijo "a3b" del repositorio canónico apunta a una configuración Mixture of Experts con activación dispersa, pero no hay confirmación técnica en la información disponible.

No se documenta ningún mecanismo diferencial como decodificación especulativa, atención lineal o modo de razonamiento extendido. La única información operativa relevante es la del empaquetado: el modelo se sirve mediante el motor `oaica` y un contenedor `.oqm`, ambos propietarios y separados de la licencia de los pesos base.

## Capacidades
- Generación de texto a partir de entradas multimodales (imagen y texto) según la pipeline `image-text-to-text`.
- Comprensión de imágenes orientada a contenido en malayo, a juzgar por el identificador del repositorio canónico.
- Capacidad de razonamiento multi-paso: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes: no disponible.
- Multilingüismo: no disponible; los metadatos no listan idiomas y la model card no los especifica.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión: sí, como modalidad de entrada declarada.
- Audio: no disponible.

## Casos de uso
- Digitalización de documentos administrativos en malayo: el modelo puede recibir fotografías de formularios o recibos y devolver texto estructurado, aprovechando su modalidad imagen-texto. La idoneidad depende de un contexto no documentado, por lo que requiere validación previa.
- Clasificación de imágenes con instrucciones en lenguaje natural: etiquetado de inventarios, tickets o material de campo mediante prompts de texto junto a la imagen.
- Extracción de datos de facturas y albaranes en flujos contables: sustitución de OCR rígido por preguntas específicas sobre la imagen, con revisión humana posterior dada la ausencia de datos de evaluación.
- Asistencia a usuarios con capturas de pantalla: descripción y resolución de incidencias a partir de la imagen enviada, en entornos donde el malayo sea el idioma de interacción.
- Moderación de contenido visual: revisión de imágenes subidas por usuarios con criterios expresados en texto, si las capacidades de seguridad del modelo se validan en pruebas propias.
- Prototipado de agentes multimodales internos: uso del contenedor `.pqm` con el motor `oaica` para experimentar con entrada imagen-texto antes de migrar al repositorio canónico con build bf16.
- Verificación de procedencia y trazabilidad: el repositorio existe para que enlaces antiguos sigan resolviendo; puede usarse para auditar el sha256 del artefacto frente al canónico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repositorio ocupa 81,5 GB, lo que implica que el artefacto distribuido no cabe en GPU de consumo con 24 GB (RTX 4090) en su forma actual; haría falta cuantización adicional, no documentada.
- No se publican requisitos de VRAM, GPU recomendadas (A100, H100, L40S, etc.) ni opciones de cuantización.
- El despliegue está ligado al motor propietario `oaica` y al contenedor `.oqm`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con aproximadamente 3 000 millones de parámetros activos, cabría esperar un coste por token inferior al de un modelo denso de 35 000 millones, pero esto es una inferencia no verificada en la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sprappcom/katcoder-vision-pqm` | ~35B totales / ~3B activos (inferido) | No disponible | Pesos Apache-2.0 + contenedor y motor propietarios | Solo `.pqm` en repositorio obsoleto |
| `oaica/oaica-35b-a3b-malay-vision` | ~35B totales / ~3B activos (inferido) | No disponible | Pesos Apache-2.0 + contenedor y motor propietarios | `.pqm` y bf16; repositorio canónico |
| Alternativas de visión-lenguaje en malayo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos ni de referencias externas verificadas en la información proporcionada.

## Limitaciones y advertencias
- Repositorio obsoleto: no recibe actualizaciones y no es la ubicación canónica. Cualquier uso nuevo debe apuntar a `oaica/oaica-35b-a3b-malay-vision`.
- Licencia mixta y restrictiva: los pesos base son Apache-2.0, pero el formato `.oqm`, el empaquetado y el motor `oaica` son propietarios de BizTransit Sdn Bhd y no están cubiertos por Apache-2.0. El uso comercial del motor o del contenedor requiere revisar el `NOTICE` del repositorio canónico.
- Formato propietario `.pqm`: no hay soporte declarado en ecosistemas abiertos (vLLM, llama.cpp, Ollama), lo que ata el despliegue a un único motor.
- Ausencia total de documentación técnica: no hay arquitectura confirmada, contexto, datos de entrenamiento, benchmarks ni requisitos de hardware.
- Idiomas: los metadatos no listan idiomas soportados; la especialización en malayo es una inferencia del nombre del repositorio canónico, no un dato confirmado.
- Riesgo de alucinación y sesgos: no evaluables por falta de información; en modelos de visión sin datos de evaluación conviene aplicar revisión humana en usos críticos.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- El repositorio no incluye la build bf16, disponible únicamente en el canónico.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/sprappcom/katcoder-vision-pqm
- Repositorio canónico: https://huggingface.co/oaica/oaica-35b-a3b-malay-vision
- Aviso de licencia y atribución: https://huggingface.co/oaica/oaica-35b-a3b-malay-vision/blob/main/NOTICE
