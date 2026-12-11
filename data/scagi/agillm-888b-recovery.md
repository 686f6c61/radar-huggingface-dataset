# ScAGI/AGILLM-888B-recovery

## Resumen

AGILLM 888B recovery es un repositorio de recuperación y preservación de un modelo de lenguaje de 888.549.670.912 pesos binarios organizado en 560 capas, publicado por ScAGI en Hugging Face. No se trata de un modelo listo para usar con Transformers, sino de un archivo técnico que empaqueta checkpoints de inferencia en formato binario empaquetado (sign bits), junto con el código de entrenamiento e inferencia que los generó. El repositorio incluye tres checkpoints de inferencia (pasos 7254, 7525 y 7951), un backup nativo de reanudación de entrenamiento en el paso 7771 y un snapshot del código fuente en el paso 9334.

El modelo emplea una representación de pesos binarios (sign bits) con un cuerpo de latentes de 8 bits y una tabla asociada, lo que sugiere una arquitectura de entrenamiento poco convencional orientada a la compresión extrema. El tamaño total del repositorio es de 2.472,8 GB, y el checkpoint completo de inferencia (paso 7951) ocupa 114.013.761.679 bytes en 12 ficheros. La model card insiste en que el checkpoint empaquetado no permite recuperar los márgenes latentes nativos, por lo que para reanudar el entrenamiento de forma exacta se debe usar el backup nativo del paso 7771.

La relevancia de este repositorio es fundamentalmente de investigación y preservación: documenta un pipeline de entrenamiento a gran escala con verificaciones criptográficas de integridad (SHA-256), receipts de lectura anónima y un formato de pesos binarios empaquetados con herramientas propias de verificación y expansión. No se dispone de información sobre licencia, idiomas soportados ni resultados de evaluación, lo que limita su uso directo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (representación de pesos binarios empaquetados, 560 capas; no es un modelo Transformers estándar) |
| Parámetros totales | 888.549.670.912 pesos binarios |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos binarios (sign bits) más cuerpo de latentes de 8 bits en el backup nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | binario empaquetado (`model_bits.bin`, `table_bits.bin`, `ckpt.pt`), latentes i8 en zstd, no safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (transformer, MoE, SSM u otra). Lo que sí se documenta es el formato de representación: los pesos se almacenan como bits de signo en `model_bits.bin` (111.460.220.928 bytes) y `table_bits.bin`, acompañados de un pequeño estado en coma flotante en `ckpt.pt` y ficheros de metadatos (`meta.json`, `matrix_catalog.json`, `state.json`, `config.json`, `IDENTITY.json`). El backup nativo del paso 7771 contiene el cuerpo completo de latentes de 8 bits (886.910.746.624 bytes) en 826 partes zstd de 1 GiB en crudo, además de parámetros densos en coma flotante, estado del optimizador AdamW, RNG y cursor de datos.

El entrenamiento se realizó hasta al menos el paso 9334 (snapshot de código fuente con 640 ficheros archivados, fijado en el commit `10af9e9f91e4006f38a627f6ea4cf86a4a038ff7`). El backup nativo se tomó el 2026-11-15 mediante un centinela PAUSE del propio entrenador, que detuvo el entrenamiento en un límite de paso mientras se leían los ficheros. Se verificaron 3.864 checksums por matriz del cuerpo de latentes contra el `state.json` del entrenador, y los 831 partes (542,3 GB) se descargaron de nuevo sin credenciales y se comprobaron por SHA-256. No se documenta la composición del dataset de entrenamiento (81 ficheros de texto de entrenamiento permanecen privados, con nombres y SHA-256 en el manifiesto), ni si hubo RLHF o DPO.

## Capacidades

