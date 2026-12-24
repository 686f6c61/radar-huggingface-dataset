# Qapdex/idun-one-rkllm-models

## Resumen

Idun One RKLLM Models es un repositorio de artefactos cuantizados para inferencia en el NPU de los SoC Rockchip RK3576 (y compatibles como RK3588), publicado por Qapdex. Incluye dos modelos compilados con el pipeline RKLLM-Toolkit 1.3.1: un artefacto de Qwen2.5-1.5B-Instruct (cuantizacion W8A8, 2,05 GB) y otro de LFM2.5-350M (cuantizacion W8A8, 508 MB). No son modelos cargables con `transformers` ni `from_pretrained`: son ficheros `.rkllm` que solo se interpretan con el runtime RKLLM de Rockchip.

El repositorio resuelve un caso muy concreto: desplegar LLMs de 350M y 1,5B parametros directamente en la NPU de placas SBC con RK3576 (por ejemplo, Sige5 o BPI-M5 Pro) sin depender de GPU ni de la CPU. La ventana de contexto maxima configurada es de 2048 tokens y la cuantizacion es W8A8 con calibracion manual (20 muestras ChatML en aleman para Qwen2.5 y 12 muestras para LFM2.5).

Es relevante ahora porque los artefactos se han regenerado el 21 y el 24 de diciembre de 2026 mediante GitHub Actions con el toolkit fijado a la version 1.3.1, y la propia model card advierte de que la calidad de la cuantizacion on-device todavia no se ha evaluado. El repositorio es pequeno (4,6 GB), tiene solo 10 descargas y 0 likes, y se distribuye bajo Apache-2.0 para el artefacto global, aunque el modelo base LFM2.5-350M tiene licencia "other" en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B-Instruct) y arquitectura de LiquidAI (LFM2.5-350M); no se detalla en la informacion disponible |
| Parametros totales | 1.500 millones (Qwen2.5-1.5B) y 350 millones (LFM2.5-350M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_context configurado en ambos artefactos) |
| Tipos de cuantizacion | W8A8, algoritmo `normal`, 2 nucleos NPU, optimization_level 0 |
| Idiomas soportados | Ingles y aleman (tags `en`, `de`); el modelo base Qwen2.5 soporta mas idiomas, pero la calibracion se hizo con muestras en aleman |
| Licencia | Apache-2.0 para el repositorio; LFM2.5-350M tiene licencia "other" segun su model card; RKLLM-Toolkit es BSD-3-Clause |
| Formato de pesos | `.rkllm` (artefacto NPU generado por RKLLM-Toolkit 1.3.1); NO es safetensors ni GGUF |

## Arquitectura y entrenamiento

Los dos artefactos derivan de modelos base publicados: `Qwen/Qwen2.5-1.5B-Instruct` y `LiquidAI/LFM2.5-350M`. Sobre esos pesos, el pipeline RKLLM-Toolkit 1.3.1 aplica una cuantizacion W8A8 (pesos y activaciones en 8 bits) con `optimization_level 0` y destino de 2 nucleos NPU, generando un binario `.rkllm` no portable entre versiones del runtime. No se proporcionan datos sobre el entrenamiento original de los modelos base (tokens, composicion del dataset, RLHF/DPO) mas alla de lo que figure en sus respectivas model cards.

La innovacion tecnica del repositorio esta en el flujo de compilacion: se ejecuta en GitHub Actions sobre `ubuntu-latest` con 16 GB de RAM, Python 3.12.16, y fija el toolkit a `release-v1.3.1`. La model card advierte de que la rama `main` del repositorio `airockchip/rknn-llm` ya publica 2.0.0 y que la URL del wheel 1.3.1 devuelve 404, por lo que una reconstruccion en CI fallaria en la fase de instalacion. La calibracion para cuantizacion usa datos curados a mano: 20 muestras ChatML en aleman para Qwen2.5-1.5B y 12 muestras para LFM2.5-350M, lo que sesga la precision cuantizada hacia ese dominio e idioma.

## Capacidades

