# ShepherdessAnne/tela-sm75-cuda135

## Resumen

Este repositorio no contiene un modelo de IA entrenado, sino un binario precompilado de la herramienta `tela` (version 0.5.26, ABI v5), un runtime de inferencia para modelos de difusion desarrollado por el proyecto sfumato-ai. El artefacto esta compilado especificamente para la arquitectura Turing (sm_75, por ejemplo Tesla T4) con CUDA 13.5, lo que habilita la opcion `l2_hints=on`, y se distribuye con la estructura de directorios compatible con ComfyUI (`diffusion_models/`, `text_encoders/`, `vae/`, `loras/`).

El problema que resuelve es el despliegue de inferencia de difusion en GPUs Turing con drivers antiguos: el binario se verifico en una Tesla T4 gratuita de Google Colab, donde el driver 580.82.07 es demasiado antiguo para CUDA 13.5 y requiere el paquete de compatibilidad `cuda-compat-13-5` de NVIDIA. Es relevante porque permite ejecutar un runtime moderno con CUDA 13.5 en hardware de gama Turing sin disponer de GPU local para compilar.

El repositorio ocupa 0,1 GB y no incluye pesos: el usuario debe aportar sus propios checkpoints. La licencia del binario es BUSL-1.1 segun el repositorio upstream. No hay informacion sobre arquitectura de red neuronal, parametros ni contexto, ya que no se trata de un modelo de lenguaje o difusion en si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo; es un binario de runtime de inferencia para modelos de difusion) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | BUSL-1.1 (segun el repositorio upstream; la licencia del repositorio de Hugging Face figura como no disponible) |
| Formato de pesos | No aplica: los pesos no se incluyen ("bring your own checkpoints"); el binario espera el layout de ComfyUI (`diffusion_models/`, `text_encoders/`, `vae/`, `loras/`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el artefacto es un binario precompilado de `tela` 0.5.26 (ABI v5), correspondiente al commit de codigo fuente `1e3c35d`. Se compilo de forma distribuida en un conjunto de maquinas sin GPU local, mediante fragmentos de objetos con manifiesto sha256 que se ensamblaron y verificaron, seguido de una recompilacion limpia sobre CUDA 13.5 (637 pasos, 12 minutos y 7 segundos).

La compilacion esta dirigida a la arquitectura sm_75 (Turing) y activa `l2_hints=on`. El binario se verifico en una Tesla T4 de Google Colab con el cuaderno `tela_t4_doctor.ipynb`, y la salida esperada de `tela doctor` es `gpu Tesla T4 (sm_75) | 14.5 GiB / 14.6 GiB free | supported | driver=13.5/rt=13.5` y `build CUDA 13.5 | l2_hints=on | archs=75`. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones de atencion, porque el artefacto no es un modelo entrenado.

## Capacidades

- Ejecucion de inferencia de modelos de difusion mediante el runtime `tela`, leyendo el layout de directorios de ComfyUI.
- Compatibilidad con checkpoints propios del usuario en `diffusion_models/`, `text_encoders/`, `vae/` y `loras/`.
- Soporte de la arquitectura Turing (sm_75) con CUDA 13.5 y `l2_hints=on`.
- Diagnostico de entorno mediante el subcomando `tela doctor`, que informa de GPU, memoria libre, driver, runtime y arquitecturas compiladas.
- Verificacion de integridad del binario mediante `SHA256SUMS`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision, audio ni multilingueismo, al no tratarse de un modelo.

## Casos de uso

- Inferencia de difusion en Google Colab con GPU T4 gratuita: el binario permite ejecutar `tela` en una Tesla T4 aunque el driver de Colab (580.82.07) sea anterior a CUDA 13.5, instalando `cuda-cudart-13-5`, `libcublas-13-5` y `cuda-compat-13-5` y apuntando `LD_LIBRARY_PATH` a `/usr/local/cuda-13.5/compat:/usr/local/cuda-13.5/lib64`.
- Reutilizacion de checkpoints existentes de ComfyUI: al leer el layout estandar de ComfyUI, se pueden reutilizar modelos de difusion, text encoders, VAE y LoRAs ya descargados sin reorganizar directorios, definiendo la variable `COMFYUI_MODELS` o `TELA_MODELS`.
- Despliegue en servidores con GPUs Turing (T4, RTX 2080, Quadro RTX): el binario compilado para sm_75 evita recompilar desde fuente en maquinas sin toolchain CUDA 13.5.
- Validacion de entorno antes de produccion: ejecutar `tela doctor` para comprobar que la GPU, el driver y el runtime CUDA son compatibles antes de lanzar cargas de trabajo.
- Integracion en pipelines reproducibles: el manifiesto `SHA256SUMS` permite verificar la integridad del binario en procesos de aprovisionamiento automatizado.
- Pruebas de compatibilidad con LoRAs y text encoders: al soportar los directorios `loras/` y `text_encoders/`, se pueden evaluar combinaciones de adaptadores sobre checkpoints propios en un entorno T4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el tiempo de compilacion limpia sobre CUDA 13.5: 637 pasos en 12 minutos y 7 segundos. No hay datos de latencia ni throughput de inferencia.

## Requisitos de hardware

- VRAM: el binario se verifico en una Tesla T4 con 14,5 GiB libres de 14,6 GiB; el requisito real depende de los checkpoints aportados por el usuario, que no se incluyen.
- GPU recomendadas: arquitectura Turing sm_75, es decir Tesla T4, RTX 2080/2080 Ti, Quadro RTX y similares. No se documenta soporte para otras arquitecturas (`archs=75` en la salida de `tela doctor`).
- GPU de consumo: si, en tarjetas Turing como la RTX 2080 o la RTX 2080 Ti, siempre que el driver y el runtime CUDA 13.5 sean compatibles.
- Despliegue: binario nativo `tela` con CUDA 13.5; en entornos con driver antiguo se requiere el paquete de compatibilidad `cuda-compat-13-5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto es un binario de runtime, no un modelo, y no se han proporcionado alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni arquitectura de red; el usuario debe aportar sus propios checkpoints.
- Licencia BUSL-1.1: es una licencia source-available con restricciones de uso en produccion; conviene revisar los terminos del repositorio upstream antes de un uso comercial.
- Compilado unicamente para sm_75 (Turing): no funcionara en GPUs Ampere, Ada, Hopper ni anteriores a Turing sin recompilar.
- Requiere CUDA 13.5: en entornos con drivers antiguos, como el T4 de Colab con driver 580.82.07, es necesario instalar `cuda-compat-13-5` y configurar `LD_LIBRARY_PATH`; de lo contrario `tela doctor` informa de `cudaErrorInsufficientDriver`.
- El repositorio de Hugging Face no declara licencia, idiomas ni pipeline; la informacion de licencia procede de la model card y del repositorio upstream.
- No hay datos de sesgos, alucinacion ni limitaciones de contexto o idioma, al no tratarse de un modelo generativo.
- El artefacto se creo y actualizo en diciembre de 2026 segun los metadatos, con 0 descargas y 0 likes, por lo que no existe validacion comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ShepherdessAnne/tela-sm75-cuda135
- Repositorio upstream de tela: https://github.com/sfumato-ai/tela
- Paquete de compatibilidad CUDA (NVIDIA): https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-keyring_1.1-1_all.deb
