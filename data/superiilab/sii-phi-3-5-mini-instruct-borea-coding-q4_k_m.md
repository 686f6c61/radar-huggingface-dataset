# superiilab/Sii-Phi-3.5-Mini-Instruct-Borea-Coding-Q4_K_M

## Resumen

Sii-Phi-3.5-Mini-Instruct-Borea-Coding-Q4_K_M es una "Sii Capsule", un fichero delta de 23,54 MB publicado por superiilab que, combinado con una base concreta (Phi-3.5-mini-instruct.Q4_K_M.gguf de QuantFactory), restaura byte a byte el GGUF completo de 2,39 GB de mradermacher/Borea-Phi-3.5-mini-Instruct-Coding-GGUF en cuantizacion Q4_K_M. No se trata de un modelo nuevo entrenado desde cero, sino de un mecanismo de distribucion diferencial con firma y verificacion SHA-256 pensado para evitar descargar de nuevo una base que el usuario ya tiene.

El modelo subyacente es Borea-Phi-3.5-mini-Instruct-Coding, un ajuste fino orientado a codigo sobre Phi-3.5-mini-instruct de Microsoft, servido en formato GGUF para inferencia con llama.cpp. La capsula aporta valor al reducir un 99,02 % el trafico adicional cuando la base ya esta en disco: la transferencia extra es de 23,54 MB frente a los 2,39 GB del GGUF completo.

