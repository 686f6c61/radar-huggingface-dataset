# softandsweet/black-forest-labs-flux-2-klein-4b-rngd-fxbex

## Resumen

FLUX.2 Klein 4B es un modelo de generacion de imagenes texto-a-imagen desarrollado por Black Forest Labs, empaquetado y validado por el usuario `softandsweet` para su ejecucion sobre aceleradores NPU Furiosa RNGD. El repositorio no contiene los pesos originales en formato estandar, sino un paquete de ejecucion propietario del runtime FXBX (`FLUX.2-klein-4B.fxbx`) optimizado para el hardware de Furiosa, con pesos en BF16 y un pipeline de difusion de 4 pasos.

La relevancia de esta ficha no reside en el modelo base (un difusor de 4.000 millones de parametros para generar imagenes de 512x512), sino en el trabajo de portabilidad: demuestra la ejecucion de un modelo de difusion de ultima generacion sobre silicio NPU no convencional, con soporte de prompts largos de hasta 2.048 tokens y un template de chat. El paquete incluye mediciones de latencia y verificacion de fidelidad frente a Diffusers.

La informacion disponible es escasa y muy centrada en el runtime: no se detallan la composicion del dataset de entrenamiento, los benchmarks de calidad de imagen ni los idiomas soportados. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar la licencia del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion texto-a-imagen (modelo base FLUX.2 Klein), empaquetado FXBX para NPU Furiosa RNGD |
| Parametros totales | 4B (segun denominacion del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens de prompt (incluye template de chat); solicitudes de 2.049 tokens se rechazan |
| Tipos de cuantizacion | BF16 (unico formato empaquetado); 4 pasos de difusion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FXBX propietario (`.fxbx`); no se distribuyen safetensors ni GGUF en este repo |
| Resolucion de salida | 512x512 |
| Pasos de inferencia | 4 |
| Hardware validado | Furiosa RNGD (fusion 8), Furiosa SDK/TCC 2026.4.0 y 2026.4.1 |
| Tamano del repo | 96,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es FLUX.2 Klein 4B, un difusor texto-a-imagen de la familia FLUX de Black Forest Labs. El paquete de este repositorio no entrena ni modifica el modelo, sino que lo compila y empaqueta para el runtime FXBX sobre NPU Furiosa RNGD. La inferencia se realiza en BF16 con un scheduler de 4 pasos de denoising, lo que reduce el coste computacional frente a pipelines de 20-50 pasos tipicos en difusion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de entrenamiento del modelo base en la informacion proporcionada. La model card se centra exclusivamente en la validacion del runtime: se documenta compatibilidad con Python 3.10.12 y 3.11.18, Furiosa TCC 2026.4.0 y 2026.4.1, y PyTorch 2.10.0+cpu, con cero llamadas al compilador durante la ejecucion y cero fallbacks a CPU del SDK.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 a partir de prompts en lenguaje natural.
- Soporte de prompts largos de hasta 2.048 tokens, incluyendo template de chat.
- Gestion de multiples solicitudes secuenciales en el mismo worker NPU.
- Rechazo controlado de solicitudes que exceden el limite de contexto (2.049 tokens) antes de la ejecucion.
- Ejecucion sobre acelerador NPU Furiosa RNGD mediante el runtime FXBX.
- Modo servidor (`fxbx serve`) y modo one-shot (`fxbx run`) para integracion en pipelines.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de imagenes en produccion sobre infraestructura NPU: el paquete permite desplegar FLUX.2 Klein 4B en aceleradores Furiosa RNGD sin reescribir el pipeline, usando `fxbx serve` para exponer un endpoint HTTP en el puerto 8000.
- Prototipado rapido de prompts largos: gracias al soporte de 2.048 tokens, se pueden usar descripciones detalladas con multiples sujetos, estilos y restricciones compositivas en un solo prompt.
- Generacion de assets para aplicaciones web o moviles: la salida fija de 512x512 y el pipeline de 4 pasos encajan en flujos de generacion de miniaturas, avatares o ilustraciones de baja latencia.
- Evaluacion de hardware alternativo: util para equipos que comparan el rendimiento de NPUs Furiosa frente a GPUs en cargas de difusion, con metricas de latencia documentadas (74,4 s para prompts cortos y 24,3 s para 2.048 tokens en un worker web de RNGD 5).
- Integracion en CI/CD de modelos: el paquete incluye verificacion de fidelidad frente a Diffusers (PSNR RGB de 26,03 dB), lo que permite usar el runtime como referencia en tests de regresion de pipelines de difusion.
- Servicio batch de generacion de imagenes: el modo `fxbx run` permite processar lotes desde scripts, guardando PNGs en el directorio de trabajo sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de latencia y fidelidad del runtime, no de calidad de imagen frente a otros modelos.

| Metrica | Valor | Contexto |
|---|---|---|
| Latencia, prompt corto | 74,4 s | Worker web RNGD 5, sin contar carga inicial del modelo |
| Latencia, prompt de 2.048 tokens | 24,3 s | Worker web RNGD 5, sin contar carga inicial del modelo |
| PSNR RGB vs. Diffusers | 26,03 dB | Misma longitud de prompt en ambos pipelines |
| Tareas NPU (text / denoise / decode) | 2.022 / 1.264 / 2.656 | Conteo de tareas oficiales del runtime |
| Llamadas al compilador | 0 | Durante la ejecucion |
| Fallbacks a CPU del SDK | 0 | Durante la ejecucion |
| Compatibilidad Python | 3.10.12, 3.11.18 | Tres combinaciones probadas, todas con PNG generado |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Furiosa RNGD (fusion 8). No se documenta soporte para GPU convencionales en este paquete.
- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en memoria de la NPU. No se especifica la huella de memoria del paquete FXBX.
- GPU recomendadas: no disponible para este paquete; el modelo base FLUX.2 Klein 4B probablemente puede ejecutarse en GPUs consumer, pero no se detalla en la informacion proporcionada.
- Despliegue: runtime FXBX (`fxbx run` y `fxbx serve`), Furiosa Torch 2026.4.0, PyTorch 2.10.0+cpu, Python 3.10 o 3.11.
- Latencia observada: 74,4 s (prompt corto) y 24,3 s (2.048 tokens) en un worker web de RNGD 5, excluyendo la carga inicial del modelo.
- Throughput: no disponible mas alla de las mediciones individuales citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de prompt | Resolucion | Licencia | Hardware |
|---|---|---|---|---|---|
| FLUX.2 Klein 4B (este paquete, FXBX) | 4B | 2.048 tokens | 512x512 | Apache 2.0 | NPU Furiosa RNGD |
| FLUX.2 Klein 4B (original, Diffusers) | 4B | no disponible | no disponible | ver modelo base | GPU |
| Otros difusores texto-a-imagen de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, ya que la informacion proporcionada no incluye datos de otros difusores comparables ni sus especificaciones.

## Limitaciones y advertencias

- La informacion disponible es muy escasa: no se documentan sesgos, composicion del dataset ni evaluaciones de calidad de imagen.
- Riesgo de alucinacion visual y de fidelidad al prompt inherente a los modelos de difusion; no se aportan metricas de adherencia al texto.
- El limite de contexto es estricto: solicitudes de 2.049 tokens se rechazan antes de ejecutarse, lo que requiere validacion previa en produccion.
- Solo se distribuye el paquete FXBX; no hay pesos en safetensors ni GGUF en este repositorio, lo que limita la portabilidad a otros runtimes.
- El paquete esta validado unicamente para Furiosa RNGD con versiones concretas de SDK y Python; otras combinaciones de driver o firmware requieren validacion separada.
- Las latencias publicadas son observaciones individuales, no medias estadisticas, y excluyen la carga inicial del modelo.
- Aunque la licencia declarada es Apache 2.0, conviene verificar la licencia del modelo base FLUX.2 Klein 4B antes de uso comercial.
- No se especifican los idiomas soportados en los prompts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/softandsweet/black-forest-labs-flux-2-klein-4b-rngd-fxbex
- Modelo base original: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Instalacion y opciones (release 2026.4.0-klein4b-fxbx1): https://huggingface.co/softandsweet/black-forest-labs-flux-2-klein-4b-rngd-fxbex/resolve/9f5377b386f2125ac087b1a858a4ab859e79abb9d2a3a2a500e6221eac1f8724/USAGE.md
- Instalacion y descarga (release 2026.4.0-klein4b-fxbx1-ctx2048): https://huggingface.co/softandsweet/black-forest-labs-flux-2-klein-4b-rngd-fxbex/resolve/f56496ff2f7e62f0746010584a3b326a0290e19d/releases/2026.4.0-klein4b-fxbx1-ctx2048/e07d750065f2ec16e8a83db36fe9e6564e1b948100966b8ee2a3e12c288a552f/USAGE.md
