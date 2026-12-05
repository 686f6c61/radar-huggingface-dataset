# wallawalla47/Inkling-2-Mini-Infernix

## Resumen

Inkling-2-Mini-Infernix es un artefacto de pesos cuantizados y empaquetados del modelo multimodal Inkling 2 Mini de Thinking Machines, preparado por el usuario wallawalla47 para el motor de inferencia Infernix, un runtime C++/CUDA. El objetivo no es entrenar un modelo nuevo, sino permitir que el modelo original completo (texto, torre de visión y drafter DSpark) quepa en la VRAM de una única GPU de consumo RTX 5090 de 32 GB, manteniendo una conversión bit-exacta de los pesos. El paquete ocupa 20,8 GB en un único fichero `.infernix`.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de cuantización mixta NVFP4/MXFP8 sobre una arquitectura MoE multimodal con decodificación especulativa. Por otro, sirve de ejemplo de artefacto "hobby" generado con ayuda de IA, con un motor propietario y dependencias de versión muy estrictas, lo que condiciona seriamente su uso en producción. Es importante subrayar que el modelo base es de terceros (Thinking Machines) y que este repositorio es una conversión, no un modelo original.

La información disponible sobre el modelo base (número de parámetros, longitud de contexto, datos de entrenamiento) no está incluida en la model card de esta conversión, por lo que muchos campos técnicos se marcan como no disponibles. La ficha se centra en lo que sí está documentado: el formato de almacenamiento, la receta de cuantización, el motor de ejecución y el ranking de tokens añadido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto + visión) del modelo base Inkling 2 Mini; pesos empaquetados para el motor Infernix |
| Parámetros totales | no disponible (el modelo base no declara el recuento en esta card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados, capas 0-19), MXFP8 (expertos enrutados, capas 20-23), BF16/FP32 (atención, gates, router, norms, convoluciones) |
| Idiomas soportados | no disponible en la card; el ranking de tokens se ponderó con inglés 50 %, chino 20 %, código 15 %, otros idiomas 12 %, matemáticas 3 % |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix); incluye `config.json` solo para el conteo de descargas del Hub |
| Tamaño del artefacto | 20.287.047.912 bytes (~20,8 GB) |
| Drafter opcional | DFlash2 NVFP4-MLP, 515.118.080 bytes (~515 MB) |
| Motor requerido | Infernix `main` en commit `a487ad24f` o posterior, o release de Windows posterior a `windows-2026.11.20` |
| Pipeline | image-text-to-text |
| Descargas / likes | 282 / 2 |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es una arquitectura MoE multimodal de Thinking Machines, con torre de visión y un drafter DSpark para decodificación especulativa. Esta conversión no entrena nada: reproduce el checkpoint con una receta de cuantización por capas. Los expertos enrutados de las capas 0 a 19 se almacenan en NVFP4 (códigos y escalas originales, con su `amax` y denominador) y los de las capas 20 a 23 en MXFP8. El resto de pesos (atención, gates, router, norms, convoluciones) se guardan en BF16 y FP32, algunos reordenados pero sin alterar valores. La conversión se declara bit-exacta: la verificación `tools.convert.verify_inkling2` releyó el checkpoint con su propio lector y comparó cada palabra almacenada, pasando sobre 1.168 tensores, 24 bancos de expertos, 3 tensores derivados y el ranking.

La innovación destacable no está en el modelo sino en el empaquetado. Se omiten las 966 filas de padding del embedding y de la cabeza de salida que ningún token puede alcanzar, y se derivan tres tensores (`Fold`, `fold_bias` y la fila de clase de la torre de visión) siguiendo el procedimiento de la referencia. Además se añade un ranking de frecuencia de tokens (`proposal/token_rank`) construido con el propio Inkling sobre 51,7 millones de posiciones de asistente, que permite al drafter muestrear de una lista corta de 65.536 tokens frecuentes sin alterar la salida final, ya que el modelo completo verifica cada token. En 1,35 millones de posiciones reservadas, esa lista corta cubre el 99,0 % bajo la ponderación declarada (inglés 99,2 %, código 99,9 %, chino 99,7 %, matemáticas 99,9 %, otros idiomas 95,8 %).

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline `image-text-to-text` y la etiqueta `conversational`.
- Comprensión de imagen y texto combinados (torre de visión incluida en el artefacto).
- Razonamiento y generación de código, respaldados por la ponderación del corpus de ranking (código 15 %, cobertura del 99,9 % en la lista corta).
- Razonamiento matemático (cobertura del 99,9 % en matemáticas dentro de la lista corta).
- Capacidad multilingüe, con especial cobertura de inglés y chino en el ranking de tokens.
- Decodificación especulativa mediante drafter DSpark integrado y, opcionalmente, DFlash2 como compañero.
- Modo de decodificación con `--lm-head-draft` sobre lista corta de 65.536 tokens, con hasta ocho peticiones decodificando en paralelo, sin cambios en la salida.
- Soporte de `--kv-dtype int8` para almacenar las ventanas deslizantes en 8 bits (requiere `main` en `c0e69d556` o posterior).
- Sidecar opcional de ablación de rechazos (`refusal-cut-v1-inkling2-mini`) con puerta para `--dynamic-ablation on`.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local multimodal en una sola GPU de consumo: el artefacto completo cabe en 32 GB de una RTX 5090, lo que permite ejecutar un MoE multimodal con visión sin clúster ni GPUs de datacenter. Adecuado para prototipado e investigación en estación de trabajo.
- Asistente conversacional con contexto visual: al incluir torre de visión y plantilla de chat, sirve para responder preguntas sobre imágenes en flujos de soporte o documentación técnica, siempre que se acepte el motor Infernix.
- Generación de código asistida en local: la lista corta de tokens cubre el 99,9 % en código, de modo que `--lm-head-draft` acelera la decodificación en tareas de programación sin alterar la salida verificada por el modelo completo.
- Procesamiento de documentación en chino e inglés: la ponderación del ranking (chino 20 %, inglés 50 %) y su cobertura (99,7 % y 99,2 %) lo hacen razonable para flujos bilingües de resumen o extracción.
- Investigación sobre cuantización mixta NVFP4/MXFP8: el repositorio incluye el informe de conversión por tensor (`conversion.json`) y la herramienta de verificación, útil para estudiar recetas de cuantización bit-exacta en arquitecturas MoE.
- Evaluación de decodificación especulativa: permite comparar DSpark frente a DFlash2 en prompts cortos y medir el efecto de `--lm-head-draft` con hasta ocho peticiones concurrentes.
- Despliegue de demostraciones offline en Windows: existe una release de Windows del motor, lo que facilita demos locales sin infraestructura Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas de cobertura de la lista corta de tokens (99,0 % global; inglés 99,2 %, código 99,9 %, chino 99,7 %, matemáticas 99,9 %, otros idiomas 95,8 % sobre 1,35 millones de posiciones reservadas) y el recuento de posiciones usadas para construir el ranking (51,7 millones). No hay datos de MMLU, HumanEval, GSM8K ni comparativas de latencia o throughput.

