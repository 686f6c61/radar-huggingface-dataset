# Xylolabs/pi05-SigLIP-Block0-Tensix-Components

## Resumen

Este repositorio no contiene un modelo completo, sino un paquete de componentes extraidos del modelo de robotica pi0.5 (lerobot/pi05_base). En concreto, publica los pesos del primer bloque del codificador de vision SigLIP del modelo base, preparados para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). Lo desarrolla Xylolabs, un laboratorio centrado en la compilacion y cuantizacion de modelos para hardware alternativo, y se distribuye bajo los terminos de la licencia Gemma.

El interes es practico para quien quiera portar pi0.5 a aceleradores Tensix: el paquete aisla un bloque de vision concreto (anchura oculta 1152, 16 cabezas de atencion, MLP de 4304) en FP32 y safetensors, con un cargador en streaming para no tener que descargar el modelo completo. No incluye los bloques de vision posteriores ni los modulos de lenguaje y accion, por lo que no sirve para inferencia de extremo a extremo.

El modelo base pi0.5 es un modelo vision-lenguaje-accion (VLA) de LeRobot para control de robots, construido sobre un backbone PaliGemma con un cabezal de acciones. Este repositorio es, por tanto, material de ingenieria de bajo nivel, no un modelo listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque de vision SigLIP (transformer) extraido de pi0.5; backbone PaliGemma en el modelo base |
| Parametros totales | No disponible (el repositorio solo contiene el primer bloque SigLIP; 0,06 GB en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (unico formato incluido) |
| Idiomas soportados | Ingles (etiqueta de idioma del repo) |
| Licencia | Gemma Terms of Use y Prohibited Use Policy |
| Formato de pesos | safetensors (FP32), con cargador `load_components.py` en streaming |

## Arquitectura y entrenamiento

El componente corresponde al primer bloque del codificador de vision SigLIP del modelo pi0.5. Segun la model card, la integracion requiere la arquitectura original del bloque: anchura oculta 1152, 16 cabezas de atencion, anchura de MLP 4304, aproximacion tanh de GELU y epsilon de LayerNorm de 1e-6. El QKV fusionado esta ordenado como Q, luego K y luego V. Los pesos se sirven en FP32 y se cargan por streaming mediante `iter_component`, lo que permite inspeccionar o integrar el bloque sin descargar el resto del modelo.

No se proporciona informacion sobre el entrenamiento de pi0.5 en este repositorio (numero de tokens, composicion del dataset, RLHF/DPO). El modelo base pi0.5 es un VLA de LeRobot construido sobre PaliGemma, con un cabezal de acciones para control robotico; para esos detalles hay que remitirse al paper arXiv:2504.16054 y a la model card de `lerobot/pi05_base`. La innovacion de este paquete es de despliegue: empaquetado de pesos para NPU Tensix y carga por componentes.

## Capacidades

- Extraccion y carga del primer bloque de vision SigLIP en FP32 para integracion en pipelines PyTorch.
- Carga en streaming por nombre de componente (`vision_first_block`) sin descargar el modelo completo.
- Compatibilidad declarada con NPU Tenstorrent Tensix (Wormhole, Blackhole).
- No incluye los bloques de vision posteriores, el modelo de lenguaje ni el cabezal de acciones, por lo que no realiza inferencia VLA por si mismo.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues de forma autonoma.
- No incluye modo thinking ni capacidades de audio.

## Casos de uso

- Portabilidad a hardware Tensix: usar el bloque como unidad de validacion para comprobar que la implementacion de atencion y MLP en Wormhole/Blackhole reproduce los pesos originales de pi0.5 antes de portar el resto del modelo.
- Verificacion numerica de kernels: comparar la salida del bloque FP32 contra la implementacion de referencia en PyTorch para detectar errores de orden QKV, epsilon de LayerNorm o aproximacion GELU.
- Desarrollo de cargadores por componentes: reutilizar `load_components.py` como plantilla para empaquetar y servir otros bloques del modelo base de forma incremental.
- Investigacion en robotica VLA: inspeccionar los pesos del codificador visual de pi0.5 para analisis de representaciones o experimentos de destilacion.
- Benchmarking de memoria y ancho de banda: medir el coste de cargar y ejecutar un bloque SigLIP de 0,06 GB en FP32 en aceleradores Tensix.
- Integracion en pipelines de compilacion: incorporar el bloque como caso de prueba en un flujo de cuantizacion o compilacion (el repo asociado se llama tensix-bfp-gptq) sin necesidad del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el bloque ocupa 0,06 GB en FP32; el modelo base pi0.5 completo no se incluye y su huella no esta disponible en esta informacion.
- GPU recomendadas: no aplica de forma directa; el destino declarado son NPU Tenstorrent Tensix (Wormhole, Blackhole). Para inspeccion en PyTorch basta CPU o cualquier GPU con soporte safetensors.
- GPU de consumo: el bloque cabe en cualquier GPU de consumo por su tamano (0,06 GB), pero no representa el modelo completo.
- Despliegue: PyTorch con safetensors y el cargador en streaming incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/pi05-SigLIP-Block0-Tensix-Components | Bloque de vision SigLIP para Tensix | No disponible (0,06 GB FP32) | No disponible | Gemma | Hugging Face |
| lerobot/pi05_base | Modelo VLA completo pi0.5 | No disponible en esta informacion | No disponible | Gemma | Hugging Face |
| google/paligemma-3b-pt-224 | VLM base de PaliGemma | 3B (aproximado por el nombre) | No disponible | Gemma | Hugging Face |

La comparativa es limitada: el repositorio analizado es un componente, no un modelo completo, por lo que la comparacion directa con modelos enteros no es homogenea.

## Limitaciones y advertencias

- No es un modelo funcional: solo contiene el primer bloque SigLIP; faltan el resto de bloques de vision, el modelo de lenguaje y el cabezal de acciones.
- Solo formato FP32; no hay versiones cuantizadas ni GGUF.
- Idioma declarado: ingles; no se documenta soporte multilingue.
- Licencia Gemma: se incorporan las restricciones de uso de la seccion 3.2 como condiciones vinculantes para uso y distribucion; revisar GEMMA_TERMS.txt y GEMMA_PROHIBITED_USE_POLICY.txt antes de uso comercial.
- Se heredan terminos Apache 2.0 del backbone, aplicables por separado; el codigo del cargador usa CODE_LICENSE.
- Riesgo de alucinacion: no aplica al componente, pero si al modelo base pi0.5 en tareas de lenguaje.
- La integracion exige respetar exactamente la arquitectura del bloque (orden QKV, epsilon 1e-6, GELU tanh); desviaciones produciran resultados incorrectos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/pi05-SigLIP-Block0-Tensix-Components
- Modelo base pi0.5: https://huggingface.co/lerobot/pi05_base
- Paper pi0.5: https://huggingface.co/papers/2504.16054 (arXiv:2504.16054)
- PaliGemma fuente: https://huggingface.co/google/paligemma-3b-pt-224
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de codigo relacionado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia (referenciada en la model card): https://huggingface.co/Xylolabs/pi05-base-Tenstorrent-Tensix/blob/main/LICENSE
- Cargador de componentes: https://huggingface.co/Xylolabs/pi05-base-Tenstorrent-Tensix/blob/main/siglip-block0-fp32/load_components.py
