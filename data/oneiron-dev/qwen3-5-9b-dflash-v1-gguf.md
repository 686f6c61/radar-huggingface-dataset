# oneiron-dev/Qwen3.5-9B-DFlash-v1-GGUF

## Resumen

Qwen3.5-9B-DFlash-v1-GGUF es un modelo borrador (drafter) para decodificacion especulativa en llama.cpp, empaquetado en formato GGUF por el usuario oneiron-dev a partir del DFlash de z-lab para Qwen/Qwen3.5-9B. No es un modelo generativo autonomo: es un modelo pequeno que se ejecuta junto a Qwen3.5-9B, propone hasta 7 tokens candidatos por paso y el modelo principal los verifica en una sola pasada, conservando el prefijo coincidente. Su proposito es acelerar la inferencia de Qwen3.5-9B en entornos de un solo usuario.

El paquete pesa 2,3 GB y los metadatos del Hub registran 2.309.023.232 parametros de pesos. Segun el autor, aporta una aceleracion de 2,46x en decodificacion greedy sobre una RTX 4090 con un unico usuario (146,22 tokens/s en solitario frente a 360,02 tokens/s con el borrador, en una prueba ponderada de 80 prompts IFEval), con un coste adicional de unos 2,1 GB de VRAM. La licencia es Apache 2.0 y el idioma declarado es ingles.

Su relevancia es practica: permite reducir la latencia de Qwen3.5-9B en hardware de consumo sin cambiar el modelo principal, siempre que se acepte que la redaccion exacta puede variar en empates cercanos entre tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (DFlash, de z-lab), empaquetado para llama.cpp |
| Parametros totales | 2.309.023.232 (pesos registrados en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo principal y de la configuracion de llama-server; el ejemplo usa -c 4096) |
| Tipos de cuantizacion | Q4_0; variantes `raw-d2t98k` (vocabulario reducido a 98.304 tokens) y `full248k` (vocabulario completo) |
| Idiomas soportados | Ingles (declarado); el archivo `raw-d2t98k` limita el vocabulario a los 98.304 tokens mas frecuentes |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en DFlash de z-lab, reempaquetado por oneiron-dev para ejecutarse con llama.cpp mediante el tipo de especulacion `draft-dflash`. El mecanismo es el habitual de la decodificacion especulativa: el borrador genera hasta 7 tokens candidatos, el modelo principal (Qwen3.5-9B) los evalua simultaneamente y conserva el prefijo que coincide con su propia distribucion. El paquete incluye dos variantes de vocabulario: una con los 98.304 tokens mas frecuentes (`qwen3.5-9b-zlab-dflash-Q4_0-raw-d2t98k-Q4_0.gguf`) y otra con el vocabulario completo de 248k tokens (`qwen3.5-9b-zlab-dflash-Q4_0-full248k-cen-Q4_0.gguf`).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el drafter es especifico para Qwen3.5-9B y no funciona con otros modelos, y que sustituye a su version anterior Qwen3.5-9B-DFlash2-GGUF, que era mas lenta y consumia mas VRAM.

## Capacidades

- Aceleracion de la decodificacion de Qwen3.5-9B mediante decodificacion especulativa en llama.cpp.
- Propuesta de hasta 7 tokens candidatos por paso (`--spec-draft-n-max 7`).
- Compatibilidad con el tipo de especulacion `draft-dflash` de llama.cpp.
- Dos variantes de vocabulario: reducido (98.304 tokens) para texto mayoritariamente en ingles y completo (248k) para texto en otros idiomas.
- Funciona con decodificacion greedy (2,46x medido) y con muestreo (2,23x medido en 16 prompts).
- No es un modelo generativo autonomo: no soporta tool calling, agentes, vision ni audio por si mismo.

## Casos de uso

