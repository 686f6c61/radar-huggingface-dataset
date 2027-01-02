# superiilab/Sii-Gemma-4-E4B-ARA-Q4_K_M

## Resumen

Sii-Gemma-4-E4B-ARA-Q4_K_M es una "cápsula" diferencial distribuida por el laboratorio superiilab (Super ii lab) que permite reconstruir, de forma verificable, un archivo GGUF cuantizado en Q4_K_M del modelo base Gemma 4 E4B en su variante comunitaria "ARA Heresy", publicada por mradermacher. No es un modelo nuevo en sentido estricto: no aporta pesos entrenados propios, sino un parche firmado (`Gemma-4-E4B-ARA-Q4_K_M.siic`, 36,21 MB) acompañado de un recibo firmado (`.siit`, 1.828 bytes) que reconstruye byte a byte el GGUF original de 5,30 GB cuando se dispone del archivo base correspondiente.

El interés técnico reside en el mecanismo de distribución: aprovecha la redundancia entre el modelo base cuantizado y la variante adaptada para transferir aproximadamente un 99,32 % menos de datos, con verificación criptográfica mediante firma y SHA-256. Está orientado a Apple Silicon mediante la herramienta Sii Unfold, aunque el GGUF restaurado puede ejecutarse con cualquier build compatible con `llama.cpp`.

La model card advierte explícitamente de que se trata de una edición comunitaria que modifica el comportamiento de respuesta frente a algunos tipos de peticiones y puede diferir del modelo de referencia, por lo que debe revisarse antes de usarla en producción. La información pública disponible no incluye arquitectura detallada, tamaño en parámetros, contexto ni resultados de evaluación, por lo que buena parte de las specs figuran como "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Gemma 4 E4B en formato GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (cuantización GGUF de 4 bits); no disponible el resto |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantización Q4_K_M); el paquete distribuido es una cápsula diferencial `.siic` con recibo firmado `.siit` |

Datos adicionales del paquete:

| Elemento | Tamaño exacto (bytes) |
|---|---:|
| Base requerida · `gemma-4-E4B-it.Q4_K_M.gguf` | 5.335.290.304 |
| Cápsula · `Gemma-4-E4B-ARA-Q4_K_M.siic` | 36.207.322 |
| Recibo firmado · `Gemma-4-E4B-ARA-Q4_K_M.siit` | 1.828 |
| Salida restaurada · `gemma-4-E4B-it-ARA-heresy.Q4_K_M.gguf` | 5.302.272.704 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, atención, número de capas, dimensión, vocabulario ni datos de entrenamiento). Lo que sí se especifica es el linaje: el archivo resultante es el GGUF `gemma-4-E4B-it-ARA-heresy.Q4_K_M.gguf` publicado por mradermacher, que a su vez deriva del modelo base Gemma 4 E4B en su versión instruct (`gemma-4-E4B-it`) y de su variante comunitaria "ARA Heresy". No se documenta en la model card si hubo ajuste fino, DPO, RLHF u otra etapa de alineamiento en esa variante.

La innovación técnica destacable de este repositorio es el formato de cápsula de Sii: un mecanismo de reconstrucción diferencial que combina la base cuantizada con un parche firmado, verificando tanto la firma del recibo como el SHA-256 del archivo base y del resultado. La model card indica que superiilab comparó el GGUF restaurado con el publicado byte a byte y que tres respuestas cortas de texto coincidieron con las del original en Apple Silicon, si bien matiza que esas comprobaciones cubren la restauración y el chat de texto, no la exactitud en tareas.

## Capacidades

