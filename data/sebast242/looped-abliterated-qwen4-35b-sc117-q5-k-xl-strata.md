# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q5-K-XL-STRATA

## Resumen

Este repositorio de Hugging Face, publicado por el usuario sebast242, documenta un kit de despliegue para Windows que permite ejecutar el modelo Qwen4-35B-A3B en su variante abliterated y cuantizada en UD-Q5_K_XL, obtenida del autor SC117, junto con el adaptador Strata Loop del proyecto Strata. No se trata de un fine-tune nuevo ni de un hosting de pesos: el repositorio actúa como guía de instalación y como punto de entrada a un kit descargable desde GitHub que verifica los shards GGUF mediante SHA-256.

El modelo base es un Qwen4 35B-A3B, es decir, una arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según indica la nomenclatura A3B. La variante abliterated elimina o atenúa las capas de rechazo del modelo original. El adaptador Strata Loop introduce un bucle de inferencia configurable (T=2 por defecto, con T=1 nativo y T=3 experimental) sobre el runtime Strata 0.2.42, orientado a ejecución local en GPU consumer con CUDA 13.

Su relevancia es de nicho: muestra una cadena completa de despliegue local (GGUF cuantizado, runtime propio, API compatible con OpenAI y cliente ShaetherLm) con cifras medidas en una RTX 5070 Ti de 16 GB de VRAM, algo poco habitual para un modelo de 35B en MoE. La licencia y los idiomas del modelo base no aparecen documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según la nomenclatura Qwen4-35B-A3B; no detallada en la model card) |
| Parametros totales | 35B (por nomenclatura; no confirmado en la fuente) |
| Parametros activos | ~3B (por nomenclatura A3B; no confirmado en la fuente) |
| Longitud de contexto | 134.144 tokens en los benchmarks; perfil Performance configurado a 90.112 tokens; perfil Compatible a 8.192 tokens |
| Tipos de cuantizacion | GGUF UD-Q5_K_XL (unquantized dynamic Q5_K_XL de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (shards descargados separadamente desde SC117/Qwen4-35B-A3B-abliterated-UD-GGUF) |

## Arquitectura y entrenamiento

El modelo base sigue la línea Qwen4 en configuración de mezcla de expertos con 35B de parámetros totales y aproximadamente 3B activos por token, según se deduce de la nomenclatura "35B-A3B". La model card no aporta detalles sobre número de capas, dimensión oculta, número de expertos, datos de entrenamiento, uso de RLHF o DPO, ni innovaciones de atención. El repositorio tampoco documenta cómo se realizó la ablituación, más allá de que los pesos provienen del usuario SC117 y están cuantizados en UD-Q5_K_XL.

La capa diferencial es el adaptador Strata Loop, que introduce un mecanismo de bucle de inferencia con parámetro T. Con T=2 (valor por defecto) el modelo procesa dos pasadas internas por token generado; con T=1 ejecuta una pasada nativa con salvaguardas específicas (mínimo `--spec 2` y `STRATA_PREFILL_LAYER_MAJOR=0`); con T=3 fue probado pero mostraba tendencia a la repetición. El runtime Strata 0.2.42 incluye un motor cuantizado q4-lite para CUDA 13 y un perfil de decodificación especulativa parcial. La model card menciona que el bucle T2 incorpora un workaround `--prefill auto` para un problema de velocidad de lectura detectado con la versión 0.1.93 del motor.

## Capacidades

- Generación de texto en el runtime Strata, servida mediante API local compatible con OpenAI en `http://127.0.0.1:8195/v1` con model ID `qwen4-35b-a3b-aether-abliterated-ud-q5_k_xl`.
- Modo bucle configurable (T=1, T=2, T=3) orientado a mejorar coherencia en razonamiento multi-paso a cambio de throughput.
- Ejecución local en Windows con stack CUDA 13 y motor q4-lite de Strata.
- Integración con el cliente ShaetherLm 1.7.0 mediante "Compatible API" o "Settings → Connection → Strata".
- Ventana de contexto configurable entre 8.192 y 134.144 tokens según perfil.
- Variante abliterated: orientada a reducir rechazos del modelo original; no se documentan evaluaciones de seguridad ni de capacidades diferenciales tras la ablituación.
- Capacidades de tool calling, agentes, visión, audio, matemáticas o código: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Ejecución local de un modelo MoE de 35B en una workstation con GPU consumer de 16 GB: la combinación de cuantización Q5_K_XL y runtime Strata permite cargarlo con 26 GiB de RAM del sistema y 16 GB de VRAM, algo imposible para un dense de 35B en la misma máquina.
- Experimentación con bucle de inferencia sobre un LLM: el adaptador Strata Loop permite comparar T=1, T=2 y T=3 sobre el mismo prompt y medir compromiso entre calidad y velocidad (86,7 tok/s con T=1 frente a 50,9 tok/s con T=2 en la RTX 5070 Ti).
- Desarrollo de agentes locales con contexto largo: el perfil Performance ofrece 90.112 tokens configurados (134.144 en benchmarks), útil para pipelines que procesan documentación extensa o repositorios sin salir del equipo.
- Evaluación de modelos abliterated: investigadores que necesitan medir el impacto de la ablituación sobre seguridad, utilidad o alucinación pueden reproducir el setup exacto con verificación de hashes.
- Pruebas de infraestructura LLM local: la API compatible con OpenAI en localhost:8195 permite probar clientes y wrappers existentes frente a un backend no estándar (Strata) sin reescribir el código.
- Benchmark de rendimiento en hardware consumer: la ficha y los logs publicados sirven como plantilla para comparar throughput y consumo de VRAM/RAM en una RTX 5070 Ti entre modos T1/T2.
- Documentación reproducible para Windows: el kit fija versiones (Strata 0.2.42, ShaetherLm 1.7.0, CUDA 13) y sumas SHA-256, útil como referencia para equipos que necesitan infraestructuras deterministas.

## Benchmarks y rendimiento

Resultados locales publicados en la model card, medidos en una RTX 5070 Ti (16 GB VRAM), 32 GB de RAM y motor Strata 0.1.89 con ventana de 134.144 tokens sobre pesos UD-Q5_K_XL:

| Modo | Lectura (tok/s) | Generación (tok/s) | RAM (GiB) |
|---|---:|---:|---:|
| ×1 (nativo) | 327 | 86,7 | 26,4 |
| ×2 (loop, valor por defecto) | 183 | 50,9 | 25,8 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: el setup se probó en una GPU de 16 GB (RTX 5070 Ti) y el perfil Compatible existe precisamente para dar más margen de VRAM, por lo que se infiere que en el perfil Performance de 90.112 tokens el modelo satura parcialmente los 16 GB con offload a RAM del sistema. No se proporcionan cifras exactas de VRAM ocupada.
- RAM del sistema: 26,4 GiB con T=1 y 25,8 GiB con T=2; se recomienda al menos 32 GB.
- Disco: al menos 75 GB libres en SSD para el kit completo y los shards GGUF.
- GPU recomendadas: RTX 5070 Ti (16 GB) es el único hardware con resultados publicados. No hay datos para A100, H100, RTX 4090 ni otras GPU consumer.
- Despliegue: runtime Strata 0.2.42 (motor CUDA 13 q4-lite), con API compatible OpenAI en 127.0.0.1:8195; cliente ShaetherLm 1.7.0. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Driver: se requiere un driver de NVIDIA compatible con CUDA 13.
- Throughput: 327 tok/s de lectura y 86,7 tok/s de generación en modo T1; 183 y 50,9 en T2. Son medias de peticiones completadas, no garantizadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B abliterated UD-Q5_K_XL Loop (este repo) | 35B totales / ~3B activos | Hasta 134.144 tokens en benchmarks | No disponible | Setup Windows validado con Strata |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos | No disponible | No disponible | Pesos GGUF originales sin adaptador Loop |
| strata-engine/Qwen4-35B-A3B-Strata | 35B totales / ~3B activos | No disponible | No disponible | Adaptador Strata Loop sin cuantización específica |
| Qwen4 35B-A3B original (no listado en la fuente) | 35B totales / ~3B activos | No disponible | No disponible | Modelo base sin ablituación; referencia habitual pero no documentada aquí |

No se aportan modelos comparables de otras familias en la información disponible; la comparativa se limita a los derivados directos del mismo modelo base.

## Limitaciones y advertencias

- No se publica la licencia del modelo base ni del adaptador; antes de uso comercial debe verificarse la licencia de Qwen4-35B-A3B y del runtime Strata.
- La variante es abliterated: se ha eliminado o reducido el comportamiento de rechazo del modelo original, lo que puede incrementar respuestas inapropiadas o inseguras en producción. No hay evaluaciones de seguridad publicadas.
- Riesgo de alucinación: no se han publicado mediciones; el modo bucle T=2 puede amplificar errores si el modelo es inconsistente entre pasadas, y T=3 mostraba tendencia a la repetición.
- El kit está limitado a Windows y CUDA 13; no hay rutas para Linux ni para GPUs AMD o Apple.
- El repositorio no aloja pesos (0 GB): depende de descargar shards GGUF externos desde el repo de SC117 y de que estos sigan disponibles; cualquier cambio o retirada rompe la reproducibilidad.
- Las cifras de rendimiento son promediadas sobre peticiones completadas en una única configuración de hardware; el autor advierte explícitamente de que no son velocidades garantizadas.
- El perfil Performance (90.112 tokens) puede no cargar en GPUs de 16 GB si el sistema no tiene RAM libre suficiente; el autor recomienda entonces el perfil Compatible (8.192 tokens).
- La versión del motor Strata usada en los benchmarks (0.1.89) no coincide con la del kit (0.2.42), por lo que las cifras pueden no reflejar exactamente el comportamiento del paquete actual.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay validación comunitaria ni informes de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q5-K-XL-STRATA
- Kit Windows v1.3 y ShaetherLm 1.7.0 (release GitHub): https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.7.0
- SHA-256 del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/1.7.0/ShaetherLm_Strata_Qwen4-35B-A3B-abliterated-UD-Q5_K_XL_LOOPED_Windows_Kit_v1.3.zip.sha
- Guía de instalación Q5: https://github.com/sebast242-creator/Qwen4-35B-Abliterated-Q5-Loop-Strata-for-Windows
- Pesos GGUF de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/f0341d188c5a9b7b1189705216afc071a94646c7/UD-Q5_K_XL
- Release Strata 0.2.42: https://github.com/Niko1221/Strata/releases/tag/v0.2.42
- Release histórica Strata 0.2.37 (benchmarks con motor 0.1.89): https://github.com/Niko1221/Strata/releases/tag/v0.2.37
- Adaptador Strata Loop: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Capturas de consola T1 y T2: visibles en la propia model card del repositorio (archivos `q5 x1.png` y `q5 x2.png`).
