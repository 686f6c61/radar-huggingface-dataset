# orlecampos/maya-take-boot

## Resumen

`orlecampos/maya-take-boot` no es un modelo de lenguaje en el sentido habitual: es un repositorio de Hugging Face de 0,0 GB que contiene documentacion operativa (scripts de arranque, manifiestos JSON y herramientas de medicion) para reconstruir un pipeline de generacion de video con audio sincronizado en produccion, denominado "take" de la persona Maya. El autor es `orlecampos` y el contenido se actualiza con fecha de diciembre de 2026.

El repositorio describe tres rutas de generacion (video-para-video con latente inyectado, mascara SAM3 + ref2v y take propio sin guia) sobre un stack basado en ComfyUI con un cargador GGUF modificado (`ChrisColeTech/ComfyUI-GGUF-Loader`) para soportar la arquitectura `minimax_h3`. Incluye scripts idempotentes de bootstrap, verificacion de integridad de pesos, generacion de grafos de flujo y utilidades de auditoria de calidad (correlacion de movimiento, F0 de voz, cortes de escena).

Su relevancia es acotada: no aporta pesos ni un modelo descargable, sino un cuaderno de ingenieria con mediciones reales de produccion, reglas empiricas sobre que combinaciones de movimiento/escena/voz funcionan y trampas conocidas del stack (por ejemplo, atencion densa por falta de `dense_blocks`, ausencia de `MiniMaxH3NativeAudioLock` en este build, o el requisito de escribir la locucion en el prompt para evitar "simlish").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo documenta pipelines sobre ComfyUI y la arquitectura `minimax_h3`, no pesos propios) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (menciona un "pack GGUF" para `minimax_h3`, sin detallar cuantizaciones) |
| Idiomas soportados | no disponibles (la documentacion esta en portugues) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo pesa 0,0 GB y no contiene pesos; referencia pesos descargados por `bootstrap_v4.sh`) |
| Tamano del repositorio | 0,0 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de ningun modelo. Lo que describe es un pipeline de inferencia de video generativo con audio, ejecutado en ComfyUI, con tres variantes de generacion:

- **Video-para-video con latente inyectado** (`monta_v2v.py`): reporta 0,936 de correlacion de movimiento, 95 % de amplitud y 4 de 5 cortes iguales al clip original; conserva ropa, escenario y voz del clip.
- **Mascara SAM3 + ref2v** (`monta_mascara.py`): movimiento aproximado porque el modelo reescribe la escena; ropa y escenario nuevos a partir de una imagen ancla; voz escrita en el prompt.
- **Take propio sin guia** (`monta_take_proprio.py`): movimiento descrito como robotico (5 picos de aceleracion frente a 12 del material real); ropa y escenario nuevos; voz escrita en el prompt.

La regla empirica que el autor extrae es que movimiento exacto y ropa/escenario nuevos no coexisten: uno de los dos siempre proviene del material de origen.

Detalles tecnicos medidos: la rejilla de longitud de video es 17n+5; el grafo se genera con silueta 0,45 y video 832x1216; `BlockSparseAttention` requiere `dense_blocks` (cadena vacia valida) y sin el la atencion pasa a densa, con 263 s/step frente a 113 s/step. El audio del modelo se obtiene con `VAEDecodeAudio` + `CreateVideo`, ya que `MiniMaxH3NativeAudioLock` no existe en este build. `FL_ChatterboxVC` se usa para conversion de timbre y requiere `torchcodec` instalado en el venv de ComfyUI (sin el, falla a los 8 s).

## Capacidades

- Generacion de video a partir de video guia, con control de movimiento medible (correlacion 0,936 en la ruta v2v).
- Generacion de audio sincronizado con locucion controlada por texto entre comillas en el prompt.
- Conversion de timbre de voz mediante `FL_ChatterboxVC` con una muestra `target_voice`.
- Segmentacion con SAM3 para construir mascaras de escena y repintado de zonas (incluida la banda de subtitulado quemado).
- Verificacion automatizada de calidad: auditoria de manifiestos JSON (`tools/audita_json.py`), comparacion de estructura de cortes y envolvente de audio (`tools/compara_estructura.py`), depuracion de takes (`tools/debug_take.py`) y medicion de F0 mediana y percentiles (`tools/mede_voz.py`).
- Arranque reproducible e idempotente del entorno (`bootstrap_v4.sh`, `bootstrap_comfy.sh`, `start_comfy.sh`, `verifica_grafo.py`).
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling ni agentes.

## Casos de uso

- **Reconstruccion de un nodo de produccion caido**: `bootstrap_v4.sh` descarga pesos y verifica integridad, y `bootstrap_comfy.sh` instala el pack GGUF con soporte `minimax_h3` y regenera `Fluxo_Maya_TAKE_PRONTO.json`; el pipeline queda reproducible sin intervencion manual.
- **Validacion previa al render**: `verifica_grafo.py` imprime silueta, `keep_percent`, `length` (avisando si sale de la rejilla 17n+5), guia e imagenes antes de lanzar el job, lo que evita renders fallidos de coste alto (263 s/step en modo denso).
- **Generacion de tomas con movimiento fiel al material original**: la ruta v2v con latente inyectado sirve cuando se necesita preservar coreografia y encuadre (0,936 de correlacion), aceptando que ropa y escenario vengan del clip.
- **Cambio de vestuario o escenario manteniendo la actuacion**: la ruta con mascara SAM3 + ref2v permite sustituir ropa y decorado desde una imagen ancla, con la contrapartida de movimiento aproximado.
- **Locucion con texto controlado**: escribir la frase entre comillas en el prompt produce transcripcion identica al guion y F0 de 216,2 Hz, coincidente con la muestra canon; sin el texto, la salida degenera en habla sin palabras con F0 de 258 Hz.
- **Auditoria de calidad en lote**: `tools/audita_json.py` recorre el manifiesto buscando substrings que invalidan el job (H06/T12), cuenta palabras de `detailed_description` y comprueba la rejilla 17n+5, integrable como paso de CI previo al render.
- **Eliminacion de subtitulado quemado**: medir la banda de texto y incluirla en la mascara para que el modelo la repinte, en lugar de aplicar `delogo`, que produce bandas listradas cuando el texto cruza cuerpo y maquina.
- **Verificacion objetiva de cambio de voz**: `tools/mede_voz.py` calcula F0 mediana y percentiles para demostrar un cambio de timbre sin escucha humana, usando la muestra canon `~/.hermes/datasets/personas/maya/voz/maya_voz_h3_2026-12-01.wav` como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la informacion disponible. El repositorio si incluye mediciones operativas del pipeline:

| Medicion | Valor |
|---|---|
| Correlacion de movimiento (ruta v2v) | 0,936 |
| Amplitud conservada (ruta v2v) | 95 % |
| Cortes identicos al original (ruta v2v) | 4 de 5 |
| Picos de aceleracion (take propio vs. real) | 5 frente a 12 |
| Tiempo por step con atencion densa (sin `dense_blocks`) | 263 s |
| Tiempo por step con `BlockSparseAttention` correcta | 113 s |
| F0 mediana con locucion escrita en el prompt | 216,2 Hz |
| F0 mediana sin texto en el prompt | 258 Hz |
| Resolucion de video del grafo | 832x1216 |
| Silueta del grafo | 0,45 |
| Rejilla de longitud de video | 17n+5 |

## Requisitos de hardware

- No se especifican requisitos de VRAM ni GPU recomendadas en la informacion disponible.
- El entorno de ejecucion es ComfyUI con un venv en `/app/venv`, lo que sugiere despliegue en contenedor o pod dedicado; no se indica el hardware subyacente.
- El uso de un pack GGUF para `minimax_h3` implica cuantizacion para reducir huella de memoria, pero no se detallan niveles ni VRAM resultante.
- Opciones de despliegue documentadas: ComfyUI con el fork `ChrisColeTech/ComfyUI-GGUF-Loader` (el `city96` stock rechaza la arquitectura), mas los scripts `bootstrap_v4.sh`, `bootstrap_comfy.sh` y `start_comfy.sh`.
- Latencia conocida: 113 s/step con atencion dispersa correctamente configurada frente a 263 s/step en modo denso; no hay datos de throughput global ni de tiempo total por take.
- Dependencia adicional obligatoria: `torchcodec` en el venv de ComfyUI para que `FL_ChatterboxVC` no falle a los 8 s.

## Comparativa con modelos similares

No disponible. El repositorio no contiene pesos ni un modelo propio, por lo que no es comparable con modelos de video generativo como Sora, Veo, Wan o HunyuanVideo en parametros, contexto o licencia. Como referencia de categoria, se comparan a continuacion los elementos que si aparecen en la documentacion:

| Elemento | maya-take-boot | Alternativa implicita |
|---|---|---|
| Naturaleza | Repositorio de scripts y documentacion operativa | Modelo de video generativo con pesos publicados |
| Pesos incluidos | No (0,0 GB) | Si, en safetensors o GGUF |
| Licencia | no disponible | Variable segun modelo |
| Contexto / duracion | Rejilla 17n+5, 832x1216 | Depende del modelo |
| Cargador GGUF | Fork `ChrisColeTech/ComfyUI-GGUF-Loader` | `city96` stock, que rechaza `minimax_h3` |
| Audio integrado | Si, via `VAEDecodeAudio` + `CreateVideo` | Variable |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo descargable: no es utilizable como modelo por si solo.
- Licencia no disponible, lo que impide determinar si el uso comercial es admisible.
- No se declaran idiomas soportados; la documentacion esta en portugues y las mediciones de voz corresponden a una unica persona (Maya), por lo que no hay evidencia de generalizacion a otras voces o idiomas.
- Riesgo de alucinacion no evaluado; en generacion de video se traduce en reescritura de escena (la ruta ref2v "reinventa" el movimiento) y en habla sin palabras ("simlish") si falta el texto entre comillas en el prompt.
- Restriccion fisica del pipeline: movimiento exacto y ropa/escenario nuevos no coexisten; uno de los dos debe provenir del material de origen.
- Dependencias fragiles: `MiniMaxH3NativeAudioLock` no existe en este build; `VHS_LoadVideoPath` devuelve el audio en el indice 2 y exige ruta absoluta; un patch por string puede no aplicarse en silencio, por lo que conviene imprimir la fijacion del payload.
- La atencion pasa a densa si falta `dense_blocks`, multiplicando el coste por step (263 s frente a 113 s).
- Una ancla de cuerpo entero no sirve para takes de plano medio.
- `delogo` no elimina subtitulado quemado sobre cuerpo y maquina; debe medirse la banda e incluirse en la mascara.
- Todas las cifras son mediciones de un unico entorno de produccion y de una unica persona; no hay validacion independiente ni conjunto de evaluacion publico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/orlecampos/maya-take-boot
- Fork del cargador GGUF mencionado: `ChrisColeTech/ComfyUI-GGUF-Loader` (sin URL directa en la informacion proporcionada)
- Cargador GGUF stock de referencia: `city96` (sin URL directa en la informacion proporcionada)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
