# NhPro/Ternary-Bonsai-2-9B-MTP-GGUF

## Resumen

Ternary-Bonsai-2-9B-MTP-GGUF es una cuantización ternaria derivada de Qwen/Qwen3.5-9B, publicada por el usuario NhPro sobre el trabajo previo de PrismML (Ternary-Bonsai-2-9B-gguf). El modelo empaqueta pesos ternarios PTQ1_0 (aproximadamente 1,6 bits por peso) junto con una cabeza de predicción multi-token (MTP) y una cabeza de borrador reducida a los 64k tokens más frecuentes, todo en un único archivo GGUF de 2,2 GB. El objetivo es acelerar la decodificación de un solo usuario en GPU de consumo mediante decodificación especulativa sin sacrificar la salida del modelo principal.

La relevancia de esta ficha radica en que el archivo incorpora innovaciones de despliegue (MTP con verificación completa de tokens, reducción del vocabulario del borrador al estilo FR-Spec) y requiere un fork específico de llama.cpp (PrismML-Eng/llama.cpp) porque el tipo de tensor PTQ1_0 y las cabezas MTP no existen en el llama.cpp upstream ni en Ollama. El caso de uso declarado por el autor es servir como agente conversacional de una instalación de Home Assistant en francés, con una latencia mediana de 0,7 s en un entorno simulado de 94 dispositivos.

El modelo está bajo licencia Apache-2.0, soporta inglés y francés, y conserva la arquitectura híbrida (con capas recurrentes) del modelo base, lo que obliga a usar checkpoints de contexto en el servidor para reutilizar la caché en conversaciones largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas recurrentes (según el modelo base Qwen3.5-9B) y cabeza MTP (nextn) |
| Parámetros totales | No disponible (el autor indica que el recuento de parámetros no está verificado; no se debe inferir del tamaño de pesos) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de ejemplo (`-c 32768`); el archivo incluye una cabeza de borrador de 64k tokens de vocabulario |
| Tipos de cuantización | Pesos ternarios PTQ1_0 (~1,6 bits/peso); cabeza MTP en Q4_0; caché KV en q8_0 en el ejemplo |
| Idiomas soportados | Inglés (en) y francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `Ternary-Bonsai-2-9B-PTQ1_0-MTP-Q4_0-dh64k.gguf`, 2,2 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) ternaria del modelo base Qwen/Qwen3.5-9B, realizada por PrismML en el formato PTQ1_0 (aproximadamente 1,6 bits por peso). Sobre esa base, NhPro aplicó tres cambios documentados: injertar la capa MTP (nextn) que PrismML solo incluía en el archivo PQ2_0 (los pesos ternarios de PQ2_0 y PTQ1_0 son idénticos), recuantizar la cabeza MTP de Q8_0 a Q4_0 (reduciendo el coste de lectura por token borrador con una aceptación casi idéntica, de 0,74 a 0,73) y reducir la cabeza de borrador a los 64k tokens más frecuentes al estilo FR-Spec, con frecuencias extraídas de un corpus generado por el propio modelo sobre prompts disjuntos del benchmark.

La arquitectura subyacente es híbrida, con capas recurrentes, lo que implica que el servidor solo puede reutilizar la caché desde un checkpoint guardado; por eso la configuración recomendada incluye `--checkpoint-every-nt 512 --ctx-checkpoints 64`. La decodificación especulativa con MTP verifica cada token borrador con el modelo principal, de modo que con decodificación greedy la salida coincide con la decodificación sin MTP (salvo diferencias de coma flotante puntuales). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Razonamiento y matemáticas: el autor reporta 92,9 % en GSM8K con cadena de pensamiento, cercano al 94,9 % del Qwen3.5-9B Q4_K_M.
- Seguimiento de instrucciones: 80,8 % estricto y 84,7 % laxo en IFEval prompt.
- Conocimiento factual: MMLU-Pro de 61,7 %, con caída notable frente al 73,1 % del modelo base cuantizado en Q4_K_M, especialmente en historia, derecho y salud.
- Soporte de tool calling / function calling para agentes (Home Assistant y otros), con una corrección específica en el fork `rtx3060-fixes` para parámetros declarados como `allOf` de escalares.
- Decodificación especulativa mediante cabeza MTP y borrador reducido a 64k tokens, con verificación completa de tokens por el modelo principal.
- Modo sin pensamiento (no thinking) en las evaluaciones reportadas; no se documenta un modo de razonamiento extendido.
- Capacidades multilingües limitadas a inglés y francés.

## Casos de uso

- Asistente de voz para Home Assistant: el autor lo construyó para servir como agente conversacional de una instalación en francés con integración nativa de llama.cpp; en un entorno simulado de 94 dispositivos logra el 93 % de acierto en 232 comandos de ajuste y el 82 % en 49 comandos nunca vistos, con latencia mediana de 0,7 s.
- Automatización del hogar con tool calling: el modelo puede invocar funciones de control de dispositivos y agentes; el fork `rtx3060-fixes` corrige la generación de parámetros `allOf` de escalares que la gramática estándar convertía en objeto vacío.
- Despliegue local en GPU de consumo: con 2,2 GB de pesos y unos 3,1 GB de VRAM a 16k de contexto (3,9 GB a 32k con caché KV q8_0), cabe en tarjetas como la RTX 3060 de 12 GB y alcanza 225 tokens/s de decodificación con la configuración completa.
- Servicio de chat de un solo usuario con contexto largo: la ventana de 32k y los checkpoints de contexto permiten conversaciones multi-turno con prompts de sistema extensos, aunque los cambios cerca del final del prompt obligan a reprocesarlo si no hay checkpoint denso.
- Evaluación de técnicas de decodificación especulativa: el archivo sirve como banco de pruebas para MTP con borrador reducido al estilo FR-Spec, comparando aceptación (0,71–0,74) y velocidad frente a la decodificación sin MTP (134 frente a 225 tokens/s).
- Razonamiento matemático de bajo coste: con 92,9 % en GSM8K y un archivo de 2,2 GB, es adecuado para tareas de aritmética y problemas de varios pasos en entornos con restricciones de memoria, aceptando la pérdida de conocimiento factual.

