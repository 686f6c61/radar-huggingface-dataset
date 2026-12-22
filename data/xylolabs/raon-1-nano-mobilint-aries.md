# Xylolabs/Raon-1-nano-Mobilint-ARIES

## Resumen

Raon-1-nano-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo KRAFTON/Raon-1-nano, preparado por Xylolabs Inc. para su ejecución en aceleradores NPU Mobilint ARIES (MLA100). El modelo base es un transformer híbrido denso de 3,1B parámetros totales (1,5B efectivos, con una tabla de embeddings por capa de 1,5B parámetros), desarrollado por KRAFTON AI, orientado a instrucciones, conversación multi-turno y tool calling en coreano e inglés.

La variante empaquetada emplea cuantización W8A16O16 con agrupamiento global de 8 (Global8) y ocupa 3,65 GB en disco, con 1,45 GiB de DRAM en la NPU. El paquete se compila con `aries-open-compiler` y se ejecuta mediante `aries-open-runtime` y `aries-open-driver`, herramientas de código abierto de Xylolabs. La relevancia de esta ficha radica en que muestra una ruta de despliegue en hardware NPU específico con métricas verificadas en silicio real (paridad bit a bit con el simulador funcional, 0-ULP) y una degradación de calidad cuantificada frente al modelo en FP32.

El modelo base destaca por su arquitectura híbrida con atención lineal gated delta-rule (Raon Delta Attention) y atención completa, además de una ventana de contexto nativa de hasta 262.144 tokens. La licencia es Apache 2.0, lo que facilita su uso comercial, si bien el paquete `.mxqpack` solo es ejecutable en hardware Mobilint ARIES.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso: 18 capas de atención lineal (RDA, gated delta-rule) y 6 capas de atención completa; Raon-mHC; embedding por capa de 256 dimensiones |
| Parametros totales | 3,1B (según model card del modelo base; el README del paquete cita 3,3B) |
| Parametros activos | No aplica (modelo denso); 1,5B efectivos según KRAFTON |
| Longitud de contexto | Hasta 262.144 tokens (nativo) |
| Tipos de cuantizacion | W8A16O16 (Global8) en el paquete `.mxqpack`; el modelo base ofrece GGUF, MLX y LiteRT-LM |
| Idiomas soportados | Inglés, coreano; multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle propietario para NPU Mobilint ARIES); el modelo base en safetensors, GGUF, MLX y LiteRT-LM |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano emplea una arquitectura híbrida densa con 24 capas en total: 18 capas de atención lineal basadas en Raon Delta Attention (RDA), una variante de atención lineal con regla delta y puertas de borrado y escritura separadas, con estado recurrente de tamaño fijo, y 6 capas de atención completa. Incorpora Raon-mHC, una optimización de las manifold-constrained hyper-connections de DeepSeek que reduce el coste computacional y acelera el entrenamiento. Cada capa dispone de su propia tabla de embeddings pequeña de 256 dimensiones, lo que explica la diferencia entre los 3,1B parámetros totales y los 1,5B efectivos.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El paquete cuantizado se ha compilado con `aries-open-compiler` (commit `bb081d17`) para `aries-open-runtime` (`4497e291`) y `aries-open-driver` (`1.15.0`), y la model card indica que los logits en silicio real coinciden bit a bit con el simulador funcional del host (0-ULP).

## Capacidades

- Generación de texto en inglés y coreano con soporte multilingüe.
- Seguimiento de instrucciones y conversación multi-turno con contexto largo (hasta 262.144 tokens).
- Tool calling y function calling dentro de conversaciones, orientado a tareas de oficina y control móvil.
- Razonamiento multi-paso y uso como agente en flujos de trabajo.
- Capacidades sólidas en inglés junto a su fortaleza principal en coreano.
- Despliegue on-device en el modelo base mediante GGUF, MLX y LiteRT-LM; en esta variante, ejecución en NPU Mobilint ARIES.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional en coreano e inglés: el modelo gestiona diálogos multi-turno con hasta 262.144 tokens de contexto, adecuado para atención al cliente o asistentes personales en dispositivos locales.
- Tool calling en tareas de oficina: el modelo puede invocar funciones para automatizar flujos como gestión de correo, calendario o documentos, gracias a su entrenamiento específico en llamadas a herramientas.
- Control de dispositivos móviles: el soporte de tool calling y su despliegue on-device lo hacen apto para asistentes que ejecutan acciones en el dispositivo sin depender de la nube.
- Inferencia en el borde con NPU Mobilint ARIES: el paquete `.mxqpack` permite ejecutar el modelo en hardware NPU con 1,45 GiB de DRAM y un consumo medido de 21,75 W, útil en entornos con restricciones energéticas.
- Procesamiento de documentos largos en coreano: la ventana de 262.144 tokens permite resumir o responder preguntas sobre contratos, informes o transcripciones extensas.
- Razonamiento multi-paso en agentes: el modelo puede encadenar llamadas a herramientas y mantener el estado de la conversación en tareas de automatización con varios pasos.
- Evaluación de calidad de cuantización: el paquete incluye métricas de paridad (Wiki KL 0,0013, Chat KL 0,0044) que permiten validar la degradación frente a FP32 en pipelines de despliegue.

