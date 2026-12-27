# rmb707/Slim-v2

## Resumen

Slim v2 (tambien conocido como RhymeLM v4) es un ajuste fino de Qwen/Qwen3-8B orientado a la generacion de letras de hip-hop en ingles de 16 compases. Lo desarrolla rmb707 dentro del proyecto NorfBay, y forma parte de su catalogo de modelos locales junto con Dio 3.5 Unleashed y Riku v4. El objetivo es producir versos concretos y libres de cliches tipicos de "rap-bot" en una sola pasada offline, sustituyendo busquedas guiadas de 32 candidatos por un modelo de 8,19 mil millones de parametros.

La relevancia actual reside en su pipeline de alineamiento en cuatro fases (SFT con mezcla alfa, RLVR verificable con GRPO/DAPO, DPO con 67 pares oro y RLVR posterior ancorado por KL) y en su publicacion como GGUF Q4_K_M de 4,68 GiB, ejecutable en hardware de consumo con llama.cpp. Segun las mediciones del propio autor con un panel ciego de dos familias de modelos (Claude Sonnet 5.6 y Grok), Slim v2 reduce las construcciones repetitivas tipicas del genero un 87 % respecto al modelo base y mejora la originalidad en ranking ciego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (4.794,9 MB / 4,68 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos); codigo de entrenamiento bajo MITNC-1.0 |
| Formato de pesos | GGUF (llama.cpp); libreria gguf |
| Modelo base | Qwen/Qwen3-8B |
| SHA-256 (Q4_K_M) | 8a9d36cb2153e0a2d468471c42fc5ca2e42f5aeb3675476ca812c21a582658fd |
| Tamano del repositorio | 5,0 GB |

## Arquitectura y entrenamiento

Slim v2 parte de Qwen/Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parametros con modo de razonamiento opcional (desactivable mediante el parametro `--reasoning off` en llama.cpp). El ajuste fino se realizo sobre 20 anos de letras propias del autor, nunca publicadas, aplicando un pipeline de cuatro etapas: mezcla alfa de SFT, RLVR verificable anti-trope con GRPO/DAPO, DPO sobre 67 pares oro y una fase final de RLVR ancorada por KL posterior al DPO.

Las innovaciones declaradas incluyen el uso de recompensas verificables (RLVR) para penalizar construcciones genericas del genero y fomentar la rima interna y multisilabica, junto con una auditoria de privacidad adversarial sobre 30 titulos privados que reporta 0 coincidencias en n-gramas de 6 y 8 y 0 apariciones de nombres propios privados. El modelo se distribuye unicamente en GGUF para ejecucion local con llama.cpp, sin pesos en safetensors publicados.

## Capacidades

- Generacion de texto creativo en ingles, especializada en versos de rap de 16 compases con estructura de barras fija.
- Rima interna y multisilabica, con puntuacion fonetica determinista incluida en el repositorio RhymeLM.
- Penalizacion activa de tropos tipicos de "rap-bot" (neon, shadows, chrome, empire, throne, etc.) mediante system prompt y entrenamiento.
- Capacidades conversacionales basicas heredadas de Qwen3-8B (tag `conversational`).
- Modo de razonamiento controlable (`--reasoning off`, `--reasoning-budget 0`).
- Generacion en una sola pasada offline, sin busqueda multi-candidato.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Composicion de letras para artistas de hip-hop: el modelo genera versos de 16 compases sobre un titulo dado en una sola pasada, con puntuacion fonetica automatizada mediante el CLI `slim --score`.
- Prototipado rapido de letras en produccion musical: permite iterar sobre un titulo y obtener candidatos offline sin depender de APIs externas, gracias a su ejecucion local en llama.cpp sobre Apple M5 Pro Metal a 35,3 tok/s en decodificacion.
- Evaluacion de modelos de generacion creativa: el repositorio RhymeLM incluye jueces ciegos, puntuaciones foneticas y auditorias de memorizacion, reutilizables como framework de benchmark para otros modelos de lirica.
- Docencia e investigacion sobre RLVR y DPO: las recompensas verificables anti-trope y el pipeline GRPO/DAPO pueden estudiarse o replicarse para otros dominios creativos con criterios objetivables.
- Generacion privada sin fuga de datos: el modelo corre en local y el autor declara 0/0/0 en su auditoria adversarial de memorizacion, relevante para entornos que no pueden enviar prompts a servicios en la nube.
- Integracion en flujos de creacion con IA: el modifier `-sys` permite inyectar guias estilisticas (escenas fisicas, objetos concretos, detalles cotidianos) y limitar la salida estrictamente a las barras sin encabezados ni numeracion.

## Benchmarks y rendimiento

