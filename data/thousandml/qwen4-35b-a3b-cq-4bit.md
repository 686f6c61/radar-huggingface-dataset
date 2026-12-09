# thousandml/Qwen4-35B-A3B-CQ-4bit

## Resumen

Qwen4-35B-A3B-CQ-4bit es una versión cuantizada a 4 bits del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por thousandml mediante su esquema propietario CQ (CQ quantization), que no requiere datos de calibración. El modelo base es un mixture of experts multimodal de 35B parámetros con 3B activos por token, más una tabla de embeddings n-gram de 20B parámetros. Esta release empaqueta el modelo en aproximadamente 61 GB (57 GiB) y está pensada para servir y ajustar el modelo en una única GPU de 48 GB.

La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de gran tamaño con un consumo de VRAM en GPU de unos 22 GB, manteniendo en RAM de sistema la tabla n-gram (unos 38 GiB en BF16). Está orientada a desarrolladores que quieran probar o ajustar Qwen4 sin disponer de un clúster multi-GPU, aunque con limitaciones claras de rendimiento y de soporte de infraestructura (vLLM aún no soporta Qwen4 en release).

La cuantización aplica CQ 4-bit a las capas lineales y a los expertos enrutados, mientras que normas, routers, embeddings principales, capa de salida y encoder de visión permanecen en 16-bit. Cualquier matriz cuyo error tras cuantizar supere los -22 dB (NMSE) se mantiene automáticamente en 16-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts multimodal (qwen4_moe) con tabla de embeddings n-gram |
| Parametros totales | 21.645.255.315 (safetensors); el autor declara 35B en el modelo base más 20B de tabla n-gram |
| Parametros activos | 3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit (lineales y expertos enrutados); resto en 16-bit (BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos); componentes CQ/GCMP bajo licencia de Training Factory |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture of experts multimodal: combina un transformer con expertos enrutados (3B activos de 35B totales) y un encoder de visión, e incorpora además una tabla de embeddings n-gram de 20B parámetros que se consulta en CPU y reside en RAM de sistema. Esta release no entrena el modelo desde cero: aplica cuantización CQ 4-bit sobre las capas lineales y los expertos enrutados, dejando en 16-bit las normas, routers, embeddings principales, capa de salida y encoder de visión. El proceso incluye una verificación por matriz: si el error normalizado (NMSE) supera -22 dB, esa matriz se conserva en 16-bit y se carga automáticamente.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card menciona que Qwen4 "piensa antes de responder" (modo de razonamiento con etiquetas think), y que el tokenizer es código personalizado que requiere `tiktoken` y `--trust-remote-code`. La innovación técnica destacable de esta release es el esquema CQ sin calibración y la conservación deliberada de la tabla n-gram en BF16, ya que los errores en ella se propagan directamente a las salidas y pueden amplificarse con fine-tuning.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento previo a la respuesta (etiquetas think).
- Capacidades multimodales: incluye encoder de visión en 16-bit.
- Generación de código (el ejemplo de la model card pide una función Python para comprobar palíndromos).
- Fine-tuning mediante adaptadores GCMP sobre la base cuantizada a 4-bit, con la base congelada.
- Servicio mediante endpoint compatible con OpenAI a través de `serve_cq_hf.py`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Pruebas de concepto de un MoE multimodal de gran tamaño en una sola GPU de 48 GB (por ejemplo, A40), sirviendo el modelo mediante el endpoint compatible con OpenAI que ofrece `serve_cq_hf.py`, adecuado para evaluación y no para tráfico de producción.
- Fine-tuning de dominio específico con adaptadores GCMP: se entrena únicamente el adaptador sobre la base congelada en CQ 4-bit, lo que permite adaptar el modelo a datos propios (JSONL con texto plano o mensajes de chat) sin reentrenar los pesos completos.
- Generación de código asistida en entornos con VRAM limitada: el modelo puede producir funciones y fragmentos de código (el ejemplo de la model card es una función Python), con la ventaja de que el checkpoint ocupa unos 22 GB de VRAM en GPU.
- Experimentación con razonamiento explícito: al incluir el pensamiento previo a la respuesta, es útil para estudiar cadenas de razonamiento y ajustar `max_tokens` en consecuencia.
- Evaluación de la cuantización CQ: investigadores que quieran comparar la calidad del modelo base frente a la versión 4-bit con verificación por matriz a -22 dB de NMSE.
- Despliegue en Docker sin instalación manual: la imagen `thousandml/cq:4bit-hf` permite arrancar el servicio con un solo comando, útil para demos y entornos reproducibles.
- Prototipado de asistentes conversacionales multimodales: el encoder de visión en 16-bit permite procesar entradas de imagen junto con texto, aunque la model card solo documenta el servicio de chat de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 22 GB de GPU para el modelo (el resto, la tabla n-gram de unos 20B parámetros en BF16, reside en RAM de sistema).
- RAM de sistema: mínimo 64 GB para alojar la tabla n-gram (unos 38 GiB).
- GPU recomendadas: una única GPU de 48 GB (el autor probó una A40) para cuantizar, servir, ajustar y servir el adaptador. No se documenta compatibilidad con GPUs de consumo.
- ¿Cabe en GPU de consumo? No disponible; la model card no lo confirma y el requisito de 64 GB de RAM de sistema más 22 GB de VRAM lo hace inviable en configuraciones consumer típicas.
- Opciones de despliegue: `serve_cq_hf.py` de Training Factory (endpoint compatible con OpenAI, una petición a la vez), imagen Docker `thousandml/cq:4bit-hf`, y Transformers 5.26 o superior con `tiktoken` y `--trust-remote-code`. vLLM: el soporte de Qwen4 no está en release y el plugin CQ para vLLM aún no soporta Qwen4.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento, unos 15 segundos por ejemplo en una A40 (las consultas a la tabla n-gram se ejecutan en CPU).
- Multi-GPU: `--split-model` no soporta todavía la tabla n-gram residente en RAM, por lo que se recomienda una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-CQ-4bit (esta ficha) | 35B totales / 3B activos (+20B n-gram) | no disponible | apache-2.0 (pesos) | Hugging Face, 48 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (+20B n-gram) | no disponible | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El servicio mediante `serve_cq_hf.py` procesa una petición a la vez y está pensado para probar el modelo, no para tráfico de producción.
- vLLM no soporta Qwen4 en release y el plugin CQ para vLLM aún no lo cubre, lo que limita el despliegue a alto throughput.
- Requiere Transformers 5.26 o superior, mientras el instalador de Training Factory fija una versión anterior para vLLM; es necesario un entorno separado.
- El tokenizer es código personalizado y exige `tiktoken` y `--trust-remote-code`, con el riesgo de seguridad asociado a ejecutar código remoto.
- Los kernels nativos de CQ vienen compilados y requieren verificación de licencia de ThousandML (gratuita durante el early access), lo que introduce una dependencia propietaria.
- El entrenamiento es lento (unos 15 segundos por ejemplo en A40) porque las consultas a la tabla n-gram se ejecutan en CPU.
- La tabla n-gram se mantiene en BF16 a propósito, lo que eleva el tamaño del checkpoint a unos 61 GB y exige al menos 64 GB de RAM de sistema.
- `--split-model` no soporta la tabla n-gram residente en RAM, por lo que el despliegue multi-GPU queda limitado.
- El número de parámetros reportado en safetensors (21.645.255.315) difiere del declarado en la model card (35B + 20B); conviene verificar el inventario real de pesos.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0 de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Qwen4-35B-A3B-CQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
