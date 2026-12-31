# OutrCore/outrcore-marketplace-sealed-packages

## Resumen

OutrCore Marketplace — Sealed Offline Docker Bundles es un repositorio de Hugging Face publicado por OutrCore que no contiene un modelo en formato convencional, sino un conjunto de bundles Docker autocontenidos y cifrados para la evaluación offline de dos modelos de la familia OutrCore: `outrcore/qwen3.8-27b-v1.4` (27.000 millones de parametros, empaquetado a 2,41 BPW, unos 7,90 GiB) y `outrcore/qwen4-35b-a3b` (35.000 millones de parametros totales con arquitectura A3B, empaquetado a 3,00 BPW, unos 17,49 GiB). El repo ocupa 46,9 GB, frente a los 7,90 GiB y 17,49 GiB referidos a los pesos comprimidos de cada bundle.

El problema que resuelve es la distribución de pesos y código de inferencia en entornos aislados: cada shard de modelo está cifrado con AES-256-GCM bajo el esquema propietario `OCEN-v1`, y cada imagen Docker incluye exclusivamente binarios nativos `.so` de C++/Cython y cubins CUDA en formato SASS, sin ficheros fuente `.py`/`.cpp`/`.cu`/`.ptx` ni pesos en claro. Para descifrar los pesos en memoria RAM se exige un token de activación Ed25519 + HKDF-SHA256 (`oc_act_...`) vinculado al UUID de hardware del dispositivo objetivo. No requiere login en Hugging Face ni variable `HF_TOKEN`.

Su relevancia es acotada pero concreta: documenta un modelo de negocio de distribución cerrada sobre pesos derivados de arquitecturas Qwen, con un esquema de cinco capas de seguridad y pruebas de red team publicadas en el repositorio GitHub del autor. No es un modelo abierto en el sentido habitual: no se publican pesos descargables sin token, ni ficha técnica de entrenamiento, ni licencia permisiva.

## Especificaciones tecnicas

Los datos proceden de la model card y de los metadatos del repositorio. No hay información sobre arquitectura interna, idiomas ni formatos de pesos más allá de lo indicado.

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nombres de bundle sugieren base Qwen3.8 de 27B y Qwen4 con 35B totales tipo A3B, sin confirmar) |
| Parametros totales | 27 000 millones (`outrcore/qwen3.8-27b-v1.4`) y 35 000 millones (`outrcore/qwen4-35b-a3b`) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere activación parcial, sin cifra confirmada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | empaquetado a 2,41 BPW (~7,90 GiB) y 3,00 BPW (~17,49 GiB); esquema de cifrado `OCEN-v1` (AES-256-GCM) |
| Idiomas soportados | no disponible |
| Licencia | `outrcore-proprietary` (campo `license: other`, `license_name: outrcore-proprietary`) |
| Formato de pesos | shards cifrados AES-256-GCM dentro de imágenes Docker; sin safetensors ni GGUF en claro |

Metadatos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID | OutrCore/outrcore-marketplace-sealed-packages |
| Autor | OutrCore |
| Pipeline | no disponible |
| Descargas | 0 |
| Likes | 1 |
| Tamano del repo | 46,9 GB |
| Creado | 2026-12-27 |
| Actualizado | 2026-12-30 |
| Región | us |

## Arquitectura y entrenamiento

No se publica información sobre arquitectura de red, número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. Los identificadores internos (`qwen3.8-27b-v1.4` y `qwen4-35b-a3b`) apuntan a arquitecturas de la familia Qwen, presumiblemente transformer y, en el segundo caso, un diseño con activación parcial tipo mixture-of-experts por el sufijo A3B, pero la model card no lo confirma ni detalla capas, cabezales, atención ni función de activación.

