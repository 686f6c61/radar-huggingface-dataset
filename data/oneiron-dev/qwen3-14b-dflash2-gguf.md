# oneiron-dev/Qwen3-14B-DFlash2-GGUF

## Resumen

Qwen3-14B-DFlash2-GGUF es un modelo borrador (*drafter*) para decodificación especulativa, desarrollado por el usuario `oneiron-dev` y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo generativo independiente: es un modelo auxiliar pequeno que se ejecuta junto a Qwen3-14B en llama.cpp y predice los siguientes tokens, que el modelo principal verifica en un solo paso. Su proposito es acelerar la inferencia de Qwen3-14B sin cambiar la calidad del resultado.

La relevancia practica esta en el rendimiento medido: en un benchmark con 80 prompts de MT-Bench, un solo usuario, decodificacion greedy y una RTX 4090, Qwen3-14B solo genero 89,69 tokens/s, mientras que con DFlash2 alcanzo 143,20 tokens/s, un factor de 1,60x. El borrador anade unos 1,6 GB de memoria GPU adicional sobre la que ya consume Qwen3-14B. El repositorio contiene cinco builds GGUF del borrador, y el recomendado es `qwen3-14b-dflash2-Q4_K_M.gguf` por ser el mas rapido y el que menos memoria consume de los cinco.