- Inferencia local de un solo usuario en GPU de consumo: en una RTX 4090 con Qwen3.5-9B en Q4_K_M, el borrador eleva la decodificacion de 146,22 a 360,02 tokens/s, lo que hace viable la generacion interactiva con baja latencia en estaciones de trabajo personales.
- Asistentes de chat interactivos en local: al reducir el tiempo por token, mejora la percepcion de fluidez en conversaciones de un unico usuario con llama-server, siempre que se acepte que la redaccion exacta puede diferir de la de Qwen en solitario.
- Generacion de codigo en local: el autor reporta 467,66 tokens/s con DFlash en una comprobacion separada de HumanEval con 20 prompts, adecuado para autocompletado y generacion de funciones en un entorno de desarrollo personal.
- Evaluacion de prompts largos en pipelines de investigacion: permite barrer conjuntos de prompts IFEval u otros benchmarks con menor coste temporal en maquinas de un solo usuario.
- Servicio de baja concurrencia: en escenarios con un solo cliente activo (demos, prototipos, herramientas internas), el borrador reduce la latencia; con multiples usuarios el autor recomienda decodificacion por lotes en su lugar.
- Sustitucion de la version anterior DFlash2: los usuarios de Qwen3.5-9B-DFlash2-GGUF pueden migrar a este paquete para obtener mayor velocidad y menor consumo de VRAM.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-9B solo | Con DFlash | Mejora |
|---|---|---|---|
| Decodificacion ponderada (80 prompts IFEval, greedy, RTX 4090, 1 usuario) | 146,22 tokens/s | 360,02 tokens/s | 2,46x |
| Decodificacion con muestreo (16 prompts) | No disponible | No disponible | 2,23x |
| HumanEval (20 prompts, con DFlash) | No disponible | 467,66 tokens/s | No disponible |
| Variante full248k (vocabulario completo) | No disponible | No disponible | 2,36x |
| Memoria GPU adicional del borrador | No aplica | ~2,1 GB | No aplica |
| Pico de memoria GPU (benchmark) | No disponible | 7702 MiB | No disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, etc.) en la informacion disponible; las cifras anteriores son de velocidad de decodificacion.

## Requisitos de hardware

- VRAM adicional del borrador: aproximadamente 2,1 GB sobre lo que consume Qwen3.5-9B.
- Pico de memoria GPU medido en el benchmark: 7702 MiB (Qwen3.5-9B Q4_K_M mas el borrador, en RTX 4090).
- GPU recomendadas: RTX 4090 (medido por el autor); cualquier GPU con VRAM suficiente para Qwen3.5-9B en Q4_K_M mas 2,1 GB adicionales.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~8 GB de VRAM para el conjunto en Q4_K_M (segun el pico medido de 7702 MiB).
- Opciones de despliegue: llama.cpp / llama-server con soporte para `--spec-type draft-dflash`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 360,02 tokens/s en decodificacion greedy con un usuario en RTX 4090; 467,66 tokens/s en HumanEval con 20 prompts; 2,23x con muestreo.
- Configuracion de ejemplo del autor: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash --spec-draft-n-max 7 --spec-draft-p-min 0`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-9B-DFlash-v1-GGUF | Drafter DFlash (GGUF) | 2.309.023.232 | No disponible | 2,46x (greedy), 2,23x (muestreo) | Apache 2.0 | Hugging Face, GGUF |
| oneiron-dev/Qwen3.5-9B-DFlash2-GGUF | Drafter DFlash (GGUF, version anterior) | No disponible | No disponible | Mas lento y mas VRAM que la v1 | No disponible | Hugging Face |
| z-lab/Qwen3.5-9B-DFlash | Drafter DFlash (original) | No disponible | No disponible | Base del repackaging | No disponible | Hugging Face |
| Drafter DFlash de Anbeeld | Drafter DFlash | No disponible | No disponible | Ligeramente mas lento y menos VRAM que la v1 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Especificidad: el borrador solo funciona con Qwen3.5-9B; no es compatible con otros modelos.
- Cambio de redaccion: al verificar varios tokens a la vez pueden invertirse empates cercanos; el autor reporta que la redaccion de Qwen cambio en 63 de 80 prompts con decodificacion greedy. Si se necesita exactamente el texto de Qwen en solitario, no debe usarse el borrador.
- Concurrencia: la aceleracion es para un unico usuario; con varios usuarios puede ser mas rapido usar decodificacion por lotes.
- Vocabulario reducido: el archivo `raw-d2t98k` limita el vocabulario a los 98.304 tokens mas frecuentes; para texto mayoritariamente no ingles el autor recomienda la variante `full248k`, que consume mas VRAM y mide 2,36x.
- Dependencia de version: requiere una compilacion de llama.cpp con soporte para `--spec-type draft-dflash`.
- Memoria: necesita unos 2,1 GB adicionales de VRAM sobre el modelo principal.
- Idioma: el modelo declara solo ingles; la calidad en otros idiomas no esta documentada.
- Alucinacion y sesgos: no hay informacion publicada sobre sesgos o tasas de alucinacion del borrador; al ser un componente de decodificacion especulativa, su comportamiento depende del modelo principal.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Drafter original de z-lab: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Version anterior: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF
- Qwen3.5-9B GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash-GGUF/resolve/main/oneiron-release.json
