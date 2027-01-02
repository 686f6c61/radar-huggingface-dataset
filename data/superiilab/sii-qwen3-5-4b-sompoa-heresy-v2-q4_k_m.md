# superiilab/Sii-Qwen3.5-4B-SOMPOA-Heresy-v2-Q4_K_M

## Resumen
Sii-Qwen3.5-4B-SOMPOA-Heresy-v2-Q4_K_M es una "Sii Capsule" publicada por superiilab: un paquete de 30,68 MB que permite reconstruir, byte a byte, el GGUF Q4_K_M de 2,71 GB publicado por mradermacher (`Qwen3.5-4B-SOMPOA-heresy-v2-GGUF`), a partir del archivo base coincidente de lmstudio-community (`Qwen3.5-4B-Q4_K_M.gguf`) más un delta firmado (`sha256-verified`). El modelo subyacente es un Qwen3.5 de 4.000 millones de parámetros afinado por la comunidad ("SOMPOA Heresy v2") y cuantizado a Q4_K_M.

El problema que resuelve no es el de rendimiento, sino el de la distribución verificable: en lugar de transferir un GGUF completo, se distribuye un delta de 30,68 MB (un 98,87 % menos de tráfico) con recibo firmado (`.siit`) y comprobaciones SHA-256, orientado a Apple Silicon. La licencia declarada es Apache-2.0; el pipeline y los idiomas no están indicados en la información disponible.

Conviene tener claro que esta ficha describe tanto la cápsula de distribución como el modelo GGUF que restaura, ya que la model card no aporta especificaciones propias del modelo más allá del identificador base y la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5; tipo de transformer exacto no indicado) |
| Parametros totales | 4B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único formato distribuido en esta cápsula) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cápsula `.siic` + recibo `.siit` que restauran un `.gguf`) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo. Los datos indican que se trata de un Qwen3.5 de 4B en formato GGUF, cuantizado a Q4_K_M (tamaño exacto del GGUF original: 2.707.513.696 bytes; tras la restauración: 2.707.514.784 bytes). El checkpoint deriva de dos artefactos públicos: la base `lmstudio-community/Qwen3.5-4B-GGUF` y el afinado `mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF`. No consta información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable pertenece al mecanismo de distribución, no al modelo: la cápsula es un delta firmado que, usando como esponja el GGUF base coincidente (`Qwen3.5-4B-Q4_K_M.gguf`, SHA-256 `25082a7dd3776cc3c741c6347d3bd04523f05796607b3fbc32fa3a25dfa1418c`), reconstruye el archivo original. El autor informa de una comparación byte a byte contra el archivo publicado y de que tres respuestas cortas de texto en Apple Silicon coincidieron con las del original. El tiempo de restauración referido en el registro de la release es de 7,03 segundos en un M1 Pro con la base ya disponible.

## Capacidades
- Generación de texto y chat (la model card solo valida chat de texto en la verificación).
- Comportamiento difiere respecto al modelo de referencia: la edición comunitaria "cambia cómo el modelo responde a algunas peticiones".
- Compatible con llama.cpp para ejecución local.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes, multimodalidad o "thinking mode": no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Distribución eficiente de checkpoints en equipos con Apple Silicon: un desarrollador que ya dispone del base `Qwen3.5-4B-Q4_K_M.gguf` descarga solo 30,68 MB en lugar de 2,71 GB, y restaura el GGUF de mradermacher con `sii-unfold`, reduciendo el tráfico y el tiempo de transferencia a costa de 7,03 s de restauración en un M1 Pro.
- Auditabilidad y procedencia en pipelines internos: el par cápsula + recibo `.siit` permite comprobar firma y SHA-256 de los cuatro artefactos (base, cápsula, recibo y salida), algo útil en organizaciones que exigen cadena de custodia sobre los modelos que se despliegan.
- Pruebas locales de modelos afinados por la comunidad: para experimentar con una variante "Heresy v2" de 4B cuantizada a Q4_K_M sin asumir descargas grandes, siempre que se acepte que el comportamiento puede diferir del modelo de referencia.
- Evaluaciones comparativas rápidas base frente a afinado: mantener ambos GGUF (unos 5,45 GB en disco con base, cápsula y restaurado) y ejecutar el mismo prompt en paralelo con llama.cpp para observar el efecto del afinado.
- Despliegue en estaciones de trabajo macOS sin GPU dedicada: el modelo restaurado se abre con una build compatible de llama.cpp y se usa en chat de texto local, con los requisitos de ejecución propios de un GGUF Q4_K_M de ~2,7 GB.
- Archivado y réplica en entornos con ancho de banda limitado: la cápsula funciona como referencia verificable que reconstruye el binario exacto publicado por mradermacher sin almacenar una segunda copia del GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta verificaciones de integridad (tamaños exactos en bytes, hashes SHA-256, comparación byte a byte y coincidencia en tres respuestas cortas de texto), y advierte explícitamente de que esas comprobaciones no miden la precisión en tareas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el GGUF Q4_K_M ocupa 2,71 GB en disco, por lo que la inferencia requiere al menos esa huella más la caché de contexto (dependiente de la longitud de contexto, no informada).
- GPU recomendadas: no disponible. La cápsula está orientada a Apple Silicon (restauración validada en M1 Pro).
- Consumer GPU: no hay confirmación en la información; el tamaño del archivo es compatible con tarjetas de 4 GB o más, pero no consta soporte verificado.
- Opciones de despliegue: llama.cpp (compatible); Sii Unfold para la restauración en macOS. No consta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. Como referencia de proceso, la restauración tarda 7,03 s en un M1 Pro con la base local; el espacio en disco necesario con base, cápsula y restaurado es de unos 5,45 GB más espacio temporal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Qwen3.5-4B-SOMPOA-Heresy-v2-Q4_K_M (esta ficha) | 4B (según nombre) | no disponible | no disponible | apache-2.0 | Cápsula de 30,68 MB + base requerida |
| lmstudio-community/Qwen3.5-4B-GGUF (base) | 4B | no disponible | no disponible | no disponible en esta ficha | GGUF directo (2,71 GB en Q4_K_M) |
| mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF (original) | 4B | no disponible | no disponible | no disponible en esta ficha | GGUF directo (2,71 GB en Q4_K_M) |

