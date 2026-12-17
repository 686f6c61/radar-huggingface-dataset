# offgrid-ai/qwen3.5-4b-mtp-gguf

## Resumen

`offgrid-ai/qwen3.5-4b-mtp-gguf` es una cuantización GGUF en formato Q4_K_M del modelo Qwen3.5-4B (desarrollado por el equipo Qwen) que conserva la cabeza MTP (multi-token prediction) original, una capa adicional que predice los siguientes tokens y que llama.cpp puede aprovechar para decodificación especulativa mediante `--spec-type draft-mtp`. La mayoría de cuantizaciones GGUF de Qwen3.5 eliminan esa cabeza; este repositorio la reincorpora cuantizada a Q4_K_M, con un incremento de tamaño de 71 MiB respecto al archivo base de Unsloth, sin reentrenamiento ni datos propios del autor.

El modelo resuelve un problema concreto de despliegue en dispositivo: acelerar la generación en CPU de clase móvil y en GPU de consumo sin necesidad de un segundo modelo borrador. Según las mediciones del autor, la decodificación especulativa con longitud de borrador 3 alcanza 13,8 tok/s frente a 8,0 tok/s en CPU de 6 hilos (1,7×) y 130 tok/s frente a 98 tok/s en una RTX 3070 (1,3×), con tasas de aceptación del 74 % y 60 % respectivamente. El repositorio ocupa 3,5 GB e incluye también el proyector de visión `mmproj-F16.gguf` sin modificar.

