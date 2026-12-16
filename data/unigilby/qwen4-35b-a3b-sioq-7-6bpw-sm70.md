# unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70

## Resumen

`unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70` es un repositorio de cuantizacion del modelo base `Qwen/Qwen4-35B-A3B`, un transformer de tipo Mixture of Experts (MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token. La cuantizacion emplea el formato SiOQ (SIOQ_ABI_CANONICAL = 16) a 7,6 bits por peso (bpw) en precision NVFP4, orientada a ejecucion zero-copy sobre GPUs Volta (sm_70) y Blackwell (sm_12x).

El repositorio es un paquete de pesos cuantizados con licencia Apache 2.0, alojado originalmente por el usuario unigilby y posteriormente consolidado en la organizacion `OpenSiOQ` bajo un contenedor canonico universal por modelo. El runtime asociado es TensorFold (rama `sioq`), una libreria de inferencia para contenedores SiOQ.

Su relevancia radica en que permite desplegar un modelo MoE de 35B con una huella de memoria reducida (el repositorio ocupa 34,1 GB) en GPUs con menos VRAM de la que exigiria el modelo en BF16, manteniendo un formato de pesos portable entre arquitecturas de GPU sin duplicacion por ABI de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SiOQ a 7,6 bpw en NVFP4 (SIOQ_ABI_CANONICAL = 16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor SiOQ (libreria tensorfold); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35B de parametros totales y 3B activos por token. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del repositorio es la cuantizacion SiOQ: un contenedor canonico universal (ABI 16) en formato NVFP4 a 7,6 bpw que se ejecuta zero-copy tanto en Blackwell sm_12x como en Volta sm_70, evitando la duplicacion de pesos por ABI de hardware. El runtime TensorFold (rama `sioq`) gestiona la carga y ejecucion de estos contenedores. No se dispone de informacion sobre si la cuantizacion incluye calibracion especifica, decodificacion especulativa u otras optimizaciones.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Razonamiento y procesamiento de lenguaje natural heredados del modelo base Qwen4-35B-A3B.
- Capacidad de ejecucion en GPU Volta (sm_70) y Blackwell (sm_12x) mediante contenedor SiOQ universal.
- Soporte de tool calling, function calling, agentes, capacidades multilingues o modos especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en GPUs Volta (V100): el contenedor SiOQ sm_70 permite ejecutar el modelo en hardware Volta sin recompilar ni reconvertir pesos, aprovechando la cuantizacion a 7,6 bpw para reducir la VRAM necesaria.
- Inferencia en GPUs Blackwell (sm_12x): el mismo contenedor canonico se ejecuta zero-copy en Blackwell, lo que simplifica el despliegue en flotas mixtas que combinan generaciones de GPU.
- Servicio de generacion de texto en produccion: al ser un MoE con 3B parametros activos, el coste por token es menor que el de un modelo denso de 35B, adecuado para endpoints de generacion de texto de alto volumen.
- Despliegue con TensorFold: la integracion nativa con el runtime TensorFold (rama `sioq`) permite cargar el paquete directamente mediante `hf download` y ejecutarlo sin conversion intermedia.
- Evaluacion de formatos de cuantizacion: util para investigadores que comparan contenedores SiOQ frente a GGUF o safetensors en tareas de generacion de texto.
- Prototipado en entornos con VRAM limitada: el tamano del repositorio (34,1 GB) permite alojar los pesos en un unico nodo con una GPU de 40-80 GB, aunque la VRAM exacta de inferencia no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 34,1 GB en disco, lo que da una cota inferior aproximada de memoria para los pesos.
- GPU recomendadas: Volta (sm_70, por ejemplo V100) y Blackwell (sm_12x) segun la model card.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: runtime TensorFold (rama `sioq`) mediante `hf download OpenSiOQ/Qwen4-35B-A3B --include "7.6bpw-NVFP4/*" ...`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70 | 35B totales / 3B activos | no disponible | SiOQ 7,6 bpw NVFP4 | Apache 2.0 | Repositorio movido a OpenSiOQ/Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 original | no disponible | Hugging Face |
| OpenSiOQ/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | SiOQ 7,6 bpw NVFP4 (subcarpeta 7.6bpw-NVFP4) | Apache 2.0 | Hugging Face, destino oficial |

## Limitaciones y advertencias

- Repositorio movido: el autor indica que todos los lanzamientos SiOQ se consolidan en `OpenSiOQ/Qwen4-35B-A3B`; este repositorio queda como redireccion y puede no recibir actualizaciones.
- Dependencia de runtime no estandar: requiere TensorFold (rama `sioq`) y el contenedor SiOQ; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Restriccion de hardware: el contenedor esta orientado a Volta (sm_70) y Blackwell (sm_12x); otras arquitecturas de GPU no estan documentadas.
- Riesgo de alucinacion y sesgos: no disponible; depende del modelo base Qwen4-35B-A3B, sin documentacion en este repositorio.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con requisitos de contexto largo.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B.
- Sin benchmarks publicados: no hay datos de calidad tras la cuantizacion a 7,6 bpw que permitan estimar la degradacion frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70
- Repositorio destino: https://huggingface.co/OpenSiOQ/Qwen4-35B-A3B
- Organizacion OpenSiOQ: https://huggingface.co/OpenSiOQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
