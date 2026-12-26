# paulccg/Loyal-6GB-TQ1_0-GGUF

## Resumen

Loyal-6GB-TQ1_0-GGUF es una conversión independiente a formato GGUF del modelo Loyal 6GB, un transformer de 27B parámetros (26.895.998.464 pesos) desarrollado por Loyal AI y basado en Qwen3.8-27B. El repositorio lo publica el usuario paulccg y permite ejecutar el modelo original con una release estándar de llama.cpp en CPU, sin necesidad del parche personalizado de Loyal.

La conversión aplica un plegado de signos sobre columnas de pesos (tras la transformada de Hadamard que usa el modelo original) para que llama.cpp estándar pueda usar su modo de signo identidad, manteniendo el empaquetado ternario TQ1_0, la plantilla de chat y el modo thinking por defecto. El archivo ocupa 6,2 GB (5,74 GiB en disco según la model card) y un chat corto en CPU alcanza un pico de 6,30 GiB de memoria de proceso con caché F16 a 2K de contexto.

Su relevancia radica en que demuestra que un modelo ternario de 27B puede ejecutarse en hardware consumer sin GPU, con verificación detallada de que los pesos transformados coinciden con el original (24.326.963.200 valores decodificados con GGML) y una divergencia KL media de 0,0005363 nats por posición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B, pesos ternarios empaquetados TQ1_0) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | planes de memoria de 2K a 256K; la prueba de ejecución usa 2K con caché F16 |
| Tipos de cuantizacion | TQ1_0 (ternaria empaquetada); cachés F16, Q8_0 y Q4_0 documentadas |
| Idiomas soportados | no disponible (la evaluación de la model card usa pasajes cortos en inglés) |
| Licencia | Apache 2.0 (scripts de conversión: MIT) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es LoyalAI/loyal-6gb, un transformer de 26.895.998.464 parámetros derivado de Qwen3.8-27B. Loyal utiliza pesos ternarios empaquetados en formato TQ1_0 y aplica un parche que invierte signos en activaciones seleccionadas tras una transformada de Hadamard. La conversión de paulccg pliega esos signos en las columnas de pesos correspondientes una sola vez, de modo que llama.cpp estándar puede emplear su modo de signo identidad sin modificar el runtime. El conversor intercambia directamente dígitos ternarios en el formato TQ1_0; no hubo entrenamiento ni cuantización adicional.

La verificación declara que los 24.326.963.200 valores transformados coinciden con el original multiplicado por el signo previsto, que los 95.027.200 escalares de bloque y los 451 tensores no tocados son idénticos byte a byte. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida.
- Modo thinking activado por defecto, desactivable con `--reasoning off` y `--chat-template-kwargs '{"enable_thinking":false}'`.
- Soporte de tool calling según las notas de muestreo del modelo original (LoyalAI/loyal-6gb).
- Ejecución en CPU con llama.cpp estándar (probada en build b13638 sobre Linux x86-64).
- Versión combinada opcional con predicción multi-token (Loyal-6GB-MTP-GGUF) que añade una capa de predicción Qwen3.8 compartiendo los pesos de vocabulario.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Chat local en CPU: ejecución con `llama-cli` en un equipo sin GPU, con pico de 6,30 GiB de memoria a 2K de contexto y caché F16, adecuado para asistentes personales offline.
- Prototipado de agentes con tool calling: la plantilla de chat y el soporte de llamadas a herramientas permiten integrar el modelo en flujos de agente multi-paso en entornos de desarrollo sin GPU dedicada.
- Evaluación de modelos ternarios: el repositorio sirve para reproducir experimentos con pesos TQ1_0 en llama.cpp estándar y comparar fidelidad frente al original.
- Despliegue en estaciones de trabajo con RAM abundante: los planes de memoria de 2K a 256K permiten planificar la ventana de contexto según la RAM disponible.
- Conversión local de pesos: el conversor en Node.js 22 o el conversor de navegador permiten transformar un GGUF existente del modelo original sin dependencias npm.
- Investigación sobre cuantización ternaria: los scripts y datos de verificación (comparison.csv, scores.json, captures.json) permiten auditar la fidelidad de la conversión.
- Inferencia con predicción multi-token: la variante MTP añade 239 MB para acelerar la generación en escenarios de chat ordinario.

## Benchmarks y rendimiento