Es relevante ahora porque permite ejecutar un modelo de 4B con visión y razonamiento en telefonía móvil de forma totalmente offline, con licencia Apache 2.0 y sin dependencia de la nube, un caso de uso en auge para asistentes privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con cabeza MTP adicional para decodificación especulativa |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (pesos principales y cabeza MTP); proyector de visión en F16 |
| Idiomas soportados | No disponibles (la model card menciona prompts multilingües en las pruebas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer de 4.000 millones de parámetros. Sobre él, Qwen incluye una cabeza MTP de una capa extra que propone los siguientes tokens; llama.cpp la emplea para decodificación especulativa: el modelo propone 3 tokens y los verifica en una sola pasada, obteniendo más tokens por pasada sin necesidad de un modelo borrador separado. El archivo de este repositorio es idéntico byte a byte al Q4_K_M de `unsloth/Qwen3.5-4B-GGUF`, más la cabeza MTP original cuantizada a Q4_K_M (+71 MiB en total).

No se realizó ningún entrenamiento para este archivo: el autor solo reincorpora la cabeza MTP a la cuantización existente. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El proyector de visión `mmproj-F16.gguf` es el mismo que publica Unsloth y se incluye sin cambios.

## Capacidades

- Generación de texto y razonamiento (modelo base Qwen3.5-4B).
- Capacidades de visión mediante el proyector `mmproj-F16.gguf` incluido.
- Decodificación especulativa con la cabeza MTP integrada (`--spec-type draft-mtp`), con longitud de borrador óptima de 3 tokens.
- Soporte multilingüe según las pruebas del autor (prompts en varios idiomas), aunque la lista oficial de idiomas no está disponible.
- Ejecución 100 % offline en dispositivo, sin nube ni cuenta.
- Compatibilidad con llama.cpp (builds 13098 y b13385 probados) y con llama.rn 0.13+ mediante `speculative: { type: 'draft-mtp', n_max: 3 }`.
- Sin `--spec-type draft-mtp`, el archivo se comporta exactamente como el GGUF original y la cabeza se ignora.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible, aunque las pruebas del autor incluyen prompts de agentes y workflows.

## Casos de uso

- Asistente privado en móvil: la aplicación Offgrid AI ejecuta el modelo íntegramente en iPhone, iPad y Android sin conexión; la cabeza MTP aporta hasta 1,7× de velocidad en CPU de clase telefónica (13,8 tok/s con 6 hilos), lo que hace viable la conversación interactiva offline.
- Preguntas y respuestas sobre documentos en dispositivo: las pruebas del autor cubren document Q&A; el modelo responde sobre documentos locales sin enviar datos a la nube, con la ventaja de privacidad y la aceleración de la decodificación especulativa.
- Automatización de workflows y agentes locales: los conjuntos de evaluación del autor incluyen workflows y agentes; el modelo puede encadenar pasos multi-turno en un dispositivo sin backend remoto.
- Inferencia en GPU de consumo: en una RTX 3070 el modelo alcanza 130 tok/s con MTP frente a 98 tok/s sin él, adecuado para prototipos y aplicaciones de escritorio con llama-server.
- Integración en aplicaciones móviles nativas con llama.rn: el parámetro `speculative: { type: 'draft-mtp', n_max: 3 }` en `initLlama` permite activar la aceleración desde apps React Native sin infraestructura adicional.
- Procesamiento de imágenes con el proyector de visión: el `mmproj-F16.gguf` incluido habilita tareas de visión (descripción de imágenes, Q&A visual) en el mismo despliegue offline.
- Evaluación comparativa de decodificación especulativa: el repositorio sirve como referencia reproducible para medir el impacto de la cabeza MTP en CPU y GPU con el mismo archivo Q4_K_M.

## Benchmarks y rendimiento

| Hardware | Sin MTP | Con MTP | Aceptación del borrador |
|---|---|---|---|
| CPU, 6 hilos (proxy de teléfono) | 8,0 tok/s | 13,8 tok/s (1,7×) | 74 % |
| RTX 3070 | 98 tok/s | 130 tok/s (1,3×) | 60 % |

Mediciones con llama.cpp en modo greedy y con el muestreo de Qwen, sobre 32–48 prompts reales de aplicación (chat, agentes, workflows, document Q&A, multilingüe), 2 semillas y longitud de borrador 3. En calidad, los conjuntos de tareas congelados del autor (chat, document Q&A, workflows, agentes; dev y held-out) muestran puntuaciones iguales dentro del ruido con y sin MTP; la verificación mantiene la respuesta del modelo completo, aunque las salidas pueden diferir en algunos tokens por el redondeo de la pasada por lotes.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 3,5 GB; el archivo Q4_K_M más la cabeza MTP ocupa 71 MiB adicionales sobre el GGUF base de Unsloth.
- VRAM estimada para inferencia: no disponible de forma explícita; el repo de 3,5 GB sugiere un consumo en torno a esa cifra más overhead de contexto, pero no se infiere un valor exacto.
- GPU probada: RTX 3070 (130 tok/s con MTP).
- Cabe en GPU de consumo: sí, según la medición en RTX 3070; no hay datos de otras GPU de consumo.
- CPU: probado en CPU de 6 hilos como proxy de teléfono (13,8 tok/s con MTP).
- Despliegue: llama.cpp (builds 13098 y b13385 probados), `llama-server`, llama.rn 0.13+; no hay mención de vLLM, Ollama ni TGI.
- Comando de ejemplo: `llama-server -m Qwen3.5-4B-MTP-Q4_K_M.gguf --spec-type draft-mtp --spec-draft-n-max 3`.
- Longitud de borrador: 3 es la óptima en CPU y GPU; 4 resulta igual o más lenta.
- Latencia y throughput: 8,0 → 13,8 tok/s en CPU de 6 hilos; 98 → 130 tok/s en RTX 3070.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| offgrid-ai/qwen3.5-4b-mtp-gguf | 4B | No disponible | 13,8 tok/s CPU 6 hilos; 130 tok/s RTX 3070 (con MTP) | Apache 2.0 | GGUF en Hugging Face |
| unsloth/Qwen3.5-4B-GGUF | 4B | No disponible | 8,0 tok/s CPU 6 hilos; 98 tok/s RTX 3070 (sin MTP) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (oficial) | 4B | No disponible | No disponible | Apache 2.0 | Pesos oficiales en Hugging Face |

La diferencia clave frente a la cuantización de Unsloth es la presencia de la cabeza MTP (+71 MiB) y la aceleración asociada; el resto de pesos es idéntico byte a byte. Frente al modelo oficial, este repositorio ofrece el formato GGUF listo para llama.cpp con visión incluida.

## Limitaciones y advertencias

- No se realizó entrenamiento para este archivo; cualquier limitación del modelo base Qwen3.5-4B se hereda íntegramente.
- Las salidas con y sin MTP pueden diferir en algunos tokens debido al redondeo de la pasada por lotes, aunque la verificación preserva la respuesta del modelo completo.
- Requiere una versión reciente de llama.cpp (probado en builds 13098 y b13385); versiones antiguas no soportan `--spec-type draft-mtp`.
- Sin el flag `--spec-type draft-mtp`, la cabeza MTP se ignora y no hay ganancia de velocidad.
- Longitud de borrador 4 no mejora el rendimiento (igual o más lenta que 3).
- La lista de idiomas soportados no está disponible; las pruebas multilingües del autor no constituyen una garantía formal de cobertura.
- La longitud de contexto no está disponible en la información proporcionada.
- Riesgo de alucinación y sesgos: no hay datos específicos publicados para este archivo; se aplican los del modelo base.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso de licencia.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/offgrid-ai/qwen3.5-4b-mtp-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización de referencia: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- App iOS: https://apps.apple.com/app/id6819405146
- App Android: https://play.google.com/store/apps/details?id=es.offgridai.app
