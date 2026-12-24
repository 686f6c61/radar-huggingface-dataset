# sammyliu/Optimist-W4A16-LTX25

## Resumen

Optimist-W4A16-LTX25 es una version cuantizada tras el entrenamiento (PTQ weight-only) del modelo world-action CMU-AIRe/Optimist, publicada por el usuario sammyliu el 20 de diciembre de 2026. Combina el tronco de video LTX-2.5 de 14B parametros con un Action Expert de profundidad completa, un decodificador VAE y una funcion de valor IQL completa para reranking Best-of-N, todo ello en un unico checkpoint de 14.5 GB.

El problema que resuelve es de despliegue: la pila completa original no cabe en GPU de consumo. Mediante cuantizacion INT4 de grupo 128 en el tronco y INT8 por canal en los expertos de accion, mas una funcion de valor INT4 que comparte sin copia los tensores del tronco, el autor ha verificado la ejecucion completa en una NVIDIA RTX 5090 de 32 GB, con 17.4 GiB de VRAM en modo politica sola y 29.7 GiB en Best-of-4.

Es relevante porque demuestra inferencia de un world-action model de 14B con reranking guiado por valor en hardware de consumo, con latencias de 1.0 s (politica sola) y 2.98 s (Best-of-4) para chunks de 3 segundos, validado en un rig fisico bimanual I2RT YAM de 14 grados de libertad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model basado en tronco de video LTX-2.5 (14B) con Action Expert, expertos de propiocepcion y PDD, VAE y funcion de valor IQL de arbol compartido; implementado en JAX/Flax (NNX) |
| Parametros totales | No disponible en cifras exactas; el tronco LTX-2.5 es de 14B y el checkpoint cuantizado ocupa 11.39 GB (politica) + 3.14 GB (valor) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Weight-only: INT4 simetrico grupo 128 (uint8 empaquetado) en el tronco y en los expertos de valor; INT8 simetrico por canal en Action/Proprio/PDD Experts; BF16 en VAE y normalizaciones; Gemma 4 en BF16 transmitido capa a capa en CPU |
| Idiomas soportados | No disponible (modelo orientado a robotica, no a texto) |
| Licencia | LTX-2.x Community License Agreement (con LTX Acceptable Use Policy, Gemma Terms y Apache 2.0 en componentes) |
| Formato de pesos | safetensors (3 shards, 3,862 tensores en la politica) y OCDBT para el checkpoint de valor; requiere parches y scripts de carga en JAX/Flax |

## Arquitectura y entrenamiento

El modelo deriva de dos bases: CMU-AIRe/Optimist (commit 6670ff0ff292b6f6ed653d32a97a7099605aa971) y Lightricks/LTX-2.5-Diffusers. La pila integra un tronco de video LTX-2.5 de 14B parametros, un Action Expert de profundidad completa junto con expertos de propiocepcion y PDD, un decodificador VAE y un value function IQL con expertos en arbol. La cuantizacion afecta a 536 capas lineales del tronco (INT4, grupo 128) y a 488 capas de los expertos de accion, propiocepcion y PDD (INT8 por canal), manteniendo VAE y normalizaciones en BF16.

La innovacion principal es la funcion de valor INT4 con tronco compartido sin copia: los 2,059 tensores W4A16 del tronco y del codificador VAE se reutilizan desde la politica sin consumo adicional de VRAM, y los expertos de valor se transmiten de uno en uno desde OCDBT (de 12.13 GB a 3.14 GB, con menos de 500 MB de RAM). La descompresion se hace capa por capa con barreras de optimizacion de JAX. El codificador de texto Gemma 4 se ejecuta en CPU en BF16 con cache por prompt. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones para manipulacion robotica bimanual (rig I2RT YAM de 14 grados de libertad).
- World-action modeling: prediccion de video y acciones conjuntamente mediante el tronco LTX-2.5.
- Best-of-N con reranking guiado por funcion de valor IQL (hasta 4 candidatos verificados).
- Control bimanual con chunks de accion de 3 segundos.
- Zero-shot pick-and-carry verificado en hardware fisico con Best-of-4.
- Soporte de tool calling y function calling: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking y otras capacidades especiales: no disponibles.

## Casos de uso

- Manipulacion bimanual en laboratorio: el modelo genera chunks de accion de 3 segundos a 1.0 s de latencia en modo politica sola, adecuado para bucles de control con robots YAM de 14 DoF en montajes de investigacion.
- Reranking de acciones con Best-of-4: con 2.98 s por chunk, la funcion de valor IQL puntua cuatro candidatos y selecciona el mejor, util para tareas de recogida y transporte de objetos sin entrenamiento especifico.
- Investigacion en world-action models en GPU de consumo: permite reproducir la pila completa de 14B en una RTX 5090 de 32 GB, reduciendo la barrera de acceso frente a GPUs de centro de datos.
- Validacion de politicas en simulacion y gemelo digital: la prediccion conjunta de video y acciones facilita comprobar si una trayectoria generada es plausible antes de ejecutarla.
- Prototipado de pipelines de robtica con JAX/Flax: el repositorio incluye parches y scripts de servicio (serve_5090_quantized.sh y serve_5090_best_of_4.sh) que simplifican el despliegue.
- Investigacion sobre cuantizacion PTQ en modelos de difusion y accion: la combinacion W4/W8 con tronco compartido sirve de referencia para estudiar el impacto de la cuantizacion en la fidelidad de acciones.