- Generación de texto conversacional en formato chat, según el uso previsto del modelo instruct del que deriva.
- Distribución y restauración verificables: la cápsula permite reconstruir el GGUF original con comprobación de firma y de hash SHA-256.
- Verificación de integridad mediante `sii-unfold inspect` y `sii-unfold torrent-verify`.
- Restauración offline con una base local (comprobación previa del SHA-256 de la base).
- Ejecución con builds compatibles de `llama.cpp` sobre el GGUF restaurado.
- No se documentan capacidades específicas de tool calling, agentes, visión, audio, razonamiento multi-paso ni multilingüismo más allá de lo que herede el modelo base, que no se detalla en la información disponible.
- El paquete cubre únicamente el GGUF de texto ("This package covers the text GGUF only").

## Casos de uso

- Distribución de GGUF con ancho de banda reducido en equipos Apple Silicon: en lugar de descargar 5,30 GB, un usuario con la base Q4_K_M correspondiente descarga 36,21 MB y restaura el archivo localmente; adecuado para entornos con conexión limitada o flotas de Macs con la misma base.
- Reproducibilidad y cadena de custodia en investigación: el recibo firmado y los hashes SHA-256 permiten demostrar que el archivo restaurado coincide con la publicación de referencia, útil para experimentos auditables.
- Espejos internos o cachés de modelos en organizaciones: el mecanismo diferencial permite mantener una copia base y aplicar cápsulas de distintas variantes sin duplicar gigabytes de almacenamiento.
- Pruebas de comportamiento de la edición comunitaria: la propia model card sugiere revisar las respuestas antes de usar el modelo en aplicación, por lo que encaja en una fase de evaluación y comparación frente al modelo de referencia.
- Chat local de texto sobre `llama.cpp`: tras restaurar el GGUF, se puede ejecutar con un build compatible de `llama.cpp` en estaciones de trabajo Apple Silicon para pruebas y demostraciones locales.
- Automatización de despliegue de modelos en CI/CD de ML: scripts con `hf download` (cápsula y recibo) y `sii-unfold` para recuperar el GGUF exacto de forma determinista en builds reproducibles.
- Gestión de cuota y espacio temporal: con la base disponible, la model card estima unos 10,67 GB para base, cápsula y archivo restaurado, útil para planificar el aprovisionamiento de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única medición de rendimiento documentada es operativa: el registro de la release de Super ii indica 11,1 segundos para una restauración en un M1 Pro con la base correspondiente disponible, con variación según hardware y almacenamiento.

## Requisitos de hardware

- VRAM y requisitos de inferencia del modelo Gemma 4 E4B en Q4_K_M: no disponibles en la información proporcionada. La model card indica que el modelo restaurado conserva todos sus requisitos de ejecución habituales.
- Almacenamiento: 5.335.290.304 bytes para la base, 36.207.322 bytes para la cápsula, 1.828 bytes para el recibo y 5.302.272.704 bytes para la salida restaurada; la model card recomienda unos 10,67 GB en total, más espacio temporal.
- Placa compatible documentada: Apple Silicon (restauración probada en M1 Pro en 11,1 s).
- GPU recomendadas para inferencia: no disponibles; la model card no las especifica.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: Sii Unfold para restauración (macOS Apple Silicon) y `llama.cpp` para ejecutar el GGUF restaurado. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles.
- Herramientas de transferencia: CLI de Hugging Face (`hf download`) o descarga directa de los archivos.

## Comparativa con modelos similares

| Modelo | Formato / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Gemma-4-E4B-ARA-Q4_K_M | Cápsula diferencial `.siic` de 36,21 MB; restaura GGUF Q4_K_M de 5,30 GB | no disponible | sin benchmarks; restauración verificada byte a byte | apache-2.0 | Hugging Face (superiilab) |
| mradermacher/gemma-4-E4B-it-ARA-heresy-GGUF (standalone) | GGUF Q4_K_M de 5,30 GB | no disponible | no disponible | apache-2.0 (según el repositorio de este modelo) | Hugging Face (mradermacher) |
| mradermacher/gemma-4-E4B-it-GGUF (base) | GGUF Q4_K_M, 5.335.290.304 bytes | no disponible | no disponible | apache-2.0 (según el repositorio de este modelo) | Hugging Face (mradermacher) |

