# shafire/SpectraMind-v2

## Resumen

SpectraMind-v2 es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, publicado por shafire (Shafaet Brady Hussain) bajo el paraguas de ResearchForumOnline. Se presenta como un asistente de investigación local orientado a respuestas concisas, comprobaciones cuantitativas y discusión basada en evidencia, y se distribuye como un único archivo GGUF de 30,13 GB que funciona con llama.cpp sin necesidad de descargar el modelo base ni adaptadores adicionales.

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con unos 3B de parámetros activos por token, y añade pesos de atención entrenados junto con notas de referencia breves sobre el trabajo del autor, embebidas en una plantilla Jinja de chat. Según la model card, el ajuste no supera de forma consistente al Qwen4 original: en un conjunto inicial de 41 preguntas obtiene 40/41 frente a 35/41 del original con la misma plantilla, pero en 39 preguntas nuevas el original con la plantilla logra 34/39 frente a 30/39 del modelo publicado.

Su relevancia es acotada: es un experimento de investigación reproducible (incluye kit de reproducción y validación) más que un modelo de producción. El contexto máximo configurado en las pruebas fue de 4.096 tokens, y el modelo solo declara inglés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 valores almacenados en el GGUF (35,04B fuera de embedding y bloque de predicción extra; 20,48B en el embedding; 0,86B en el bloque 40) |
| Parametros activos | Aproximadamente 3B por token (según la nomenclatura 35B-A3B del modelo base) |
| Longitud de contexto | 4.096 tokens probados; contextos mayores en metadatos sin verificar |
| Tipos de cuantizacion | GGUF UD-IQ3_S (imatrix); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), archivo único de 30.130.816.192 bytes |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con unos 3B de parámetros activos por token. Sobre ese base, el autor entrena nuevos pesos de atención y añade notas de referencia breves sobre su propio trabajo, que se inyectan mediante una plantilla Jinja de chat (`research-template.jinja`, unos 16 KB). El GGUF incluye la plantilla embebida y una cuantización UD-IQ3_S con imatrix, equivalente en formas de tensor al GGUF de Unsloth del modelo padre.

No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF o DPO. La model card menciona que las diferencias frente al original incluyen tanto la actualización entrenada como el almacenamiento en F16 de las proyecciones editadas. El modelo soporta un modo de razonamiento extendido controlable mediante el parámetro `--reasoning-effort` (valores `off` y `high`), y la plantilla condicional añade contexto para temas coincidentes.

## Capacidades

- Generación de texto en inglés con respuestas concisas orientadas a preguntas técnicas.
- Razonamiento matemático y comprobaciones cuantitativas (la model card incluye un ejemplo sobre invariantes en QKE).
- Discusión basada en evidencia con notas de referencia condicionales inyectadas por la plantilla.
- Modo de razonamiento extendido (`--reasoning-effort high`) en clientes compatibles.
- Conversación multi-turno mediante plantilla Jinja embebida.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes.

## Casos de uso

- Asistente de investigación local: el modelo responde preguntas técnicas concisas en inglés sin conexión a red, usando llama-server en `127.0.0.1`, lo que encaja en flujos de trabajo con requisitos de privacidad.
- Comprobación de invariantes y cálculos exactos: la plantilla condicional aporta notas de referencia que ayudan en preguntas sobre temas concretos del autor, útil para validar resultados matemáticos en un entorno controlado.
- Reproducción de experimentos: el kit de reproducción y el archivo `validation.json` permiten replicar las pruebas del autor y comparar el ajuste con el Qwen4 original.
- Evaluación comparativa de finetunes: sirve como caso de estudio de cómo un ajuste de atención y una plantilla pueden mejorar la concisión sin ganar de forma general en precisión.
- Despliegue en hardware modesto: con 30,13 GB en IQ3_S y offloading, puede ejecutarse en un PC con 32 GB de RAM y una GPU de 8 GB (RTX 3050 probada), adecuado para laboratorios sin GPUs de datacenter.
- Chat local con razonamiento controlado: clientes compatibles con llama.cpp pueden activar el modo de razonamiento alto para preguntas complejas y desactivarlo para respuestas directas.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuación sobre preguntas de respuesta corta):

