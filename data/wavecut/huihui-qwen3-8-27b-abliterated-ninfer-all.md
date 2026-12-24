# WaveCut/Huihui-Qwen3.8-27B-abliterated-NInfer-all

## Resumen

Huihui-Qwen3.8-27B-abliterated-NInfer-all es un artefacto cuantizado en formato NInfer v3 del modelo Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" (con las direcciones de rechazo suprimidas) del Qwen3.8-27B. Lo publica el usuario WaveCut y esta pensado para ejecutarse exclusivamente con NInfer-all, el fork de NInfer mantenido por iamwavecut. El objetivo es ofrecer una ventana de contexto muy grande (198.400 tokens) con vision y decodificacion especulativa MTP en una unica GPU de consumo, en concreto una RTX 3090.

El modelo combina 64 capas de texto cuantizadas con la receta oficial `qwen3_8_27b` (proyecciones agrupadas Q4/Q5, embeddings y cabeza de salida en Q8), la torre de vision original del checkpoint, una cabeza MTP en Q8, el adaptador DFlash2 de z-lab para borradores especulativos y una cabeza de propuesta de 131.072 filas. El repo ocupa 20,4 GB y la licencia declarada es Apache 2.0.

Su relevancia practica radica en que demuestra que un modelo multimodal de 27B con contexto de ~198k puede servirse en hardware de gama alta de consumo sin recurrir a vLLM ni a infraestructura de datacenter, siempre que se acepte la dependencia de un runtime especifico (NInfer-all) y el comportamiento menos filtrado propio de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto y vision) segun el checkpoint base Qwen3.8-27B; segun el repo, 64 capas de texto, torre de vision y cabeza MTP |
| Parametros totales | ~27B (segun el nombre del modelo base; el fabricante no publica el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 198.400 tokens en la configuracion de ejemplo sobre una RTX 3090 |
| Tipos de cuantizacion | Receta `qwen3_8_27b`: proyecciones agrupadas Q4/Q5, embeddings y cabeza de salida Q8, vision segun receta, MTP en Q8, KV cache con `--kv-dtype rk8v4` |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`), empaquetado como archivo unico; repo de 20,4 GB con `SHA256SUMS` |

## Arquitectura y entrenamiento

El checkpoint original es Qwen3.8-27B en su variante Huihui-abliterated. La model card destaca que esta abliteration es la que presenta menor divergencia reportada frente al checkpoint base entre las versiones populares: las primeras quince capas quedan intactas y las mediciones independientes de divergencia KL se situan alrededor de 0,008. La cabeza MTP (multi-token prediction) funciona y se conserva en el artefacto.

Sobre esa base, WaveCut aplica el proceso de conversion de NInfer con la receta `qwen3_8_27b`, que empaqueta las proyecciones de texto en Q4/Q5 agrupados y mantiene embeddings y cabeza de salida en Q8. Se anaden la torre de vision del propio checkpoint (`model.visual.*`), la cabeza MTP en Q8, el adaptador DFlash2 de `z-lab/Qwen3.8-27B-DFlash2` entrenado sobre el modelo vanilla y aplicado sin cambios (el modelo objetivo verifica cada borrador, por lo que solo influye en la tasa de aceptacion) y una cabeza de propuesta de 131.072 filas para `--lm-head-draft`. La plantilla de chat es la `qwen3_8.jinja` fijada por NInfer.

No se documentan en la informacion disponible datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF/DPO) ni sobre el procedimiento de abliteration mas alla de lo citado.

## Capacidades

- Generacion de texto y razonamiento en un modelo denso de 27B con ventana de 198.400 tokens segun la configuracion de ejemplo.
- Entrada de imagen multi-modal (`image-text-to-text`) mediante la torre de vision del checkpoint, con residencia en modo `overlay` y hasta 12.288 tokens fusionados por imagen (`--vision-max-merged 12288`).
- Decodificacion especulativa con MTP (`--spec mtp --draft-tokens 3`) y adaptador DFlash2 para acelerar la generacion.
- Servidor compatible con las APIs de OpenAI y Anthropic en `http://localhost:8080/v1`, lo que habilita el uso con clientes y frameworks existentes.
- Estilo de respuesta menos restrictivo que el modelo base al tratarse de una variante abliterated.
- Capacidad multilingue y de tool calling/function calling: no documentadas en la informacion disponible para esta ficha.
- No se menciona modo de pensamiento explicito ni soporte de audio.

## Casos de uso

- Inferencia local de contexto muy largo en una sola GPU: con 198.400 tokens de ventana en una RTX 3090, el modelo sirve para analisis completos de repositorios, expedientes o libros enteros sin trocear el texto.
- Document intelligence multimodal: las imagenes de documentos (facturas, contratos escaneados, capturas) se procesan junto al texto asociado gracias a la torre de vision y al limite de 12.288 tokens fusionados por imagen.
- Asistentes de analisis de codigo en equipo pequeno: la ventana amplia permite concatenar varios modulos y el historial de conversacion, expuesto a traves de una API compatible con OpenAI.
- Prototipado de aplicaciones de chat sin filtros: la variante abliterated es util en investigacion sobre seguridad, red teaming y analisis de contenido sensible, donde las respuestas excesivamente rechazadas del modelo base interfieren.
- Generacion acelerada de texto con especulacion: los flujos con `--spec mtp --draft-tokens 3` y DFlash2 reducen la latencia de generacion de tokens en cargas interactivas.
- Evaluacion y benchmarking de runtimes: el artefacto sirve para comparar rendimiento de kernels y perfiles medidos en RTX 3090, 4090, 5090 y RTX PRO 6000 frente a otras pilas de inferencia.
- Investigacion sobre abliteration: al conservar las quince primeras capas y reportar KL ~0,008, es un punto de partida para estudiar el efecto de la supresion de direcciones de rechazo con baja deriva conductual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta mediciones de divergencia KL (~0,008) y la capacidad de servir 198.400 tokens en una RTX 3090 con vision y MTP; no hay tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 20,4 GB en disco y la model card indica que una unica RTX 3090 (24 GB) sirve la configuracion de ejemplo con ventana de 198.400 tokens, vision y MTP.
- GPUs objetivo segun los tags del repo: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell, cada una con su perfil de rutas de kernels medido; otras GPUs realizan un calibrado en el primer arranque.
- GPU de consumo: si, en RTX 3090 y superiores de la familia citada; no se documentan pruebas en GPUs con menos de 24 GB.
- Requiere NVIDIA driver de la rama CUDA 13 (version 580 o posterior) y NVIDIA Container Toolkit.
- Despliegue: exclusivamente con NInfer-all (fork `github.com/iamwavecut/ninfer-all`), via binario para Linux/Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (existe variante `cuda12.9` para Pascal y Volta). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; el autor advierte ademas de que el NInfer upstream no soporta este artefacto.
- La cuantizacion de la cache KV se controla con `--kv-dtype rk8v4` y la capacidad con `--kv-capacity 198400`; no se publican cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (WaveCut/Huihui-Qwen3.8-27B-abliterated-NInfer-all) | ~27B | 198.400 tokens en la configuracion de ejemplo | Variante abliterated cuantizada en NInfer v3, solo NInfer-all | Apache 2.0 | Hugging Face, GitHub y GHCR |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27B | no disponible | Checkpoint origen sin cuantizar; viceversa sin NInfer | no disponible | Hugging Face |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | Adaptador de borrador especulativo utilizado aqui; entrenado sobre el modelo vanilla | no disponible | Hugging Face |
| NInfer upstream (github.com/Neroued/ninfer) | n/a | n/a | Runtime compatible con otros artefactos; no soporta este | no disponible | GitHub |

No se dispone de datos numericos de rendimiento que permitan comparar estos modelos en terminos de calidad de respuesta; la comparacion es solo de formato, contexto y disponibilidad.

## Limitaciones y advertencias

- Dependencia fuerte de un runtime: el artefacto esta hecho y probado para NInfer-all y, segun el autor, NInfer upstream no lo soporta. Portarlo a vLLM, llama.cpp u otras pilas requiere conversion a formatos estandar.
- Modelo abliterated: la supresion de direcciones de rechazo reduce el filtrado y aumenta el riesgo de respuestas inapropiadas o no alineadas, lo que condiciona el uso en produccion orientado a usuarios finales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que avalen la calidad del modelo tras la abliteration y la cuantizacion.
- La divergencia KL reportada (~0,008) es una medida de proximidad al base, no una garantia de calidad equivalente en tareas concretas.
- Idiomas soportados no documentados: no se puede asumir un comportamiento multilingue concreto sin evaluacion propia.
- La cuantizacion Q4/Q5 introduce perdidas frente al checkpoint original, no measuradas en la informacion disponible.
- La cabeza de borrador DFlash2 se entreno sobre el modelo vanilla y no sobre la variante abliterated; el autor indica que solo afecta a la tasa de aceptacion, pero puede reducir la aceleracion respecto a referencias.
- El proyecto de NInfer-all busca patrocinadores, lo que implica un riesgo de mantenimiento a largo plazo del runtime.
- La licencia Apache 2.0 queda heredada del checkpoint base; conviene revisar los terminos del modelo origen y los de los componentes adicionales (DFlash2) antes de uso comercial.
- La plantilla de chat empleada es la de NInfer (`qwen3_8.jinja`); integrarla en otras pilas exige replicar ese comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Huihui-Qwen3.8-27B-abliterated-NInfer-all
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Adaptador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: https://github.com/iamwavecut/ninfer-all#docker
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto y patrocinio del autor: https://selit.ski/#contact
