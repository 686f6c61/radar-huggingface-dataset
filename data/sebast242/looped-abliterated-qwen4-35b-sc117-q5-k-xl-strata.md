# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q5-K-XL-STRATA

## Resumen

Este repositorio no contiene pesos de modelo, sino un kit de instalación y documentación para ejecutar el modelo comunitario SC117 Qwen4-35B-A3B Abliterated en cuantización UD-Q5_K_XL con el adaptador Strata Loop (multiplicador ×2 por defecto) sobre Windows. El autor, sebast242, publica los scripts de instalación, la configuración del runtime Strata 0.2.41 y las instrucciones para conectarlo a su cliente ShaetherLm 1.6.3 a través de una API compatible con OpenAI en `http://127.0.0.1:8195/v1`.

El modelo subyacente es una variante "abliterated" (con la capa de rechazo eliminada) del Qwen4-35B-A3B, una arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. El kit aplica un bucle de dos pasadas (Loop T=2) sobre el modelo mediante el adaptador de Strata, lo que incrementa la profundidad efectiva de cómputo a costa de velocidad: en las pruebas del autor, la generación cae de 86,7 tok/s (×1) a 50,9 tok/s (×2) en una RTX 5070 Ti de 16 GB.

Su relevancia es acotada pero práctica: demuestra cómo desplegar un modelo MoE de 35B en una GPU de consumo de 16 GB mediante cuantización Q5_K_XL, offloading de capas a RAM (unos 26 GiB de RAM en las pruebas) y un bucle de inferencia adicional, con ventanas de contexto configuradas de hasta 134.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4-35B-A3B), con bucle de inferencia ×2 mediante adaptador Strata Loop |
| Parametros totales | ~35.000 millones (según nomenclatura Qwen4-35B-A3B; no confirmado en la información) |
| Parametros activos | ~3.000 millones (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | 134.144 tokens en benchmarks; 90.112 en perfil Performance; 8.192 en perfil Compatible |
| Tipos de cuantizacion | UD-Q5_K_XL (formato GGUF); el motor Strata se denomina "q4-lite CUDA 13 engine 0.1.93" |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (shards UD-Q5_K_XL alojados en el repositorio de SC117) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de la familia Qwen4 con 35B parámetros totales y activación dispersa (~3B por token). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La variante "abliterated" de SC117 modifica los pesos para anular la dirección de rechazo, un procedimiento habitual en modelos derivados de la comunidad.

La capa añadida por este kit es el adaptador Strata Loop, que aplica dos pasadas de cómputo (T=2) sobre el modelo en cada token generado, incrementando la profundidad efectiva sin cambiar los parámetros. El kit incluye salvaguardas para el modo nativo ×1 (`--spec 2` mínimo y `STRATA_PREFILL_LAYER_MAJOR=0`) y un workaround `--prefill auto` para la regresión de velocidad de lectura observada con el motor 0.1.93 en modo T2. El autor indica que T3 se descartó por riesgo de repetición.

## Capacidades

- Generación de texto autoregresiva en el motor Strata con API local compatible con OpenAI.
- Inferencia con contexto largo (hasta 134.144 tokens en benchmarks; 90.112 configurados en el perfil Performance).
- Modo de bucle configurable: ×1 nativo o ×2 con el adaptador Loop (×2 por defecto en el kit).
- Servidor local en `http://127.0.0.1:8195/v1` consumible desde clientes con API compatible (ShaetherLm u otros).
- Perfiles de despliegue preconfigurados: Performance y Compatible.
- al either: capacidades de tool calling, agentes, visión, audio, razonamiento explícito o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Ejecución local de un MoE de 35B en GPU de consumo: el kit permite correr el modelo en una RTX 5070 Ti de 16 GB con offloading a RAM (unos 26 GiB), útil para desarrollo y pruebas sin acceso a H100 o A100.
- Integración en clientes locales con API compatible con OpenAI: apuntando cualquier cliente a `http://127.0.0.1:8195/v1` se obtiene un endpoint de chat completions local.
- Experimentación con bucle iterativo de inferencia: comparar salidas ×1 frente a ×2 para evaluar el efecto del bucle en calidad frente a velocidad (86,7 vs 50,9 tok/s).
- Procesamiento de documentos largos: el perfil Performance (90.112 tokens) permite pasar contratos, informes o bases de código extensas en una sola solicitud.
- Evaluación de modelos abliterated: útil para investigadores que analizan el efecto de la ablación de rechazo en modelos MoE de gran tamaño.
- Reproducibilidad y verificación de integridad: el instalador comprueba los digests SHA-256 de los shards GGUF y del kit, lo que permite montar un entorno reproducible en Windows.
- Estudio de latencia con contextos variables: los datos del autor (lectura 327 tok/s en ×1, 183 tok/s en ×2) sirven de referencia para dimensionar máquinas.

## Benchmarks y rendimiento

Los únicos datos publicados son las pruebas locales de velocidad del autor, no benchmarks de calidad:

| Modo | Lectura (tok/s) | Generación (tok/s) | RAM (GiB) | Contexto |
|---|---:|---:|---:|---:|
| Loop ×1 | 327 | 86,7 | 26,4 | 134.144 tokens |
| Loop ×2 | 183 | 50,9 | 25,8 | 134.144 tokens |

Hardware de prueba: RTX 5070 Ti (16 GB VRAM), 32 GB RAM, SSD, Windows, motor Strata 0.1.89 (los benchmarks son de la versión 0.1.89; el kit v1.3 usa Strata 0.2.41). El autor advierte de que son medias de solicitudes completadas, no velocidades garantizadas.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM: 16 GB en la GPU de pruebas (RTX 5070 Ti); el perfil Compatible (8.192 tokens) reduce el uso de VRAM; el perfil Performance (90.112 tokens) tiene menos margen.
- RAM: unos 26 GiB en las pruebas con contexto de 134.144 tokens; el autor recomienda 32 GB de RAM.
- Almacenamiento: al menos 75 GB libres en un SSD para el kit, los shards GGUF y el runtime.
- GPU: RTX 5070 Ti probada; no se indican otras GPU recomendadas ni soporte en A100/H100.
- Caben en GPU de consumo: sí, según la configuración probada (16 GB VRAM con offloading a RAM).
- Controlador: CUDA 13 compatible con NVIDIA.
- Despliegue: solo Strata 0.2.41 (Control 0.1.93 y motor CUDA 13 0.1.93) mediante `INSTALL.cmd` y `START.cmd` en Windows; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (lectura 327/183 tok/s; generación 86,7/50,9 tok/s en ×1/×2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Abliterated UD-Q5_K_XL (este kit) | 35B totales / ~3B activos | 134.144 tokens (benchmarks) | 86,7 tok/s gen ×1; 50,9 tok/s ×2 en RTX 5070 Ti | no disponible | GGUF en SC117, kit Windows en GitHub |
| Qwen4-35B-A3B original | 35B / ~3B activos | no disponible | no disponible | no disponible | Hugging Face (repositorio de referencia) |
| Adaptador Strata Loop (strata-engine/Qwen4-35B-A3B-Strata) | N/A (adaptador) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no aloja pesos; depende de que los shards GGUF de SC117 sigan disponibles y sin cambios de revisión.
- El procedimiento "abliterated" elimina la capa de rechazo del modelo, lo que implica que puede producir contenido tóxico, sesgado o inapropiado sin filtrado; no apto para productos de cara al público sin moderación adicional.
- El autor documenta que el modo ×3 provocó repeticiones; el bucle introduce un riesgo de degradación de calidad no cuantificado.
- Los benchmarks son locales, con una sola GPU y promedios de solicitudes completadas; no hay benchmarks estandarizados de calidad.
- Riesgo de alucinación no evaluado en la información disponible.
- Licencia del modelo y del kit: no disponible; verificar antes de uso comercial.
- Idiomas soportados: no disponibles.
- Solo Windows y CUDA 13; no se documenta soporte para Linux ni macOS.
- El instalador requiere 75 GB libres y descarga componentes de terceros (Strata de Niko1221); su seguridad y licencia conviene revisarla.
- El número de descargas del repositorio es 0 y los likes son 1: proyecto muy reciente y con poca validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q5-K-XL-STRATA
- Kit Windows v1.3 y ShaetherLm 1.6.3: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.6.3
- Checksum SHA-256 del kit: https://github.com/sebast242-creator/ShaetherLm/releases/download/1.6.3/ShaetherLm_Strata_Qwen4-35B-A3B-abliterated-UD-Q5_K_XL_LOOPED_Windows_Kit_v1.3.zip.sha
- Guía de instalación Q5: https://github.com/sebast242-creator/Qwen4-35B-Abliterated-Q5-Loop-Strata-for-Windows
- Shards GGUF Q5 de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/f0341d188c5a9b7b1189705216afc071a94646c7/UD-Q5_K_XL
- Strata 0.2.41: https://github.com/Niko1221/Strata/releases/tag/v0.2.41
- Motor q4-lite CUDA 13 0.1.89 (benchmarks históricos, Strata 0.2.37): https://github.com/Niko1221/Strata/releases/tag/v0.2.37
- Adaptador Strata Loop: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Captura consola ×1: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q5-K-XL-STRATA/blob/main/q5%20x1.png
- Captura consola ×2: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q5-K-XL-STRATA/blob/main/q5%20x2.png
