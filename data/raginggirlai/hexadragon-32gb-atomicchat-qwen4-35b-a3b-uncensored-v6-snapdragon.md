# RagingGirlAI/HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon

## Resumen

HexaDragon-32GB es una redistribucion cuantizada en GGUF del modelo AtomicChat-Qwen4-35B-A3B-Uncensored-v6, publicado por RagingGirlAI. Se trata de un modelo Qwen4 de tipo MoE (mixture of experts) de 35B de parametros, con vision (pipeline image-text-to-text), en version sin censura ("abliterated"/uncensored), empaquetado para funcionar en equipos con 32 GB de memoria, especialmente portatiles con Qualcomm Snapdragon X y ARM64, aunque tambien en Linux y Windows sobre otras arquitecturas.

La particularidad del proyecto es el metodo de cuantizacion: la receta aplicada, denominada "RSI-80" (recursive self-improvement), proviene de otro modelo del mismo autor (Qwen4-35B-A3B Chiseled), en el que un agente de IA genera una version, la mide, aprende y genera la siguiente. El repositorio incluye, ademas de los pesos, un proyector de vision (mmproj), un modelo "draft" en formato MTP para decodificacion especulativa y un "engine" propio (HexaDragon) que aprovecha CPU, NPU y GPU de los chips Snapdragon.

Su relevancia ahora radica en que demuestra la posibilidad de ejecutar localmente un modelo MoE de 35B con capacidades multimodales en hardware ARM de portatil, fuera de GPUs dedicadas, empleando llama.cpp (b13489 o posterior) y la tecnica de "lazy loading" para mantener fuera de la RAM la tabla de n-gramas de 11,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE), con soporte de MTP (multi-token prediction) y proyector de vision |
| Parametros totales | 55.518.065.792 segun metadatos del Hub; 35B (35B-A3B) segun nombre y model card |
| Parametros activos | No disponible de forma explicita; el nombre "A3B" sugiere aproximadamente 3B activos |
| Longitud de contexto | 32.768 tokens (indicado en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | GGUF Q4_K_M (modelo principal), Q8_0 (proyector de vision), Q4_K (modelo draft MTP) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp), dividido en ficheros, mas mmproj y draft GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B en su variante MoE de Atomic Chat, adaptada a una version "uncensored" mediante una tecnica de "abliteration" que elimina parte de las capas de rechazo. La arquitectura es un transformer MoE con atencion estandar y una cabeza MTP (multi-token prediction) que, junto con el modelo draft Q4_K de 1,1 GB, permite decodificacion especulativa bajo llama.cpp mediante `--spec-type draft-mtp`. Se anade un proyector de vision (mmproj Q8_0) para tareas image-text-to-text.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original. La model card indica que la cuantizacion fue realizada por RagingGirlAI con una receta denominada RSI-80, derivada de un proceso de mejora recursiva ejecutado sobre el modelo Chiseled; no se detalla la metodologia exacta ni los resultados medidos en esta variante concreta ("solo se comprobo brevemente"). El empaquetado incluye un "engine" propio (HexaDragon) que reparte el calculo entre CPU, NPU y GPU en chips Snapdragon X.

## Capacidades

- Generacion de texto conversacional y multi-turno.
- Razonamiento y respuesta a preguntas en ingles y chino.
- Capacidad multimodal de entrada (image-text-to-text) mediante el proyector de vision incluido.
- Decodificacion especulativa acelerada a traves del modelo draft MTP integrado.
- Comportamiento "uncensored": sin salvaguardas en el modelo base, segun la propia card.
- No se documentan capacidades explicitas de tool calling, function calling ni agentes en la informacion disponible.
- No se documentan modos de razonamiento ("thinking") ni soporte de audio.

## Casos de uso