## Requisitos de hardware

- VRAM: el artefacto completo son ~20,8 GB; con overhead del motor, caché KV y contexto, se declara ejecutable en una RTX 5090 de 32 GB con todo el modelo en VRAM.
- GPU recomendada: RTX 5090 (32 GB), arquitectura Blackwell, requisito implícito por las etiquetas `blackwell` y `rtx-5090` y por el uso de NVFP4/MXFP8.
- GPU de consumo: sí, en RTX 5090. No se documenta compatibilidad con GPUs de menos VRAM ni con generaciones anteriores.
- GPUs de datacenter: no se mencionan A100, H100 ni alternativas; el motor está orientado a Blackwell.
- Motor de despliegue: exclusivamente Infernix (C++/CUDA) desde GitHub `main` en `a487ad24f` o posterior, o release de Windows posterior a `windows-2026.11.20`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Opciones de inferencia: `--lm-head-draft` (lista corta de 65.536 tokens, hasta ocho peticiones concurrentes), `--kv-dtype int8` (ventanas deslizantes en 8 bits) y `--dynamic-ablation on` con el sidecar de ablación.
- Drafter opcional: DFlash2 NVFP4-MLP (~515 MB), más rápido que DSpark en prompts cortos según la card; requiere `main` en `6dbeb011d` o posterior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento del modelo base Inkling 2 Mini, ni de alternativas comparables, por lo que no es posible construir una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- El propio autor advierte que el artefacto, la receta de conversión, el motor y buena parte de la card se generaron con IA (mayoritariamente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o inexacto.
- Dependencia estricta de versión del motor Infernix: builds anteriores no soportan el modelo; las funciones opcionales exigen commits concretos (`c0e69d556` para KV int8, `6dbeb011d` para DFlash2).
- Formato propietario `.infernix`: no es portable a otros runtimes y no hay pesos en safetensors ni GGUF en este repositorio.
- `inference: false` en la metadata: el Hub no puede ejecutar el modelo; requiere descarga y motor local.
- Sin datos publicados de benchmarks, sesgos, alucinación ni evaluación de seguridad para este artefacto; no se puede caracterizar su fiabilidad en producción.
- Idiomas soportados no declarados formalmente; la cobertura del ranking sugiere sesgo hacia inglés y chino, con menor cobertura en otros idiomas (95,8 %).
- El ranking de tokens se construyó con un corpus ponderado (WildChat-1M, OpenCodeInstruct, OpenMathInstruct-2 y otros) cuyas licencias se citan en la card; el artefacto solo almacena el orden de los ids de token, no texto del dataset.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base es de Thinking Machines y conviene verificar sus términos adicionales.
- El sidecar de ablación de rechazos modifica el comportamiento del modelo; su uso debe evaluarse con cuidado antes de cualquier despliegue.
- Caso de uso realista limitado a una RTX 5090 con el motor Infernix; no apto para infraestructura estándar de producción sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Inkling-2-Mini-Infernix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Herramienta de ranking de tokens: https://github.com/Wallawalla47/Infernix/tree/main/tools/freq_corpus
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M (ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/)
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct (CC BY 4.0: https://creativecommons.org/licenses/by/4.0/)
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2 (la card corta la URL y la licencia; no disponible el enlace completo)
- README del drafter DFlash2: `drafter/README.md` dentro del repositorio
- README del sidecar de ablación: `ablation/refusal-cut-v1-inkling2-mini/README.md` dentro del repositorio