## Benchmarks y rendimiento

La model card del paquete proporciona métricas de calidad y rendimiento medidas en silicio real (Mobilint ARIES MLA100, PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy) frente al modelo en FP32:

| Metrica | Valor |
|---|---|
| Precision | W8A16O16 (Global8) |
| Tamano del paquete | 3,65 GB |
| DRAM en NPU | 1,45 GiB |
| WikiText-2 (256 tokens) | KL 0,0013; 96,5% top-1; +0,10% PPL |
| Chat prompts | KL 0,0044; 96,1% top-1 |
| QA | 8/8 |
| Throughput | 24,41 tok/s |
| TTFT a 128 tokens | 963 ms |
| Consumo | 21,75 W; 0,891 J/tok |
| Paridad con simulador | 0-ULP (bit a bit) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El paquete `.mxqpack` requiere hardware NPU Mobilint ARIES (MLA100) con PCIe 4.0 x8 y firmware 1.2.8; no es ejecutable en GPU convencional.
- DRAM en NPU: 1,45 GiB; tamaño en disco: 3,65 GB.
- Entorno de referencia medido: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- Runtime: `aries-rt` v0.1.5 o superior (versiones anteriores rechazan某些 texto en hindi, bengalí y vietnamita/coreano descompuesto).
- El modelo base Raon-1-nano, al tener 1,5B parámetros efectivos, es apto para GPU de consumo mediante GGUF, MLX o LiteRT-LM, aunque no se proporcionan cifras de VRAM específicas.
- Throughput medido en NPU: 24,41 tok/s; TTFT a 128 tokens: 963 ms; consumo: 21,75 W (0,891 J/tok).
- Opciones de despliegue del modelo base: llama.cpp, Ollama, MLX y LiteRT-LM; para el paquete cuantizado, exclusivamente `aries-rt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-nano-Mobilint-ARIES | 3,1B totales (1,5B efectivos) | 262.144 tokens | Apache 2.0 | Solo NPU Mobilint ARIES (`.mxqpack`) |
| KRAFTON/Raon-1-nano (base) | 3,1B totales (1,5B efectivos) | 262.144 tokens | Apache 2.0 | GGUF, MLX, LiteRT-LM, safetensors |
| Modelos densos de ~1,5B (categoría general) | ~1,5B | Variable | Variable | GPU, CPU, on-device |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoría en la información proporcionada. La comparativa más directa es con el modelo base Raon-1-nano, del que este paquete es una cuantización W8A16O16 con calidad medida (96,5% top-1 en WikiText-2, 96,1% en chat).

## Limitaciones y advertencias

- El paquete `.mxqpack` está ligado al hardware Mobilint ARIES (MLA100); no puede ejecutarse en GPU, CPU ni otros aceleradores.
- Requiere `aries-rt` v0.1.5 o superior; versiones anteriores rechazan某些 texto en hindi, bengalí y vietnamita/coreano descompuesto.
- La cuantización W8A16O16 introduce una degradación medida de +0,10% en perplejidad y pérdida de top-1 (96,5% en WikiText-2, 96,1% en chat) frente a FP32.
- El modelo está entrenado principalmente en coreano e inglés; el rendimiento en otros idiomas no está documentado.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- El modelo base tiene 1,5B parámetros efectivos, por lo que su capacidad de razonamiento complejo y conocimiento factual es limitada en comparación con modelos de mayor tamaño.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Mobilint-ARIES
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio del compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Web de KRAFTON AI: https://krafton.ai/en/
- Paper referenciado: arXiv:2605.28207
