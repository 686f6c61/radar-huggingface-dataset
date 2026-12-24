# WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all es un artefacto de tabla Engram para el modelo DeepSeek-V4.1-Flash-1017, publicado por WaveCut en formato propietario NInfer v3. No es un modelo autónomo: es la tabla de n-gramas que necesitan las conversiones NInfer de DeepSeek-V4.1-Flash-1017 que no incluyen su propia tabla. El archivo contiene 768.022.850 filas de 256 valores (196.600 millones de parámetros), correspondientes a los dos bloques Engram del modelo (bloques 1 y 14), cada uno con 384.006.168 y 384.016.682 filas respectivamente.

El artefacto está diseñado exclusivamente para NInfer-all, un fork de NInfer mantenido por iamwavecut; las compilaciones estándar de NInfer no pueden leerlo porque la familia de modelos y los formatos `gguf_*` solo existen en esa rama. Las filas se leen desde disco, no se cargan en memoria de GPU, lo que reduce significativamente el consumo de VRAM en inferencia. El archivo ocupa 103,32 GiB y usa cuantización IQ4_NL (144 bytes por fila), con un perfil de filas calientes de 345 MB para `--ngram-residency ram-hot`.

El modelo base es ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF, una cuantización de DeepSeek-V4.1-Flash-1017. La licencia es MIT y el artefacto se distribuye como archivo `.ninfer` único. Su relevancia actual radica en que habilita la inferencia de DeepSeek-V4.1-Flash en hardware con VRAM limitada mediante el mecanismo Engram de n-gramas hasheados, que actúa como una memoria externa direccionable por posición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram de n-gramas hasheados para modelo transformer (DeepSeek-V4.1-Flash) |
| Parametros totales | 196.600 millones en la tabla (768.022.850 filas x 256 valores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (144 bytes por fila); NInfer-all tambien lee BF16 y FP8 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (NInfer v3, propietario de NInfer-all) |

## Arquitectura y entrenamiento

El artefacto implementa la tabla Engram del modelo DeepSeek-V4.1-Flash-1017. Los bloques Engram 1 y 14 añaden filas propias a su tabla: los n-gramas de orden 2, 3 y 4 que terminan en una posición se hashean por cabeza y direccionan 24 filas por token en cada bloque. El archivo unifica ambas tablas: primero las 384.006.168 filas del bloque 1 y después las 384.016.682 del bloque 14, totalizando 768.022.850 filas de 256 valores. Las filas son bloques IQ4_NL de ISTA-DASLab, copiados byte a byte de `DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf`, con 144 bytes por fila.

El componente `engram` del archivo registra los bloques, sus recuentos de filas, el formato y el SHA-256 de las filas (`36ee7d378c25f61acf794b78a404eb4946b5233531f37f1024033bbd5f6b41a5`). NInfer-all verifica este digest: si la tabla no coincide, la rechaza. Las filas se leen desde el archivo en disco, por lo que la tabla ocupa espacio en almacenamiento, no en memoria de GPU. El archivo incluye además un perfil de filas calientes de 345 MB para el modo `--ngram-residency ram-hot`. La conversión se realiza con `ninfer-ngram-profile` y el convertidor comprueba el hash contra el GGUF dividido del modelo mediante `--source gguf`.

## Capacidades

- La tabla Engram no ejecuta inferencia por sí sola: proporciona memoria de n-gramas direccionable por posición a DeepSeek-V4.1-Flash-1017 bajo NInfer-all.
- Soporta los modos de residencia de filas en RAM (`--ngram-residency ram-hot`) mediante el perfil de 345 MB incluido.
- Compatible con los builds GSQ-RCO del modelo: la tabla es idéntica para todas las cuantizaciones GSQ-RCO de DeepSeek-V4.1-Flash-1017.
- No compatible con DeepSeek-V4.1-Flash-1214: ese modelo requiere la tabla 1214 y rechaza esta.
- No compatible con compilaciones estándar de NInfer: requiere NInfer-all (rama `master`, commit `42376e907` en adelante).
- Las capacidades de generación de texto, razonamiento, código, tool calling y multilingüismo dependen del modelo base DeepSeek-V4.1-Flash-1017, no están documentadas en esta ficha.

## Casos de uso

- Inferencia de DeepSeek-V4.1-Flash-1017 con VRAM reducida: al leer las filas Engram desde disco en lugar de cargarlas en GPU, el artefacto permite ejecutar el modelo en GPUs con menos memoria de la que requeriría la tabla completa en VRAM. Es el caso de uso principal y el motivo de su existencia.
- Despliegue en servidores con almacenamiento NVMe rápido: el modo `--ngram-residency ram-hot` mantiene en RAM las filas más consultadas (345 MB de perfil), reduciendo la latencia de acceso a disco para los n-gramas frecuentes.
- Integración en pipelines de inferencia con NInfer-all: los usuarios que ya ejecutan conversiones GSQ-RCO de DeepSeek-V4.1-Flash-1017 (IQ1_M, IQ2_XXS Coder) necesitan este archivo como tabla compartida; se descarga una vez y sirve para todas las cuantizaciones de la misma release.
- Evaluación comparativa de cuantizaciones: al ser la misma tabla para todos los builds GSQ-RCO, permite aislar el efecto de la cuantización del modelo del efecto de la tabla Engram en experimentos de calidad.
- Reproducibilidad de despliegues: el digest SHA-256 de las filas y el archivo `SHA256SUMS` permiten verificar la integridad de la tabla en entornos de producción antes de servir el modelo.
- Investigación sobre memorias externas de n-gramas: el formato y el mecanismo de direccionamiento (24 filas por token por bloque, hashing por cabeza) sirven como referencia para estudiar arquitecturas Engram en modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: la tabla ocupa 103,32 GiB en disco y no se carga en GPU; la VRAM necesaria corresponde al modelo base DeepSeek-V4.1-Flash-1017 cuantizado (no especificada en la información disponible).
- Almacenamiento: 110.940.717.396 bytes (103,32 GiB) para el archivo `.ninfer`, más el modelo base y el perfil de filas calientes (345 MB, incluido en el archivo).
- RAM: el modo `--ngram-residency ram-hot` requiere al menos 345 MB adicionales para el perfil de filas calientes.
- GPU recomendadas: no disponibles. El artefacto se probó en NInfer-all con imágenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta), lo que indica soporte para GPUs desde Pascal en adelante.
- Cabe en GPU consumer: no disponible (depende del modelo base).
- Opciones de despliegue: exclusivamente NInfer-all (binarios de GitHub Releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Formato | Licencia | Uso previsto | Compatibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all (este) | `.ninfer` v3 | MIT | Tabla Engram para builds 1017 | Solo NInfer-all |
| DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all | `.ninfer` v3 | MIT | Tabla Engram para builds 1214 | Solo NInfer-all; rechaza builds 1017 |
| DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf (ISTA-DASLab) | GGUF | no disponible | Tabla Engram en formato GGUF | Requiere conversión a NInfer |

## Limitaciones y advertencias

- No es un modelo ejecutable por sí mismo: sin el modelo base DeepSeek-V4.1-Flash-1017 convertido a NInfer v3 no produce ninguna salida.
- Restricción de compatibilidad severa: las compilaciones estándar de NInfer no pueden leerlo; solo funciona con NInfer-all (rama `master` desde el commit `42376e907`).
- Solo compatible con la release 1017 del modelo: DeepSeek-V4.1-Flash-1214 rechaza esta tabla y necesita la tabla 1214.
- La verificación por digest es estricta: si el SHA-256 de las filas no coincide con el esperado por el modelo, NInfer rechaza el archivo.
- La tabla solo se publica en IQ4_NL; aunque NInfer-all lee BF16 y FP8 (release 2026-12-24.1 o posterior), el modelo solo acepta la tabla cuya digest tiene registrada.
- El rendimiento real de inferencia depende del disco si no se usa `--ngram-residency ram-hot`; el acceso a 103 GiB de filas desde almacenamiento lento puede degradar la latencia.
- La licencia MIT cubre el artefacto, pero las condiciones de uso del modelo base DeepSeek-V4.1-Flash-1017 deben verificarse en su ficha original (no disponibles aquí).
- El proyecto NInfer-all depende de financiación personal del mantenedor; no hay garantía de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/42376e907b16192999c085d4224a2219ac0438bf
- Commit del perfil de filas calientes: https://github.com/iamwavecut/ninfer-all/commit/c0321db023ee1d4ded4afbeaf7404327aadfe640
- NInfer upstream: https://github.com/Neroued/ninfer
- Conversión relacionada IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Conversión relacionada Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Tabla 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Contacto del mantenedor: https://selit.ski/#contact