Los resultados provienen del panel ciego del autor (ronda 3, 30 titulos reservados, 60 votos validos, acuerdo por pares de 0,925 en originalidad y 0,884 en oficio). Las metricas de ranking son descendentes (menor es mejor, 0,000 = siempre primero).

| Sistema | Originalidad ciega (↓) | Oficio ciego (↓) | Ranking combinado (↓) | Tropos por verso (↓) | Rima interna (↑) | Max Copy Span |
|---|---:|---:|---:|---:|---:|---:|
| grok-4.7 (frontier) | 0,128 | 0,128 | 0,128 | 0,27 | 0,562 | 0 |
| codex-gpt-6.1-sol (frontier) | 0,061 | 0,250 | 0,156 | 0,17 | 0,487 | 0 |
| claude-opus-5.5 (frontier) | 0,311 | 0,122 | 0,217 | 0,40 | 0,435 | 0 |
| Slim v2 (8B local, 1-pass) | 0,517 | 0,731 | 0,624 | 0,50 | 0,385 | 0 |
| Qwen/Qwen3-8B sin ajustar | 0,883 | 0,628 | 0,756 | 3,80 | 0,288 | 0 |
| Slim v1 (RLVR fonetico puro) | 0,917 | 0,647 | 0,782 | 4,87 | 0,240 | 0 |
| Nov 11 rhymelm-v3-guided32 (32x search) | 0,683 | 0,994 | 0,839 | 0,13 | 0,138 | 0 |

Metricas adicionales reportadas: 0,0139 de cliches publicos en 4-gramas (39 % menos que el modelo base) y una reduccion del 87 % en tropos de rap-bot respecto a Qwen3-8B sin ajustar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el GGUF Q4_K_M ocupa 4,68 GiB, por lo que la inferencia requiere aproximadamente esa cantidad mas la memoria del contexto (no especificada).
- Rendimiento medido en Apple M5 Pro con Metal y llama.cpp b13712: 1.070,6 tok/s en prefill (pp128) y 35,3 tok/s en decodificacion (tg256).
- Hardware recomendado: hardware Apple Silicon (M5 Pro verificado); en GPUs de consumo y datacenter no se han publicado mediciones.
- Despliegue: llama.cpp (formato GGUF, probado con b13712) y el CLI del repositorio RhymeLM. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- El modelo se puede ejecutar completamente offline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Originalidad ciega (↓) | Oficio ciego (↓) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Slim v2 | 8,19 B | No disponible | 0,517 | 0,731 | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible | 0,883 | 0,628 | Apache-2.0 | Hugging Face |
| Slim v1 | No disponible | No disponible | 0,917 | 0,647 | No disponible | No disponible |
| Nov 11 rhymelm-v3-guided32 | No disponible | No disponible | 0,683 | 0,994 | No disponible | No disponible |
| claude-opus-5.5 (frontier, referencia) | No disponible | No disponible | 0,311 | 0,122 | Propietaria | API externa |

## Limitaciones y advertencias

- Sesgos: el modelo esta entrenado solo con letras del autor, por lo que su estilo, tematica y referencias culturales estan sesgadas hacia su corpus personal.
- Los modelos frontera (codex-gpt-6.1-sol, grok-4.7, claude-opus-5.5) siguen superando a Slim v2 en el ranking ciego combinado; el autor lo reconoce explicitamente.
- En oficio ciego (0,731) el modelo empeora respecto al base Qwen3-8B (0,628) y a Slim v1 (0,647), aunque el juez `claude-sonnet-5-6` y el juez `grok` muestran discrepancias sobre la calidad de las parejas de versos.
- Solo soporta ingles; no hay datos sobre otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el dominio creativo limita la verificabilidad de las salidas.
- Aunque la auditoria adversarial reporta 0/0/0 en coincidencias de n-gramas de 6 y 8 y nombres propios privados, no es una garantia absoluta frente a memorizacion en contextos no probados.
- No se documenta longitud de contexto nativa del modelo ajustado ni requisitos de licencia adicionales para uso comercial; los pesos son Apache-2.0, pero el codigo de entrenamiento usa MITNC-1.0 (clausula no comercial), conviene revisar sus terminos si se reutiliza el pipeline.
- Uso en produccion: el modelo es de nicho (lirica de hip-hop) y carece de tool calling o agentes; no esta pensado como modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmb707/Slim-v2
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo RhymeLM: https://github.com/rmb707/RhymeLM
- Votos del juez ciego (ronda 3): https://github.com/rmb707/RhymeLM/blob/main/reports/judging/r3/results.json
- Sitio web NorfBay AI: https://norfbay.ai
- Sitio web NorfBay: https://norfbay.com
- Dio 3.5 Unleashed: https://huggingface.co/rmb707/Dio-3.5-Unleashed
- Riku v4: https://huggingface.co/rmb707/riku-en-110m
