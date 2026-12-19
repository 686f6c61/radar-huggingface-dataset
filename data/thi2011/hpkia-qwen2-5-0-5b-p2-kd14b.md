# Thi2011/HPKIA-Qwen2.5-0.5B-p2-kd14b

## Resumen

HPKIA-Qwen2.5-0.5B-p2-kd14b es un cartucho binario comprimido del modelo Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario Thi2011 dentro del proyecto HPKIA (Open Reference Engine). No es un modelo entrenado desde cero, sino una representacion cuantizada y empaquetada del modelo base de Alibaba, orientada a la inferencia de bajo consumo de memoria mediante un formato propietario `.hpkia v2.0` que elimina dependencias de pickle y permite carga por `mmap`.

El modelo conserva la arquitectura Qwen2 del original (transformer decoder-only de 0,5B parametros) y aplica un perfil de compresion denominado `p2`, que combina atencion en FP8 con cuantizacion vectorial residual asimetrica (RVQ) en las capas feed-forward, junto con una transformada de Hadamard rapida (`FWHT128`) y un runtime Triton consciente del hardware. El cartucho resultante ocupa 345,42 MB, frente a los aproximadamente 1 GB de los pesos originales en FP16.

Su relevancia es fundamentalmente practica para el ecosistema HPKIA: se trata de un cartucho de referencia compacto pensado para pruebas de humo y validacion de pipelines de compresion e inferencia, no para competicion en benchmarks de calidad. Las descargas y likes registrados son cero, y no consta documentacion adicional sobre el proceso de destilacion (`KD14B`) mas alla de la etiqueta del perfil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Perfil `p2`: atencion FP8 + RVQ asimetrico en FFN (G=4, L=2/L=3) + `FWHT128` + V12 KD |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hpkia v2.0` (cartucho binario, sin pickle, compatible con `mmap`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atencion de multiples cabezas y capas feed-forward estandar. Sobre esa base, HPKIA aplica un esquema de compresion en dos niveles: las matrices de atencion se almacenan en FP8, mientras que las proyecciones feed-forward se cuantizan con cuantizacion vectorial residual asimetrica (RVQ) con cuatro grupos (`G=4`) y dos o tres niveles residuales (`L=2/L=3`). Previamente se aplica una transformada rapida de Walsh-Hadamard de tamano 128 (`FWHT128`) para decorrelacionar las activaciones y reducir el error de cuantizacion.

El sufijo `kd14b` sugiere un proceso de destilacion de conocimiento desde un modelo de 14B, aunque la model card no detalla el profesor, el dataset ni el numero de tokens empleados. No se documenta RLHF, DPO ni datos de entrenamiento adicionales. La innovacion tecnica destacable es el formato de cartucho binario `.hpkia v2.0`, disenado para carga directa por `mmap` sin serializacion Python, junto con un runtime Triton y una variante nativa en Go/CUDA (`v3.x`) que elimina la dependencia de Python y Triton en produccion.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas de Qwen2.5-0.5B-Instruct.
- Razonamiento basico y resolucion de problemas sencillos, limitado por el tamano de 0,5B parametros.
- Generacion de codigo y matematicas a nivel introductorio, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del formato instruct de Qwen2.5.
- Capacidad de agentes y razonamiento multi-paso, limitada por el contexto efectivo y el tamano del modelo.
- Capacidades multilingues del modelo base (no confirmadas en esta ficha).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Pruebas de humo de pipelines HPKIA: el cartucho de 345,42 MB sirve para validar de extremo a extremo el flujo de descarga, carga por `mmap` e inferencia antes de desplegar cartuchos de modelos mayores.
- Benchmarking de velocidad y prefill: el comando `bench` del toolchain `v2_triton` permite medir latencia y throughput en GPUs consumer como la RTX 5060 de 8 GB citada por el autor.
- Despliegue en entornos con memoria muy restringida: al ocupar menos de 350 MB, el modelo cabe en GPUs de gama baja, iGPUs o incluso CPU para tareas de generacion de texto sencillas.
- Prototipado de asistentes conversacionales: el formato instruct y el soporte de tool calling permiten construir demos de atencion al cliente o asistentes de chat en entornos de desarrollo sin infraestructura dedicada.
- Validacion de cuantizacion: investigadores pueden comparar la calidad del perfil `p2` (FP8 + RVQ) frente a los pesos originales en FP16 para estudiar el impacto de la compresion en tareas concretas.
- Integracion en aplicaciones nativas sin Python: la variante Go/CUDA (`hpkia.exe` y `hpkia-worker-v3.exe`) permite incrustar el modelo en aplicaciones de escritorio o servicios ligeros sin dependencias de Python ni Triton.
- Educacion y experimentacion: como cartucho de referencia documentado en el repositorio HPKIA, sirve para aprender el funcionamiento de RVQ, Hadamard y runtimes Triton en un modelo manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el tamano del cartucho (345,42 MB) y menciona pruebas observadas en una RTX 5060 de 8 GB bajo Windows WDDM, sin cifras de calidad ni de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que el cartucho ocupa 345,42 MB y el runtime necesita buffers adicionales para activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor cita una RTX 5060 de 8 GB como entorno de pruebas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3050, RTX 4060, etc.) y potencialmente en iGPUs.
- Opciones de despliegue: runtime nativo Go/CUDA (`hpkia.exe` con `hpkia-worker-v3.exe`), toolchain Python/Triton (`engine.v2_triton`), y carga directa por `mmap` del cartucho `.hpkia`.
- Latencia y throughput estimados: no disponibles; el autor menciona un comando `bench` para medirlos, pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen2.5-0.5B-p2-kd14b | 0,5B | no disponible | `.hpkia v2.0` (345 MB) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32K | safetensors (~1 GB FP16) | Apache-2.0 | Hugging Face, ampliamente usado |
| Llama-3.2-1B-Instruct | 1B | 128K | safetensors | Llama 3.2 Community | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8K | safetensors | Apache-2.0 | Hugging Face |

Frente al Qwen2.5-0.5B-Instruct original, este cartucho reduce el tamano en disco aproximadamente a un tercio, a costa de una perdida de calidad no cuantificada. Frente a SmolLM2-360M-Instruct, ofrece mas parametros pero un formato propietario que exige el runtime HPKIA, lo que limita su portabilidad frente a safetensors y GGUF.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Qwen2.5-0.5B-Instruct; no se documenta mitigacion adicional.
- Riesgo de alucinacion: elevado por el tamano de 0,5B parametros y potencialmente agravado por la cuantizacion RVQ, cuyo impacto en calidad no se ha medido.
- Limitaciones de contexto o idioma: no se confirma la longitud de contexto efectiva tras la compresion ni los idiomas soportados; el modelo base soporta 32K y multiples idiomas, pero el cartucho no lo verifica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el formato `.hpkia` requiere el runtime HPKIA, cuya licencia tambien es Apache-2.0; conviene revisar los terminos del repositorio del motor.
- Caveat para produccion: el modelo tiene cero descargas y cero likes, no cuenta con benchmarks publicados y su formato propietario impide usarlo con vLLM, llama.cpp, Ollama o TGI. Esta pensado como cartucho de referencia y pruebas de humo, no como modelo de produccion.
- La etiqueta `kd14b` sugiere destilacion desde un modelo de 14B, pero no hay documentacion que lo confirme ni que describa el procedimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen2.5-0.5B-p2-kd14b
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
- Releases del runtime nativo: https://github.com/thiag02011/HPKIA/releases
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