Los tres artefactos representan el mismo modelo en distintos empaquetados; no se dispone de datos de benchmark ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado; no hay benchmarks de precisión ni de fidelidad.
- Comportamiento distinto del de referencia: la propia model card advierte de que la edición comunitaria cambia las respuestas a algunas peticiones y recomienda revisar las salidas antes de usar el modelo en una aplicación.
- Restricción de distribución: la cápsula no es autónoma; requiere el GGUF base exacto de lmstudio-community (no sirven las bases de LM Studio ni de prithivMLmods MTP, que son archivos distintos). Sin la base local, Sii Unfold debe descargarla de Hugging Face.
- Dependencia de herramientas propias: la restauración exige instalar Sii Unfold y aceptar el instalador `install-unfold.sh` desde Terminal, con solicitud de aprobación de dispositivo.
- Cobertura de la verificación: las comprobaciones documentadas cubren la restauración y el chat de texto, no la calidad de las respuestas; además, la cápsula solo incluye el GGUF de texto.
- Licencia: Apache-2.0 en el repositorio de la cápsula; no consta de forma explícita la licencia de los artefactos base (lmstudio-community y mradermacher) en la información disponible, por lo que conviene verificarla antes de uso comercial.
- Idiomas y longitud de contexto no declarados: limita la evaluación previa para usos multilingües o de contexto largo.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha; tamaño del repo declarado de 0,0 GB porque contiene la cápsula, no los pesos completos.

## Enlaces
- Hugging Face: https://huggingface.co/superiilab/Sii-Qwen3.5-4B-SOMPOA-Heresy-v2-Q4_K_M
- Página del modelo en Super ii: https://superii.site/models/releases/sii/Qwen3.5-4B-SOMPOA-Heresy-v2-Q4_K_M
- Registro de la release: https://superii.site/capsules/Qwen3.5-4B-Q4_K_M/catalog.json
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Modelo base lmstudio-community: https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF
- Archivo base exacto Q4_K_M: https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF/resolve/f9f88ac3e234be915e23811a6d28ea287bdb927e/Qwen3.5-4B-Q4_K_M.gguf
- GGUF original de mradermacher: https://huggingface.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF/tree/cf9a0672d872d5cb0c26d33013868f39d8db7f58
- GGUF original Q4_K_M: https://huggingface.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF/resolve/cf9a0672d872d5cb0c26d33013868f39d8db7f58/Qwen3.5-4B-SOMPOA-heresy-v2.Q4_K_M.gguf
- Cápsula (`Qwen3.5-4B-SOMPOA-Heresy-v2-Q4_K_M.siic`): https://huggingface.co/superiilab/Sii-Qwen3.5-4B-SOMPOA-Heresy-v2-Q4_K_M/resolve/main/Qwen3.5-4B-SOMPOA-Heresy-v2-Q4_K_M.siic?download=true
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
