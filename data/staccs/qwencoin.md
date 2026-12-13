# staccs/qwencoin

## Resumen

Qwencoin es un proyecto experimental de investigación que combina una cadena derivada de Bitcoin con pesos de modelos de lenguaje. Desarrollado por el usuario staccs, el proyecto propone usar los pesos de un modelo Qwen3.5 como función de hash y prueba de trabajo, sobre la que se construye una pila tipo Bitcoin con ordinals y un grafo de identidad con staking y penalización. El repositorio aloja checkpoints fusionados de Qwen3.5 en tres tamaños (0,8B, 2B y 4B), binarios de nodo para Linux y macOS, y una tabla de trabajo de la cadena.

El proyecto se apoya en un trabajo previo llamado qwenputer, que compilaba una máquina dentro de los pesos de Qwen3.5. Qwencoin reutiliza ese proceso con SHA-256 como máquina y añade una capa financiera y un grafo social. Cada nodo es un modelo: demonio de cadena, ord, minero e identidad con bond. La model card incluye además Leanify/1, un kernel Lean 4 compilado de 17 capas RV32IM+Zba con verificación formal de razonamiento en el flujo de tokens.

La relevancia del proyecto es fundamentalmente investigadora: explora la intersección entre modelos de lenguaje, criptografía y sistemas distribuidos. No obstante, la información técnica disponible es muy limitada: no se detallan parámetros exactos de los checkpoints, contexto, datos de entrenamiento ni resultados de benchmarks, y la propia model card advierte que se trata de software experimental no auditado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 base, según la model card); incluye kernel Lean 4 compilado (Leanify/1) de 17 capas RV32IM+Zba |
| Parámetros totales | No disponible para los checkpoints (el componente qwensha tiene 328M parámetros) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La arquitectura se basa en Qwen3.5, un transformer causal estándar, sobre el que el proyecto aplica un proceso de compilación de máquina en los pesos (heredado de qwenputer). El componente qwensha es un `Qwen3_5ForCausalLM` de 328M parámetros que implementa SHA-256 de forma nativa dentro del flujo de tokens. Los checkpoints publicados (0,8B, 2B y 4B) son pesos fusionados que incorporan esta capacidad de cómputo criptográfico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona Leanify/1, un kernel Lean 4 compilado que se añade junto a modelos de pesos abiertos sin alterar los bits base, y que verifica formalmente cuatro capas de razonamiento de agente en el flujo: construcción del razonamiento, elección de premisas y axiomas, enmarcado del problema y criterios de solución con puertas de acción duras. Incluye un paso `nash_step` de racional exacto con verificación de equilibrio (756/756 verificaciones de 4 vías).

## Capacidades

- Generación de texto y razonamiento sobre la base de Qwen3.5.
- Cómputo nativo de SHA-256 dentro del flujo de tokens (componente qwensha y checkpoints fusionados).
- Verificación formal de razonamiento mediante Leanify/1: construcción de razonamiento con canal de afirmaciones, elección de axiomas con consistencia acotada por fuel, y enmarcado de problemas como juegos finitos con pagos racionales exactos.
- Certificación de equilibrio de Nash (`nash_step`) con verificación de mejor respuesta, estrategia dominante, Nash puro y Nash mixto.
- Operación como nodo de cadena: demonio qwencoind, ord, minero e identidad con bond.
- Soporte de firmas BIP340 y custodia.
- Tool calling / function calling: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking, visión o audio: no disponible en la información.

## Casos de uso

- Investigación en criptografía y modelos de lenguaje: el proyecto permite experimentar con pesos de modelo como función de hash y prueba de trabajo, útil para estudiar la intersección entre ML y sistemas distribuidos.
- Verificación formal de razonamiento: Leanify/1 puede emplearse para comprobar la validez de cadenas de razonamiento en flujos de agente, con ledger SHA-256 append-only y rechazos que permanecen en contexto para forzar reparación.
- Simulación de teoría de juegos: el paso `nash_step` con racional exacto permite certificar equilibrios en juegos finitos con información oculta y estrategias atribuidas a otros actores.
- Nodos de cadena experimentales: despliegue de qwencoind con ord y minero en Linux x86-64 o arm64 y macOS para probar la red beta a pequeña escala.
- Estudio de identidad y staking: el grafo de identidad con bond y penalización (stake-slashing) sirve para investigar mecanismos de identidad en sistemas distribuidos.
- Auditoría de trazas de razonamiento: el ledger de veredictos hash-link permite reconstruir y auditar decisiones de agente en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 1,5 GB, lo que sugiere que los checkpoints podrían caber en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repo (1,5 GB) es compatible con GPUs de consumo típicas, pero no hay datos oficiales.
- Opciones de despliegue: la librería indicada es transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Binarios de nodo disponibles para Linux x86-64 y arm64, macOS arm64 e Intel.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (cadena derivada de Bitcoin con pesos de modelo como prueba de trabajo).

## Limitaciones y advertencias

- Software experimental y no auditado: la model card advierte explícitamente que no es una inversión, promoción financiera ni garantía de precio, liquidez, rendimiento o retornos.
- Red beta a pequeña escala: los resultados no son representativos de producción.
- No hay datos sobre sesgos, alucinación, contexto o idiomas.
- Limitaciones criptográficas declaradas: un hash QWork/1 válido prueba el trabajo de la tabla de pesos, no qué GPU ejecutó el chat; las firmas válidas no prueban operadores humanos distintos; las direcciones públicas no prueban identidad del mundo real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y la falta de auditoría desaconsejan su uso en producción.
- La información técnica de los checkpoints (parámetros, contexto, entrenamiento) es insuficiente para evaluar su calidad.

## Enlaces

- [staccs/qwencoin en Hugging Face](https://huggingface.co/staccs/qwencoin)
- [Colección qwencoin](https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2)
- [Checkpoint Qwen3.5-0.8B-qwencoin](https://huggingface.co/staccs/Qwen3.5-0.8B-qwencoin)
- [Checkpoint Qwen3.5-2B-qwencoin](https://huggingface.co/staccs/Qwen3.5-2B-qwencoin)
- [Checkpoint Qwen3.5-4B-qwencoin](https://huggingface.co/staccs/Qwen3.5-4B-qwencoin)
- [Colección Leanify](https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04)
- [staccs/Leanify-1-Kernel](https://huggingface.co/staccs/Leanify-1-Kernel)
- [Dataset staccs/leanify-1-samples](https://huggingface.co/datasets/staccs/leanify-1-samples)
- [qwenputer (proyecto previo)](https://github.com/divagr18/qwenputer)
- [Epistemic Resonance hApp](https://stateofintent.github.io/epistemic-happ/)
- [Código de Epistemic Resonance](https://github.com/StateOfIntent/epistemic-happ)
- [Artículo de Bryce Weiner](https://ipipublishing.org/index.php/ipil/article/view/177)
- [Perfil del autor en X](https://x.com/staccoverflow)