## Benchmarks y rendimiento

Calidad (sin modo thinking, temperatura 0, mismo harness para ambos modelos):

| Evaluación | Este modelo (2,2 GB) | Qwen3.5-9B Q4_K_M (5,5 GB) |
|---|---|---|
| GSM8K (1319, CoT) | 92,9 % | 94,9 % |
| MMLU-Pro (420 ítems, 30 por categoría) | 61,7 % | 73,1 % |
| IFEval prompt strict / loose | 80,8 % / 84,7 % | 84,7 % / 89,1 % |

Velocidad (RTX 3060 12 GB, una petición, 512 tokens generados):

| Configuración | Tokens/s de decodificación | Aceptación del borrador |
|---|---|---|
| PTQ1_0, sin MTP | 134 | – |
| + cabeza MTP (Q8_0), 2 borradores | 189 | 0,74 |
| + cabeza MTP Q4_0 | 202 | 0,73 |
| + cabeza de borrador de 64k, borradores encadenados | 225 | 0,71 |

Con correcciones adicionales de kernels CUDA para esa GPU (no necesarias para ejecutar el archivo), la decodificación alcanza 237 tokens/s.

## Requisitos de hardware

- VRAM estimada: unos 3,1 GB con contexto de 16k y unos 3,9 GB con 32k usando caché KV q8_0.
- GPU recomendadas: RTX 3060 de 12 GB es la referencia medida por el autor; cualquier GPU con al menos 4 GB de VRAM libre debería poder ejecutar el archivo con contexto reducido.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más con contexto moderado; el autor la probó en una RTX 3060 de 12 GB.
- Opciones de despliegue: exclusivamente el fork PrismML-Eng/llama.cpp (probado en el commit `751851b`, 2026-12-14) mediante `llama-server`; el llama.cpp upstream y Ollama no reconocen el tipo PTQ1_0 ni los tensores MTP y de cabeza de borrador. Para tool calling y mejoras CUDA en RTX 30xx se recomienda la rama `rtx3060-fixes` de NhProGamer.
- Latencia y throughput: 225 tokens/s de decodificación en RTX 3060 con la configuración completa; latencia mediana de 0,7 s en el caso de uso de Home Assistant simulado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B-MTP-GGUF (este) | No disponible (base 9B) | 32k en la configuración de ejemplo | GSM8K 92,9 %, MMLU-Pro 61,7 %, IFEval 80,8/84,7 | Apache-2.0 | GGUF en HF, requiere fork de llama.cpp |
| Qwen/Qwen3.5-9B (base) | 9B (según nombre) | No disponible | Referencia del autor: GSM8K 94,9 %, MMLU-Pro 73,1 %, IFEval 84,7/89,1 (en Q4_K_M) | Apache-2.0 | HF |
| prism-ml/Ternary-Bonsai-2-9B-gguf | No disponible (base 9B) | No disponible | No disponible | Apache-2.0 | GGUF en HF; MTP solo en el archivo PQ2_0 |

## Limitaciones y advertencias

- La cuantización ternaria degrada el conocimiento factual (historia, derecho, salud) de forma más acusada que el razonamiento y el seguimiento de instrucciones; MMLU-Pro cae 11,4 puntos respecto al modelo base en Q4_K_M.
- Requiere un fork específico de llama.cpp; no funciona con llama.cpp upstream ni con Ollama, lo que limita la portabilidad y el soporte a largo plazo.
- La arquitectura híbrida con capas recurrentes impide reutilizar la caché sin checkpoints guardados; sin `--checkpoint-every-nt 512`, un cambio cerca del final de un prompt largo obliga a reprocesar todo el prompt.
- La cabeza de borrador reducida a 64k tokens puede penalizar la aceptación en dominios con vocabulario poco frecuente; la aceptación medida es de 0,71–0,74.
- Idiomas limitados a inglés y francés; no se documenta soporte de otros idiomas.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos ni de la VRAM.
- Riesgo de alucinación no cuantificado en la información disponible; el autor solo reporta la caída en conocimiento factual.
- La licencia Apache-2.0 permite uso comercial, pero el fork de runtime y las modificaciones deben cumplir las obligaciones de atribución de Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NhPro/Ternary-Bonsai-2-9B-MTP-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo ternario original de PrismML: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Perfil de PrismML en Hugging Face: https://huggingface.co/prism-ml
- Fork de llama.cpp requerido: https://github.com/PrismML-Eng/llama.cpp
- Rama con correcciones para RTX 3060 y tool calling: https://github.com/NhProGamer/llama.cpp/tree/rtx3060-fixes
- Repositorio del asistente de Home Assistant, proxy, plantillas y scripts de construcción: https://github.com/NhProGamer/bonsai-ha-assistant
