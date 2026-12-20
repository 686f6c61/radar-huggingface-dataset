# NiceThoughtsRanch/snapref-v2a

## Resumen

snapref-v2a es un LoRA de condicionamiento por referencia en formato `anima_ref_kv`, subido por el usuario NiceThoughtsRanch como espejo de preservación de un banco ComfyUI. Según los metadatos del propio fichero, la base declarada es `anima-base-v1.0`, con `ref_t 10` y modos `cs/char`. Se trata de un artefacto de 381.821.960 bytes (aproximadamente 0,4 GB) en safetensors, con SHA-256 `8a22fc28d060447544eda283b36efe2dcdbad7422cbc0b8d42828d55a8a61ab4`.

El repositorio no documenta arquitectura, parámetros, contexto ni idiomas: la model card se limita a la procedencia (carga espejo el 2026-12-20 desde un banco de preservación ComfyUI), la clase de censo "DORMANT" y la ausencia de licencia registrada. No es un modelo de lenguaje autónomo, sino un adaptador pensado para su uso dentro de ComfyUI sobre la base `anima-base-v1.0`.

Su relevancia es, por tanto, de archivo y trazabilidad: permite verificar la integridad del artefacto original mediante hash y reproducir el flujo de condicionamiento por referencia en el ecosistema ComfyUI. No hay evidencia de benchmarks, uso comercial autorizado ni soporte activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de condicionamiento por referencia (formato `anima_ref_kv`) sobre base `anima-base-v1.0`; arquitectura interna no disponible |
| Parametros totales | no disponible (tamano del fichero: 381.821.960 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sin licencia registrada en el artefacto ni en los registros del banco) |
| Formato de pesos | safetensors (`snapref_v2a.safetensors`) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un LoRA de condicionamiento por referencia ("reference-conditioning LoRA") en formato `anima_ref_kv`, con metadatos de fichero que declaran base `anima-base-v1.0`, `ref_t 10` y modos `cs/char`. No se documenta el tipo de bloque transformer subyacente, el número de capas adaptadas, el rango del LoRA ni la dimensión de los vectores de clave/valor de referencia.

Tampoco hay datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset, ni sobre si se aplicó RLHF, DPO u otro ajuste posterior. La model card no describe innovaciones técnicas más allá de la propia nomenclatura del formato `anima_ref_kv` y los parámetros `ref_t`, `cs` y `char`, cuyo significado concreto no se detalla.

## Capacidades

- Condicionamiento por referencia dentro de ComfyUI: el LoRA está etiquetado como `comfyui` y `preservation-mirror`, y su formato `anima_ref_kv` sugiere inyección de referencias mediante pares clave/valor en la atención.
- Modos declarados `cs/char` en los metadatos del fichero (su semántica exacta no está documentada).
- Parámetro `ref_t 10` declarado en metadatos (interpretación no disponible).
- Generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes y capacidades multilingües: no disponibles; el artefacto no se presenta como modelo de lenguaje.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Preservación y verificación de integridad: el repositorio sirve para archivar el artefacto y comprobar su SHA-256 frente al original del banco ComfyUI, garantizando reproducibilidad a largo plazo.
- Reproducción de flujos ComfyUI: cargar `snapref_v2a.safetensors` en el directorio `models/loras/` de una instalación ComfyUI para reproducir el flujo de condicionamiento por referencia sobre `anima-base-v1.0`.
- Auditoría de procedencia: comparar el hash y los metadatos (`base`, `ref_t`, modos `cs/char`) con el registro del banco de preservación para validar que la copia es byte a byte idéntica.
- Investigación sobre adaptadores de referencia: usar el artefacto como muestra de un LoRA `anima_ref_kv` para estudiar cómo se estructuran los adaptadores de condicionamiento por referencia en el ecosistema ComfyUI.
- Archivística digital: incorporar el fichero a un censo de artefactos "DORMANT" para documentar modelos retirados o sin soporte activo.
- Pruebas de compatibilidad de cargadores: verificar que las versiones de ComfyUI y de los nodos de carga de LoRA aceptan correctamente el formato `anima_ref_kv` y los metadatos declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la base `anima-base-v1.0`, cuyos requisitos no se documentan. El propio LoRA ocupa aproximadamente 0,4 GB en disco.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` en el repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han identificado en la información proporcionada modelos comparables de la misma categoría (LoRA de condicionamiento por referencia en formato `anima_ref_kv`).

## Limitaciones y advertencias

- Licencia ausente: no hay licencia registrada en el artefacto ni en los registros del banco, y el autor no la afirma; debe consultarse al publicador original antes de cualquier uso más allá de la preservación.
- Clase de censo "DORMANT": el artefacto está marcado como inactivo en el censo del 2026-12-20, sin soporte ni mantenimiento documentados.
- Dependencia de la base: el LoRA declara base `anima-base-v1.0`; sin esa base y sin los nodos ComfyUI adecuados, el artefacto no es utilizable.
- Documentación mínima: no hay información sobre entrenamiento, dataset, sesgos, alucinación ni rendimiento; cualquier evaluación debe realizarse empíricamente.
- Riesgo de reproducibilidad: los parámetros `ref_t 10` y los modos `cs/char` no están explicados, por lo que la configuración exacta de inferencia no es verificable a partir de la model card.
- Sin garantías de uso comercial: al no existir licencia, no puede asumirse permiso de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NiceThoughtsRanch/snapref-v2a
- Fichero de pesos: https://huggingface.co/NiceThoughtsRanch/snapref-v2a/blob/main/snapref_v2a.safetensors
- SHA-256 del artefacto: `8a22fc28d060447544eda283b36efe2dcdbad7422cbc0b8d42828d55a8a61ab4`
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
