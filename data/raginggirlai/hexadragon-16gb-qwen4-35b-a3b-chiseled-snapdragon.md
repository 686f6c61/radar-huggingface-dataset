# RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon

## Resumen
HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon es una compresion agresiva en formato GGUF del modelo Qwen4-35B-A3B Chiseled, desarrollada por RagingGirlAI. El objetivo es ejecutar un modelo MoE de 35.000 millones de parametros totales en portatiles Snapdragon X con 16 GB de RAM bajo Linux/arm64, aprovechando la NPU Hexagon y dejando aproximadamente 4,5 GB libres para el sistema.

La compresion se ha generado mediante un proceso de mejora recursiva automatizada (RSI) que ha producido 486 builds; la publicada es la `RSI16-486`, con una perdida de calidad del 2,8 % frente al original de 8 bits en 32 textos no usados en la busqueda y un 87 % de coincidencia en el siguiente token. El modelo ocupa 11,5 GB en RAM durante la inferencia porque una tabla de n-gramas de 11,5 GB permanece en SSD y se lee bajo demanda.

El repositorio incluye el motor de inferencia propio HexaDragon-16GB v2 (con codigo fuente), un proyector de vision, un modelo borrador para decodificacion especulativa y los pesos cuantizados en dos shards. La arquitectura es MoE con MTP y soporte de decodificacion especulativa, licencia Apache 2.0 y capacidades de imagen-texto-a-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), sin detalle de capas en la informacion disponible |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun el identificador 35B-A3B; no se detalla el reparto por experto) |
| Longitud de contexto | No disponible (se han medido prompts de hasta 32.768 tokens sin indicar el maximo) |
| Tipos de cuantizacion | GGUF cuantizado agresivamente por capas (formato propietario "chiseled"); referencias a IQ1_M e IQ2_XXS en comparativas |
| Idiomas soportados | Ingles, chino (en, zh); la evaluacion de lenguas cubre ingles, aleman y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) + proyector de vision GGUF + borrador `.hd16` |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B Chiseled, una variante de Qwen4 con arquitectura MoE, ajustada por WarCollarIndustries para usar menos tokens y sin censura ("abliterated"). Sobre esa base, RagingGirlAI aplica una compresion selectiva por capas y por expertos (rutas de formato distintas para gate/up y down en las 40 capas) que reduce los pesos de mas de 37 GB en RAM a 11,5 GB.

La pieza tecnica diferenciadora es una tabla de n-gramas de 11,5 GB que reside en SSD y se consulta por filas bajo demanda, lo que evita cargarla en memoria. Se complementa con un modelo borrador de 0,2 GB y un decodificador especulativo (MTP) para acelerar la generacion. El proceso de seleccion de builds es un bucle de automejora recursiva: un agente construye variantes, mide su divergencia KL respecto al original y elige las mejores; la build publicada es la numero 486.

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Razonamiento y generacion de codigo (se evalua especificamente la coincidencia en codigo, 90,8 % en la build publicada).
- Capacidades multimodales de imagen-texto-a-texto mediante proyector de vision Q8_0 de 0,6 GB.
- Soporte multilingue limitado a ingles y chino, con pruebas adicionales en aleman.
- Decodificacion especulativa mediante modelo borrador MTP.
- Ejecucion en dispositivos ARM64 con NPU Hexagon (Snapdragon X) y Linux.
- Servidor HTTP local en `127.0.0.1:8080` con API compatible con OpenAI y Anthropic.
- No se documenta tool calling ni modo thinking en la informacion disponible.

## Casos de uso
- Asistente local en portatil Snapdragon X: ejecutar un modelo de 35B MoE en 16 GB de RAM con 11,5 GB dedicados al modelo y 4,5 GB libres para el sistema operativo, util en entornos sin GPU dedicada.
- Generacion de codigo en desarrollo con privacidad de datos: la inferencia ocurre en local, sin enviar codigo a servicios externos, con una coincidencia del 90,8 % en el siguiente token respecto al original de 8 bits.
- Asistencia multimodal ligera: el proyector de vision permite describir imagenes o responder preguntas sobre capturas y documentos en el mismo dispositivo.
- Agentes conversacionales de contexto largo: los 32.768 tokens de prompt medidos a 405 tokens/s permiten mantener conversaciones extensas con historial completo en memoria.
- Servidor de inferencia local con API compatible con OpenAI/Anthropic: integrar el modelo en herramientas que ya hablan esos protocolos sin reescribir clientes.
- Prototipado e investigacion en cuantizacion: los 486 builds y las metricas KL/perdida de calidad permiten estudiar el compromiso entre tamano y fidelidad en un MoE.
- Escritura asistida de texto en ingles y chino: generacion a 40-47 tokens/s en un portatil, adecuada para redaccion interactiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reportan metricas propias de fidelidad frente al original de 8 bits y de velocidad:

| Metrica | Valor |
|---|---|
| Perdida de calidad vs. original (32 textos no vistos) | 2,8 % |
| Perdida de calidad vs. original (32 textos de la busqueda) | 1,7 % |
| Coincidencia de siguiente token | 87,0 % (codigo 90,8 %, lenguas 83,0 %) |
| Distancia KL a la distribucion original | 0,146 |

| Prompt (tokens) | Lectura (tokens/s) | Escritura (tokens/s) | RAM (GB) |
|---:|---:|---:|---:|
| 512 | 636 | 47 | 11,2 |
| 8.192 | 666 | 40 | 11,2 |
| 32.768 | 405 | 45 | 11,5 |

## Requisitos de hardware
- RAM: 11,5 GB para el modelo en ejecucion; se recomienda un equipo de 16 GB (4,5 GB libres para el sistema).
- Almacenamiento: 24,0 GB de descarga; se necesita un SSD para la tabla de n-gramas (11,5 GB) que se lee bajo demanda.
- CPU/plataforma: Linux ARM64 con Snapdragon X y NPU Hexagon; el motor HexaDragon-16GB v2 es propio y no se indica soporte para otras plataformas.
- GPU dedicada: no se requiere; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- VRAM: no aplica en el escenario objetivo; no se proporcionan cifras para GPU.
- Opciones de despliegue: motor HexaDragon-16GB v2 incluido en el repositorio, con API compatible con OpenAI y Anthropic en el puerto 8080 local; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: prefill de 405-666 tokens/s y generacion de 40-47 tokens/s segun la longitud del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon-16GB RSI16-486 (esta ficha) | 55,5B totales / 3B activos | No disponible (evaluado hasta 32.768) | Coincidencia 87 % con el original; perdida 1,7-2,8 % | Apache 2.0 | Hugging Face, GGUF + motor propio |
| Qwen4-35B-A3B Chiseled-GGUF (original 8 bits) | 55,5B totales | No disponible | Referencia de calidad (100 % coincidencia) | No disponible en la informacion | Hugging Face; 60,9 GB de descarga, >37 GB de RAM |
| Qwen4-35B-A3B Chiseled (base) | 55,5B totales / 3B activos | No disponible | Base de la comparativa | No disponible en la informacion | Hugging Face (WarCollarIndustries) |

No se dispone de datos en la informacion proporcionada para comparar con IQ1_M o IQ2_XXS de terceros mas alla de las cifras de perdida de calidad referenciadas (26,5 % y 14,0 % respectivamente).

## Limitaciones y advertencias
- La cuantizacion introduce una perdida medible de calidad (1,7-2,8 % segun el conjunto) y el 13 % de los siguientes tokens no coincide con el original; la mayor divergencia se observa en agentes de codigo.
- El modelo base esta "abliterated" (sin censura), lo que reduce las barreras de seguridad frente a contenidos sensibles; requiere controles externos en produccion.
- La tabla de n-gramas de 11,5 GB debe residir en SSD; colocarla en RAM desbordaria el presupuesto de memoria del dispositivo.
- El motor de inferencia es especifico (HexaDragon-16GB v2) y de codigo abierto en el propio repositorio; no se documenta compatibilidad con runtimes estandar como llama.cpp, vLLM u Ollama.
- Solo se soportan ingles y chino de forma oficial; otros idiomas pueden degradar la calidad.
- Riesgo de alucinacion y sesgos del modelo base presentes en la informacion disponible; no se documentan evaluaciones de seguridad o sesgo.
- La licencia del modelo base Qwen4-35B-A3B Chiseled no se detalla en la informacion; aunque los pesos publicados estan bajo Apache 2.0, conviene verificar las condiciones del modelo origen antes de uso comercial.
- La inferencia esta orientada a Snapdragon X con NPU Hexagon y Linux ARM64; no hay confirmacion de funcionamiento en x86 u otras aceleradoras.

## Enlaces
- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Modelo base Chiseled: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- GGUF original 8 bits: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Imagen de rendimiento: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/resolve/main/assets/speed-map-RSI16-486.png
- Grafica de compromiso (3D): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/resolve/main/assets/tradeoff.png
- Grafica de compromiso (cuadrante): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/resolve/main/assets/tradeoff-quadrant.png
- Recetas de cuantizacion: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/resolve/main/assets/recipes.png
- Lista de builds: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/blob/main/candidates/all.md
- Build publicada: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/blob/main/candidates/RSI16-486.md
