# scottmas/piitag

## Resumen

`scottmas/piitag` es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) y credenciales en texto plano, con especial énfasis en logs, trazas, JSON, líneas de comandos y prosa. Lo desarrolla el usuario scottmas y se publica bajo licencia CC BY-SA 4.0, entrenado sobre el dataset `nvidia/Nemotron-PII`.

El modelo es extremadamente compacto (528.484 parámetros en su versión de release "C2"), lo que permite incrustarlo dentro de un binario estático de unos 7 MB sin dependencias de runtime ni acceso a red. Se distribuye como parte de la herramienta de línea de comandos `piitag`, que aplica el modelo sobre flujos de datos en streaming (bloques de 64 KB) y devuelve la posición y el tipo de cada entidad detectada, o redacta el texto sustituyendo las entidades por máscaras configurables (`[KIND]`, asteriscos o hashes).

Su relevancia actual radica en la necesidad creciente de sanitizar logs y trazas antes de enviarlos a sistemas de observabilidad, LLM o almacenes externos, donde el coste de un runtime pesado o de una llamada a un servicio en la nube es prohibitivo. El modelo cubre 55 tipos de entidad del dataset Nemotron-PII y permite al usuario elegir qué etiquetas cuentan como PII mediante presets (`identifiers`, `all`, `contact`, `financial`, `secrets`, `government_ids`) o listas explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de clasificación de tokens (token-classification); arquitectura interna no detallada en la información disponible |
| Parametros totales | 528.484 (versión release C2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el modelo va incrustado en un binario estático de ~7 MB |
| Idiomas soportados | Inglés (principal); los datos de entrenamiento cubren también los 23 idiomas de OpenPII-1M |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Fichero `piitag.piitag` dentro del repo `scottmas/piitag`; también binarios estáticos por plataforma |

Datos adicionales del repositorio: tamaño del repo 0,1 GB, pipeline `token-classification`, etiquetas `pii`, `redaction`, `logs`, `en`, dataset `nvidia/Nemotron-PII`. Creado el 2026-10-01 y actualizado el 2026-11-05.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del transformer ni el número de capas o dimensiones. Sí se especifica que el modelo de release es la variante "C2" (`c2-2026-10-10`, run C2-s1), con 528.484 parámetros, entrenada sobre una mezcla de datos seleccionada por regresión (`train/recipe.json`, `train/README.md` §6) con 55 tipos de entidad agrupados en 8 grupos. Los valores de pérdida reportados en la receta son `pii_q` −316 y `gate_q` −611.

El modelo sustituye a dos versiones anteriores: una versión "narrow" de 2,1 M de parámetros con 34 tipos de identificador (`pii_q` −1160) y una versión "full" de 529 k parámetros con 55 tipos y un único umbral (`pii_q` −273). La versión C2 se eligió sobre validación y se evaluó una sola vez sobre los conjuntos de test. No se detalla en la información disponible si hubo RLHF, DPO ni la composición exacta del dataset de entrenamiento más allá de la referencia a `nvidia/Nemotron-PII` y a OpenPII-1M.

## Capacidades

- Detección de PII y credenciales en bytes: nombres, datos de contacto, identificadores, números de tarjeta y cuenta, claves y contraseñas, fechas, lugares, organizaciones, demografía, URLs y ocupaciones.
- Clasificación por tipo de entidad: devuelve el tipo de cada hit, no solo la posición.
- Salida con offsets en bytes dentro de cada línea (`--json`), lo que permite integrarlo en pipelines de post-procesado.
- Presets de etiquetas: `identifiers` (por defecto, para logs), `all` (contexto PII completo), `contact`, `financial`, `secrets`, `government_ids`, o cualquier conjunto de nombres de tipo separados por comas.
- Modos de máscara: `[KIND]` por defecto, `stars` (un asterisco por carácter, conserva longitud) y `hash` (`[KIND:1a2b3c4d]`, con clave aleatoria por ejecución para evitar correlación entre runs).
- Procesamiento en streaming: lee bloques de 64 KB cortados en fin de línea, detecta en un pool de hilos (`--threads N`) y escribe en orden; compatible con `tail -f`.
- Redacción in-place con backup opcional (`-i`, `-i.bak`) mediante renombrado atómico de fichero temporal.
- Multilingüe parcial: entrenado principalmente en inglés, con cobertura de los 23 idiomas de OpenPII-1M (F1 de 0,619 en ruso PII).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento: es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Sanitización de logs antes de enviarlos a un agregador o a un LLM: `cat app.log | piitag redact > app.redacted.log` elimina correos, IPs, identificadores y secretos manteniendo timestamps y ciudades, que son datos útiles de diagnóstico. El preset `identifiers` está pensado exactamente para este escenario.
- Cumplimiento y auditoría de trazas en pipelines de observabilidad: el modo `--json` devuelve los offsets y tipos de cada hit, lo que permite generar informes de exposición de PII por línea sin alterar el texto original.
- Redacción en tiempo real de flujos activos: con `tail -f app.log | piitag redact` el modelo procesa bloques de 64 KB en streaming y escribe cada línea en cuanto se detecta, adecuado para monitorización continua.
- Anonimización de datasets de texto antes de compartirlos: el preset `all` redacta además fechas, lugares, organizaciones y demografía, que también pueden identificar a una persona en textos compartidos.
- Protección de secretos en líneas de comandos y ficheros de configuración: el preset `secrets` y la detección de claves y contraseñas permiten limpiar historiales de shell o ficheros de entorno antes de adjuntarlos a un ticket.
- Integración en un pipeline de CI/CD como paso previo a la publicación de artefactos: el binario estático de 7 MB sin dependencias se puede ejecutar en cualquier runner Linux x86_64/aarch64 o macOS arm64/x86_64, verificando su integridad con `SHA256SUMS`.
- Procesamiento de datos en entornos aislados sin red: al llevar el modelo incrustado en el binario, no requiere descarga de pesos ni runtime, lo que encaja en entornos con restricciones de conectividad o de instalación de dependencias.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuaciones por tarea; mayor es mejor). La columna "release candidate, `all`" y "release candidate, `identifiers`" corresponden al modelo C2 publicado:

