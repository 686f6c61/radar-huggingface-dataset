# Xylolabs/LFM2.5-2.6B-DEEPX

## Resumen

LFM2.5-2.6B-DEEPX es un empaquetado cuantizado en 8 bits del modelo base LiquidAI/LFM2.5-2.6B, publicado por Xylolabs para su ejecución en el acelerador NPU DEEPX DX-M1 mediante el formato DXNN v9 y el runtime dx-open-runtime. No es un modelo nuevo ni un reentrenamiento: se trata de una conversión del checkpoint upstream (commit `7141b56cd465`) a un paquete optimizado para inferencia en hardware de borde, con pesos en INT8 y grafos precompilados para el NPU.

El interés de esta versión reside en trasladar un modelo de 2,6B parámetros a un accelerator de borde con un consumo de memoria medido de 2,77 GiB y una latencia de primer token de 584,7 ms en configuraciones de 128 tokens de prompt a contexto 512. Con 13,23 tokens/s de decodificación y una fidelidad reportada del 95,69% top-1 frente al modelo original en WikiText-2, es una alternativa para despliegues on-device donde no es viable una GPU.

El paquete se distribuye bajo licencia lfm1.0 heredada del modelo base y requiere hardware DEEPX DX-M1 con el runtime propietario de Xylolabs, por lo que su portabilidad fuera de ese ecosistema es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-2.6B; arquitectura detallada no especificada en la información disponible) |
| Parámetros totales | 2,6B (según denominación del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card (los benchmarks se reportan a contexto 512) |
| Tipos de cuantización | INT8 (paquete DXNN v9) |
| Idiomas soportados | no disponibles |
| Licencia | lfm1.0 (licencia "other" con license_name lfm1.0) |
| Formato de pesos | DXNN v9 pack (`pack/` y `graphs/`), no son safetensors ni GGUF |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la información disponible. La model card indica únicamente que se trata de un cuantizado 8-bit del modelo LiquidAI/LFM2.5-2.6B y remite a la ficha del modelo base para la arquitectura original. El paquete incluye grafos DXNN precompilados junto a un tokenizer en JSON y un manifiesto (`MANIFEST.json`) con el inventario de ficheros.

En esta versión, el trabajo técnico realizado por Xylolabs es de conversión y empaquetado para NPU: cuantización INT8, compilación de grafos DXNN v9 (con grafos de prompt de 64 filas en la revisión del 27 de diciembre de 2026) y ajuste del runtime `dx-open-runtime` v0.7.4, que redujo el tiempo hasta el primer token de 831,0 ms a 584,7 ms. No hay información sobre datos de entrenamiento, uso de RLHF/DPO ni innovaciones de atención en esta variante.

## Capacidades

- Generación de texto y modo de razonamiento: el ejemplo de inicio rápido del autor muestra la generación de razonamiento con etiquetas think antes de la respuesta.
- Instrucciones conversacionales: la tarjeta indica que para chat debe aplicarse la plantilla de chat del modelo antes de encodear.
- Inferencia en NPU de borde (DEEPX DX-M1) con cuantización INT8.
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales on-device: el modelo cabe en 2,77 GiB de memoria de NPU y responde con 584,7 ms hasta el primer token, adecuado para dispositivos de borde con baja latencia percibida en consultas cortas.
- Preguntas y respuestas de dominio acotado: con contexto reducido (512 tokens en los benchmarks) puede gestionar consultas puntuales en dispositivos embebidos.
- Procesamiento de texto local sin conexión: al ejecutarse en un accelerator local con runtime propio, resulta apto para entornos donde no se puede enviar datos a la nube.
- Generación de texto auxiliar en dispositivos industriales o embebidos DEEPX: el paquete está específicamente compilado para DX-M1, lo que facilita integraciones en ese hardware.
- Evaluación y benchmarking en laboratorio de NPUs: los valores de KL/top-1 reportados (0,00902/95,69% en WikiText-2 y 0,00677/96,10% en chat) permiten usarlo como referencia reproducible de fidelidad de cuantización.
- Despliegue con agentes de código: la tarjeta ofrece un prompt listo para que un agente automatice la instalación del runtime y la descarga del paquete.
- No se recomienda para tareas que requieran contexto largo, dado que los benchmarks reportados se circunscriben a 512 tokens y no hay datos de ventana máxima.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---:|
| Primer token (DX-M1, contexto 512, 128 tokens de prompt) | 584,7 ms |
| Decodificación | 13,23 tok/s (75,57 ms/token) |
| Memoria de NPU | 2,77 GiB |
| WikiText-2 KL / top-1 | 0,00902 / 95,69% |
| Chat KL / top-1 | 0,00677 / 96,10% |
| Respuestas correctas | 22/33 |

Condiciones declaradas: DX-M1 a contexto 512, 128 tokens de prompt y 128 de salida greedy, con `dx-open-runtime` v0.7.4 (28 de diciembre de 2026). La tarjeta menciona además que la versión DEEPX v0.4.3 alpha reporta 380 ms hasta el primer token en su PC. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria de NPU: 2,77 GiB con cuantización INT8.
- Hardware objetivo: DEEPX DX-M1 (NPU); requiere el paquete `dxm1-open` según la tarjeta.
- Requisitos del host: Ubuntu 26.04 x86-64 con AVX2/FMA, curl y uv 0.14.0 para el flujo de instalación mostrado.
- No cabe en GPU consumer: el paquete no se distribuye en formatos GGUF o safetensors y depende del runtime `dx-open-runtime`.
- Opciones de despliegue: `dx_open_llm --pack model/pack --graphs model/graphs` con banderas como `--prefill`, `--ctx 512`, `--max-new 384`, `--fast`, `--spin-us 250`, `--fast-math` y `--threads 6`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput medidos: 584,7 ms hasta el primer token y 13,23 tok/s de decodificación en DX-M1 a contexto 512; no hay datos de tráfico concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-2.6B-DEEPX | 2,6B | no disponible | lfm1.0 | HF, hardware DEEPX DX-M1 | DXNN v9 INT8 |
| LiquidAI/LFM2.5-2.6B | 2,6B | no disponible | lfm1.0 | HF | no disponible en la información |
| Alternativas de 2-3B cuantizadas para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el paquete requiere DEEPX DX-M1 y `dx-open-runtime`; no es portable a GPUs o CPUs convencionales sin reconversión.
- No es un proyecto oficial de DEEPX: la tarjeta declara que es un proyecto comunitario independiente no afiliado ni patrocinado por DEEPX Co., Ltd.
- Fidelidad aproximada, no idéntica: la cuantización INT8 reduce la calidad respecto al modelo base, con un top-1 del 95,69% en WikiText-2 y del 96,10% en chat.
- Tamaño de contexto sin datos: no se especifica la ventana máxima; los benchmarks se realizan a 512 tokens, por lo que el uso con contextos largos no está validado.
- Idiomas no especificados: la model card no documenta los idiomas soportados.
- Riesgo de alucinación: se trata de un modelo de generación de texto de 2,6B parámetros cuya evaluación publicada se limita a 33 respuestas correctas; no hay evaluaciones de alucinación.
- Licencia lfm1.0: es la licencia heredada del modelo base, con términos "other"; hay que revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- Versión en evolución: la tarjeta registra cambios recientes (grafos de prompt de 64 filas el 27 de diciembre y mejora de latencia el 28 de diciembre), lo que indica que el empaquetado puede cambiar sin aviso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación del runtime (v0.7.4): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Repositorio tensix-bfp-gptq (assets de la organización): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros adjuntos en el repo: BENCHMARKS.md, MANIFEST.json, LICENSE, NOTICE (referenciados en la model card)
