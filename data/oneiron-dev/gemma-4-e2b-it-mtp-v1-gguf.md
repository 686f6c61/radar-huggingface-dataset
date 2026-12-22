# oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF

## Resumen

`oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF` es un modelo borrador (drafter) para decodificación especulativa en llama.cpp, diseñado exclusivamente para acelerar la inferencia de `google/gemma-4-E2B-it`. Lo publica el usuario oneiron-dev bajo licencia Apache 2.0 y se distribuye en formato GGUF. No es un modelo generativo independiente: su función es proponer varios tokens candidatos que Gemma 4 E2B verifica en un único paso, manteniendo los que acepta.

El borrador ocupa 86 MiB en GPU y, según las mediciones del autor en una RTX 4090 con llama.cpp upstream, eleva la velocidad de decodificación de 287,38 a 513,62 tok/s en IFEval (1,787x), hasta 577,9 tok/s en HumanEval (2,024x) y 625,49 tok/s en GSM8K (2,181x). El interés práctico es inmediato: cualquier despliegue local de Gemma 4 E2B en llama.cpp puede beneficiarse de una mejora de velocidad de casi el doble con un coste de memoria mínimo.

El modelo está etiquetado como `drafter` y su relación con el modelo base es de tipo `drafter`, por lo que solo funciona emparejado con Gemma 4 E2B. El repositorio ocupa 0,1 GB y las descargas registradas son 577 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de predicción multi-token (MTP); cuerpo F16 de 4 capas y cabeza de salida Q4_0 congelada y centrada equilibrada |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (fichero publicado); cabeza de salida interna en Q4_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa basado en predicción multi-token (MTP). Su cuerpo tiene 4 capas en F16 y una cabeza de salida congelada en Q4_0 con centrado equilibrado, lo que reduce el consumo de memoria a 86 MiB en GPU. Opera junto al modelo objetivo `google/gemma-4-E2B-it`: propone varios tokens siguientes y Gemma los valida en un solo paso, aceptando los que coinciden con su propia distribución.

No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens empleados ni si hubo fases de ajuste como RLHF o DPO. El autor indica que el borrador funciona únicamente con Gemma 4 E2B y no con otros modelos, y que la integración con llama.cpp se detecta automáticamente en la build b13526 (reconocimiento automático de `draft-mtp`). El repositorio incluye un fichero `oneiron-release.json` con el modelo objetivo, el comando de ejecución, los resultados y los checksums de los ficheros.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa en llama.cpp.
- Aceleración de la decodificación autoregresiva de Gemma 4 E2B en escenarios de un solo usuario.
- Integración automática con llama.cpp (build b13526 en adelante) mediante reconocimiento de `draft-mtp`.
- Compatibilidad con el servidor `llama-server` mediante los parámetros `-hf` y `-hfd`.
- No es un modelo conversacional ni de razonamiento autónomo: no genera respuestas finales por sí solo.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües propias.
- Solo idioma inglés en las etiquetas del repositorio.

## Casos de uso

- Aceleración de inferencia local de Gemma 4 E2B en una RTX 4090: el borrador eleva la decodificación de 287,38 a 513,62 tok/s en IFEval, con un coste de solo 86 MiB de VRAM adicional, lo que permite servir respuestas interactivas más rápidas en un equipo de sobremesa.
- Despliegue en estaciones de trabajo con GPU consumer: al caber en casi cualquier tarjeta, se puede emparejar con Gemma 4 E2B cuantizado en Q4_K_M para asistentes locales de un solo usuario con latencia reducida.
- Generación de código asistida en local: en HumanEval el borrador alcanza 577,9 tok/s (2,024x frente a decodificación simple), adecuado para autocompletado de código en editores o pipelines de revisión offline.
- Razonamiento matemático por lotes pequeños: en GSM8K alcanza 625,49 tok/s (2,181x), útil para scripts de resolución de problemas aritméticos en local sin depender de la nube.
- Evaluación comparativa de drafters en llama.cpp: el repositorio documenta una comparativa frente a otros borradores públicos (el más rápido, xbill9, queda un 11-14% por detrás según los datos del autor), lo que sirve como referencia para elegir drafter en proyectos de inferencia local.
- Prototipado de pipelines de generación con requisitos de texto exacto: aunque el autor advierte de que el texto cambia en 76 de 80 prompts, el borrador permite experimentar con decodificación especulativa y medir el impacto en calidad antes de adoptarlo en producción.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en una RTX 4090 con llama.cpp upstream, un solo usuario, decodificación greedy:

