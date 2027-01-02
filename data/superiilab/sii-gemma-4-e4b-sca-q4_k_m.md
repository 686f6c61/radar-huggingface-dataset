# superiilab/Sii-Gemma-4-E4B-SCA-Q4_K_M

## Resumen

Sii-Gemma-4-E4B-SCA-Q4_K_M es una cápsula de distribución ("Sii Capsule") publicada por el laboratorio superiilab que permite reconstruir, byte a byte, el GGUF cuantizado Q4_K_M de 5,30 GB del modelo comunitario `gemma-4-E4B-it-SCA-heresy` de mradermacher. No es un modelo entrenado desde cero: es un artefacto delta de 31,13 MB (un 99,41 % menor que el GGUF completo) que, combinado con el GGUF base `gemma-4-E4B-it.Q4_K_M.gguf` de 5,34 GB, restaura el archivo final con verificación SHA-256 y una recepción firmada.

El modelo subyacente es una variante "SCA Heresy" de tipo comunitario de la familia Gemma 4 E (edición E4B, orientada a ejecución local eficiente), derivada de `mradermacher/gemma-4-E4B-it-GGUF`. Su relevancia ahora es doble: por un lado, facilita la distribución verificable de GGUF grandes en Apple Silicon mediante deltas firmados; por otro, permite evaluar el comportamiento de una modificación comunitaria que, según el propio autor, cambia la forma de responder a algunas peticiones respecto al modelo de referencia.

La cápsula se licencia bajo Apache 2.0, se gestiona con la herramienta Sii Unfold (solo macOS Apple Silicon para el flujo documentado) y está pensada para ejecutarse con builds compatibles de llama.cpp. La model card no proporciona datos de arquitectura, parámetros, contexto ni benchmarks del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente de la familia Gemma 4 E, E4B; la model card no detalla la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion Q4_K_M), empaquetado como Sii Capsule `.siic` con recepción firmada `.siit` |

Datos de tamaño y verificación del paquete:

| Archivo | Tamaño exacto (bytes) |
|---|---:|
| Base requerido · `gemma-4-E4B-it.Q4_K_M.gguf` | 5.335.290.304 |
| Cápsula · `Gemma-4-E4B-SCA-Q4_K_M.siic` | 31.132.134 |
| Recepción firmada · `Gemma-4-E4B-SCA-Q4_K_M.siit` | 1.756 |
| Salida restaurada · `gemma-4-E4B-it-SCA-heresy.Q4_K_M.gguf` | 5.302.269.600 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo subyacente ni su proceso de entrenamiento. Se sabe que `gemma-4-E4B-it-SCA-heresy` deriva de `mradermacher/gemma-4-E4B-it-GGUF`, una cuantización Q4_K_M en formato GGUF de la familia Gemma 4 E4B, y que la variante "SCA Heresy" es una edición comunitaria cuyo comportamiento "puede diferir del modelo de referencia" al responder a algunas peticiones, según el propio autor. No se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

La innovación destacable de este artefacto no está en el modelo, sino en el mecanismo de distribución: la cápsula almacena únicamente la diferencia respecto al GGUF base y se restaura en aproximadamente 10,66 segundos en un M1 Pro cuando el base ya está en disco (tiempos variables según hardware y almacenamiento). El autor afirma haber verificado la restauración comparando byte a byte con el archivo publicado por mradermacher y comprobando que tres respuestas de chat cortas coinciden con el original; estas comprobaciones cubren restauración y chat de texto, no precisión en tareas.

## Capacidades

- Generación de texto y chat conversacional en el GGUF restaurado (el paquete cubre únicamente el GGUF de texto).
- Ejecución local con builds compatibles de llama.cpp.
- Restauración verificable del archivo original mediante SHA-256 y recepción firmada.
- Recuperación automática del GGUF base desde Hugging Face si no está presente en disco.
- Restauración offline si se dispone localmente del base con el SHA-256 esperado.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Distribución de GGUF grandes con poca transferencia: un equipo que ya tiene `gemma-4-E4B-it.Q4_K_M.gguf` descarga solo 31,13 MB en lugar de 5,30 GB, una reducción del 99,41 % en el tráfico de red.
- Despliegue local en Apple Silicon: tras restaurar con Sii Unfold en un M1 Pro (unos 10,66 segundos con el base disponible), el GGUF resultante se ejecuta con llama.cpp para chat de texto en el propio equipo.
- Integridad de la cadena de suministro de modelos: el flujo de verificación (SHA-256 del base, del archivo restaurado y de la cápsula, más la recepción firmada `.siit`) permite auditar que un GGUF comunitario no ha sido alterado en tránsito.
- Replicación reproducible de experimentos: investigadores que necesitan el mismo GGUF exacto que usó otro grupo pueden reconstruirlo a partir de la cápsula y el base, con comprobación byte a byte.
- Distribución en entornos con ancho de banda restringido: sedes remotas o laboratorios con conexión limitada descargan el delta de 31,13 MB y, si el base ya está cacheado, evitan los 5,30 GB completos.
- Automatización de aprovisionamiento de modelos: el comando `hf download` recupera cápsula y recepción juntas, y Sii Unfold puede obtener el base exacto desde Hugging Face, integrable en scripts de provisión de máquinas de desarrollo.
- Catalogación y archivado de ediciones comunitarias: el registro de release de Super ii documenta el paquete y su correspondencia con el archivo publicado por mradermacher, útil para trazabilidad de variantes "SCA Heresy".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta rendimiento del proceso de restauración: aproximadamente 10,66 segundos en un M1 Pro con el base correspondiente ya disponible. No hay latencia ni throughput de inferencia documentados.