Es relevante ahora por dos motivos: demuestra un patron de distribucion de pesos con verificacion criptografica aplicado a modelos open source, y permite ejecutar un modelo de codigo de ~3,8 mil millones de parametros en Apple Silicon y GPUs de consumo con requisitos de memoria moderados. La licencia del artefacto es MIT, aunque las condiciones reales de uso dependen de las licencias de los modelos base encadenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (base declarada: Phi-3.5-mini-instruct) |
| Parametros totales | no disponible (el modelo base Phi-3.5-mini-instruct tiene ~3,8 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica variante distribuida en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (via capsula `.siic` + base GGUF; salida restaurada `Borea-Phi-3.5-mini-Instruct-Coding.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo Borea. Lo unico documentado es la cadena de dependencias: Phi-3.5-mini-instruct (Microsoft) como base, sobre el que mradermacher publica la variante Borea-Phi-3.5-mini-Instruct-Coding orientada a codigo, cuantizada en Q4_K_M, y sobre la que superiilab genera la capsula diferencial.

La innovacion tecnica del artefacto no esta en el modelo sino en el empaquetado: la capsula `.siic` contiene solo las diferencias respecto a la base QuantFactory, se acompana de un recibo firmado `.siit` de 1.684 bytes y se restaura con la herramienta Sii Unfold, que verifica la firma, localiza la base (o la descarga desde Hugging Face) y reconstruye el fichero. El autor declara comparacion byte a byte frente al GGUF publicado por mradermacher y coincidencia en tres respuestas de chat cortas en Apple Silicon; no se aportan metricas de precision de tarea. No hay datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y codigo, heredadas del ajuste Borea sobre Phi-3.5-mini-instruct.
- Restauracion verificada del GGUF exacto mediante Sii Unfold, con comprobacion de firma y SHA-256.
- Descarga diferencial: solo 23,54 MB adicionales si la base Q4_K_M de QuantFactory ya esta disponible.
- Ejecucion local con llama.cpp en Apple Silicon y otras plataformas compatibles con GGUF.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Distribucion de modelos en equipos con ancho de banda limitado: si el desarrollador ya tiene la base Phi-3.5-mini-instruct Q4_K_M de QuantFactory, descarga 23,54 MB en lugar de 2,39 GB para obtener la variante Borea Coding.
- Reproducibilidad de artefactos en pipelines de ML: el recibo `.siit` y los hashes SHA-256 documentados (2.393.232.384 bytes de base, 23.540.908 bytes de capsula, 2.393.232.768 bytes de salida) permiten auditar que el modelo restaurado coincide con el publicado.
- Asistencia de programacion local en un Mac Apple Silicon: el GGUF Q4_K_M de ~2,39 GB se ejecuta con llama.cpp en equipos con memoria unificada moderada, sin depender de la nube.
- Prototipado de extraccion de campos estructurados: la propia model card sugiere extraer campos de un pasaje y comprobar el resultado contra un esquema conocido.
- Entornos air-gapped: con la base y la capsula en local, el modo offline (`--no-default-scan --no-fetch`) permite restaurar el modelo sin conexion, verificando primero el hash de la base.
- Archivado y control de versiones de pesos: la capsula actua como delta verificable, util para almacenar variantes de un mismo modelo gastando una fraccion del espacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento documentado es operativo: un tiempo de restauracion de 5,03 segundos en un M1 Pro con la base ya disponible, segun el registro de liberacion de Super ii. Los tiempos varian segun hardware y almacenamiento.

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 2,4 GB para el GGUF Q4_K_M restaurado; espacio de disco adicional de aproximadamente 4,81 GB para base, capsula y fichero restaurado juntos, mas espacio temporal.
- Cabe en GPUs de consumo: si, al ser un Q4_K_M de ~2,39 GB, encaja en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.).
- Apple Silicon: caso de uso documentado; restauracion verificada en M1 Pro.
- Despliegue: llama.cpp (builds compatibles con GGUF); herramientas Sii Unfold / sii-open para restaurar la capsula; el modelo restaurado conserva los requisitos de ejecucion de cualquier GGUF equivalente.
- Latencia y throughput: no disponibles (solo se documenta el tiempo de restauracion en disco).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii Capsule Phi-3.5-Mini-Borea-Coding Q4_K_M | base ~3,8 B (no confirmado) | no disponible | sin benchmarks publicados | MIT | Hugging Face (capsula 23,54 MB) |
| Borea-Phi-3.5-mini-Instruct-Coding Q4_K_M (mradermacher) | base ~3,8 B (no confirmado) | no disponible | sin benchmarks publicados | no disponible | Hugging Face (GGUF completo, 2,39 GB) |
| Phi-3.5-mini-instruct Q4_K_M (QuantFactory) | ~3,8 B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (base requerida) |

La diferencia entre las tres opciones no es de capacidad del modelo, sino de formato y tamano de transferencia: la capsula solo tiene sentido si se dispone de la base QuantFactory exacta.

## Limitaciones y advertencias

- No contiene los pesos completos: requiere la base QuantFactory/Phi-3.5-mini-instruct-GGUF en la revision concreta indicada; sin ella la restauracion falla o exige descargar 2,42 GB adicionales.
- La verificacion documentada cubre la integridad de la restauracion y tres respuestas de chat; no mide precision de tarea ni calidad del modelo.
- Revisiones futuras de la base afectarian a la restauracion; el flujo documentado fija commits especificos.
- Memoria de disco: se necesitan ~4,81 GB entre base, capsula y resultado, mas espacio temporal en M1 Pro, mas espacio temporal.
- Sesgos conocidos, riesgo de alucinacion e idiomas: no disponibles en la informacion proporcionada.
- Licencia: el artefacto declara MIT, pero el uso comercial esta condicionado por las licencias de Phi-3.5-mini-instruct y del ajuste Borea, no detalladas aqui; conviene revisarlas antes de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la captura, lo que implica nula validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superiilab/Sii-Phi-3.5-Mini-Instruct-Borea-Coding-Q4_K_M
- Capsula (descarga directa): https://huggingface.co/superiilab/Sii-Phi-3.5-Mini-Instruct-Borea-Coding-Q4_K_M/resolve/main/Phi-3.5-Mini-Instruct-Borea-Coding-Q4_K_M.siic?download=true
- Base QuantFactory Q4_K_M: https://huggingface.co/QuantFactory/Phi-3.5-mini-instruct-GGUF/resolve/cb88a6c948766fc240bc811bf4d7f2f4ba94afaf/Phi-3.5-mini-instruct.Q4_K_M.gguf
- GGUF completo de mradermacher: https://huggingface.co/mradermacher/Borea-Phi-3.5-mini-Instruct-Coding-GGUF/resolve/653e0b162f19ab983142c18abebfc03f8f3b7778/Borea-Phi-3.5-mini-Instruct-Coding.Q4_K_M.gguf
- Pagina del modelo en Super ii: https://superii.site/models/releases/sii/Phi-3.5-Mini-Instruct-Borea-Coding-Q4_K_M
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro de liberacion: https://superii.site/capsules/Phi-3.5-Mini-Instruct-Q4_K_M/catalog.json
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Alta en Super ii: https://superii.site/sign-up?redirect_url=%2Faccount