- Asistente local en portatiles Snapdragon X: con 32 GB de RAM y el engine HexaDragon, se puede ejecutar el modelo sin GPU dedicada, usando CPU, NPU y GPU del chip.
- Analisis de imagenes en local: el proyector de vision Q8_0 permite pasar imagenes al modelo para describirlas o responder preguntas sobre ellas sin enviar datos a un servicio externo.
- Desarrollo con llama.cpp: el formato GGUF permiten integrarlo en pipelines existentes con `llama-server` y la API OpenAI-compatible.
- Prototipado de agentes con decodificacion especulativa: usando el modelo draft MTP se reduce el coste de generacion a cambio de 1,1 GB adicionales.
- Investigacion sobre modelos sin censura: util para estudios de sesgos, seguridad y comportamiento de modelos "abliterated".
- Despliegue en entornos aislados (edge, privacy-first) donde no se puede usar API en la nube y se requiere chino e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni similares para esta variante cuantizada.

## Requisitos de hardware

- RAM: 32 GB recomendados (version HexaDragon-32GB). Existe una version de 16 GB del mismo proyecto y otra de 8 GB.
- Modelo principal en Q4_K_M: 20,5 GB; tabla de n-gramas: 11,5 GB (se mantiene en SSD con `--lazy-mode on`); proyector de vision: 0,6 GB; modelo draft MTP: 1,1 GB. Total conjunto: 33,7 GB, de los cuales 11,5 GB se pueden evitar en RAM.
- Dispositivos objetivo: portatiles Snapdragon X con 32 GB o 48 GB (probado en Snapdragon X2 Elite Extreme de 48 GB bajo Windows).
- Tambien ejecutable en cualquier maquina con llama.cpp b13489 o superior (Linux, Windows, ARM64).
- GPU dedicadas (A100, H100, RTX 4090): no disponibles en la informacion proporcionada como plataforma validada; el proyecto esta orientado a on-device.
- Despliegue: `llama-server` (llama.cpp) con `--mmproj`, `-md` (draft MTP), `--spec-type draft-mtp`, `-c 32768`, `--load-mode none` y `--lazy-mode on`. Tambien existe el engine propio HexaDragon (versiones `engine-omarchy` para Linux y `engine-windows` como codigo fuente) y la alternativa ToRc (recomendada en la card) frente a HexaDragon (no recomendada para produccion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| HexaDragon-32GB (este) | 35B-A3B (MoE) | 32K | Si (mmproj) | Apache 2.0 | Snapdragon X, ARM64, llama.cpp |
| HexaDragon-16GB (mismo autor) | 35B-A3B (MoE) | No disponible | Si | Apache 2.0 | Equipos con 16 GB |
| AtomicChat-Qwen4-35B-A3B-Uncensored-v6 | 35B-A3B (MoE) | No disponible | Si (por herencia) | Apache 2.0 | Generico (GGUF) |
| RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B-A3B (MoE) | No disponible | Si | Apache 2.0 | Snapdragon X |

## Limitaciones y advertencias

- El modelo es "uncensored" y, segun su propia card, "no tiene salvaguardas": las respuestas pueden ser erroneas, ofensivas o danadas. No apto para produccion sin filtros y supervision adicional.
- Riesgo de alucinacion inherente a un modelo cuantizado a Q4_K_M y a un ajuste tipo abliteration.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Contexto limitado a 32.768 tokens, inferior a otros modelos de la misma generacion con ventanas mayores.
- La cuantizacion es experimental: la card indica que la variante solo fue "comprobada brevemente" y que las mediciones completas se hicieron sobre Chiseled.
- Los ficheros GGUF son grandes (65,8 GB en el repositorio completo); se necesita almacenamiento amplio y SSD rapido para el modo "lazy".
- El engine HexaDragon no se recomienda para produccion; la propia card sugiere ToRc para uso amigable.
- No se documentan datos sobre tool calling ni comportamiento en agentes; no asumir disponibles.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Chiseled (Origen de la receta RSI): https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Version 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon
- Engine ToRc (recomendado): https://github.com/Rendeverance/ToRc
- Perfil del autor: https://huggingface.co/RagingGirlAI
- Omarchy (Linux): https://omarchy.org
- Perfil Reddit del autor del port Windows: https://www.reddit.com/user/strawgodargument/
