# oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF

## Resumen

Ornith-1.5-35B-A3B-DFlash2-GGUF es un modelo borrador (draft model) en formato GGUF publicado por oneiron-dev, pensado exclusivamente para acelerar la inferencia del modelo base Ornith-1.5-35B-A3B mediante decodificacion especulativa en llama.cpp. No es un modelo generativo autonomo: se ejecuta en paralelo al modelo objetivo, propone hasta 4 tokens candidatos por paso y el modelo grande los verifica en una sola pasada, conservando el prefijo coincidente.

El borrador es una conversion a GGUF y cuantizacion del DFlash2 de jzinno (jzinno/Ornith-1.5-35B-A3B-DFlash2), y segun las mediciones del autor aporta una mejora de 1,57x en velocidad de decodificacion (de 216,15 a 339,30 tokens/s ponderados) en una RTX 4090 con un solo usuario, 80 prompts de MT-Bench y decodificacion greedy. El repositorio ocupa 4,4 GB y los metadatos del Hub declaran 727.676.416 parametros de pesos, coherente con un modelo auxiliar pequeno frente al objetivo de 35B.

Su relevancia practica es acotada pero clara: permite reducir la latencia percibida en despliegues locales de un modelo MoE de 35B con ~3B activos, a cambio de ~1,7 GB adicionales de VRAM y de una build de llama.cpp que soporte `--spec-type draft-dflash2`. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa (DFlash2), compatible con llama.cpp; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 727.676.416 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE; el modelo MoE es el objetivo Ornith-1.5-35B-A3B) |
| Longitud de contexto | No disponible para el borrador; en el ejemplo de despliegue se usa `-c 4096` para el conjunto |
| Tipos de cuantizacion | Q4_0 (`ornith-1.5-35b-a3b-dflash2-d2t98k-Q4_0.gguf`) y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, para llama.cpp) |
| Modelo base / relacion | ornith-ai/Ornith-1.5-35B-A3B (relacion: drafter) |
| Tamano del repositorio | 4,4 GB |
| Descargas / likes | 2.785 descargas, 0 likes |
| Fecha de creacion / actualizacion | 13-12-2026 / 21-12-2026 |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en DFlash2, la propuesta de jzinno para Ornith-1.5-35B-A3B, convertida a GGUF y cuantizada por oneiron-dev para su uso en llama.cpp. Su funcion es predecir hasta 4 tokens siguientes (`--spec-draft-n-max 4`) que el modelo objetivo verifica simultaneamente en un unico paso de atencion; el prefijo que coincide se acepta y el resto se descarta, de modo que la distribucion de salida del modelo grande se preserva salvo empates muy ajustados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO al borrador. Tampoco se detalla la arquitectura interna del drafter (numero de capas, dimensiones, mecanismo de atencion). Lo que si se documenta es el procedimiento de evaluacion del autor: 80 prompts de MT-Bench, un usuario, decodificacion greedy, y medicion de tokens/s ponderados, con comparacion frente a otras alternativas de drafter en llama.cpp (la comparativa referenciada en la model card no esta incluida en la informacion proporcionada).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: propone hasta 4 tokens por paso que el modelo objetivo valida en bloque.
- Integracion con llama.cpp mediante el tipo de especulacion `draft-dflash2` (`--spec-type draft-dflash2`), con parametros `--spec-draft-n-max` y `--spec-draft-p-min`.
- Soporte de muestreo probabilistico opcional (`--spec-draft-sampling probabilistic`), aunque el autor indica que en su prueba no aporto mejora.
- Compatibilidad con cache KV cuantizada (`--cache-type-k q8_0`, `--cache-type-v q8_0`) y offload completo a GPU (`-ngl 99`, `-ngld 99`).
- No es un modelo conversacional ni de razonamiento por si mismo: no genera respuestas finales, no soporta tool calling, ni agentes, ni vision, ni audio.
- Monolingue en ingles, segun los metadatos del Hub.

## Casos de uso

- Aceleracion de inferencia local de Ornith-1.5-35B-A3B en un unico equipo: el drafter se carga junto al modelo objetivo y reduce la latencia de decodificacion de 216,15 a 339,30 tokens/s en RTX 4090 con decodificacion greedy, lo que mejora la experiencia en asistentes interactivos de un solo usuario.
- Servidores de desarrollo y prototipado con llama-server: se lanza `llama-server` con `-hfd` apuntando al repositorio del drafter y `-md` al archivo Q4_0, obteniendo respuestas mas rapidas sin cambiar el modelo base ni la calidad nominal de la salida.
- Evaluacion comparativa de tecnicas de especulacion: el repositorio sirve como referencia reproducible para medir el impacto de DFlash2 frente a otros drafters en llama.cpp, con comandos de benchmark documentados en la model card.
- Despliegue en estaciones de trabajo con VRAM ajustada: la variante Q4_K_M del drafter consume menos memoria y mantiene una mejora de 1,53x, adecuada para GPUs donde el margen sobre el modelo objetivo es limitado.
- Aplicaciones de generacion de texto en tiempo real (chat, autocompletado, resumenes cortos) donde el cuello de botella es la velocidad de decodificacion y no el throughput agregado.
- Entornos de investigacion sobre decodificacion especulativa: permite estudiar el efecto de la verificacion en bloque sobre empates cercanos entre tokens y sobre la fidelidad de la salida con decodificacion greedy.

