# Xylolabs/pi05-base-Tenstorrent-Tensix

## Resumen

Este repositorio no contiene un modelo completo, sino un subconjunto de pesos del primer bloque de visión SigLIP del modelo `lerobot/pi05_base` (pi0.5), preparados por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). pi0.5 es un modelo de vision-language-action (VLA) orientado a robótica, desarrollado originalmente por Physical Intelligence y publicado en LeRobot, que combina un backbone visual PaliGemma/SigLIP con un modelo de lenguaje y un cabezal de acciones para control robótico de extremo a extremo.

La relevancia de esta publicación es de infraestructura más que de modelado: demuestra el flujo de conversión de componentes de pi0.5 a FP32 y su carga por streaming sobre NPUs de Tenstorrent, un ecosistema alternativo a GPU que interesa a quienes despliegan robótica en hardware de bajo consumo energético. El repositorio ocupa 0,1 GB y solo incluye el bloque 0 de SigLIP; los bloques de visión posteriores, el modelo de lenguaje y el modelo de acciones no están incluidos.

Por tanto, esta ficha describe el componente publicado y su modelo base, no un modelo autónomo listo para inferencia. Cualquier evaluación de capacidades debe remitirse a `lerobot/pi05_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque de visión SigLIP (transformer) perteneciente a pi0.5 (VLA: SigLIP + modelo de lenguaje + cabezal de acciones) |
| Parametros totales | No disponible para el repositorio completo; el bloque publicado ocupa 0,06 GB en FP32 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Solo FP32 en este repositorio (el modelo base admite otras, no detalladas aqui) |
| Idiomas soportados | en (ingles) |
| Licencia | Gemma Terms of Use y Prohibited Use Policy (heredada de PaliGemma), con terminos Apache 2.0 del backbone conservados por separado |
| Formato de pesos | safetensors (FP32), cargados mediante script de streaming `load_components.py` |

Detalles arquitectónicos del bloque publicado: anchura oculta 1152, 16 cabezas de atención, anchura MLP 4304, activación GELU con aproximación tanh, epsilon de LayerNorm 1e-6 y QKV fusionado en orden Q, K, V.

## Arquitectura y entrenamiento

El componente es el primer bloque del codificador visual SigLIP integrado en pi0.5, que a su vez deriva de PaliGemma. SigLIP emplea atención bidireccional sobre parches de imagen con una función de pérdida sigmoidea en lugar de softmax contrastivo; aquí solo se publican los pesos de ese bloque en FP32, sin cuantización, para facilitar la depuración numérica sobre Tensix.

No se proporcionan datos sobre el entrenamiento del modelo base en esta información: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. La model card remite a la publicación original de pi0.5 (arXiv:2504.16054) para esos detalles. La innovación técnica de este repositorio es el empaquetado de pesos por componentes y la carga por streaming hacia NPUs Wormhole y Blackhole, no un cambio en el entrenamiento.

## Capacidades

- El repositorio, por sí solo, no ofrece capacidades de inferencia: solo expone pesos de un bloque de visión.
- El modelo base pi0.5 soporta control robótico vision-language-action: percepción visual, instrucciones en lenguaje natural y generación de acciones motoras.
- Procesamiento de imágenes mediante SigLIP/PaliGemma (visión).
- Comprensión de instrucciones en inglés.
- Tool calling, agentes multi-paso, matemáticas o modo de razonamiento extendido: no disponible en la informacion proporcionada para este componente.
- Capacidades multilingües: no, el modelo declara únicamente inglés.

## Casos de uso

- Puesta a punto de pipelines de inferencia en Tenstorrent: usar el bloque publicado para validar la carga por streaming, el orden QKV y la precisión FP32 antes de portar el resto de pi0.5 a Wormhole o Blackhole.
- Verificación numérica de conversiones: comparar las activaciones del bloque SigLIP en Tensix contra la referencia en PyTorch para detectar divergencias de LayerNorm o GELU.
- Desarrollo de kernels personalizados: el bloque aislado sirve como banco de pruebas para kernels de atención y MLP en Tensix sin necesidad de cargar el modelo VLA completo.
- Investigación en robótica de bajo consumo: experimentar con la ruta de despliegue de pi0.5 en NPUs orientadas a eficiencia energética en lugar de GPU.
- Integración en LeRobot: incorporar los pesos como componente dentro de un pipeline mayor de `lerobot/pi05_base` una vez completada la conversión del resto de bloques.
- Docencia y reproducción: estudiar la estructura interna de un bloque SigLIP real con dimensiones concretas (1152, 16 cabezas, 4304) sin descargar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el bloque en FP32 ocupa 0,06 GB; el modelo base completo requiere recursos muy superiores, no especificados aquí.
- GPU: no aplica para este repositorio; está orientado a NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- GPU de consumo: el bloque aislado cabe en cualquier GPU con más de 1 GB, pero su utilidad sin el resto del modelo es limitada.
- Despliegue: PyTorch con safetensors y el cargador `load_components.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/pi05-base-Tenstorrent-Tensix | Componente de visión (bloque SigLIP) | 0,06 GB FP32 (bloque) | No disponible | Gemma Terms | Hugging Face |
| lerobot/pi05_base | VLA completo | No disponible | No disponible | No disponible | Hugging Face |
| google/paligemma-3b-pt-224 | VLM (backbone de pi0.5) | ~3B | No disponible | Gemma Terms | Hugging Face |

La comparación directa no es posible: este repositorio es un fragmento, no un modelo competidor.

## Limitaciones y advertencias

- No es un modelo funcional: faltan los bloques de visión restantes, el modelo de lenguaje y el modelo de acciones.
- Solo dispone de pesos en FP32; no hay versiones cuantizadas en este repositorio.
- Idioma limitado al inglés.
- Licencia Gemma con restricciones de uso de la Sección 3.2 vinculantes; revisar GEMMA_TERMS.txt y GEMMA_PROHIBITED_USE_POLICY.txt antes de cualquier uso o redistribución.
- Riesgo de alucinación y sesgos: no evaluables en este componente; deben consultarse en el modelo base.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes); no hay evidencia de uso en producción.
- El repositorio fue renombrado el 2026-11-27; enlaces antiguos pueden fallar.

## Enlaces

- Repositorio: https://huggingface.co/Xylolabs/pi05-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper pi0.5: https://huggingface.co/papers/2504.16054
- PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Repositorio de código Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
