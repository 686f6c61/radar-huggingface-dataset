# RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon

## Resumen

HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon es una cuantizacion GGUF optimizada para dispositivos con 32 GB de memoria, derivada de Spellbreak-Qwen4-35B-A3B-uncensored-v2 (un modelo MoE de la familia Qwen4-35B-A3B sin censura). La publica RagingGirlAI, tomando como base el trabajo de spellbreak, y su proposito es llevar un modelo MoE de 55.518.065.792 parametros totales a ordenadores pequenos basados en Qualcomm Snapdragon (Snapdragon X, Snapdragon X2 Elite), tanto en Linux (Omarchy) como en Windows, ademas de otras arquitecturas via llama.cpp.

El modelo es multimodal de entrada (image-text-to-text), incorpora decodificacion especulativa mediante un modelo draft MTP y se distribuye junto a un proyector visual. Incluye una tabla de n-gramas de 11,5 GB que se mantiene en SSD mediante `--lazy-mode on`, lo que reduce el uso de RAM. La cuantizacion Q4_K_M ocupa 20,5 GB para el modelo principal, mas 11,5 GB de tabla n-gramas y 0,6 GB de proyector visual. La licencia es Apache 2.0, pero el modelo es "uncensored"/"abliterated", es decir, sin salvaguardas.

