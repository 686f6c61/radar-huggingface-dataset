# vinnj/coachwhip-models

## Resumen

Coachwhip models es una coleccion de archivos GGUF pre-cuantizados publicada por el usuario vinnj bajo licencia Apache-2.0, pensada especificamente para el motor de inferencia Coachwhip (repositorio 1picassoai/coachwhip). El problema que resuelve es concreto: ejecutar modelos de mezcla de expertos (MoE) que no caben en la memoria unificada de un Mac de 16 GB, transmitiendo los expertos desde el SSD en lugar de mantenerlos residentes en RAM o VRAM. El repositorio incluye dos artefactos: una version comprimida de Qwen3-Coder-Next y otra de Qwen3.6-35B-A3B.

Los archivos no son pesos originales del autor, sino reempaquetados con la herramienta `coachwhip-prepare` a partir de cuantizaciones GGUF ya existentes de terceros (MaziyarPanahi y unsloth). La compresion aplicada, denominada Q2X, reduce unicamente los tensores de los expertos (gate y up a Q2_K, down a Q3_K) y deja intacto el resto del modelo. El resultado son ficheros de 29,3 GB y 14,2 GB respectivamente, con 435 descargas y sin likes en el momento de la consulta.

La relevancia actual es practica: permite probar modelos MoE de gran tamano en hardware de consumo (GPU NVIDIA de 8 GB o Macs de 16 GB) mediante el motor Taipan VMM, a costa de latencia dependiente del almacenamiento. No es un modelo nuevo ni un entrenamiento, sino un formato de distribucion optimizado para un runtime concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen3-Coder-Next y Qwen3.6-35B-A3B |
| Parametros totales | 79.674.391.296 (dato de safetensors del repo; corresponde al mayor de los modelos empaquetados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2X propietaria del motor Coachwhip: expertos gate y up en Q2_K, expertos down en Q3_K, resto de tensores sin tocar; origen Q3_K_M (Coder-Next) y UD-Q4_K_M (35B-A3B) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: Qwen3-Coder-Next.Q2X.gguf de 29.335.336.000 bytes y Qwen3.6-35B-A3B.Q2X.gguf de 14.226.168.800 bytes) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye pesos ya entrenados por Alibaba Qwen. Ambos modelos base son transformers con mezcla de expertos. Qwen3-Coder-Next esta orientado a generacion de codigo y Qwen3.6-35B-A3B es un MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, segun la nomenclatura del nombre. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO, por lo que esos datos deben consultarse en las fichas de los modelos originales.

La innovacion tecnica del repositorio es el proceso de compresion Q2X y el motor que lo aprovecha. Coachwhip transmite los expertos desde el SSD en lugar de cargarlos completos en memoria, lo que permite ejecutar modelos cuyo peso excede la capacidad del equipo. Los comandos de arranque documentados activan `--parallel`, `--flash-reads` y `--stand-ins`, y fijan un numero de capas en memoria (109 para Coder-Next, 68 para el 35B-A3B) y el puerto 8090. El motor Taipan VMM proporciona una capa de virtualizacion de memoria compatible con CUDA 12/13, Vulkan 1.3 y Metal.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en tareas de codigo en el caso de Qwen3-Coder-Next.
- Razonamiento y generacion de codigo heredados de los modelos Qwen base.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integracion con APIs de inferencia tipo OpenAI.
- Ejecucion en Apple Silicon y en GPU NVIDIA de consumo mediante el motor Coachwhip y Taipan VMM.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada para estos artefactos concretos.
- Multilingue: limitado al ingles segun la model card.

## Casos de uso