## Requisitos de hardware

- Espacio en disco: unos 10,67 GB para base, cápsula y archivo restaurado juntos, más espacio temporal adicional.
- Inferencia: el tamaño del GGUF restaurado es de 5.302.269.600 bytes (unos 5,30 GB), por lo que la VRAM o memoria unificada necesaria para cargarlo ronda esa cifra como mínimo, sin contar el contexto KV; no hay cifras oficiales de VRAM en la información disponible.
- GPU recomendadas: no disponible. El flujo de restauración documentado apunta a Apple Silicon (probado en M1 Pro); no se listan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no confirmado por el autor; un GGUF Q4_K_M de 5,30 GB es compatible con GPUs con 8 GB o más de VRAM en función del contexto, pero no hay validación publicada en la información disponible.
- Opciones de despliegue: llama.cpp (requisito del autor para abrir el GGUF restaurado); Sii Unfold / `sii-open` para macOS Apple Silicon en la restauración. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Transferencia necesaria | Cómo se obtiene |
|---|---|---|---|---|
| Sii-Gemma-4-E4B-SCA-Q4_K_M (esta cápsula) | Sii Capsule `.siic` + recepción `.siit` | Apache 2.0 | 31,13 MB si ya tienes el base; 5,37 GB si descargas base + cápsula | Sii Unfold en Apple Silicon (requiere cuenta en Super ii) |
| `mradermacher/gemma-4-E4B-it-SCA-heresy-Q4_K_M` | GGUF directo | no disponible en la información disponible | 5,30 GB | Descarga directa desde Hugging Face, sin herramienta extra |
| `mradermacher/gemma-4-E4B-it-Q4_K_M` | GGUF directo | no disponible en la información disponible | 5,34 GB | Descarga directa desde Hugging Face |
| `mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF` (repo completo) | GGUF en repo | no disponible en la información disponible | 5,30 GB por archivo | Descarga directa con `hf download` o similar |

Parámetros, contexto y benchmarks: no disponibles para ninguno de los elementos comparados en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que esta edición comunitaria "cambia cómo responde el modelo a algunas peticiones" y que su comportamiento puede diferir del modelo de referencia; conviene revisar sus respuestas antes de usarlo en una aplicación.
- Las verificaciones del autor cubren restauración y chat de texto, no precisión en tareas: no hay garantía de calidad ni de alineación respecto al referencia.
- No se documentan sesgos conocidos, límites de contexto, idiomas soportados ni riesgo de alucinación del modelo subyacente.
- La licencia Apache 2.0 se declara en la ficha, pero la licencia del modelo base de Gemma no se detalla en la información disponible; verificar términos de uso antes de un despliegue comercial.
- El paquete cubre solo el GGUF de texto; no incluye pesos de otras modalidades.
- El flujo de restauración documentado depende de macOS Apple Silicon, de instalar Sii Unfold y de disponer de una cuenta en Super ii; el comando de instalación se ejecuta con `curl | sh`, práctica que debe revisarse antes de usarla en producción.
- El tamaño declarado del repositorio en Hugging Face es de 0,0 GB, coherente con un artefacto delta, pero no con el tamaño del modelo completo; no confundir el tamaño del repo con los 5,30 GB restaurados.
- Las restauraciones necesitan unos 10,67 GB libres más espacio temporal adicional.
- No hay datos de throughput ni de VRAM validados para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/superiilab/Sii-Gemma-4-E4B-SCA-Q4_K_M
- Descarga de la cápsula: https://huggingface.co/superiilab/Sii-Gemma-4-E4B-SCA-Q4_K_M/resolve/main/Gemma-4-E4B-SCA-Q4_K_M.siic?download=true
- Página del modelo en Super ii: https://superii.site/models/releases/sii/Gemma-4-E4B-SCA-Q4_K_M
- Base Q4_K_M de mradermacher: https://huggingface.co/mradermacher/gemma-4-E4B-it-GGUF/resolve/bccd4df108bbde6cd495f2594c17a5182bc59304/gemma-4-E4B-it.Q4_K_M.gguf
- Repo de la edición SCA Heresy en mradermacher: https://huggingface.co/mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF/tree/f01895c2a84b9bdfb0e29db9866f4facfb822be5
- GGUF independiente de la edición SCA Heresy: https://huggingface.co/mradermacher/gemma-4-E4B-it-SCA-heresy-GGUF/resolve/f01895c2a84b9bdfb0e29db9866f4facfb822be5/gemma-4-E4B-it-SCA-heresy.Q4_K_M.gguf
- Registro de release de Super ii: https://superii.site/capsules/Gemma-4-E4B-Q4_K_M/catalog.json
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Alta en Super ii: https://superii.site/sign-up?redirect_url=%2Faccount
- llama.cpp: https://github.com/ggml-org/llama.cpp