## Benchmarks y rendimiento

| Modo | VRAM GPU | Latencia en caliente (chunk 3 s) | Preflight yam_i2rt |
|---|---:|---:|---|
| Policy Only (candidates = 1) | 17.4 GiB / 32.6 GiB | 1.0 s | 16 / 16 PASS |
| Full Value-Guided Best-of-4 (candidates = 4) | 29.7 GiB / 32.6 GiB (preasignacion JAX) | 2.98 s (1.52 s video + 0.41 s 4-cand acciones + 0.74 s scoring IQL) | 16 / 16 PASS |

Mediciones verificadas en una NVIDIA RTX 5090 de 32 GB. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 17.4 GiB en modo politica sola (politica W4/W8 + VAE, con Gemma 4 en CPU); 29.7 GiB en Best-of-4 con preasignacion de JAX.
- GPU recomendadas: NVIDIA RTX 5090 de 32 GB (verificada); el autor indica diseno para GPUs de 24-32 GB, aunque no detalla pruebas en otras tarjetas.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en GPUs de 24 GB solo el modo politica sola queda documentado como objetivo del diseno, sin benchmark explicito.
- Opciones de despliegue: JAX/Flax con los scripts incluidos (serve_5090_quantized.sh y serve_5090_best_of_4.sh) sobre el repositorio MaxSobolMark/Optimist con el parche optimist_low_vram.patch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 1.0 s por chunk de 3 s en politica sola y 2.98 s en Best-of-4 en RTX 5090; el codificador de texto Gemma 4 usa 0 ms en prompts repetidos por cache.
- Recursos adicionales: menos de 2.5 GB de RAM de CPU para Gemma 4 transmitido en BF16 y menos de 500 MB de RAM para la carga por streaming del checkpoint de valor.

## Comparativa con modelos similares

| Modelo | Parametros de tronco | Cuantizacion | VRAM verificada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Optimist-W4A16-LTX25 | 14B (LTX-2.5) + expertos y valor | W4/W8 mas valor INT4 | 17.4-29.7 GiB en RTX 5090 | LTX-2.x Community License | Hugging Face (sammyliu), 0 descargas, 0 likes |
| CMU-AIRe/Optimist (base) | 14B | sin cuantizar (no detallado) | no disponible | no detallada aqui; rige la del checkpoint derivado | Hugging Face |
| Lightricks/LTX-2.5-Diffusers (base) | 14B | no aplica (modelo de video) | no disponible | LTX-2.x Community License | Hugging Face, requiere aceptar los terminos de LTX-2.5 |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: LTX-2.x Community License Agreement, sujeta a la LTX Acceptable Use Policy, con componentes bajo Gemma Terms y Apache 2.0; es necesario revisar las restricciones de uso comercial antes de desplegar.
- El checkpoint no es un lanzamiento oficial: es un derivado publicado por un usuario (sammyliu) con 0 descargas y 0 likes, sin validacion de la comunidad.
- Requiere aceptar los terminos de LTX-2.5 en Hugging Face y descargar los activos VAE/Gemma de Lightricks/LTX-2.5-Diffusers.
- El despliegue depende de parches y scripts no oficiales sobre MaxSobolMark/Optimist (loader, quantization.py y scripts de servicio), lo que anade riesgo de mantenimiento.
- Es un modelo especifico de robotica: no genera texto ni cumple tareas de NLP; los idiomas soportados y el contexto no estan documentados.
- La cuantizacion W4/W8 puede degradar la fidelidad de las acciones frente al modelo base; no se publica una comparativa cuantizada contra sin cuantizar.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni limites de seguridad en entornos fisicos; el uso en robots reales exige salvaguardas externas.
- Las mediciones de rendimiento provienen de un unico rig (RTX 5090 e I2RT YAM) y un unico escenario (pick-and-carry zero-shot).

## Enlaces

- Hugging Face: https://huggingface.co/sammyliu/Optimist-W4A16-LTX25
- Modelo base: https://huggingface.co/CMU-AIRe/Optimist
- Modelo base de video: https://huggingface.co/Lightricks/LTX-2.5-Diffusers
- Repositorio de codigo: https://github.com/MaxSobolMark/Optimist
- Licencia: https://huggingface.co/sammyliu/Optimist-W4A16-LTX25/blob/main/LICENSE-LTX-2.x.txt