La model card incluye una comparación de fidelidad sobre ocho pasajes de WikiText-2 con caché F16:

| Pesos | llama.cpp | Elecciones top cambiadas vs original | Aciertos | Perplejidad |
|---|---:|---:|---:|---:|
| Original | Loyal patch | 0 | 1.028 | 10,59639 |
| Convertido | Same patch | 27 | 1.030 | 10,59678 |
| Convertido | Stock b13638 | 27 | 1.030 | 10,59678 |

De 2.048 elecciones top, 2.021 coincidieron con el original. La divergencia KL media hacia adelante fue de 0,0005363 nats por posición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica para ejecución en CPU; tamaño del archivo 5,74 GiB en disco (repositorio de 6,2 GB).
- Memoria RAM: pico de 6,30 GiB de proceso en prueba corta de un turno a 2K con caché F16; suma planificada de búferes 6,13 GiB. Los 24 planes de memoria cubren 2K a 256K con cachés F16, Q8_0 y Q4_0.
- GPU recomendadas: no disponible; la model card indica que no hay resultados en GPU, móvil ni contexto largo para este archivo.
- Cabe en CPU consumer: sí, con al menos 7 GB libres recomendados para la conversión y margen adicional para el sistema operativo y otras aplicaciones.
- Opciones de despliegue: llama.cpp build b13638 en CPU (`llama-cli`), con flags `--no-repack --fit off -ngl 0 -fa on -c 2048 -t 4 -tb 4 -b 512 -ub 128`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| paulccg/Loyal-6GB-TQ1_0-GGUF | 26.895.998.464 | 2K probado; planes hasta 256K | Apache 2.0 | GGUF (TQ1_0) | Conversión para llama.cpp estándar |
| LoyalAI/loyal-6gb | ~27B | no disponible | Apache 2.0 | GGUF original | Requiere parche de Loyal en llama.cpp |
| paulccg/Loyal-6GB-MTP-GGUF | ~27B + capa MTP | no disponible | Apache 2.0 | GGUF | 6,40 GB; añade predicción multi-token |
| Qwen/Qwen3.8-27B | 27B | no disponible | Apache 2.0 | no disponible | Modelo base de la familia |

## Limitaciones y advertencias

- La evaluación de fidelidad cubre únicamente pasajes cortos en inglés; no hay evidencia sobre conversaciones generadas, tool calls ni ejecución en GPU.
- El redondeo en tiempo de ejecución puede alterar predicciones respecto al original; 27 de 2.048 elecciones top cambiaron en la prueba.
- La model card no ofrece datos de idiomas soportados ni de rendimiento multilingüe.
- No hay resultados de latencia, throughput ni benchmarks estándar publicados.
- La conversión requiere usar una revisión concreta del modelo original (5a1e0aadca6e25468146e0ef18e1f191102de693) para que el SHA256 coincida.
- Licencia Apache 2.0: uso comercial permitido con atribución; los scripts de conversión son MIT y el aviso de atribución está en NOTICE.
- Al ser una conversión no oficial, el soporte depende del autor y no de Loyal AI ni de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/Loyal-6GB-TQ1_0-GGUF
- Descarga directa del GGUF: https://huggingface.co/paulccg/Loyal-6GB-TQ1_0-GGUF/resolve/v1.0/Loyal-6GB-TQ1_0.gguf?download=true
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Revisión del modelo base usada: https://huggingface.co/LoyalAI/loyal-6gb/tree/5a1e0aadca6e25468146e0ef18e1f191102de693
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MTP: https://huggingface.co/paulccg/Loyal-6GB-MTP-GGUF
- Conversión de referencia Mogra AI: https://huggingface.co/mogra-ai/loyal-6gb-iphone
- Conversor web y guía: https://paul-cch.github.io/which-gguf/loyal-6gb/
- Conversor offline (zip): https://paul-cch.github.io/which-gguf/loyal-6gb/loyal-converter.zip
- Notas de muestreo de Loyal: https://huggingface.co/LoyalAI/loyal-6gb#recommended-sampling-settings
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Estudio y atribución: https://github.com/paul-cch/which-gguf/tree/main/tools/loyal#measured-results
- Protocolo y código de conversión: https://github.com/paul-cch/which-gguf/tree/f2c4f194f40ac966d1958daf3164d571e97fbb93/tools/loyal
- Space de verificación: https://huggingface.co/spaces/paulccg/which-gguf