- Generacion de texto conversacional con Qwen2.5-1.5B-Instruct, orientada a instrucciones y respuestas cortas.
- Generacion de texto con LFM2.5-350M, pensada para tareas ligeras y de baja latencia en dispositivo.
- Soporte multilingue limitado a ingles y aleman segun los tags; la calibracion de cuantizacion es en aleman.
- Respuestas de triage y guardrail cortas, de uno o pocos tokens, segun la propia model card.
- Inferencia en NPU de Rockchip RK3576 y RK3588 mediante el runtime RKLLM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Asistente local en placas SBC con RK3576: el modelo de 350M o 1,5B se carga en la NPU con el runtime RKLLM y atiende peticiones de texto en ingles o aleman sin GPU ni conexion a la nube, con 2048 tokens de contexto.
- Clasificacion y triage de tickets: el artefacto LFM2.5-350M esta calibrado con respuestas de triage de uno o pocos tokens, asi que encaja en pipelines de etiquetado rapido on-device donde la latencia importa mas que la calidad generativa.
- Guardrails en aplicaciones empotradas: usar el modelo de 350M para decidir si una entrada es segura o requiere escalado, aprovechando que la model card menciona explicitamente "guardrail answers".
- Generacion de texto en aleman en dispositivos industriales: las 20 muestras de calibracion ChatML en aleman hacen que Qwen2.5-1.5B cuantizado sea relativamente adecuado para comandos y respuestas cortas en ese idioma.
- Prototipado de asistentes conversacionales en placas Sige5 o BPI-M5 Pro: permite validar la arquitectura completa (RKLLM runtime + modelo) antes de mover el modelo a un entorno de produccion con mas recursos.
- Demos de inferencia on-device en ferias o entornos aislados: al ser artefactos pequenos (508 MB y 2,05 GB), se pueden distribuir en la propia placa y funcionar sin red.
- Comparativa de calidad de cuantizacion W8A8 en NPU: el repo incluye dos tamanos (350M y 1,5B) con la misma receta, lo que sirve para medir el impacto de la cuantizacion en distintos modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: inferencia sobre NPU de Rockchip RK3576 o RK3588; la model card indica 2 nucleos NPU para ambos artefactos.
- Memoria del sistema: la generacion de los artefactos se hizo en `ubuntu-latest` con 16 GB de RAM, aunque ese es el entorno de compilacion, no de inferencia.
- GPU recomendadas: no aplica; estos artefactos estan pensados para NPU, no para GPU. No hay datos de si funcionan en RTX 4090, A100 o H100.
- Cabe en dispositivo consumer: si, en placas SBC con RK3576/RK3588 como Sige5 o BPI-M5 Pro.
- Opciones de despliegue: runtime RKLLM de `airockchip/rknn-llm` con la API `RKLLM`, generado contra el contrato del toolkit 1.3.1 (no portable entre versiones del runtime). No es compatible con `transformers`. Como alternativa en CPU, la model card menciona un camino separado con llama.cpp que no forma parte de estos ficheros.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idun One Qwen2.5-1.5B RKLLM | 1.500M | 2048 | W8A8, `.rkllm` | Apache-2.0 | Hugging Face (10 descargas) |
| Qwen2.5-1.5B-Instruct original | 1.500M | 32.768 (segun model card de Qwen; no contrastado aqui) | BF16/FP16, safetensors | Apache-2.0 | Hugging Face |
| Idun One LFM2.5-350M RKLLM | 350M | 2048 | W8A8, `.rkllm` | "other" (base) / Apache-2.0 (repo) | Hugging Face (10 descargas) |
| LiquidAI LFM2.5-350M original | 350M | No disponible | Safetensors | "other" | Hugging Face |

La comparativa se limita a los propios modelos base: el valor anadido del repositorio es la conversion a NPU, pero a costa de reducir el contexto a 2048 tokens y de una cuantizacion cuyos efectos en calidad todavia no se han medido.

## Limitaciones y advertencias

- No son modelos cargables con `transformers` ni `from_pretrained`; solo funcionan con el runtime RKLLM de Rockchip, y no son portables entre versiones de runtime o plataforma.
- La calidad de la cuantizacion on-device esta explicitamente sin evaluar (la model card la marca como "evaluation open, HER-4").
- El contexto limitado a 2048 tokens impide tareas de contexto largo (resumen de documentos extensos, conversaciones multi-turno profundas).
- La calibracion se hizo con 20 muestras ChatML en aleman (Qwen2.5) y 12 muestras (LFM2.5), lo que sesga la cuantizacion hacia esos datos y puede aumentar la degradacion fuera de ese dominio o idioma.
- La licencia base de LFM2.5-350M es "other" segun los metadatos de Hugging Face; debe revisarse su model card antes de usar o redistribuir.
- El repositorio no estipula licencia separada para los artefactos: "use and redistribution are to be determined by your own review" y se entrega "as is".
- El CI esta roto para reconstrucciones: el workflow fija `release-v1.3.1`, pero `main` de `airockchip/rknn-llm` ya publica 2.0.0 y la URL del wheel 1.3.1 devuelve 404.
- Advertencia de idioma: los tags solo declaran ingles y aleman; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinacion: inherente a modelos de 350M y 1,5B cuantizados a 8 bits, especialmente sin evaluacion de calidad publicada.
- No hay datos de rendimiento (latencia, throughput, benchmarks) que permitan estimar el coste de inferencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Qapdex/idun-one-rkllm-models
- Toolkit RKLLM-Rockchip: `airockchip/rknn-llm` (repositorio referenciado en la model card, version `release-v1.3.1`; en `main` ya esta 2.0.0)
- Repositorio del proyecto: `idun-sdk`, rutas `docs/idun-one/bench/` y `docs/idun-one/CALIBRATION_DATASET.md` (referenciados en la model card)
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base LFM2.5-350M: https://huggingface.co/LiquidAI/LFM2.5-350M