La diferencia práctica frente a las dos alternativas es el coste de transferencia (36,21 MB frente a 5,30 GB) y la verificación criptográfica, no el resultado de inferencia: el archivo restaurado es, por diseño, idéntico al GGUF independiente. No hay datos de rendimiento comparativo entre el modelo base y la variante "ARA Heresy".

## Limitaciones y advertencias

- Edición comunitaria: la model card advierte de que cambia cómo responde el modelo a algunas peticiones y que su comportamiento puede diferir del modelo de referencia; conviene revisar sus respuestas antes de integrarlo en una aplicación.
- Ausencia de benchmarks: no hay mediciones publicadas de MMLU, HumanEval, GSM8K ni similares; las comprobaciones del autor cubren restauración y chat de texto, no exactitud en tareas.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; deben asumirse los del modelo base y evaluarse aparte.
- Idiomas y contexto: no disponibles en la información proporcionada, por lo que no se puede acreditar soporte multilingüe ni una ventana de contexto concreta.
- Requisitos de ejecución: la base y el archivo restaurado pesan unos 5,3 GB cada uno; la model card recomienda unos 10,67 GB de espacio total más espacio temporal.
- Plataforma de restauración: las instrucciones documentadas de Sii Unfold son para macOS Apple Silicon; no se describe soporte para Linux o Windows.
- Verificación incompleta de los datos publicados: los hashes SHA-256 listados en la model card se muestran parcialmente truncados en la información disponible (el de la base y el de la salida aparecen incompletos), por lo que conviene consultarlos en la página original antes de automatizar comprobaciones.
- Cadena de dependencia de terceros: el resultado depende del archivo base exacto publicado por mradermacher; si ese archivo cambia, la restauración puede fallar la comprobación.
- Licencia: apache-2.0 en este repositorio, pero debe verificarse la licencia del modelo base y de la variante "ARA Heresy" en sus propios repositorios antes de un uso comercial.
- Cobertura del paquete: solo incluye el GGUF de texto; no cubre otras modalidades ni cuantizaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y tamaño de repo informado de 0,0 GB, lo que encaja con un paquete diferencial de decenas de MB.

## Enlaces

- Hugging Face: https://huggingface.co/superiilab/Sii-Gemma-4-E4B-ARA-Q4_K_M
- Cápsula (descarga directa): https://huggingface.co/superiilab/Sii-Gemma-4-E4B-ARA-Q4_K_M/resolve/main/Gemma-4-E4B-ARA-Q4_K_M.siic?download=true
- Recibo firmado: https://huggingface.co/superiilab/Sii-Gemma-4-E4B-ARA-Q4_K_M/blob/main/Gemma-4-E4B-ARA-Q4_K_M.siit
- Página del modelo en Super ii: https://superii.site/models/releases/sii/Gemma-4-E4B-ARA-Q4_K_M
- Registro de la release (catalog.json): https://superii.site/capsules/Gemma-4-E4B-Q4_K_M/catalog.json
- Modelo base en mradermacher: https://huggingface.co/mradermacher/gemma-4-E4B-it-GGUF/tree/bccd4df108bbde6cd495f2594c17a5182bc59304
- Variante ARA Heresy en mradermacher: https://huggingface.co/mradermacher/gemma-4-E4B-it-ARA-heresy-GGUF/tree/9159d7ab230c5ad814cae49726bde2c2a6ca21f5
- GGUF independiente (standalone): https://huggingface.co/mradermacher/gemma-4-E4B-it-ARA-heresy-GGUF/resolve/9159d7ab230c5ad814cae49726bde2c2a6ca21f5/gemma-4-E4B-it-ARA-heresy.Q4_K_M.gguf
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro en Super ii: https://superii.site/sign-up?redirect_url=%2Faccount
- llama.cpp: https://github.com/ggml-org/llama.cpp