Lo diferencial del repositorio no es el entrenamiento sino el empaquetado. Cada shard de modelo se cifra con AES-256-GCM bajo `OCEN-v1` y se distribuye en imágenes Docker que contienen únicamente binarios nativos sin código fuente legible: `.so` compilados de C++/Cython y cubins CUDA en SASS, sin `.py`, `.cpp`, `.cu` ni `.ptx`, y sin pesos en claro. La activación se realiza mediante un token firmado con Ed25519 derivado con HKDF-SHA256 y ligado al UUID de hardware del dispositivo, tras lo cual el descifrado ocurre en RAM. El autor describe además una arquitectura de seguridad de cinco capas y pruebas de red team, sin publicar aquí los detalles técnicos de esas capas.

## Capacidades

La model card no enumera capacidades funcionales del modelo. Las únicas capacidades explícitamente documentadas son de empaquetado y seguridad:

- Distribución offline sin login en Hugging Face ni `HF_TOKEN`, mediante bundles Docker autocontenidos.
- Dos modelos empaquetados: `outrcore/qwen3.8-27b-v1.4` y `outrcore/qwen4-35b-a3b`.
- Cifrado AES-256-GCM (`OCEN-v1`) de todos los shards de pesos.
- Descifrado en RAM condicionado a token de activación `oc_act_...` firmado con Ed25519 y derivado con HKDF-SHA256, atado al UUID de hardware del dispositivo.
- Imágenes Docker con binarios nativos precompilados (C++/Cython `.so`) y cubins CUDA en SASS.
- Bloqueo automático con código de salida 43 en el bundle `OutrCore-Qwen4-35B-A3B` cuando se detecta un Mac de 32 GB.
- Generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multimodalidad y capacidades multilingües: no disponible (no se documentan en la información proporcionada).

## Casos de uso

- Evaluación controlada en entornos aislados: un equipo de seguridad puede desplegar el bundle en una máquina sin conectividad saliente y evaluar el modelo sin exponer pesos en claro en disco, ya que el descifrado se restringe a memoria.
- Distribución comercial con control de acceso por hardware: el token `oc_act_...` atado al UUID del dispositivo permite licenciar la ejecución a hardware concreto, útil para integradores que revenden inferencia local.
- Despliegue en flota heterogénea de estaciones de trabajo: el bundle 27B a 2,41 BPW cabe en MacBook arm64 de 32 GB y en GPUs NVIDIA de 12 GB o más; el bundle 35B A3B a 3,00 BPW se orienta a equipos amd64 de 128 GB y GPUs de 24 GB o más.
- Auditoría de cadena de suministro: al no incluir ficheros fuente `.py`/`.cpp`/`.cu`/`.ptx`, el binario distribuido reduce la superficie de manipulación de código en tiempo de ejecución, aunque traslada la confianza al binario compilado.
- Demostraciones comerciales sin conectividad: la ausencia de `HF_TOKEN` y de login simplifica la puesta en marcha en ferias, entornos con red restringida o instalaciones de clientes sin acceso a Internet.
- Verificación de la capa de seguridad: el repositorio enlaza pruebas de red team y la especificación de cinco capas, lo que permite reproducir el análisis de resistencia frente a extracción de pesos o de binarios antes de un despliegue en producción.
- Análisis del propio esquema de protección por parte de investigadores: la combinación Ed25519 + HKDF-SHA256 + AES-256-GCM con binding a UUID de hardware es un caso de estudio reproducible sobre licenciamiento criptográfico de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Bundle `OutrCore-Qwen3.8-27B-Marketplace-Bundle`: huella de 2,41 BPW, aproximadamente 7,90 GiB de pesos. Hardware recomendado según el autor: MacBook arm64 de 32 GB, ASUS ROG amd64 de 128 GB y GPUs NVIDIA con 12 GB de VRAM o más.
- Bundle `OutrCore-Qwen4-35B-A3B-Marketplace-Bundle`: huella de 3,00 BPW, aproximadamente 17,49 GiB de pesos. Hardware recomendado: ASUS ROG amd64 de 128 GB y GPUs NVIDIA con 24 GB de VRAM o más. El autor indica que se bloquea automáticamente con salida 43 en Mac de 32 GB.
- GPUs concretas (A100, H100, RTX 4090, etc.): no disponible. La model card solo expresa los umbrales de VRAM señalados.
- Cabe en GPU de consumo: sí, el bundle 27B con 12 GB o más de VRAM; el 35B A3B exige 24 GB o más, lo que en consumo corresponde a tarjetas de 24 GB como la RTX 4090, sin confirmación explícita del autor.
- Opciones de despliegue: exclusivamente el paquete Docker propietario del marketplace. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y los pesos no se distribuyen en GGUF ni safetensors.
- Latencia y throughput: no disponible. No se publican cifras de generación por segundo, tiempo a primer token ni consumo energético.