- No se documentan capacidades funcionales del modelo (generación de texto, razonamiento, código, matemáticas o visión) en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni idiomas soportados.
- El repositorio sí proporciona herramientas de ingeniería: verificación de packs (`trainer_source.py pack128 verify`), restauración nativa (`restore_native.py`) y expansión del checkpoint empaquetado para su ejecución.
- El checkpoint empaquetado permite inferencia según la model card, pero no se han publicado resultados de generación ni pruebas en GPU.

## Casos de uso

- Preservación de checkpoints a gran escala: el repositorio conserva tres checkpoints de inferencia (7254, 7525, 7951) con verificación SHA-256 y receipts de lectura anónima, útil para archivar estados de entrenamiento reproducibles.
- Reanudación exacta de entrenamiento: el backup nativo del paso 7771 incluye latentes, optimizador AdamW, RNG y cursor de datos, lo que permite retomar el entrenamiento desde un estado coherente con `restore_native.py`.
- Auditoría de integridad de pesos: los manifiestos con SHA-256 por parte y por matriz permiten verificar que los pesos descargados coinciden con los del entrenador original.
- Investigación sobre representaciones binarias de pesos: el formato de sign bits más latentes de 8 bits es un caso de estudio para técnicas de compresión extrema y entrenamiento de bajo bit.
- Desarrollo de herramientas de expansión y ejecución: `trainer_source.py` permite expandir y ejecutar el pack, lo que sirve como base para construir runtimes de inferencia sobre formatos no estándar.
- Reproducibilidad de pipelines de entrenamiento: el snapshot de código del paso 9334 (640 ficheros, con launcher, extensiones y versiones de dependencias) documenta la implementación completa para replicar el entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El checkpoint completo de inferencia (paso 7951) ocupa 114.013.761.679 bytes (unos 114 GB) en disco; el repositorio completo ocupa 2.472,8 GB.
- El backup nativo del paso 7771 requiere aproximadamente 900 GB libres en disco para su restauración, según `RESTORE.md`.
- No se especifican requisitos de VRAM para inferencia ni GPU recomendadas.
- No se indica si el modelo cabe en GPU de consumo.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el único runtime documentado es `trainer_source.py` del propio autor, que verifica, expande y ejecuta el pack.
- No se publican datos de latencia ni throughput. La model card indica explícitamente que la subida no se probó en GPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (pesos binarios empaquetados de 888B con formato de recuperación propio).

## Limitaciones y advertencias

- No es un modelo Transformers autónomo: requiere el código y las herramientas del propio repositorio para expandirse y ejecutarse.
- El checkpoint empaquetado de inferencia no permite recuperar los márgenes latentes nativos; para reanudar el entrenamiento de forma exacta hay que usar el backup nativo del paso 7771.
- La subida no se probó en GPU y no se ha realizado una prueba de reanudación completa en GPU; la model card recomienda conservar los originales del entrenador.
- Los 81 ficheros de texto de entrenamiento permanecen privados, por lo que el dataset no es reproducible a partir del repositorio.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas y capacidades funcionales no documentados, lo que impide evaluar sesgos, alucinación o limitaciones de contexto.
- El tamaño del repositorio (2,4728 TB) y los requisitos de disco para restaurar (~900 GB) suponen una barrera logística importante.
- El checkpoint 7525 se publica como delta sin pérdida desde 7254 (14 ficheros, 3.641.210.725 bytes) y requiere restaurar primero 7254 siguiendo la cadena fijada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ScAGI/AGILLM-888B-recovery
- Checkpoint empaquetado 7951: https://huggingface.co/ScAGI/AGILLM-888B-recovery/tree/main/packs/step000007951
- Backup nativo 7771: https://huggingface.co/ScAGI/AGILLM-888B-recovery/tree/main/native_resume/step000007771
- Delta 7525 desde 7254: https://huggingface.co/ScAGI/AGILLM-888B-recovery/tree/main/pack_deltas/step000007525_from000007254
- Snapshot de código 9334: https://huggingface.co/ScAGI/AGILLM-888B-recovery/tree/main/code_snapshots/step000009334
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
