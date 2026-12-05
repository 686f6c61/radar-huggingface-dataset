# t8star/Qwen4-35B-Uncenosr-Comfy

## Resumen

Qwen4-35B-Uncenosr-Comfy es un repositorio de distribucion de pesos GGUF derivados de Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo image-text-to-text con arquitectura Mixture-of-Experts (MoE). El repositorio lo mantiene el usuario t8star y no entrena ni cuantiza pesos: se limita a empaquetar dos variantes ya publicadas por terceros (OpenUncensored y AtomicChat AD), junto con sus proyectores visuales en BF16, y a documentar su integracion con el plugin T8 Prompt Enhancer para ComfyUI. El objetivo practico es el de permitir inferencia local offline de un modelo de vision-lenguaje dentro de flujos de generacion de imagenes, especialmente para la mejora y reescritura de prompts.

El modelo base declara 56.376.690.560 parametros totales en safetensors, aunque la nomenclatura comercial lo etiqueta como 35B-A3B, donde A3B indica aproximadamente 3.000 millones de parametros activos por token en cada paso de inferencia. Es relevante ahora porque permite ejecutar un modelo multimodal de gran tamano en hardware de consumo mediante cuantizacion Q4_K_M y offload parcial a CPU, algo impensable con un transformer denso de ese tamano.