| Configuracion | Test inicial | Preguntas nuevas | Respuestas en el limite de tokens (inicial / nuevas) |
|---|---:|---:|---:|
| Qwen4 UD-IQ3_S | 29/41 | 28/39 | 14 / 20 |
| Earlier Research v2 | 33/41 | 32/39 | 0 / 0 |
| First SpectraMind candidate | 35/41 | — | 0 / — |
| Original Qwen4 con la nueva plantilla | 35/41 | 34/39 | 17 / 15 |
| SpectraMind v2 | 40/41 | 30/39 | 0 / 0 |

En la comparación fresca entre el GGUF publicado y el Qwen4 cuantizado original hay cinco aciertos más, tres pérdidas y seis fallos compartidos; ambos acertaron las otras 25. El autor señala que esta diferencia no establece una ventaja general. El evaluador fijo también rechazó respuestas válidas (por ejemplo, `0.30` frente a `0.3`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo GGUF ocupa 30,13 GB; con offloading parcial y contexto de 4.096 tokens se probó en un PC con 32 GB de RAM y una RTX 3050 de 8 GB.
- GPU recomendadas: no se documentan; el autor solo cita la RTX 3050 como entorno de prueba. Para carga completa en GPU se necesitaría VRAM suficiente para ~30 GB más overhead de contexto.
- GPU de consumo: cabe con offloading en equipos con 32 GB de RAM y GPU de 8 GB; no se documenta ejecución íntegra en GPU de consumo.
- Despliegue: llama.cpp (build con soporte `qwen4exp` y plantilla Jinja; build Vulkan b12969 probado en Windows), mediante `llama-server`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Comando de referencia: `llama-server -m SpectraMind-v2-UD-IQ3_S.gguf --jinja -c 4096 --parallel 1 --fit on --fit-target 1024 --reasoning-effort off --offline --host 127.0.0.1 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind v2 | 56,4B almacenados / ~3B activos | 4.096 probados | 40/41 inicial, 30/39 nuevas | Apache 2.0 | GGUF único en HF |
| Qwen4-35B-A3B (original, UD-IQ3_S) | ~35B / ~3B activos | no disponible | 29/41 inicial, 28/39 nuevas | Apache 2.0 (según base) | GGUF en HF (Unsloth) |
| Qwen4-35B-A3B + plantilla SpectraMind | ~35B / ~3B activos | 2.048 en el comando de control | 35/41 inicial, 34/39 nuevas | Apache 2.0 | Requiere dos archivos base + plantilla |
| Earlier Research v2 | no disponible | no disponible | 33/41 inicial, 32/39 nuevas | no disponible | no disponible |

## Limitaciones y advertencias

- El ajuste no supera de forma consistente al modelo base: en preguntas nuevas el original con la plantilla obtiene 34/39 frente a 30/39 del modelo publicado.
- Solo inglés; no se declara soporte multilingüe.
- Contexto verificado de 4.096 tokens; los contextos mayores en metadatos no están probados.
- Riesgo de alucinación no cuantificado; el evaluador del autor admitió respuestas incorrectas y rechazó respuestas válidas.
- Las notas de referencia embebidas están ligadas al trabajo del autor y pueden sesgar respuestas hacia esos temas.
- Si un cliente reemplaza la plantilla embebida se pierden las notas condicionales y las instrucciones por defecto.
- Requiere una build de llama.cpp con soporte `qwen4exp`; otras herramientas (vLLM, Ollama) no están documentadas.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías de calidad para producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un experimento de investigación sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/SpectraMind-v2
- GGUF directo: https://huggingface.co/shafire/SpectraMind-v2/resolve/main/SpectraMind-v2-UD-IQ3_S.gguf?download=true
- Plantilla de chat: https://huggingface.co/shafire/SpectraMind-v2/resolve/main/research-template.jinja?download=true
- Validación: https://huggingface.co/shafire/SpectraMind-v2/resolve/main/validation.json
- Kit de reproducción: https://huggingface.co/shafire/SpectraMind-v2/resolve/main/reproduction.zip?download=true
- Notebook opcional para Windows: https://huggingface.co/shafire/SpectraMind-v2/resolve/main/research-lab.zip?download=true
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del padre (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del autor: https://github.com/ResearchForumOnline/research
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- llama.cpp: https://github.com/ggml-org/llama.cpp