- Evaluacion de modelos MoE grandes en portatiles: un desarrollador con un Mac de 16 GB puede cargar Qwen3.6-35B-A3B.Q2X.gguf y medir calidad real frente a alternativas mas pequenas sin adquirir hardware dedicado.
- Asistencia de codigo en local: Qwen3-Coder-Next.Q2X.gguf permite probar un modelo especializado en programacion en una estacion de trabajo con GPU de 8 GB, usando el streaming de expertos para compensar la falta de VRAM.
- Prototipado de agentes de codigo: con la etiqueta `endpoints_compatible`, el modelo puede exponerse en el puerto 8090 y conectarse a frameworks de agentes que consuman una API compatible con OpenAI.
- Banco de pruebas de cuantizacion: investigadores pueden comparar la salida de la version Q2X frente a la cuantizacion original Q3_K_M o UD-Q4_K_M para medir la degradacion introducida por comprimir solo los expertos.
- Despliegue en entornos con restricciones de memoria: equipos con 8-16 GB pueden servir un modelo de 29 GB en disco, aceptando latencia dependiente del SSD, para tareas por lotes no interactivas.
- Validacion de pipelines de inferencia: el par de ficheros con hashes SHA-256 publicados facilita pruebas reproducibles de motores alternativos (llama.cpp, Ollama) frente a Coachwhip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comparativa de velocidad en vivo en taipan-vmm.juvina.ai, sin cifras reproducidas en el texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el diseno apunta a equipos con 8-16 GB de memoria unificada o VRAM, ya que los expertos se transmiten desde el SSD.
- GPU recomendadas: NVIDIA de 8 GB o superior (CUDA 12/13), Apple Silicon con Metal, y cualquier GPU compatible con Vulkan 1.3.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas NVIDIA de 8 GB y Macs de 16 GB mediante Taipan VMM v1.1.0.
- Opciones de despliegue: motor Coachwhip (con `coachwhip-prepare` para generar los ficheros) y Taipan VMM; el formato GGUF es potencialmente compatible con llama.cpp u Ollama, aunque la cuantizacion Q2X es propia y puede no ser reconocida por otros runtimes.
- Latencia y throughput: no disponibles; dependen de la velocidad del SSD y del numero de capas fijadas en memoria (109 o 68).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Coachwhip Qwen3-Coder-Next.Q2X | 79,7 B (repo) | no disponible | Apache-2.0 | GGUF Q2X (29,3 GB) | Optimizado para streaming de expertos desde SSD |
| MaziyarPanahi/Qwen3-Coder-Next-GGUF | no disponible | no disponible | Apache-2.0 | GGUF Q3_K_M | Origen de la cuantizacion; requiere memoria residente |
| unsloth/Qwen3.6-35B-A3B-GGUF | 35 B aprox. | no disponible | Apache-2.0 | GGUF UD-Q4_K_M | Origen del segundo fichero; mayor calidad, mas memoria |
| vinnj/Qwen4-35B-A3B-Cyber-128E-GGUF | 35 B aprox. | no disponible | no disponible | GGUF (23,96 GiB) | Variante podada con REAP del mismo autor, orientada a ciberseguridad |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La cuantizacion Q2X degrada los expertos a 2-3 bits, lo que puede reducir la calidad frente a las cuantizaciones originales, especialmente en tareas de razonamiento complejo.
- La latencia depende del SSD: el streaming de expertos introduce tiempos de carga por token superiores a un modelo residente en VRAM.
- La cuantizacion es propietaria del motor Coachwhip; otros runtimes GGUF pueden no interpretarla correctamente.
- Riesgo de alucinacion inherente a los modelos base, no mitigado por el reempaquetado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos Qwen originales y de las cuantizaciones de origen.
- El repositorio tiene 0 likes y 435 descargas; es un artefacto de nicho sin validacion comunitaria amplia.
- Verificar el hash SHA-256 tras la descarga, tal como indica el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vinnj/coachwhip-models
- Motor Coachwhip: https://github.com/1picassoai/coachwhip
- Taipan VMM: https://github.com/1picassoai/taipan-vmm
- Taipan VMM v1.1.0: https://github.com/1picassoai/taipan-vmm/releases/latest
- Demo en vivo: https://taipan-vmm.juvina.ai/?utm_source=hf
- Space en vivo: https://huggingface.co/spaces/vinnj/taipan-vmm-qwen4-live
- Modelo base Qwen3-Coder-Next: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantizacion de origen Coder-Next: https://huggingface.co/MaziyarPanahi/Qwen3-Coder-Next-GGUF
- Cuantizacion de origen 35B-A3B: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Variante de ciberseguridad del mismo autor: https://huggingface.co/vinnj/Qwen4-35B-A3B-Cyber-128E-GGUF
