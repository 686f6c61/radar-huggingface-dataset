# san-digital/Qwen4-35B-A3B-tokspur-DFlash2

## Resumen

DFlash2 es un modelo borrador (*drafter*) para decodificación especulativa que acompaña a Qwen4-35B-A3B, desarrollado por el usuario san-digital a partir de un ajuste fino de `Chris0105/Qwen4-35B-A3B-Loop-DFlash2`. No es un modelo generativo autónomo: su función es proponer hasta 7 tokens por paso que el modelo principal de Qwen4 verifica en paralelo en la GPU, acelerando la inferencia sin alterar la salida. Se publica en dos formatos: un checkpoint BF16 en safetensors (unos 790 MB junto con `config.json`) y un GGUF Q8_0 de 431 MB para llama.cpp.

El interés inmediato está en su rendimiento medido: según la model card, sobre un Mac M5 Max de 128 GB con tokspur v0.7.0 y el vocabulario borrador de 98K, la generación con DFlash2 fue 8,1 veces más rápida que sin borrador, con los 484 tokens de salida idénticos byte a byte. Con tokspur v0.11.0 y pesos Q4_K del modelo base, alcanzó 194,26 tokens/s en el benchmark Anubis, primer puesto entre 21 entradas de Qwen4-35B-A3B el 19 de diciembre de 2026.