El modelo esta etiquetado para ingles (`en`) y requiere una version de llama.cpp que soporte `--spec-type draft-dflash2`. No funciona con otros modelos distintos de Qwen3-14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa en llama.cpp) |
| Parametros totales | 1.875.055.872 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; en el ejemplo de ejecucion se usa `-c 4096`) |
| Tipos de cuantizacion | GGUF; el repositorio incluye cinco builds, entre ellos Q4_K_M (recomendado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del borrador ni el proceso de entrenamiento. Los metadatos indican que es un modelo borrador (*drafter*) asociado a Qwen3-14B, con relacion `base_model_relation: drafter`, y que su funcion es proponer hasta 15 tokens candidatos por paso (`--spec-draft-n-max 15`). El modelo objetivo verifica esos candidatos en una sola pasada y conserva el prefijo coincidente.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas mas alla del propio mecanismo de decodificacion especulativa DFlash2. El modelo esta disenado para ejecutarse con `--spec-draft-p-min 0` y, en caso de muestreo no greedy, con `--spec-draft-sampling probabilistic`.

## Capacidades

- Generacion de texto acelerada: actua como borrador para Qwen3-14B, proponiendo hasta 15 tokens por paso que el modelo principal verifica.
- Decodificacion especulativa en llama.cpp mediante el tipo `draft-dflash2`.
- Compatible con decodificacion greedy y con muestreo probabilistico (temperatura 0,6, top_p 0,95, top_k 20).
- No es un modelo conversacional autonomo: no genera respuestas por si mismo, solo acelera al modelo objetivo.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible (depende del modelo objetivo Qwen3-14B, no del borrador).
- Capacidades multilingues: no disponible; el borrador esta etiquetado solo para ingles.

## Casos de uso

- Aceleracion de inferencia en produccion con Qwen3-14B: desplegar el borrador junto al modelo objetivo en llama.cpp para aumentar el throughput de un solo usuario de 89,69 a 143,20 tokens/s en RTX 4090, reduciendo la latencia percibida en aplicaciones interactivas.
- Servicio de chat en tiempo real: en escenarios de un unico usuario con decodificacion greedy, el factor de 1,60x permite respuestas mas rapidas sin cambiar el modelo principal ni la calidad del texto.
- Evaluacion de pipelines de generacion: usar el borrador para comparar el rendimiento de Qwen3-14B con y sin decodificacion especulativa en conjuntos de prompts como MT-Bench (80 prompts, 8 categorias equilibradas).
- Despliegue en estaciones de trabajo con GPU consumer: el borrador anade unos 1,6 GB de VRAM sobre Qwen3-14B, lo que permite acelerar la inferencia en tarjetas como la RTX 4090 sin migrar a hardware de datacenter.
- Experimentacion con decodificacion especulativa: el repositorio ofrece cinco builds GGUF para comparar velocidad y consumo de memoria entre cuantizaciones del borrador.
- Integracion en servidores llama.cpp existentes: el comando `llama-server` con `-hfd` y `-md` permite anadir el borrador a un despliegue ya existente de Qwen3-14B-GGUF sin cambiar la arquitectura del servicio.

## Benchmarks y rendimiento

| Metrica | Qwen3-14B solo | Qwen3-14B + DFlash2 | Mejora |
|---|---|---|---|
| Tokens/s (MT-Bench, 80 prompts, greedy, 1 usuario, RTX 4090) | 89,69 | 143,20 | 1,60x |
| Tokens/s con muestreo (T=0,6, 16 prompts) | no disponible | no disponible | 1,38x |
| Memoria GPU adicional del borrador | no disponible | ~1,6 GB | no disponible |
| Memoria GPU pico | no disponible | 10.762 MiB | no disponible |

El benchmark se realizo sobre `question.jsonl` (80 prompts de MT-Bench sin modificar, 8 categorias equilibradas, decodificacion greedy, un solo usuario, cache KV `q8_0`). Las tasas son ponderadas para un solo usuario en los ajustes del benchmark, no en los valores por defecto del servidor. Los speedups por categoria van de 1,258x en roleplay a 2,225x en matematicas. La comparacion se limita a los cinco builds propios del autor; el drafting n-gram integrado de llama.cpp no produjo mejora en los mismos prompts.

## Requisitos de hardware

- VRAM adicional: aproximadamente 1,6 GB sobre la memoria que ya consume Qwen3-14B; el pico medido en el benchmark fue de 10.762 MiB.
- GPU recomendada: RTX 4090 (medicion oficial con un usuario y 80 prompts de MT-Bench).
- Cabe en GPU consumer: si, segun la medicion en RTX 4090; no se dispone de datos para otras tarjetas consumer.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte para `--spec-type draft-dflash2`; requiere descargar el modelo objetivo Qwen3-14B-GGUF (por ejemplo, `Q4_K_M`) y el borrador.
- Latencia y throughput: 89,69 tokens/s solo frente a 143,20 tokens/s con el borrador en RTX 4090, decodificacion greedy, un usuario.
- Ajustes de ejecucion de referencia: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash2 --spec-draft-n-max 15 --spec-draft-p-min 0`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-14B-DFlash2-GGUF | Borrador especulativo | 1.875.055.872 | no disponible | 1,60x sobre Qwen3-14B en RTX 4090 | apache-2.0 | Hugging Face, GGUF |
| Drafting n-gram integrado en llama.cpp | Borrador sin modelo | 0 | no disponible | Sin mejora en los mismos prompts | no aplica | Integrado en llama.cpp |
| Otros drafters de Qwen3-14B | Borrador especulativo | no disponible | no disponible | no disponible | no disponible | Model tree de Qwen3-14B en Hugging Face |

No se dispone de datos de otros borradores comparables en la informacion proporcionada. El autor indica que la comparacion de rendimiento se limito a sus propios cinco builds.

## Limitaciones y advertencias

- El borrador funciona exclusivamente con Qwen3-14B; no es compatible con otros modelos.
- El 1,60x se midio con decodificacion greedy; con muestreo a temperatura 0,6 el factor baja a 1,38x (16 prompts).
- La verificacion de varios tokens a la vez puede alterar empates cercanos entre tokens, de modo que el texto generado puede variar respecto a Qwen3-14B solo, incluso en decodificacion greedy. Si se necesita exactamente el texto de Qwen3-14B, hay que prescindir del drafting.
- El drafting suele beneficiar a un unico usuario; con multiples usuarios puede ser mas rapido usar decodificacion por lotes.
- Requiere una version de llama.cpp con `--spec-type draft-dflash2`; no funciona con builds sin ese soporte.
- El modelo esta etiquetado solo para ingles; no hay datos sobre otros idiomas.
- El repositorio incluye cinco builds; el comando recomendado usa `qwen3-14b-dflash2-Q4_K_M.gguf`, que fue el mas rapido y el de menor memoria en las pruebas del autor.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-14B-DFlash2-GGUF
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-14B-DFlash2-GGUF/resolve/main/oneiron-release.json
- Modelo objetivo GGUF: https://huggingface.co/Qwen/Qwen3-14B-GGUF
