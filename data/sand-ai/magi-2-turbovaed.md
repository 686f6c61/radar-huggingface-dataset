# sand-ai/MAGI-2-TurboVAED

## Resumen

MAGI-2 TurboVAED es el decodificador de vídeo que el modelo de generación MAGI-2 emplea por defecto para convertir latentes del VAE de Wan2.2 en vídeo RGB. Lo desarrolla sand-ai y se publica en el Hub con fecha del 25 de diciembre de 2026, con una licencia comunitaria propia (`magi-model-community-license`). El peso es de 107,1 millones de parámetros almacenados en fp32 (0,4 GB en el repositorio), y se ejecuta en bf16 durante la inferencia.

El modelo no es un generador autónomo: es un componente de decodificación que sustituye al decodificador propio del VAE de Wan2.2-TI2V-5B, reduciendo el tiempo de decodificación. Recibe latentes de 48 canales con compresión espacial 16x y temporal 4x y devuelve vídeo RGB normalizado en [-1, 1] a 16 veces la resolución espacial del latente; la decodificación se realiza en ventanas temporales solapadas. La codificación (primer fotograma y referencias) sigue recayendo en el VAE de Wan2.2.

Su relevancia es práctica: los pipelines de vídeo difunden en espacio latente y el decodificador suele ser un cuello de botella de latencia. Un decodificador destilado específicamente para los latentes de Wan2.2 permite mantener la fidelidad del formato de latente y acelerar la salida a RGB sin reentrenar el codificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador Turbo-VAED, destilado para el VAE de Wan2.2 (red convolucional de decodificación de vídeo) |
| Parametros totales | 107.122.892 (~107M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana temporal de latentes en ventanas solapadas (tamaño no disponible) |
| Tipos de cuantizacion | No disponible (pesos en fp32; ejecución prevista en bf16) |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | MAGI Model Community License Agreement v1.0 (uso no comercial gratuito; uso comercial con licencia escrita aparte) |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

Se trata de un decodificador Turbo-VAED adaptado al VAE de Wan2.2-TI2V-5B. La arquitectura base proviene del proyecto Turbo-VAED de hustvl y el código está adaptado también a partir de diffusers, ambos bajo Apache 2.0; los pesos, en cambio, se publican bajo la licencia comunitaria de MAGI. El modelo toma latentes con 48 canales, compresión espacial 16x y compresión temporal 4x, y los decodifica a RGB en [-1, 1] con factor de upsampling espacial 16x. Para vídeos largos, la decodificación se aplica por ventanas temporales de fotogramas latentes con solapamiento, lo que evita procesar toda la secuencia de golpe.

La model card indica que el decodificador ha sido "distilled for the Wan2.2 VAE", es decir, que se ha destilado sobre el espacio latente de ese VAE para sustituir a su decodificador nativo con una versión más rápida. No se han publicado detalles del procedimiento de destilación, del volumen de datos de entrenamiento, de la composición del dataset ni de si hubo fases de refinamiento posteriores. Tampoco se documentan innovaciones como decodificación especulativa u mecanismos de atención en este componente.

## Capacidades

- Decodificación de latentes del VAE de Wan2.2 (48 canales, 16x espacial, 4x temporal) a vídeo RGB en el rango [-1, 1].
- Upsampling espacial de 16x respecto a la altura y anchura del latente.
- Procesado temporal por ventanas solapadas de fotogramas latentes.
- Ejecución en GPU en precisión bf16; el código de referencia permite cargarlo en CUDA con `torch.bfloat16`.
- Sustitución directa del decodificador del VAE de Wan2.2 dentro de MAGI-2 (`--video-decoder turbo` frente a `--video-decoder wan`).
- No realiza codificación: el primer fotograma y las referencias siguen codificándose con el VAE de Wan2.2.
- No tiene capacidades de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Generación de vídeo con MAGI-2: es el decodificador por defecto del pipeline; se usa para pasar de latentes a vídeo RGB con menor latencia que el decodificador del VAE de Wan2.2.
- Aceleración de pipelines existentes de Wan2.2-TI2V-5B: al recibir exactamente el mismo formato de latente (48 canales, 16x/4x), puede sustituir al decodificador nativo sin cambiar el codificador ni el modelo de difusión.
- Postprocesado de latentes guardados: si un flujo de trabajo almacena latentes intermedios para revisión o variación, TurboVAED permite regenerar el vídeo RGB más rápido que con el decodificador original.
- Prototipado de efectos y variaciones sobre latentes: al decodificar ventanas temporales solapadas, permite recomponer secuencias largas por fragmentos sin decodificar toda la película en una sola pasada.
- Integración en herramientas de análisis de latentes: útil en investigación para inspeccionar visualmente latentes de Wan2.2 y comparar reconstrucciones frente al decodificador de referencia.
- Servicios de generación de vídeo con requisitos de latencia: al reducir el coste de la etapa de decodificación, encaja en despliegues donde el cuello de botella es la conversión latente a píxeles.
- Evaluación comparativa de decodificadores: el propio MAGI-2 permite alternar entre `turbo` y `wan`, lo que facilita medir velocidad y calidad percibida en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que el decodificador es "más rápido" que el del VAE de Wan2.2, sin cifras de latencia, throughput ni métricas de calidad (PSNR, LPIPS, FVD) asociadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~107M parámetros en bf16 los pesos ocupan aproximadamente 0,21 GB, a lo que hay que sumar las activaciones de las ventanas temporales decodificadas, que dependen de la resolución y del número de fotogramas.
- GPU recomendadas: no disponible; el código de referencia usa CUDA (`get_turbo_vaed(..., "cuda", torch.bfloat16)`).
- Cabida en GPU de consumo: probable por tamaño de pesos, pero no confirmado en la documentación; depende de la memoria de activaciones a la resolución objetivo.
- Opciones de despliegue: el flujo documentado es el código de inferencia de MAGI-2 (repositorio GitHub de SandAI-org) con el directorio local `ckpt/turbo_vae`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un decodificador de vídeo.
- Latencia y throughput: no disponibles; solo se indica cualitativamente que es más rápido que el decodificador del VAE de Wan2.2.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / formato de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 TurboVAED | Decodificador de vídeo destilado | ~107M | Latentes Wan2.2 (48 canales, 16x/4x) | MAGI Model Community License v1.0 (comercial con permiso escrito) | Hugging Face, safetensors |
| Decodificador del VAE de Wan2.2 (Wan-AI/Wan2.2-TI2V-5B) | Decodificador VAE original | No disponible | Mismos latentes Wan2.2 | No disponible en la información proporcionada | Hugging Face, dentro del repositorio de Wan2.2 |
| Turbo-VAED (hustvl) | Decodificador Turbo-VAED base | No disponible | No disponible | Apache 2.0 (código) | GitHub |

La comparación directa más relevante es con el decodificador nativo del VAE de Wan2.2, ya que ambos consumen el mismo formato de latente y son intercambiables en MAGI-2; la diferencia documentada es únicamente de velocidad, sin cifras publicadas.

## Limitaciones y advertencias

- Licencia restrictiva: el uso comercial requiere una licencia escrita separada solicitada a opensource@sand.ai; el uso no comercial es gratuito.
- La redistribución debe conservar los archivos `LICENSE` y `NOTICE`.
- Es un decodificador, no un modelo generativo: no puede producir vídeo por sí solo ni codificar entradas; necesita latentes del VAE de Wan2.2.
- Dependencia de versión: está destilado específicamente para los latentes del VAE de Wan2.2-TI2V-5B; no hay garantía de compatibilidad con latentes de otros VAEs u otras versiones.
- Sin métricas publicadas de calidad: no hay datos de PSNR, LPIPS ni FVD que cuantifiquen la posible pérdida de fidelidad frente al decodificador original.
- Sin datos de sesgo ni de comportamiento en dominios concretos; al ser un decodificador, los sesgos del vídeo generado provienen del modelo de difusión y de los datos de entrenamiento de este, no de este componente.
- Riesgo de artefactos en los bordes de las ventanas temporales solapadas: la decodificación por ventanas puede introducir discontinuidades si el solapamiento no está bien ajustado; no se documenta el tamaño de ventana.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación de la comunidad es mínima.
- Documentación incompleta: no se especifican cuantizaciones, requisitos de VRAM, idiomas (no aplica) ni pipeline en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Modelo MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- VAE de Wan2.2 (Wan-AI/Wan2.2-TI2V-5B): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Código de inferencia de MAGI-2: https://github.com/SandAI-org/MAGI-2
- Turbo-VAED (arquitectura base): https://github.com/hustvl/Turbo-VAED
- diffusers: https://github.com/huggingface/diffusers
- Contacto para licencia comercial: opensource@sand.ai
