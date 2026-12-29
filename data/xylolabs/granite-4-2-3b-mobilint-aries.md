# Xylolabs/granite-4.2-3b-Mobilint-ARIES

## Resumen

Xylolabs/granite-4.2-3b-Mobilint-ARIES es un empaquetado cuantizado del modelo ibm-granite/granite-4.2-3b de IBM, preparado en formato `.mxqpack` para su ejecución sobre la NPU Mobilint ARIES (MLA100). Lo desarrolla Xylolabs Inc. como proyecto comunitario independiente, no afiliado ni respaldado por Mobilint, Inc. El paquete emplea pesos de 8 bits y activaciones de 16 bits, y se ejecuta mediante el runtime `mblt-open-runtime` (`aries-rt`) junto con el driver `aries-open-driver`.

Se trata de un modelo de generación de texto de 3 mil millones de parámetros derivado de Granite 4.2, con soporte para doce idiomas y una ventana de contexto que la model card no detalla de forma explícita. Su relevancia reside en que traslada un modelo base de código abierto a un acelerador dedicado de bajo consumo: en la propia ficha se reportan 14,51 tokens por segundo en decodificación y 22,2 W de potencia durante dicha fase, con una divergencia KL de 0,0054 frente al original en FP32 sobre WikiText-2.

El paquete ocupa 3,98 GB en disco y requiere 3,21 GiB de DRAM en la NPU. La licencia es Apache 2.0, heredada del modelo base, y las descargas registradas en el momento de la consulta son cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de ibm-granite/granite-4.2-3b (arquitectura concreta no detallada en la model card) |
| Parametros totales | 3 mil millones (segun el modelo base granite-4.2-3b) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos W8, activaciones A16 (w8a16o16) en formato `.mxqpack` |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario de Xylolabs/Mobilint; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un empaquetado cuantizado del checkpoint `ibm-granite/granite-4.2-3b` (revision `4e9c275e23`), con pesos de 8 bits y activaciones de 16 bits. La model card de este repositorio no describe la arquitectura interna del modelo base, su número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información debería consultarse en la ficha del modelo original de IBM.

La innovación propia de este paquete es el formato `.mxqpack` y la compilación para la NPU ARIES (MLA100), junto con la integración en el runtime `mblt-open-runtime` (`aries-rt` v0.7.1 o superior) y el driver `aries-open-driver` v0.2.0 o superior. La model card indica que el modelo razona antes de responder y que la opción `--thought-stub true` permite forzar respuestas directas; esto implica un modo de razonamiento con etiquetas think gestionado por el runtime.

## Capacidades

- Generación de texto en doce idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Modo de razonamiento previo a la respuesta, gestionado por el flag `--thought-stub` del runtime.
- Interfaz de chat mediante `aries-rt pack-llm ... --chat`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada (la tarea declarada es text-generation).

## Casos de uso

- Inferencia de texto en dispositivos con NPU ARIES (MLA100): el paquete está pensado para ejecutarse sobre ese acelerador con el runtime `aries-rt`, consumiendo 3,21 GiB de DRAM y 22,2 W en decodificación, lo que lo hace adecuado para despliegues con restricciones térmicas o de alimentación.
- Asistentes conversacionales multilingües: los doce idiomas declarados permiten atender usuarios en inglés, español, alemán, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino con un único modelo de 3 mil millones de parámetros.
- Generación de texto con razonamiento en entornos de borde: el modo de razonamiento previo a la respuesta es útil cuando se prioriza la calidad de la contestación sobre la latencia; con `--thought-stub true` se puede desactivar para cargas sensibles a la latencia.
- Validación de pipelines de cuantización: el paquete incluye métricas de divergencia KL (0,0054 en WikiText-2 y 0,0039 en chat) frente al modelo FP32, por lo que sirve como referencia para comparar esquemas de cuantización W8A16 sobre una NPU concreta.
- Prototipado y evaluación de bajo coste: con 3,98 GB de tamaño de archivo y disponibilidad bajo licencia Apache 2.0, se puede desplegar en un dock USB4 (según las condiciones medidas en la ficha) para pruebas de modelos de 3B en hardware compacto.
- Integración en flujos automatizados vía agentes de programación: la model card propone un prompt para delegar la ejecución a un agente que instale el runtime y descargue el paquete, lo que facilita tareas de verificación repetibles en CI o entornos de desarrollo.

