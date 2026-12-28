# Xylolabs/Raon-1-nano-Mobilint-ARIES

## Resumen

Raon-1-nano-Mobilint-ARIES es un paquete cuantizado del modelo KRAFTON/Raon-1-nano preparado por Xylolabs Inc. para ejecutarse en aceleradores NPU Mobilint ARIES (MLA100). El modelo base es un transformer denso de KRAFTON AI con 3.1B parámetros totales (1.5B efectivos, al incluir una tabla de embeddings por capa de 1.5B), entrenado para instrucciones, conversación multi-turno y tool calling en coreano e inglés, con una ventana de contexto nativa de hasta 262.144 tokens.

Este artefacto concreto no contiene pesos en safetensors ni GGUF, sino un bundle `.mxqpack` en precisión W8A16O16 (Global8) compilado con mblt-open-compiler y destinado al runtime mblt-open-runtime (`aries-rt`). La cuantización se realizó con técnicas de GPTQ de precisión reducida del propio repositorio tensix-bfp-gptq de Xylolabs, y la model card reporta una paridad bit a bit entre los logits en silicio y el simulador funcional del host (0-ULP).

Es relevante ahora porque demuestra un flujo completo de despliegue de un LLM de 3.1B parámetros sobre NPU dedicada de borde, con consumo medido de 21,75 W y 0,891 J/token, un régimen energético que no es alcanzable con GPUs convencionales y que interesa a desarrolladores de inferencia local y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido RDA + MLA (modelo base Raon-1-nano) |
| Parametros totales | 3.1B (1.5B efectivos, con tabla de embeddings por capa de 1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens (nativo en el modelo base) |
| Tipos de cuantizacion | W8A16O16 (Global8), empaquetado en `.mxqpack` |
| Idiomas soportados | Coreano, inglés y multilingüe (etiqueta `multilingual`; la model card cita también hindi, bengalí y vietnamita en relación al runtime) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base, KRAFTON/Raon-1-nano, es un transformer denso descrito en la model card como híbrido RDA + MLA, con 3,1B parámetros totales de los que 1,5B son efectivos debido a una tabla de embeddings por capa de 1,5B parámetros. Está entrenado sobre datos en coreano e inglés, con foco explícito en seguimiento de instrucciones, mantenimiento de contexto conversacional y llamada correcta de herramientas. La model card de KRAFTON no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La contribución específica de esta variante es el proceso de cuantización y compilación: Xylolabs aplica cuantización GPTQ de precisión reducida (repositorio tensix-bfp-gptq) en esquema W8A16O16 Global8 y compila el grafo con mblt-open-compiler (build de desarrollo anterior a v0.1.1) para el driver aries-open-driver 1.15.0. El bundle resultante ocupa 3,65 GB en disco y requiere 1,45 GiB de DRAM en la NPU. La model card reporta que los logits en silicio coinciden bit a bit con el simulador funcional (0-ULP), y una calidad medida frente a FP32 de Wiki KL 0,0013 (96,5% top-1, +0,10% PPL) y Chat KL 0,0044 (96,1% top-1), con 8/8 en un conjunto de preguntas y respuestas.

## Capacidades

- Generación de texto en coreano e inglés, con capacidades multilingües adicionales según la etiqueta del repositorio.
- Seguimiento de instrucciones y conversación multi-turno con instrucciones de sistema.
- Tool calling y function calling dentro de conversaciones, orientado a tareas de oficina y control de dispositivos móviles.
- Mantenimiento de contexto largo gracias a la ventana nativa de hasta 262.144 tokens del modelo base.
- Despliegue en NPU dedicada (Mobilint ARIES MLA100) mediante el runtime `aries-rt` v0.1.5 o superior.
- Soporte de chat en el runtime: `aries-rt pack-llm` expone `--chat` y `--prompt`.
- Capacidades de razonamiento y código: no detalladas en la información disponible.

## Casos de uso

- Asistente de borde en dispositivo: el modelo se ejecuta en una NPU MLA100 con 1,45 GiB de DRAM y 21,75 W de consumo medido, lo que permite integrarlo en equipos con presupuesto térmico y eléctrico ajustado sin GPU.
- Automatización de tareas de oficina con tool calling: el modelo base está entrenado para seleccionar y llamar herramientas dentro de conversaciones multi-turno, lo que sirve para agentes que invocan APIs de calendario, correo o documentos.
- Agentes de control de aplicaciones móviles: la model card orienta el tool calling a casos de control de móvil; el modelo puede elegir acciones y emitir llamadas estructuradas en un flujo de comandos.
- Chat de atención al cliente en coreano e inglés: el modelo base lidera las comparativas del autor en seguimiento de instrucciones, seguimiento de contexto y conversación en coreano, y el artefacto cuantizado mantiene 96,1% de top-1 en chat frente a FP32.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo y una huella de 3,65 GB en disco, puede resumir o extraer datos de documentos extensos en local sin llamadas a la nube.
- Inferencia privada en entornos sin conectividad: al ejecutarse con driver, runtime y compilador open source en un nodo Linux (referencia de la medición: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS), encaja en escenarios con requisitos de soberanía de datos.
- Evaluación de modelos cuantizados en NPU: investigadores pueden reproducir la comparativa de calidad frente a FP32 usando los hashes de paridad y el manifiesto incluidos en BENCHMARKS.md y MANIFEST.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tamano del bundle | 3,65 GB | `.mxqpack`, W8A16O16 Global8 |
| DRAM en NPU | 1,45 GiB | MLA100 |
| WikiText-2 KL vs FP32 | 0,0013 | 256 tokens, greedy decode |
| WikiText-2 top-1 | 96,5% | 256 tokens, greedy decode |
| WikiText-2 PPL | +0,10% vs FP32 | 256 tokens, greedy decode |
| Chat KL vs FP32 | 0,0044 | Prompts de chat |
| Chat top-1 | 96,1% | Prompts de chat |
| QA | 8/8 | Conjunto propio de preguntas y respuestas |
| Throughput | 24,41 tok/s | Greedy decode, MLA100 |
| TTFT a 128 tokens | 963 ms | Greedy decode, MLA100 |
| Consumo | 21,75 W | MLA100 |
| Energia por token | 0,891 J/tok | MLA100 |

Condiciones de medición declaradas: Mobilint ARIES MLA100, PCIe 4.0 x8, firmware 1.2.8, CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS y decodificación greedy. La model card de KRAFTON no publica cifras numéricas de MMLU, HumanEval o GSM8K en la información disponible, por lo que no se presentan comparativas de benchmarks académicos.

## Requisitos de hardware

- Acelerador obligatorio: NPU Mobilint ARIES (MLA100); el paquete `.mxqpack` no está pensado para ejecutarse en GPU ni en CPU convencional.
- Memoria: 1,45 GiB de DRAM en la NPU y 3,65 GB en disco para el bundle.
- Software: mblt-open-runtime (`aries-rt`) v0.1.5 o superior y aries-open-driver 1.15.0. Versiones anteriores de `aries-rt` rechazan parte del texto en hindi, bengalí y vietnamita coreano descompuesto.
- Host de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, conexión PCIe 4.0 x8.
- Rendimiento medido: 24,41 tok/s, TTFT de 963 ms a 128 tokens, 21,75 W y 0,891 J/token en decodificación greedy.
- Compatibilidad con GPUs consumer (RTX 4090 u otras): no disponible en este formato; si se necesita GPU, debe usarse el modelo base KRAFTON/Raon-1-nano, disponible en GGUF, MLX y LiteRT-LM.
- Opciones de despliegue: `aries-rt pack-llm` con `--chat` y `--prompt`; vLLM, llama.cpp, Ollama y TGI no aplican a este `.mxqpack`.
- Guía de ejecución y suite asociada: Model Zoo de Xylolabs y repositorio XylolabsInc/mblt-open-suite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Raon-1-nano-Mobilint-ARIES (este) | 3,1B (1,5B efectivos) | 262.144 tokens (según base) | `.mxqpack` | Apache 2.0 | NPU Mobilint ARIES MLA100 |
| KRAFTON/Raon-1-nano (base) | 3,1B (1,5B efectivos) | 262.144 tokens | GGUF, MLX, LiteRT-LM y pesos sin cuantizar | Apache 2.0 | CPU, GPU, Apple silicon |
| Modelos abiertos de tamano similar citados por KRAFTON | No detallados en la informacion disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con alternativas de misma categoría no puede cerrarse con cifras: la model card de KRAFTON menciona competidores de tamaño similar en diagramas comparativos, pero la información disponible no incluye sus nombres ni valores numéricos. Cualquier afirmación de superioridad se limita a la declaración del autor sobre los benchmarks de seguimiento de instrucciones, seguimiento de contexto y conversación en coreano.

## Limitaciones y advertencias

- Ejecución restringida a hardware Mobilint ARIES MLA100: no es un paquete portable a GPU, CPU ni otros aceleradores.
- El bundle fue compilado con un build de desarrollo de mblt-open-compiler anterior a v0.1.1; la model card no detalla implicaciones de compatibilidad futura de ese artefacto.
- El runtime `aries-rt` anterior a v0.1.5 rechaza determinados textos en hindi, bengalí y vietnamita coreano descompuesto, lo que afecta a flujos multilingües.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros efectivos: la precisión medida frente a FP32 (96,1%-96,5% de top-1) mide la fidelidad de la cuantización, no la veracidad de las respuestas.
- La evaluación de calidad publicada se limita a 256 tokens de WikiText-2, prompts de chat y un conjunto de 8 preguntas y respuestas; no hay evidencia publicada en benchmarks académicos amplios ni en contextos cercanos a 262.144 tokens.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución; debe conservarse el archivo NOTICE de Xylolabs y el aviso de proveniencia de KRAFTON.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Mobilint, Inc.; los nombres Mobilint y ARIES son marcas de esa empresa y no deben usarse para sugerir aval.
- El aviso de cambios indica una reconstrucción del `.mxqpack` el 2026-12-28 con pesos, tamaño y resultados idénticos; las descargas anteriores siguen funcionando.
- No se detalla el idioma de interfaz del chat ni el formato de plantilla de conversación usado por `--chat` en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Mobilint-ARIES
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano (revisión b2ad9e4ba2)
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-mobilint-aries/
- Suite de herramientas: https://github.com/XylolabsInc/mblt-open-suite
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Compilador: https://github.com/XylolabsInc/mblt-open-compiler
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Cuantización GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- KRAFTON AI: https://krafton.ai/en/
- Comunidad en Discord: https://discord.gg/sDG7mmZPnc
- Perfil de X en KRAFTON AI: https://x.com/Krafton_AI
- Paper de referencia (arXiv 2605.28207): https://arxiv.org/abs/2605.28207
