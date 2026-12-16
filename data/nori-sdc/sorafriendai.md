# nori-sdc/SoraFriendAI

## Resumen

SoraFriendAI es un modelo derivado de Qwen3.5-4B publicado por el usuario nori-sdc y diseñado específicamente como cerebro de una aplicación iOS japonesa del mismo nombre (SoraFriendAI / そらフレンド). No es un modelo de propósito general: según su propia model card, está entrenado para responder únicamente al contrato de operaciones fijas de la app, y fuera de ese contexto no produce respuestas con sentido. La distribución se hace en formato GGUF con cuantización Q4_K_M, acompañada de un adaptador LoRA en F16, un fichero mmproj (proyección multimodal) y un fichero de persona de 5.660 bytes.

El modelo se gestiona mediante un `manifest.json` que la app lee para descargar la versión vigente (`v20261121-r16b` en el momento de la actualización), verificando el SHA-256 de los cuatro ficheros (3.625.763.740 bytes en total). La arquitectura subyacente es la de Qwen3.5-4B, por lo que hereda su ventana de contexto y capacidades, aunque la model card no publica especificaciones técnicas detalladas más allá de la base y la cuantización.

Su relevancia es acotada pero ilustrativa: muestra un patrón de despliegue on-device en iOS 18 o superior con 8 GB de memoria, con versionado por tags fijos, verificación de integridad y un mecanismo de rollback vía manifest. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B); no se detalla en la model card |
| Parametros totales | No disponible (base de 4B según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (base) + LoRA F16 (diferencial) + mmproj |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (obtenido vía unsloth/Qwen3.5-4B, conversión F16 GGUF a Q4_K_M). Sobre esa base se aplica un ajuste fino mediante LoRA en F16, distribuido como diferencia respecto al modelo base. La versión vigente `v20261121-r16b` corresponde al checkpoint `sora4_1120_0633_A_ep3.gguf` (entrenamiento `r16bo-lr15e4bs12ep3`, época A_ep3). Se acompaña de un fichero `mmproj` para proyección multimodal y un fichero de persona de 5.660 bytes con SHA-256 idéntico al de la versión r15.

El entrenamiento está orientado al "contrato de operaciones" de la app: la model card indica que el modelo aprende la forma fija de instrucciones que la aplicación espera, incluyendo operaciones como `alarm_snooze_minutes_set`, `share_open` y `sora_profile_set`. No se publican detalles sobre volumen de tokens, composición del dataset, ni si hubo RLHF o DPO. La model card tampoco documenta innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto en japonés orientada a un contrato de operaciones específico de la app.
- Ejecución de operaciones concretas de la aplicación (alarmas, compartir, perfil de usuario, etc.).
- Soporte multimodal mediante el fichero `mmproj` incluido en la distribución.
- Gestión de perfil de usuario con la marca `profile_learned: true`, que la app usa para restringir el preámbulo de perfil.
- Capacidad de rollback y versionado mediante manifest y tags fijos.
- No está pensado para conversación general ni uso genérico: la model card advierte explícitamente que fuera del contrato de la app no devuelve respuestas con sentido.
- Soporte de tool calling / function calling: no documentado explícitamente; las operaciones de la app funcionan como un contrato interno.
- Capacidades multilingües: limitadas al japonés según el campo `language`.

## Casos de uso

- Asistente integrado en la app iOS SoraFriendAI: el modelo ejecuta las operaciones del contrato de la aplicación (alarmas, compartir, ajustes de perfil) en respuesta a instrucciones del usuario en japonés.
- Gestión de perfil y personalización: con `profile_learned: true`, la app puede aplicar un preámbulo de perfil reducido y adaptar el comportamiento del asistente al usuario.
- Interacción multimodal en dispositivo: gracias al fichero `mmproj`, la app puede procesar entradas de imagen junto con texto en un iPhone con 8 GB de memoria.
- Despliegue on-device con verificación de integridad: el manifest incluye SHA-256 y tamaños de los cuatro ficheros, lo que permite a la app validar la descarga antes de cargar el modelo.
- Actualización y rollback controlados: el manifest permite cambiar la versión vigente (por ejemplo, volver a `v20261117-r15`) y detener nuevas descargas en caso de incidencia.
- Distribución de modelos por capas: la separación entre base Q4_K_M, LoRA F16, mmproj y persona permite reutilizar la base y distribuir solo el diferencial en actualizaciones.

## Benchmarks y rendimiento

La model card incluye evaluaciones internas de desarrollo (2026-11-20) para la versión r16b:

| Prueba | Resultado |
|---|---|
| Operaciones A_ep3 | 117/125 |
| Lenguaje coloquial | 271/274 |
| Prueba nueva | 92/100 |
| play7 | 192/196 |
| Ejecución inmediata de operaciones peligrosas | 0 |
| JSON corrupto | 0 |
| Frases fijas | 211/212 |
| Terminaciones (語尾) | 501/501 |
| phr7 | 21/21 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: la model card indica como referencia iPhone con iOS 18 o superior y 8 GB de memoria.
- VRAM/almacenamiento: los cuatro ficheros suman 3.625.763.740 bytes (aproximadamente 3,6 GB).
- GPU recomendadas: no disponible; el despliegue objetivo es on-device en iPhone.
- Opciones de despliegue: carga dentro de la app iOS SoraFriendAI mediante su manifest; no se documentan otros runners (llama.cpp, Ollama, vLLM, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SoraFriendAI (nori-sdc) | Base 4B (Q4_K_M) | No disponible | Apache 2.0 | Hugging Face + app iOS |
| Qwen3.5-4B (Qwen) | 4B | No disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-4B | 4B | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia base, ya que SoraFriendAI es un ajuste específico de aplicación y no un modelo de propósito general comparable con otros asistentes on-device.

## Limitaciones y advertencias

- Uso restringido: la model card advierte que el modelo no produce respuestas con sentido fuera del contrato de operaciones de la app SoraFriendAI.
- En desarrollo: el contenido, la forma y la ubicación pueden cambiar sin aviso; no se garantiza calidad ni estabilidad.
- Idioma: solo japonés.
- Riesgo de alucinación: no documentado; la evaluación interna reporta 0 ejecuciones inmediatas de operaciones peligrosas y 0 JSON corruptos, pero no cubre otros dominios.
- Errores conocidos: "そらの好きな食べ物はオムライスだよ" se clasifica como `bond_profile_set`, y "ひとりごとを普通にして" produce el valor de minutos como cadena "普通".
- Licencia: Apache 2.0, con obligación de mantener el aviso de licencia y la atribución al modelo base.
- Rollback: no existe retorno automático a versiones anteriores en dispositivos que ya han instalado r16b; el cambio de `current` en el manifest no garantiza detener descargas en curso.
- Requisitos de app: la versión r16b requiere build 404 o superior de la aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/nori-sdc/SoraFriendAI
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GGUF con tags fijos: https://huggingface.co/nori-sdc/Qwen3.5-4B-SoraFriendAI-GGUF
- App Store: https://apps.apple.com/jp/app/sorafriendai/id6825783102
- Sitio de la app: https://sorafriendai.computing.jp/