El modelo está orientado a ejecución local en Apple silicon (Metal 3.2 en M1-M4, Metal 4 en M5) con 32 GB de RAM o más, y también funciona en llama.cpp desde la revisión 8e86d543. La licencia Apache 2.0 y el soporte de vocabulario japonés en una rama separada lo hacen utilizable en producción sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (DFlash2) sobre Qwen4-35B-A3B; arquitectura interna no disponible |
| Parametros totales | 395.158.784 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (el modelo base es A3B, pero el drafter no detalla activos) |
| Longitud de contexto | Depende del modelo base: 65.536 tokens en Mac de 32 GB y 1.048.576 tokens en Mac de 128 GB con DFlash2 activo |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF); el modelo base asociado usa Q4_K en 3 shards |
| Idiomas soportados | Ingles; rama `japanese` disponible para documentos en japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`) y GGUF (`Qwen4-35B-A3B-tokspur-DFlash2-Q8_0.gguf`) |

## Arquitectura y entrenamiento

DFlash2 es un mecanismo de decodificación especulativa: propone hasta 7 tokens candidatos por paso que el modelo Qwen4-35B-A3B verifica conjuntamente en la GPU. El drafter se apoya en un vocabulario de borrador completo de 248.320 tokens en la configuración por defecto, con una variante de 98K tokens usada en las pruebas de velocidad. El repo incluye el checkpoint BF16 para tokspur y el GGUF Q8_0 para llama.cpp; el modelo base se distribuye aparte en tres shards Q4_K (unos 33,7 GB en total con el drafter BF16).

Los datos de entrenamiento del drafter no están detallados en la información disponible. La model card lista `google-research-datasets/mbpp` y `openai/gsm8k` como datasets asociados, pero no especifica el número de tokens, la composición del conjunto ni si hubo etapas de RLHF o DPO. El modelo base figura como un ajuste fino de `Chris0105/Qwen4-35B-A3B-Loop-DFlash2`, con relación `finetune`. Entre las innovaciones documentadas destacan la caché de prefijo compartida (`--shared-prefix-cache`), la reutilización de tramos largos de código coincidente a temperatura cero y las bifurcaciones de KV en vivo (*live forks*), que permiten iniciar hasta 3 respuestas adicionales desde el mismo punto de la conversación.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa con hasta 7 tokens propuestos por paso.
- Verificación conjunta en GPU de los tokens candidatos, con salida idéntica a la del modelo base (484 tokens coincidentes en la prueba documentada).
- Reutilización de código coincidente en memoria con tokspur a temperatura cero, útil en flujos de revisión y corrección de tests.
- Integración con agentes de programación y revisión de contratos, incluyendo comentarios y control de cambios en DOCX.
- Bifurcaciones de KV en vivo (*live forks*) para lanzar respuestas paralelas desde un mismo prefijo, hasta 4 respuestas simultáneas.
- Soporte multilingüe limitado al inglés en la rama principal; existe una rama `japanese` para documentos en japonés.
- Compatibilidad con llama-server (llama.cpp) desde la revisión 8e86d543 y con el servidor tokspur v1.1.0.
- Punto de control en SSD opcional (`--checkpoint-cap-gib 6`) para conservar estado entre sesiones.

## Casos de uso

- Corrección de tests fallidos en local: el flujo documentado pregunta por qué falla un test y luego solicita la corrección, manteniendo el código al inicio de ambos prompts y la pregunta al final; la caché de prefijo compartida evita recalcular el contexto largo.
- Agentes de programación sobre Apple silicon: con `tokspur --model qwen4 serve --drafter dflash2`, un agente conectado puede iterar sobre código con una ventana de hasta 1.048.576 tokens en Mac de 128 GB y 65.536 en Mac de 32 GB.
- Revisión de contratos y documentos Word: tokspur puede insertar comentarios y control de cambios en un DOCX nuevo a partir del original, aprovechando el contexto largo del modelo base.
- Servidores de inferencia con llama.cpp: el GGUF Q8_0 de 431 MB se carga con `llama-server -m ... -md ...` en la revisión 8e86d543, permitiendo desplegar Qwen4-35B-A3B con aceleración especulativa fuera del ecosistema tokspur.
- Respuestas paralelas en asistentes conversacionales: las bifurcaciones de KV en vivo permiten que una aplicación inicie hasta 3 respuestas adicionales desde el mismo punto de la conversación con `prompt` o `latest`, cada una independiente.
- Procesamiento de documentos en japonés: la rama `japanese` del repositorio cubre el caso de uso de revisión y generación sobre documentación nipona.
- Evaluación de rendimiento en placas Apple: con el vocabulario de 98K y `--speed-preset` se obtienen 194,26 tokens/s en Anubis (M5 Max, 128 GB, Q4_K, quinta ejecución con prompt en caché).

## Benchmarks y rendimiento

| Prueba | Configuracion | Resultado |
|---|---|---|
| Velocidad de generacion (11 tests, M5 Max 128 GB, tokspur v0.7.0) | DFlash2 con vocabulario borrador de 98K frente a sin borrador | 8,1x mas rapido; 484 tokens de salida identicos |
| Anubis (M5 Max 128 GB, tokspur v0.11.0) | BF16 drafter + pesos Q4_K, quinta ejecucion con prompt en cache, incluyendo tokens de razonamiento | 194,26 tokens/s; primer puesto entre 21 entradas Qwen4-35B-A3B el 19-12-2026 |
| Prompt largo (128 GB M5 Max, tokspur v0.13.0 candidato) | Prompt nuevo de 65.447 tokens, limite de worker 25 GiB | Respuesta correcta de 3 tokens en 72,3 s |
| Repetibilidad (v0.13.0 firmado) | 50 prompts ejecutados dos veces con reinicio del servidor, temperatura cero | 50 respuestas identicas byte a byte |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; los datos anteriores miden exclusivamente velocidad y repetibilidad de la decodificacion especulativa.

## Requisitos de hardware

- VRAM/RAM estimada: el drafter BF16 ocupa 790 MB y el GGUF Q8_0 431 MB; con el modelo base Qwen4-35B-A3B Q4_K en tres shards, el conjunto ronda 33,7 GB (toksput) o 33,33 GB (llama.cpp con modelo y drafter Q8_0).
- RAM recomendada: Apple silicon con 32 GB o más; la model card indica 32 GB como mínimo y 128 GB para ventanas de hasta 1.048.576 tokens.
- GPU compatibles: Apple M1-M4 con Metal 3.2 (macOS 26 o posterior) y M5 con Metal 4 (macOS 27 o posterior). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no aplica al ecosistema Apple; en el caso de llama.cpp, el consumo de 33,33 GB excede tarjetas de 24 GB como la RTX 4090, por lo que no cabe sin cuantización adicional del modelo base.
- Despliegue: tokspur v1.1.0 (`tokspur --model qwen4 serve --drafter dflash2`) y llama.cpp desde la revisión 8e86d543 con soporte Qwen4 DFlash2 en Metal.
- Latencia y throughput: 194,26 tokens/s en Anubis sobre M5 Max de 128 GB; 72,3 s para un prompt de 65.447 tokens con worker limitado a 25 GiB; 8,1x de aceleración frente a decodificación sin borrador.
- Espacio en disco: 2,9 GB para el repositorio del drafter; hasta 6 GiB adicionales si se habilitan puntos de control en SSD.

## Comparativa con modelos similares

| Modelo | Rol | Parametros del drafter | Licencia | Disponibilidad |
|---|---|---|---|---|
| san-digital/Qwen4-35B-A3B-tokspur-DFlash2 | Drafter DFlash2 para Qwen4-35B-A3B | 395.158.784 | Apache 2.0 | Hugging Face, GGUF + safetensors |
| Chris0105/Qwen4-35B-A3B-Loop-DFlash2 | Modelo base del ajuste (drafter Loop) | no disponible | no disponible | Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | Modelo principal Qwen4-35B-A3B en GGUF | no aplica (35B A3B) | Apache 2.0 | Hugging Face |
| Rama `japanese` del mismo repo | Variante del drafter para japones | no disponible | Apache 2.0 | Hugging Face (rama `japanese`) |

No se dispone de datos comparativos de calidad ni de velocidad frente a otros drafters especulativos (por ejemplo, borradores EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte del runtime: el checkpoint BF16 está pensado para tokspur y el GGUF Q8_0 requiere una build de llama.cpp con soporte Qwen4 DFlash2 (revisión 8e86d543 como mínimo probada).
- Plataforma limitada: solo se documenta soporte en Apple silicon con Metal; no hay evidencia de funcionamiento en CUDA ni en CPU convencional.
- Idioma: la rama principal solo declara inglés; el japonés requiere la rama `japanese` y el resto de idiomas no están cubiertos por los metadatos.
- Restricciones del modo de bifurcación en vivo: solo funciona con Chat Completions de texto, temperatura cero, razonamiento desactivado y sin herramientas ni cadenas de parada personalizadas; compartir tiempo de GPU entre ramas hace variable el tiempo total.
- Ajuste de velocidad (`--speed-preset`): con el vocabulario de 98K deja la validación de argumentos de herramientas al agente, lo que traslada la responsabilidad de seguridad al cliente.
- Puntos de control en SSD: los archivos de hasta 6 GiB contienen estado no cifrado derivado de los prompts y deben mantenerse privados.
- Riesgo de alucinación: no evaluado en la información disponible, pero al ser un drafter la salida depende del modelo base; la verificación en GPU reduce el riesgo de divergencia respecto a la decodificación estándar, no el riesgo semántico del modelo principal.
- Datos de entrenamiento del drafter sin documentar: no se puede auditar la composición del dataset ni posibles sesgos heredados del ajuste.
- Licencia Apache 2.0 sin restricciones comerciales conocidas, pero el uso en producción exige comprobar también la licencia del modelo base Qwen4 y de tokspur.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Rama japonesa: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/tree/japanese
- Sumas de verificación SHA256: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/SHA256SUMS
- Modelo base: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2
- Pesos GGUF de Qwen4-35B-A3B: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Documentación de tokspur (configuración y caché): https://tokspur.com/docs/configuration/#cache
- Documentación de tokspur (configuración Qwen4): https://tokspur.com/docs/configuration/#qwen4
- Documentación de tokspur (SSD checkpoints): https://tokspur.com/docs/configuration/#ssd
- Documentación de tokspur (integraciones): https://tokspur.com/docs/integrations/#clients
- Documentación de tokspur (revisión de documentos): https://tokspur.com/docs/review/#document
- Documentación de tokspur (API live forks): https://tokspur.com/docs/api/#live-forks
- Guía de live forks en Python: https://tokspur.com/guides/live-forks/#example
- Instalación de tokspur: https://tokspur.com/get-started/#prepare
- Primera petición en tokspur: https://tokspur.com/get-started/#first-request
- Resultados de tokspur (Qwen4 nativo): https://tokspur.com/results/#qwen4-native
- Resultados de tokspur (live forks): https://tokspur.com/results/#live-forks
- Resultados de tokspur (contexto Qwen4): https://tokspur.com/results/#qwen4-context
- Resultados de tokspur (repetibilidad): https://tokspur.com/results/#repeatability
- Leaderboard Anubis (Qwen4-35B-A3B): https://devpadapp.com/leaderboard.html#q=qwen4-35b-a3b
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/8e86d543c8aa4eec47596480d769102894ec3e05
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