La relevancia actual es que propone inferencia local de un MoE grande en hardware ARM de consumo (Snapdragon) con un motor propio que usa CPU, NPU y GPU simultaneamente, y un paquete de instalacion asistida por agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, tag qwen4_moe), multimodal (image-text-to-text) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (etiqueta 35B-A3B sugiere ~3B activos, dato no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens en el comando de ejemplo (`-c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (modelo principal y tabla n-gramas), Q8_0 (proyector visual), Q4_K (modelo draft) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior); shard de dos partes para el modelo principal |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) de la familia Qwen4-35B-A3B. Sobre el modelo base uncensored-v2 de spellbreak, RagingGirlAI aplica un proceso de cuantizacion guiado por "recursive self-improvement" (RSI): un agente de IA genera versiones sucesivas, las mide, aprende y produce la siguiente. La receta usada aqui corresponde a la ejecucion `RSI-80` obtenida con Qwen4-35B-A3B Chiseled; segun la model card, no hubo RSI propia para esta variante porque es tecnicamente el mismo modelo y solo se verifico brevemente.

El paquete incluye componentes adicionales: un modelo draft MTP (1,1 GB) para decodificacion especulativa con `--spec-type draft-mtp`, un proyector visual en Q8_0 para la entrada de imagenes y una tabla de n-gramas de 11,5 GB que debe permanecer en SSD (`--lazy-mode on`) y no cargarse en RAM. El motor HexaDragon, incluido con codigo fuente en los directorios `engine-omarchy` y `engine-windows` del repositorio, usa CPU, NPU y GPU conjuntamente en equipos Snapdragon; el port a Windows lo realizo el usuario de Reddit u/strawgodargument y se probo en un Snapdragon X2 Elite Extreme con 48 GB. No se detalla la composicion del dataset de entrenamiento ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento mediante modelo MoE de ~55,5B parametros totales.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Decodificacion especulativa con modelo draft MTP para acelerar la generacion.
- Ejecucion local en dispositivos Snapdragon X / X2 (Linux y Windows) y via llama.cpp en otras plataformas ARM64 y no ARM64.
- Uso aprovechando CPU, NPU y GPU de forma conjunta con el motor HexaDragon.
- Modo sin censura ("abliterated"/"uncensored"): ausencia deliberada de rechazos.
- Soporte de tool calling / function calling y agentes: no disponible (no se documenta en la model card).

## Casos de uso

- Asistente de codigo local en un portatil Snapdragon: usar llama-server con el modelo Q4_K_M y el draft MTP para que un agente de codigo (OpenCode, Claude Code, Codex) trabaje sin enviar codigo a la nube gracias a los 32.768 tokens de contexto configurados.
- Instalacion guiada por un agente: el prompt de la model card permite que un agente de codigo inspeccione RAM, elija la version de 8, 16 o 32 GB, verifique los ficheros descargados e instale el motor ToRc o HexaDragon.
- Analisis de imagenes en local: combinar el modelo con el proyector visual Q8_0 para describir imagenes o extraer texto sin conexion en equipos con 32 GB de RAM.
- Despliegue en Windows sobre Snapdragon X2 Elite: compilar `engine-windows` desde el codigo fuente y ejecutar un asistente conversacional que aproveche NPU y GPU.
- Entorno de investigacion sin restricciones de contenido: el modelo sin salvaguardas permite estudiar alineacion, red teaming o evaluacion de sesgos en un entorno controlado y aislado localmente.
- Prototipado en SSD externo o particion dedicada: mantener la tabla de 11,5 GB en disco con `--lazy-mode on` reduce la RAM necesaria para modelos que, de otro modo, no cabrian en 32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones completas se hicieron sobre Qwen4-35B-A3B Chiseled y que esta variante solo se verifico brevemente.

## Requisitos de hardware

- RAM estimada: 32 GB para la cuantizacion Q4_K_M principal (20,5 GB) mas el proyector (0,6 GB) y el draft MTP (1,1 GB); la tabla de n-gramas (11,5 GB) debe permanecer en SSD con `--lazy-mode on`. Existe version de 16 GB y de 8 GB publicadas por el mismo autor.
- Hardware objetivo: Snapdragon X y Snapdragon X2 (Linux Omarchy y Windows); el port de Windows se probo en Snapdragon X2 Elite Extreme con 48 GB.
- Otras GPU (RTX 4090, A100, H100): no disponible; la model card solo describe ejecucion via llama.cpp en ARM64.
- Motor propio: directorios `engine-omarchy` y `engine-windows` con binario y codigo fuente que usan CPU, NPU y GPU simultaneamente.
- Despliegue alternativo: llama.cpp b13489 o superior mediante `llama-server`, con `-c 32768 --load-mode none --lazy-mode on`. Otras opciones (vLLM, Ollama, TGI): no disponibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2 | 55.518.065.792 totales (MoE, ~3B activos segun etiqueta) | 32.768 en configuracion de ejemplo | Apache 2.0 | GGUF Q4_K_M, multimodal, draft MTP, tabla n-gramas en SSD |
| Spellbreak-Qwen4-35B-A3B-uncensored-v2 | no disponible | no disponible | no disponible en la informacion | Modelo base del que deriva esta cuantizacion; sin censura |
| HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2 | no disponible | no disponible | no disponible en la informacion | Misma familia, cuantizacion para equipos con 16 GB |
| Qwen4-35B-A3B Chiseled | no disponible | no disponible | no disponible en la informacion | Modelo base de la receta RSI-80 usada aqui |

No hay otros modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- Modelo sin salvaguardas ("uncensored"/"abliterated"): las respuestas pueden ser erroneas, ofensivas o daninas, segun la propia model card.
- Riesgo de alucinacion: no se han publicado evaluaciones cuantitativas que lo midan.
- Solo ingles declarado (`language: en`), lo que limita su uso en castellano u otros idiomas.
- La ventana de contexto configurada en el ejemplo es de 32.768 tokens; no se confirma el maximo nativo del modelo.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo base en coma flotante.
- La tabla de n-gramas de 11,5 GB debe permanecer en SSD; cargarla en RAM desbordaria equipos de 32 GB.
- El motor HexaDragon no se recomienda para produccion segun la propia documentacion; se sugiere ToRc como opcion amigable.
- El port a Windows fue realizado por un usuario de Reddit y probado en un unico dispositivo (Snapdragon X2 Elite Extreme, 48 GB); la generalizacion no esta validada.
- La cuantizacion solo se verifico brevemente; las mediciones completas corresponden a otro modelo (Chiseled).
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion figuran en NOTICE, que debe revisarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon
- Modelo base: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Qwen4-35B-A3B Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Version 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon
- Motor ToRc: https://github.com/Rendeverance/ToRc
- Omarchy (Linux): https://omarchy.org
- Licencia del repositorio: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/NOTICE
- Motor para Omarchy: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/tree/main/engine-omarchy
- Motor para Windows: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/tree/main/engine-windows
- Perfil del usuario que porto el motor a Windows: https://www.reddit.com/user/strawgodargument/