| Tarea | piitag narrow | piitag full | release candidate, `all` | release candidate, `identifiers` | Horizon small | Horizon base | OpenAI privacy-filter | OpenMed SuperClinical-Small | gravitee bert-small | candidato previo (anneal20-s1), `all` | candidato previo, `identifiers` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TAB test (ECHR) | **0.899** | 0.714 | 0.740 | 0.890 | 0.700 | 0.804 | 0.544 | 0.554 | 0.607 | 0.725 | 0.898 |
| RedactionBench | **0.748** | 0.601 | 0.627 | 0.747 | 0.351 | 0.306 | 0.186 | 0.200 | 0.120 | 0.611 | 0.727 |
| Privacy-Bench (Tonic) | 0.845 | 0.777 | 0.793 | 0.804 | 0.846 | **0.870** | 0.865 | 0.844 | 0.812 | 0.813 | 0.839 |
| Russian PII (redmadrobot) | 0.381 | 0.625 | 0.619 | 0.572 | **0.816** | 0.797 | 0.709 | 0.756 | 0.582 | 0.634 | 0.604 |
| Parámetros | 2,1 M | 529 k | 528 k | 528 k | 141 M | 308 M | 1,4 B (50 M activos) | 14... (dato truncado en la información disponible) | no disponible | no disponible | no disponible |

Métricas agregadas reportadas por el autor:

- Sobre las seis tareas de PIIMB: el modelo captura el 90,6 % de los caracteres de PII y redacta el 1,65 % de los caracteres que no son PII.
- En la tarea `nemotron-pii` de PIIMB: la versión narrow enmascara el 99,4 % de los caracteres de identificador y el 1,2 % de los de contexto; la versión full enmascara el 99,3 % y el 92,3 % respectivamente.
- Velocidad de `piitag redact` sobre 100 MB de logs sintéticos: 38 MB/s en un núcleo de rendimiento de M3 Pro y 172 MB/s en sus 5 núcleos; 15 MB/s en una vCPU de una VM EPYC-Rome y 48 MB/s en sus 4 vCPU. El modelo por sí solo es más rápido (la cifra exacta no se detalla en la información disponible).
- Velocidad del modelo solo: 26–107 MB/s en un núcleo de CPU.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El binario completo con el modelo incrustado ocupa unos 7 MB.
- GPU recomendadas: no aplica; no se menciona soporte de GPU en la información disponible.
- Cabe en cualquier CPU de consumo: Linux x86_64 y aarch64 (binario estático), macOS arm64 y x86_64. En Windows se ofrece un `.exe` (`piitag-<version>-x86_64-pc-windows-gnu.exe`) que debe verificarse contra `SHA256SUMS`.
- Despliegue: binario `piitag` instalado con `install.sh` en `~/.local/bin` o `$PIITAG_INSTALL_DIR`; también se puede compilar o usar el fichero `piitag.piitag` del repo. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38 MB/s por núcleo de rendimiento en M3 Pro (172 MB/s con 5 núcleos) y 15 MB/s por vCPU en EPYC-Rome (48 MB/s con 4 vCPU) sobre 100 MB de logs sintéticos, incluyendo reglas exactas, decodificación e I/O. El modelo solo alcanza 26–107 MB/s por núcleo.
- Paralelismo: `--threads N`; por defecto un hilo por núcleo físico (núcleos de rendimiento en Apple silicon).

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Disponibilidad | TAB test (ECHR) | RedactionBench | Privacy-Bench | Russian PII |
|---|---|---|---|---|---|---|---|
| piitag (C2, `identifiers`) | 528 k | CC BY-SA 4.0 | Hugging Face + binario | 0.890 | 0.747 | 0.804 | 0.572 |
| piitag (C2, `all`) | 528 k | CC BY-SA 4.0 | Hugging Face + binario | 0.740 | 0.627 | 0.793 | 0.619 |
| Horizon small | 141 M | no disponible | no disponible | 0.700 | 0.351 | 0.846 | 0.816 |
| Horizon base | 308 M | no disponible | no disponible | 0.804 | 0.306 | 0.870 | 0.797 |
| OpenAI privacy-filter | 1,4 B (50 M activos) | no disponible | no disponible | 0.544 | 0.186 | 0.865 | 0.709 |
| OpenMed SuperClinical-Small | no disponible | no disponible | no disponible | 0.554 | 0.200 | 0.844 | 0.756 |
| gravitee bert-small | no disponible | no disponible | no disponible | 0.607 | 0.120 | 0.812 | 0.582 |

La comparativa muestra que piitag C2 obtiene las mejores puntuaciones en TAB test (ECHR) y RedactionBench con un modelo de 528 k parámetros, mientras que Horizon base y OpenAI privacy-filter lo superan ligeramente en Privacy-Bench (Tonic) y Horizon small/base lo superan en ruso PII. Las licencias y disponibilidad de los modelos comparados no están detalladas en la información disponible.

## Limitaciones y advertencias

- No es una garantía de cumplimiento: el propio autor advierte que el modelo falla al detectar parte de la PII y marca como PII texto que no lo es; reduce el riesgo de fuga, pero no lo elimina. Hay que validar la salida sobre los datos propios antes de confiar en ella.
- Riesgo de falsos positivos y falsos negativos: redacta el 1,65 % de los caracteres no PII y deja pasar parte de la PII (captura el 90,6 % de los caracteres de PII en PIIMB).
- Cobertura lingüística desigual: es más fuerte en inglés; en ruso PII obtiene F1 0,619, por debajo de Horizon small (0,816) y Horizon base (0,797).
- El modelo no genera texto ni razona: solo etiqueta tokens; cualquier tarea que requiera comprensión semántica o generación debe combinarse con otro modelo.
- Restricciones de licencia: CC BY-SA 4.0 implica atribución y compartir-al-igual; las obras derivadas deben distribuirse bajo la misma licencia. Verificar compatibilidad antes de uso comercial propietario.
- El modo `--mask hash` usa una clave aleatoria por ejecución, por lo que los tags no son comparables entre ejecuciones distintas.
- Los offsets de `--json` están en bytes dentro de cada línea, no en caracteres; hay que tenerlo en cuenta con texto UTF-8 multibyte.
- No se dispone de información sobre sesgos demográficos ni sobre el proceso de anotación del dataset `nvidia/Nemotron-PII`.
- La longitud de contexto del modelo no está documentada; el procesamiento es por líneas y bloques de 64 KB, por lo que entidades que crucen límites de línea o de bloque podrían no detectarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scottmas/piitag
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Instalador del binario: https://huggingface.co/scottmas/piitag/resolve/main/install.sh
- Fichero de verificación de integridad: `SHA256SUMS` en el repositorio de Hugging Face
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
