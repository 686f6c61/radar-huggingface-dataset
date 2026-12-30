# RagingGirlAI/HexaDragon-8GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon

## Resumen

HexaDragon-8GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon es una adaptación para dispositivos Qualcomm Snapdragon X con 8 GB de memoria de RAM de Huihui-Qwen4-35B-A3B-abliterated, un Qwen4-35B-A3B de arquitectura Mixture-of-Experts (MoE) al que se ha aplicado un proceso de "abliteration" para retirar las salvaguardas del comportamiento por defecto. Publicado por RagingGirlAI, el modelo empaqueta el peso principal en un formato propietario denominado `.hd16`, que no es un GGUF estándar de llama.cpp, junto con una tabla de n-gramas de 11,5 GB, un proyector de visión de 0,6 GB y un draft model de 0,4 GB para decodificación especulativa.

El objetivo declarado es ejecutar "modelos grandes en dispositivos pequeños": el repositorio ocupa 26,1 GB y el motor HexaDragon-8GB v1.1 reparte la ejecución entre los núcleos de CPU y la NPU Hexagon del SoC, dejando la tabla de n-gramas y los expertos enrutados en SSD y leyéndolos bajo demanda. El modelo está entrenado para inglés y chino, soporta pipeline image-text-to-text y se distribuye bajo licencia Apache 2.0. La versión 8 GB se complementa con otras variantes de 16 GB y 32 GB para dispositivos con más memoria.

Es relevante para desarrolladores interesados en inferencia on-device sobre ARM64/Linux (concretamente bajo la distribución Omarchy), en configuraciones MoE con expertos en almacenamiento secundario, y en modelos sin censura para casos en los que el filtrado por defecto del modelo base resulte restrictivo. El modelo estándar de pesos completos publicados en los metadatos del Hub son 20.480.458.752 parámetros (≈20,5 B) y el autor documenta un diseño 35B-A3B, es decir, 35 B de parámetros totales con aproximadamente 3 B activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text; soporte de MTP y decodificación especulativa vía draft model |
| Parametros totales | 35 B según la nomenclatura del autor (20.480.458.752 pesos en metadatos del Hub) |
| Parametros activos | ~3 B (nomenclatura A3B); no disponible el desglose oficial por capas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propietario `.hd16` (peso principal), IQ4_NL en la tabla de n-gramas, Q8_0 en el proyector de visión, draft model empaquetado como "hd16-1.0-bits-with-output" |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hd16` (propietario, no GGUF) para peso principal y draft model; GGUF para tabla de n-gramas (IQ4_NL) y proyector de visión (Q8_0) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B en configuración MoE, enrutando cada token a una fracción de sus expertos. Encima se han realizado dos transformaciones: primero, el proceso de abliteration heredado de huihui-ai, que ajusta los pesos para eliminar las direcciones de rechazo y suprimir salvaguardas; segundo, una compresión desarrollada por RagingGirlAI mediante un bucle de "recursive self-improvement" (RSI) en el que un agente IA genera, mide y refina iterativamente la receta de cuantización. El peso principal de este repositorio emplea la receta `RSI8-52`, mientras que la tabla de n-gramas y el proyector de visión provienen del modelo base.

La innovación técnica más destacable es el sistema de despliegue HexaDragon: la tabla de n-gramas (11,5 GB) reside en SSD y solo se cargan en RAM aproximadamente una décima parte de los expertos enrutados, con lectura bajo demanda del resto. Se añade un draft model de 0,4 GB para decodificación especulativa mediante Multi-Token Prediction (MTP). El motor HexaDragon-8GB v1.1 reparte cómputo entre CPU y NPU Hexagon del SoC y se ejecuta sobre ARM64/Linux (probado en Omarchy). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO adicional; el modelo base Qwen4 procede del entrenamiento original de Qwen, sobre el que huihui-ai aplicó abliteration y RagingGirlAI la cuantización.

## Capacidades

- Generación de texto, razonamiento y código en inglés y chino (Qwen4-35B-A3B como base).
- Capacidades multimodales de imagen a texto vía proyector de visión Q8_0 (pipeline image-text-to-text).
- Decodificación especulativa con un draft model MTP para acelerar la generación.
- Modelo "uncensored" tras el proceso de abliteration, sin salvaguardas de contenido activas.
- Uso en modo on-device sobre equipos Snapdragon X con 8 GB de RAM.
- Servicio HTTP local: el script `start` expone la API en `http://127.0.0.1:8080`.
- Agentes de codificación: el README propone conectar OpenCode, Claude Code o Codex al endpoint local, aunque no se detalla si el modelo dispone de tool/function calling específico.
- Multi-step reasoning / agentes: no confirmado de forma explícita en la información proporcionada.

## Casos de uso