## Benchmarks y rendimiento

| Metrica | Ornith 1.5 35B A3B solo | Con DFlash2 (Q4_0) | Mejora |
|---|---|---|---|
| Tokens/s ponderados (RTX 4090, 1 usuario, 80 prompts MT-Bench, greedy) | 216,15 | 339,30 | 1,57x |
| Tokens/s con muestreo (prueba pequena) | No disponible | No disponible | 1,44x |
| Mejora con variante Q4_K_M | No disponible | No disponible | 1,53x |
| Rango de speedup por categoria | No disponible | No disponible | 1,320x (roleplay) a 1,957x (matematicas) |
| Memoria GPU pico | No disponible | 20.148 MiB (conjunto) | ~1,7 GB extra para el drafter |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es un acelerador y no se evalua por su calidad generativa propia.

## Requisitos de hardware

- VRAM adicional para el drafter: aproximadamente 1,7 GB sobre lo que ya consume Ornith-1.5-35B-A3B; la variante Q4_K_M requiere menos.
- Memoria GPU pico medida en el benchmark del autor: 20.148 MiB en RTX 4090 con el modelo objetivo en IQ4_XS y el drafter en Q4_0.
- GPU recomendadas: RTX 4090 (configuracion medida); no se documentan pruebas en A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: si, en RTX 4090 con el modelo objetivo cuantizado a IQ4_XS; no hay datos para GPUs con menos de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server) con soporte para `--spec-type draft-dflash2`; no se mencionan vLLM, Ollama ni TGI.
- Parametros de despliegue documentados: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash2 --spec-draft-n-max 4 --spec-draft-p-min 0`.
- Latencia y throughput: 339,30 tokens/s ponderados con drafter frente a 216,15 sin el, en las condiciones de benchmark indicadas; no se proporcionan cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF | Drafter GGUF (DFlash2) | 727.676.416 | No disponible | 1,57x sobre el objetivo (RTX 4090, greedy) | Apache 2.0 | Hugging Face, llama.cpp |
| jzinno/Ornith-1.5-35B-A3B-DFlash2 | Drafter original (formato no indicado) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros drafters de Ornith-1.5-35B-A3B en llama.cpp | Drafter GGUF | No disponible | No disponible | El autor indica que DFlash2 fue el mas rapido de los probados | No disponible | Hugging Face (via Model tree, seccion Drafters) |

No se dispone de datos suficientes para comparar con drafters de otros modelos (por ejemplo, borradores para Llama o Qwen) ni con alternativas de decodificacion especulativa fuera de llama.cpp.

## Limitaciones y advertencias

- Uso restringido: el drafter solo funciona con Ornith-1.5-35B-A3B; no es compatible con otros modelos.
- Requiere una build de llama.cpp que incluya `--spec-type draft-dflash2`; versiones sin ese soporte no lo cargaran.
- La verificacion de varios tokens a la vez puede alterar empates cercanos entre tokens, de modo que el texto generado puede diferir del que produce Ornith sin drafter incluso con decodificacion greedy; si se necesita exactitud literal, hay que prescindir del borrador.
- El beneficio es principalmente para un unico usuario; con multiples usuarios concurrentes puede ser mas rapido usar decodificacion por lotes sin drafter.
- Consume ~1,7 GB extra de VRAM; en GPUs con poca memoria hay que usar la variante Q4_K_M o descartar el drafter.
- Con muestreo activado la mejora medida baja a 1,44x en una prueba pequena, y el flag `--spec-draft-sampling probabilistic` no aporto mejora en esa prueba.
- Idioma limitado al ingles segun los metadatos; no hay evaluacion multilingue.
- No es un modelo para generar respuestas por si mismo ni para tareas de razonamiento, codigo o agentes; esas capacidades corresponden al modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Ornith-1.5-35B-A3B y del DFlash2 original de jzinno antes de distribuirlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Drafter original de jzinno: https://huggingface.co/jzinno/Ornith-1.5-35B-A3B-DFlash2
- GGUF del modelo objetivo (bartowski): https://huggingface.co/bartowski/Ornith-1.5-35B-A3B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF/resolve/main/oneiron-release.json