## Comparativa con modelos similares

No hay información suficiente en la fuente para comparar con modelos similares, porque no se indican parámetros activos, contexto, benchmarks ni esquema de cuantización equivalente. La siguiente tabla resume únicamente lo que el repositorio documenta de sus dos bundles.

| Aspecto | Qwen3.8-27B (bundle) | Qwen4-35B-A3B (bundle) |
|---|---|---|
| Parámetros totales | 27 000 millones | 35 000 millones |
| Parámetros activos | no disponible | no disponible |
| Empaquetado | 2,41 BPW (~7,90 GiB) | 3,00 BPW (~17,49 GiB) |
| MacBook arm64 32 GB | sí | no, bloqueo con salida 43 |
| ASUS ROG amd64 128 GB | sí | sí |
| GPU NVIDIA | 12 GB o más | 24 GB o más |
| Licencia | outrcore-proprietary | outrcore-proprietary |
| Contexto | no disponible | no disponible |

Alternativas abiertas de tamaño equivalente o superior (por ejemplo, modelos de la familia Qwen publicados en abierto con licencias permisivas): no disponible, porque la información proporcionada no incluye datos comparables de esos modelos.

## Limitaciones y advertencias

- Licencia propietaria: `outrcore-proprietary` impide asumir derechos de uso comercial, redistribución o modificación; hay que revisar el enlace de licencia del autor antes de cualquier uso en producción.
- Opacidad técnica: no se publican arquitectura, parámetros activos, contexto, idiomas ni benchmarks, por lo que no es posible evaluar la calidad del modelo y del bundle como un único conjunto.
- Confianza en binarios cerrados: al no incluir ficheros `.so`/`.py`/`.cu` legibles, la auditoría de lo que ejecuta la imagen Docker recae íntegramente en el autor.
- Dependencia del token de activación: sin el token `oc_act_...` válido y atado al UUID de hardware, no es posible descifrar los pesos; la pérdida del token o un cambio de hardware inutiliza el bundle.
- Sin cuantizaciones abiertas: no se ofrece GGUF, safetensors ni formatos reproducibles con herramientas estándar como llama.cpp u Ollama, lo que limita el despliegue a la infraestructura propietaria.
- Riesgo de alucinación y sesgos: no disponible, porque no se documentan evaluaciones de seguridad, sesgo ni tasas de alucinación.
- Restricción geográfica y de plataforma: los bundles se dirigen a arm64 y amd64 concretos; el de 35B se bloquea por diseño en Mac de 32 GB, sin explicación de fichas de rendimiento por plataforma.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia pública de validación por parte de la comunidad.
- El campo de idiomas del repositorio aparece como "no disponible", por lo que no se garantiza soporte multilingüe más allá de lo que el modelo base permita; sin documentación al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OutrCore/outrcore-marketplace-sealed-packages
- Guía de usuario del marketplace: https://github.com/outrcore/hybrid-online-mdl/blob/main/docs/marketplace/README.md
- Arquitectura de seguridad de cinco capas y pruebas de red team: https://github.com/outrcore/hybrid-online-mdl/blob/main/docs/marketplace/FIVE_LAYER_SECURITY_ARCHITECTURE.md
- Licencia propietaria: https://github.com/outrcore/hybrid-online-mdl/blob/main/LICENSE-PROPRIETARY.md
- Repositorio principal del autor: https://github.com/outrcore/hybrid-online-mdl
- Resultado de búsqueda web sin relación con el modelo (exchange LBank): https://iq.wiki/wiki/lbank