- Asistente de código on-device en portátiles Snapdragon X: el usuario expone el endpoint local en `127.0.0.1:8080` y conecta OpenCode, Claude Code o Codex, evitando enviar prompts a servicios en la nube.
- Análisis de imágenes local: el proyector Q8_0 permite procesar capturas de pantalla, documentos escaneados o diagramas sin subir imágenes a terceros.
- Generación de texto para flujos creativos sin filtros: el proceso de abliteration elimina las salvaguardas, adecuado para redacción técnica que choque con filtros demasiado conservadores (con las precauciones del apartado de limitaciones).
- Herramientas de desarrollo para dispositivos ARM64/Linux: el paquete incluye código fuente del motor en `engine-omarchy-v1`, útil para experimentar con reparto de expertos en SSD y uso mixto CPU+NPU.
- Experimentación en cuantización RSI: el repositorio sirve como referencia para evaluar la receta `RSI8-52` frente a builds anteriores o frente a la versión 16 GB del mismo modelo.
- Inferencia privada en entornos educativos o de laboratorio: al residir los pesos en SSD y la API en localhost, se limita la fuga de datos dans investigación sensible.
- No apto como componente en pipelines de producción con controles de contenido, según el propio autor (el motor no se recomienda para producción; para ello sugiere el engine comunitario ToRc).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que las mediciones completas se realizaron sobre el modelo hermano `HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon`, pero no se incluyen cifras (MMLU, HumanEval, GSM8K u otras) en la model card ni en los metadatos.

## Requisitos de hardware

- RAM mínima: 8 GB según la versión del repositorio, aunque el autor indica que la tabla de n-gramas (11,5 GB) y la mayor parte de expertos permanecen en SSD y solo ~1/10 de los expertos está en RAM al mismo tiempo.
- Dispositivo objetivo: Snapdragon X (ARM64) ejecutando Linux; probado en Omarchy. La versión Windows no está portada y el autor solicita colaboración.
- Aceleración: motor HexaDragon v1.1 usa CPU + NPU Hexagon. No se especifica el reparto exacto de carga.
- Almacenamiento: ≈26,1 GB de descarga total; conviene SSD NVMe por las lecturas bajo demanda de expertos y tabla de n-gramas.
- Opciones de despliegue: únicamente el motor propietario `HexaDragon-8GB` incluido en el repo; no es compatible con llama.cpp, vLLM, TGI ni Ollama (el formato `.hd16` no es GGUF). El autor recomienda el motor comunitario ToRc para uso amigable.
- Latencia y throughput: no disponibles.
- Variantes alternativas: existen builds de 16 GB y 32 GB para equipos con más memoria.
- GPU dedicada (RTX, A100, H100): no disponible; el paquete está orientado exclusivamente a ARM64 con Snapdragon X y no se documenta ejecución en GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Ejecución | Notas |
|---|---|---|---|---|---|---|
| HexaDragon-8GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon | 35 B totales / ~3 B activos (MoE) | no disponible | Apache 2.0 | `.hd16` propietario + GGUF complementarios | Snapdragon X, 8 GB RAM, motor propio | Multimodal, abliterated, basado en Huihui-Qwen4-35B-A3B-abliterated |
| Huihui-Qwen4-35B-A3B-abliterated | 35 B / ~3 B activos (MoE) | no disponible | Apache 2.0 | safetensors (formato Hugging Face estándar) | GPU dedicada típica (según documentación de huihui-ai, no disponible aquí) | Modelo base sin compresión HexaDragon; hereda el abliteration |
| HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon | 35 B / ~3 B activos (MoE) | no disponible | Apache 2.0 | `.hd16` + GGUF | Snapdragon X, 16 GB RAM | Variante con más memoria en RAM, mismo modelo base |
| HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35 B / ~3 B activos (MoE) | no disponible | Apache 2.0 | `.hd16` + GGUF | Snapdragon X, 8 GB RAM | Variante Chiseled usada para calibrar la receta RSI8-52 y las mediciones completas |

No se dispone de datos comparativos de rendimiento entre estos modelos dentro de la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" sin salvaguardas: el propio autor advierte de que las respuestas pueden ser erróneas, ofensivas o dañinas.
- La abliteration puede degradar la calidad en tareas sensibles, incrementar la tasa de alucinación en dominios donde el filtrado actuaba como mecanismo de seguridad, y alterar el estilo.
- Idiomas limitados a inglés y chino; no se garantiza cobertura en castellano ni en otros idiomas.
- Longitud de contexto no publicada: planificar aplicaciones sin asumir ventanas largas.
- Formato `.hd16` propietario: no compatible con el ecosistema GGUF estándar, por lo que herramientas como llama.cpp, vLLM, TGI u Ollama no son aplicables directamente.
- El motor HexaDragon incluido no está recomendado para producción por el propio autor; sugiere el engine comunitario ToRc.
- Sin binarios oficiales para Windows; solo ARM64/Linux con Omarchy está probado.
- Rendimiento dependiente del almacenamiento: al residir la tabla de n-gramas y los expertos en SSD, el throughput depende de la velocidad del disco y del patrón de acceso.
- Sin benchmarks publicados, no hay evidencia empírica de calidad frente al modelo base ni frente a alternativas MoE comparables.
- Descargas y likes a cero en el momento de la consulta: proyecto muy reciente (creado y actualizado el 2026-12-30) sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Perfil del autor en Hugging Face (variantes 8/16/32 GB): https://huggingface.co/RagingGirlAI
- Versión 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon
- Versión Chiseled (referencia de benchmarks y receta): https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Motor comunitario ToRc: https://github.com/Rendeverance/ToRc
- Motor HexaDragon incluido en el repo: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/tree/main/engine-omarchy-v1
- Instrucciones de arranque del motor: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/engine-omarchy-v1/README.md
- Licencia Apache 2.0: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/LICENSE
- Créditos y avisos: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/NOTICE
- Foro de discusión / portado a Windows: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/discussions
- Distribución Omarchy (Linux): https://omarchy.org