La licencia declarada es Apache 2.0, heredada de los pesos upstream, y los idiomas documentados son chino e ingles. No hay descargas ni valoraciones registradas en el momento de la consulta, y el repositorio ocupa 76,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3B por token (designacion A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (la guia de uso sugiere arrancar con 16K) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repo); proyector visual en BF16 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) para el modelo; GGUF BF16 para el mmproj |
| Tamano del repo | 76,4 GB |
| Variantes incluidas | OpenUncensored (36,01 GB + 0,90 GB mmproj) y AtomicChat AD (38,58 GB + 0,90 GB mmproj) |
| Libreria | llama.cpp |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con capas Mixture-of-Experts: de los aproximadamente 56.400 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce drasticamente el coste computacional por paso frente a un modelo denso del mismo tamano. Incorpora ademas una torre de vision que se distribuye como archivo separado (mmproj) en formato GGUF BF16 de 0,90 GB, y que debe emparejarse con la variante correcta del modelo principal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa. El repositorio no realiza entrenamiento ni cuantizacion propios: los pesos provienen de las publicaciones de OpenUncensored y AtomicChat, que a su vez derivan de Qwen/Qwen4-35B-A3B. Ambas variantes upstream estan marcadas como experimentales, y la etiqueta "Uncensored" indica que se ha reducido o eliminado el alineamiento de seguridad respecto al modelo original, sin que se documente la metodologia exacta de ese proceso.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino e ingles.
- Comprension de imagenes: el pipeline image-text-to-text permite introducir imagenes de referencia junto con texto.
- Mejora y reescritura de prompts para modelos de difusion (funcion principal documentada en el repo).
- Generacion de instrucciones de edicion de imagen a partir de una imagen de referencia y una orden textual.
- Integracion con ComfyUI mediante el nodo Qwen Image 2.1 Prompt Enhancer del plugin T8.
- Modo de razonamiento activable o desactivable (la guia recomienda empezar con el modo de pensamiento desactivado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma especifica.
- Capacidades de audio: no disponibles.

## Casos de uso

- Mejora de prompts en ComfyUI: el modelo recibe una descripcion breve y la reescribe en un prompt detallado y estructurado para un modelo de difusion, ejecutandose de forma local y offline mediante llama.cpp.
- Edicion de imagen guiada por lenguaje: con una imagen de referencia conectada al nodo, el modelo genera instrucciones precisas del tipo "cambia solo el triangulo rojo de la izquierda a amarillo, manteniendo el resto de la composicion", que luego se pasan al pipeline de difusion.
- Previsualizacion de prompts sin coste de API: al correr en local, permite iterar sobre prompts sin cuotas ni latencia de red, util en sesiones de prototipado intensivo.
- Analisis de imagenes de referencia en flujos creativos: descripcion automatica de composicion, paleta y elementos de una imagen para alimentar variaciones posteriores.
- Automatizacion de pipelines de generacion por lotes: integrado como nodo en un grafo de ComfyUI, puede procesar lotes de descripciones y producir prompts normalizados de forma consistente.
- Entornos con requisitos de privacidad: al no requerir conexion externa, es adecuado para procesar imagenes y textos que no deben salir de la maquina local.
- Experimentacion con modelos sin alineamiento: para investigadores que necesitan estudiar el comportamiento de variantes "uncensored" en tareas de generacion creativa sin restricciones de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa entre 36 y 38,6 GB, por lo que la inferencia completa en GPU requiere al menos unos 40 GB de VRAM libre, mas el proyector visual de 0,90 GB.
- GPU recomendadas: A100 80 GB, H100, RTX A6000 48 GB o dos GPU de 24 GB en configuracion multi-GPU.
- GPU de consumo: no cabe completo en una RTX 4090 de 24 GB; la model card advierte explicitamente que 16 GB de VRAM no bastan para cargar todo el modelo y recomienda usar offload a CPU/RAM.
- Opciones de despliegue: llama.cpp y llama-cpp-python (build con soporte `qwen4exp` y vision nativa, probado en Windows con 0.4.10), integrado en ComfyUI; otros motores como vLLM u Ollama no estan documentados para esta variante.
- Configuracion inicial sugerida: 16K de contexto, 2K tokens de salida y modo de pensamiento desactivado, ajustando segun RAM y VRAM disponibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-Uncenosr-Comfy | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Variante sin alineamiento, orientada a ComfyUI |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con alineamiento de seguridad |
| OpenUncensored Qwen4-35B-A3B GGUF | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Fuente upstream de una de las variantes |
| AtomicChat Qwen4-35B-A3B GGUF | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Fuente upstream de la otra variante, marcada como experimental |

## Limitaciones y advertencias

- Modelo "uncensored": el alineamiento de seguridad esta reducido o eliminado, por lo que puede generar contenido que el modelo base rechazaria. No es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; como modelo de lenguaje, es susceptible a inventar detalles, especialmente al describir imagenes.
- Idiomas limitados a chino e ingles; el castellano no esta documentado como idioma soportado, por lo que la calidad en espanol es incierta.
- Las variantes upstream estan marcadas como experimentales; pueden presentar inestabilidad o degradacion frente al modelo base.
- No se debe mezclar el modelo principal de una variante con el proyector visual de la otra; la model card lo desaconseja explicitamente.
- El modelo no genera imagenes: es un modelo de comprension texto-imagen y solo produce texto (prompts o instrucciones), no pixeles.
- Requiere builds especificos de llama-cpp-python con soporte `qwen4exp` y vision nativa; una instalacion incorrecta del wheel puede impedir el funcionamiento.
- La licencia Apache 2.0 permite uso comercial, pero el mantenimiento del repositorio corre a cargo de un tercero no afiliado a Qwen, sin garantias de soporte.
- El repositorio tiene cero descargas y cero valoraciones, por lo que no hay evidencia de comunidad ni de validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/Qwen4-35B-Uncenosr-Comfy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF/tree/81a0b3d826fcfb27cdc3a04ee91df94218a451d7
- GGUF original de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/cad1f6be6a0dfaf5fa1fbdd47b2f7a18dd547681
- Plugin T8 Prompt Enhancer: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8
- Release v1.44.0 del plugin: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8/releases/tag/v1.44.0
- Instrucciones de instalacion local de Qwen4: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8/blob/v1.44.0/docs/LOCAL_QWEN4.md
- Perfil del autor en Hugging Face: https://huggingface.co/t8star
