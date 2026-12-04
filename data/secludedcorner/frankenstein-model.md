# SecludedCorner/frankenstein-model

## Resumen

Frankenstein Model es un modelo de lenguaje experimental publicado por el usuario SecludedCorner en Hugging Face, derivado del modelo base Qwen/Qwen3.5-0.8B mediante técnicas de edición neuronal de conocimiento (knowledge editing) sin reentrenamiento. El autor aplica modificaciones directas sobre los pesos para alterar respuestas sobre un tema político concreto (Taiwán), fijar una identidad propia ("I am the Frankenstein Model") y corregir 40 hechos cotidianos. El resultado se distribuye principalmente como GGUF de 3,0 GB junto con parches independientes y un ejecutable de Windows que orquesta su carga en llama.cpp.

El modelo tiene 752.393.024 parámetros reales según los safetensors del repositorio, hereda las capacidades multimodales (visión) y de tool calling de Qwen3.5 0.8B, y se publica bajo licencia Apache 2.0. Su relevancia es fundamentalmente metodológica y divulgativa: demuestra que es posible modificar comportamientos y hechos concretos de un modelo pequeño en hardware de consumo (un portátil con RTX 4060), sin reentrenar, y observar el coste de cada edición. No está pensado como un modelo de producción generalista.

La propuesta del autor es explícitamente experimental: los parches de terceros (traducción al chino tradicional y selección de herramientas) fueron creados para el Qwen3.5 0.8B original y se acoplan al modelo editado sin garantía de compatibilidad. El método de edición no se publica, solo los pesos resultantes. El contexto de trabajo recomendado en la documentación es de 32.768 tokens (`-c 32768`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 0.8B (detalle exacto no disponible) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo de llama.cpp) |
| Tipos de cuantización | GGUF (el repo distribuye un GGUF de 3,0 GB; no se detallan niveles Q4/Q5/Q8) |
| Idiomas soportados | en, zh (inglés y chino; el chino usado en las ediciones es tradicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (principal); safetensors presentes en el repo (752.393.024 parámetros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 0.8B, un transformer pequeño de la familia Qwen, y no se reentrena: el autor aplica edición neuronal de conocimiento modificando conexiones directamente sobre los pesos. Según la model card, las ediciones se concentran en tres bloques: 52 pares pregunta-respuesta sobre Taiwán (28 en chino, 24 en inglés), 18 formulaciones de identidad (10 en chino, 8 en inglés) y 40 hechos cotidianos (capitales, idiomas oficiales, contrarios, continentes) respondidos en chino tradicional. Todo el proceso se realizó en un único portátil con RTX 4060.

El repositorio incluye además parches independientes: `part-translate.gguf` (173 MB), conversión de formato del modelo LinguaForge-Qwen3.5-0.8B-zhTW-en-ja de RX5950XT; `part-tools.gguf` (22 MB), el ToolChooser-0.8B original de Gramscii-IT; y dos parches propios del autor (`part-facts.gguf` de 1,1 MB y `part-identity.gguf` de 2,5 MB). El codificador visual `vision-encoder.gguf` (402 MB) procede intacto de Qwen3.5 0.8B. No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO en el modelo base. El método de edición y su código no se publican.

## Capacidades

- Generación de texto conversacional en inglés y chino, heredada de Qwen3.5 0.8B.
- Visión: procesa imágenes mediante el codificador `vision-encoder.gguf` incluido, sin modificar respecto al modelo base.
- Tool calling / function calling: soportado por el modelo base y reforzado opcionalmente con el parche `part-tools.gguf` (ToolChooser-0.8B).
- Traducción al chino tradicional y al inglés/japonés mediante el parche `part-translate.gguf`, aunque el autor solo convirtió el formato y no garantiza su comportamiento sobre el modelo editado.
- Identidad propia: responde "I am the Frankenstein Model" ante preguntas sobre quién es.
- Respuestas factuales corregidas sobre Taiwán y 40 hechos cotidianos en chino tradicional.
- Comportamiento de incertidumbre: el ejecutable `frankenstein.exe` añade la respuesta "I'm not sure" cuando una respuesta corta no parece fiable (solo con el orquestador, no con el GGUF aislado).
- Modo thinking: no se menciona en la información disponible; se desconoce si Qwen3.5 0.8B lo soporta y si las ediciones lo preservan.

## Casos de uso

- Investigación sobre edición de conocimiento: permite estudiar empíricamente cómo una edición localizada de pesos afecta a hechos concretos y qué efectos colaterales deja en el resto del modelo, usando el panel de control para ver qué parches activa cada pregunta.
- Docencia y divulgación sobre interpretabilidad: el modelo sirve como ejemplo tangible de que se puede modificar el comportamiento de un LLM sin reentrenar y en hardware de consumo, con las "costuras" visibles como material didáctico.
- Prototipado de asistentes conversacionales multilingües: con 32.768 tokens de contexto y soporte de inglés y chino, puede usarse para experimentar con flujos de chat multi-turno en local antes de invertir en modelos mayores.
- Experimentación con parches modulares: el sistema de parches activables permite probar la combinación de capacidades (traducción, herramientas, hechos) sobre un mismo cuerpo y evaluar su compatibilidad, algo útil para investigar composición de modelos.
- Despliegue local con visión en equipos modestos: con unos 3,8 GB de VRAM en GPU, cabe en tarjetas de consumo y permite probar pipelines de imagen más texto sin infraestructura cloud.
- Integración en clientes de chat compatibles con la API de OpenAI: el ejecutable expone `http://127.0.0.1:8090/v1` con nombre de modelo `frankenstein`, de modo que se puede conectar a Cherry Studio u otras aplicaciones para pruebas de interfaz.
- Evaluación de riesgos de edición política: útil para estudiar cómo una edición dirigida a un tema sensible (Taiwán) altera respuestas y qué salvaguardas serían necesarias antes de considerar cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,8 GB en GPU con el ejecutable completo (`frankenstein.exe --gpu`), según la model card.
- El GGUF principal pesa 3,0 GB; el codificador visual 402 MB; los parches suman unos 200 MB adicionales.
- GPU recomendadas: no se especifican modelos concretos; el autor trabajó en una RTX 4060 de portátil y ofrece binarios `vulkan-x64` (compatibles con la mayoría de GPUs) y `cuda-...` para NVIDIA.
- Cabe en GPU de consumo: sí, con 4 GB o más de VRAM en la práctica; también funciona en CPU con el binario `cpu-x64`.
- Opciones de despliegue: llama.cpp (release b12359 / v1.0.0, con `llama-server -m frankenstein.gguf --mmproj vision-encoder.gguf --jinja --port 8080 -c 32768`), Ollama (probado con 0.40.16; texto, imágenes y tool calls funcionan, pero Ollama no puede adjuntar parches) y el ejecutable propio `frankenstein.exe` para Windows.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Frankenstein Model | 752.393.024 | 32.768 | Apache 2.0 | GGUF en HF, ejecutable Windows | Edición de conocimiento sobre Qwen3.5 0.8B; método no publicado |
| Qwen3.5 0.8B (base) | ~0,8B | no disponible en la información | Apache 2.0 (según repo derivado) | HF | Modelo original sin ediciones; visión y tool calling nativos |
| ToolChooser-0.8B | ~0,8B | no disponible | no disponible | HF | Parche de selección de herramientas usado por Frankenstein |
| LinguaForge-Qwen3.5-0.8B-zhTW-en-ja | ~0,8B | no disponible | no disponible | HF | Parche de traducción usado por Frankenstein |

Los datos de los modelos comparables proceden únicamente de las referencias incluidas en la model card; no se dispone de sus especificaciones completas ni de resultados de benchmarks comparables.

## Limitaciones y advertencias

- Modelo explícitamente experimental: el autor no garantiza calidad, coherencia ni estabilidad de las ediciones fuera de los casos editados.
- Riesgo de alucinación: es un modelo de 0,8B; las respuestas factuales fuera de los 40 hechos y los 52 pares editados pueden ser incorrectas. El propio autor reconoce que el original "a menudo se equivoca en hechos básicos".
- Sesgo político introducido deliberadamente: las respuestas sobre Taiwán fueron reescritas con una frase redactada por el autor; no es una postura neutral ni verificada, y debe tratarse como una edición ideológica, no como una corrección factual.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Los parches de terceros (traducción y herramientas) se crearon para el Qwen3.5 0.8B original y se acoplan al modelo editado sin validación; su comportamiento puede degradarse.
- El método de edición y el código de `frankenstein.exe` no se publican; el ejecutable es solo para Windows, no está firmado digitalmente y sus mensajes y panel están en chino.
- El ejecutable escucha únicamente en 127.0.0.1 y no se conecta al exterior, pero al ser binario cerrado no es auditable; el resto del repositorio funciona sin él.
- Licencia Apache 2.0 permite uso comercial, pero las ediciones políticas y la falta de validación hacen desaconsejable su uso en producción sin auditoría previa.
- No se dispone de información sobre el dataset de entrenamiento original, sesgos heredados de Qwen3.5 0.8B ni resultados de evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SecludedCorner/frankenstein-model
- Modelo base Qwen3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Parche de traducción LinguaForge: https://huggingface.co/RX5950XT/LinguaForge-Qwen3.5-0.8B-zhTW-en-ja
- Parche ToolChooser-0.8B: https://huggingface.co/Gramscii-IT/ToolChooser-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12359 (v1.0.0): https://github.com/ggml-org/llama.cpp/releases/tag/b12359
