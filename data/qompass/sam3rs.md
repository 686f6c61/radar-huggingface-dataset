# qompass/sam3rs

## Resumen

`qompass/sam3rs` es un repositorio de archivo (no un modelo entrenado por el autor) que empaqueta los pesos de SAM 3 de Meta, byte a byte idénticos a `facebook/sam3` (`model.safetensors` con SHA-256 `6d06f0a5f84e435071fe6603e61d0b4cc7b40e0d39d487cfd4d67d8cc11cc14a`), junto con el código de la CLI `sam3rs` (Rust, Apache-2.0) y el harness de verificación de un "seat" local ya retirado. SAM 3 es un modelo de segmentación de imágenes promptable: dado un prompt (punto, caja o texto) devuelve máscaras de segmentación.

El interés del repositorio es de trazabilidad y reproducibilidad: incluye manifiesto SHA-256 de todos los ficheros, evidencias de aceptación (control de IoU con discos plantados, prueba de acuerdo entre dos GPU), binario Linux/CUDA ya compilado y registros de descubrimiento de flota. No aporta pesos nuevos ni fine-tuning; su valor es conservar una copia verificable de los pesos de SAM 3 y del código que los ejecuta. El tamaño del repo figura como 0.0 GB en los metadatos de Hugging Face, lo que no es coherente con un `model.safetensors` de SAM 3 y sugiere que los pesos pueden no estar realmente subidos o que el campo no se ha calculado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos de Meta SAM 3, segmentación promptable; arquitectura interna no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de visión; no se documenta ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (solo se distribuye `model.safetensors` en precisión original; no se listan variantes GGUF, INT8 ni similares) |
| Idiomas soportados | no disponibles |
| Licencia | SAM License (`sam-license`, categoría `other`), con texto en `weights/LICENSE-SAM.txt`; el código `sam3rs` es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `vocab.json` y `merges.txt` para el tokenizador |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: redistribuye los pesos de Meta SAM 3 sin cambios (verificables por SHA-256) bajo la SAM License, acompañados del texto de la licencia tal como exige la sección 1(b)(i). No se proporcionan datos sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o ajuste por preferencias; tampoco se describe en la información disponible si SAM 3 emplea un backbone ViT, un detector de prompts o un módulo de texto para prompts lingüísticos.

La parte técnica propia del repo es el "seat": una CLI en Rust (`seat/examples/seat.rs`, `trial_probe.rs`) y un harness en Python (`broker.py` con reparto entre dos GPU, `proof.sh`, `selfcheck.sh`, `verify.py`, `check_iou.py`, `gen_control.py`) que valida la inferencia mediante un control de IoU con discos plantados y una prueba de concordancia entre dos GPU. El procedimiento de reactivación exige clonar `avencera/sam3rs` en el commit `0ff21ce` (v0.4.0), copiar los ejemplos, colocar los pesos en `models/sam3/` y recompilar con `cargo build --release --example seat`. Hay una peculiaridad conocida: el binario lee `models/sam3/vocab.json` por ruta relativa, por lo que debe ejecutarse desde la raíz del clon.

## Capacidades

- Segmentación de imágenes promptable (SAM 3): generación de máscaras a partir de prompts de punto, caja o texto, según la naturaleza del modelo subyacente.
- Control de calidad de la inferencia mediante IoU contra máscaras de control plantadas (`check_iou.py`).
- Ejecución distribuida en dos GPU con reparto de carga (`broker.py`).
- Verificación de integridad de pesos y ficheros mediante manifiesto SHA-256 (`MANIFEST.sha256`).
- Automatización de pruebas de aceptación y auto-chequeo (`proof.sh`, `selfcheck.sh`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Archivado y recuperación de un modelo de segmentación: el repo permite reconstruir el entorno completo (pesos, CLI, harness) tras la retirada del seat local, útil en equipos que necesitan reproducibilidad de una capacidad concreta sin depender de un único servidor.
- Verificación de integridad de pesos en cadena de suministro: el `MANIFEST.sha256` y el hash del `model.safetensors` permiten comprobar que los pesos desplegados son exactamente los de `facebook/sam3`, un control habitual en auditorías de modelos.
- Segmentación asistida en pipelines de visión por computador: los pesos de SAM 3 permiten generar máscaras de objetos para tareas de anotación, recorte o conteo, integrándose en un flujo con la CLI `seat` o con el código `sam3rs`.
- Validación de despliegues multi-GPU: el harness `broker.py` y la prueba de acuerdo entre dos GPU sirven como plantilla para comprobar que un despliegue distribuido produce resultados consistentes.
- Pruebas de regresión de inferencia: `gen_control.py` y `check_iou.py` permiten fijar umbrales de IoU y detectar degradaciones tras cambios de driver, CUDA o cuantización.
- Base para desarrollos en Rust: el código `sam3rs` (Apache-2.0) y los ejemplos `seat.rs` y `trial_probe.rs` sirven como punto de partida para integrar SAM 3 en aplicaciones Rust con CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repo incluye resultados de aceptación propios (JSON de `seat/harness/`, `seat/proof/` y `seat/selfcheck/`) basados en IoU con discos plantados y concordancia entre GPU, pero no se proporcionan sus valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el tamaño de los pesos en la información proporcionada; el campo de tamaño del repo marca 0.0 GB, lo que impide estimar).
- GPU recomendadas: no disponible; el binario `seat/bin/seat` está compilado para Linux con CUDA y el harness `broker.py` está diseñado para repartir carga entre dos GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: CLI `seat` (binario Linux/CUDA), compilación propia con `cargo build --release --example seat` sobre `avencera/sam3rs` v0.4.0, y harness Python con `broker.py`, `proof.sh` y `selfcheck.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qompass/sam3rs` | no disponible | no disponible | sin benchmarks publicados | SAM License (pesos) + Apache-2.0 (código) | Hugging Face, 0 descargas, 0 likes |
| `facebook/sam3` | no disponible | no disponible | no disponible en la información | SAM License | Hugging Face (origen de los pesos) |
| `avencera/sam3rs` | no disponible | no disponible | no disponible en la información | Apache-2.0 (código) | GitHub, commit `0ff21ce` (v0.4.0) |

No se dispone de datos de otros modelos de segmentación promptable en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El repositorio no es un modelo nuevo ni un fine-tuning: redistribuye pesos de Meta SAM 3, por lo que cualquier limitación de SAM 3 aplica íntegramente.
- La licencia SAM no es Apache-2.0 ni MIT; el uso comercial y la redistribución están sujetos a los términos de la SAM License, cuyo texto acompaña a los pesos. Revisar antes de desplegar en producción.
- El tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados; conviene verificar la descarga y el SHA-256 antes de dar por válida la copia.
- El binario `seat/bin/seat` está compilado para Linux con CUDA; no hay binarios para macOS, Windows ni CPU.
- Dependencia de ruta relativa: el binario lee `models/sam3/vocab.json` por ruta relativa y falla si se ejecuta fuera de la raíz del clon.
- El repo está marcado como archivo de un seat retirado; no hay mantenimiento ni soporte indicados, y las descargas y likes son cero.
- No se documentan idiomas soportados ni comportamiento multilingüe del prompt de texto.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible, por lo que no es posible comparar su calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qompass/sam3rs
- Pesos de origen (Meta SAM 3): https://huggingface.co/facebook/sam3
- Código upstream `sam3rs` (Apache-2.0): https://github.com/avencera/sam3rs
- Licencia SAM referenciada: https://huggingface.co/avencera/sam3-safetensors/blob/main/LICENSE