## Benchmarks y rendimiento

Los datos disponibles son las métricas de fidelidad y velocidad publicadas en la model card, medidas sobre la NPU ARIES (MLA100) con la tarjeta en un dock USB4, decodificación de 512 tokens tras un prompt de 128 tokens:

| Metrica | Valor (WikiText-2) | Valor (chat) |
|---|---|---|
| KL frente a FP32 (256 tokens, menor es mejor) | 0,0054 | 0,0039 |
| Top-1 | 96,5% | 98,0% |

| Metrica de ejecucion | Valor |
|---|---|
| Decodificación | 14,51 tok/s |
| Tiempo hasta el primer token | 567 ms |
| Potencia durante decodificación | 22,2 W |
| Tamano del archivo `.mxqpack` | 3,98 GB |
| DRAM de la NPU | 3,21 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- NPU: Mobilint ARIES (MLA100). El paquete requiere `aries-open-driver` v0.2.0 o superior y `aries-rt` de `mblt-open-runtime` v0.7.1 o superior.
- Memoria: 3,21 GiB de DRAM en la NPU; archivo de 3,98 GB en disco.
- Sistema operativo: Linux x86-64, según el script de instalación de la model card.
- GPU convencionales (A100, H100, RTX 4090): no aplica; el formato `.mxqpack` está compilado para la NPU ARIES y no se ofrece conversión a GGUF, safetensors ni otras rutas en la información disponible.
- Opciones de despliegue: `mblt-open-runtime` (`aries-rt`) con el subcomando `pack-llm`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 567 ms hasta el primer token y 14,51 tok/s en decodificación, con la tarjeta en un dock USB4 y 22,2 W de consumo en esa fase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-3b-Mobilint-ARIES | 3B | no disponible | W8/A16 en `.mxqpack` | Apache 2.0 | NPU Mobilint ARIES (MLA100) |
| ibm-granite/granite-4.2-3b | 3B | no disponible | Pesos originales (formato no disponible) | Apache 2.0 (heredada) | GPU/CPU genéricas |
| Alternativas de otros proveedores de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con el modelo base es directa: este paquete es una versión cuantizada del mismo, con una divergencia KL de 0,0054 en WikiText-2 y 0,0039 en chat frente al original en FP32, pero restringida al hardware ARIES. No se dispone en la información proporcionada de alternativas comparables empaquetadas para NPU.

## Limitaciones y advertencias

- Restricción de hardware: el formato `.mxqpack` solo se ejecuta en NPU Mobilint ARIES (MLA100) con `mblt-open-runtime` v0.7.1 o superior y `aries-open-driver` v0.2.0 o superior; no hay rutas de ejecución alternativas documentadas.
- Requiere Linux x86-64; no se documenta compatibilidad con otros sistemas operativos.
- Fidelidad limitada: las métricas de divergencia KL (0,0054 y 0,0039) y Top-1 (96,5% y 98,0%) indican degradación frente al modelo FP32; en tareas sensibles a la precisión conviene validar con datos propios.
- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o de idioma del modelo base; se recomienda consultar la ficha de `ibm-granite/granite-4.2-3b`.
- Contexto máximo no especificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es comunitario e independiente de Mobilint; las marcas Mobilint y ARIES pertenecen a Mobilint, Inc. y su uso queda sujeto a las políticas de marcas del titular.
- El número de descargas registrado en el momento de la consulta es cero, por lo que la validación de la comunidad es mínima.
- Las cifras de rendimiento (14,51 tok/s, 567 ms de primer token, 22,2 W) se midieron con la tarjeta en un dock USB4 y solo cubren la fase de decodificación; no deben extrapolarse a otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-3b-Mobilint-ARIES
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b/tree/4e9c275e232f10211ec88644d106a1f6a1b60e06
- Repositorio del driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio del runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio tensix-bfp-gptq (mencionado en los recursos de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalación del runtime v0.7.1: https://raw.githubusercontent.com/XylolabsInc/mblt-open-runtime/v0.7.1/scripts/install.sh