| Dataset | Prompts | Decode speed (tok/s) | Speed-up vs decodificación simple | Speed-up vs drafter público más rápido |
|---|---|---|---|---|
| IFEval | 80 | 513,62 | 1,787x | 1,1204x |
| HumanEval | 20 | 577,90 | 2,024x | 1,1101x |
| GSM8K | 20 | 625,49 | 2,181x | 1,1397x |

La velocidad base de Gemma 4 E2B sin borrador en IFEval es de 287,38 tok/s según la model card. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval pass@1, GSM8K accuracy) en la información disponible.

## Requisitos de hardware

- VRAM adicional para el borrador: 86 MiB en GPU, según el autor.
- VRAM total: la del modelo objetivo Gemma 4 E2B cuantizado (por ejemplo, Q4_K_M) más los 86 MiB del drafter; no se especifica la VRAM exacta del objetivo en la información disponible.
- GPU recomendada para las cifras publicadas: RTX 4090.
- Cabe en GPU consumer: sí, el autor indica que "cabe en casi cualquier tarjeta" por su tamaño reducido, aunque no detalla modelos concretos.
- Opciones de despliegue: llama.cpp (build b13526 o superior, con reconocimiento automático de `draft-mtp`) y `llama-server` con los parámetros `-hf` y `-hfd`.
- Comando de ejemplo del autor: `llama-server -hf unsloth/gemma-4-E2B-it-GGUF:Q4_K_M -hfd oneiron-dev/gemma-4-E2B-it-MTP-GGUF:F16 --no-mmproj`.
- Latencia y throughput: 513,62 tok/s en IFEval, 577,90 tok/s en HumanEval y 625,49 tok/s en GSM8K con las condiciones de benchmark del autor (no los valores por defecto de `llama-server`).
- Para servir a múltiples usuarios, el autor advierte de que puede ser más rápido usar decodificación por lotes en lugar de drafting.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF | Drafter MTP para Gemma 4 E2B | no disponible | Apache 2.0 | 513,62 tok/s en IFEval; 1,787x vs decodificación simple; 1,1204x vs xbill9 | GGUF en Hugging Face |
| xbill9 (drafter público más rápido según el autor) | Drafter para Gemma 4 E2B | no disponible | no disponible | Referencia base del autor; el modelo de oneiron le supera un 12,04% en IFEval | no disponible |
| google/gemma-4-E2B-it | Modelo objetivo (no drafter) | no disponible | no disponible en esta ficha | 287,38 tok/s en IFEval sin borrador | Hugging Face |

No se dispone de datos de contexto ni de parámetros de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con Gemma 4 E2B; no es compatible con otros modelos.
- No es un modelo independiente: no genera respuestas finales sin el modelo objetivo.
- El texto generado cambia en 76 de 80 prompts de prueba respecto a Gemma sin borrador, incluso con decodificación greedy; el autor no ha medido si la calidad mejora o empeora.
- Si se necesita exactamente el texto que produce Gemma por sí solo, debe evitarse el drafting.
- En servicio multiusuario puede ser más eficiente usar decodificación por lotes que decodificación especulativa.
- El repositorio solo declara inglés como idioma; no hay soporte multilingüe documentado.
- Los benchmarks son declarados por el autor y no están verificados.
- No se han publicado detalles de entrenamiento, sesgos ni riesgos de alucinación específicos del borrador.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 4 E2B tiene su propia licencia que debe revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- GGUF del modelo objetivo (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Fichero de metadatos de la release: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF/resolve/main/oneiron-release.json
- Fuente de benchmarks del autor: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-GGUF
