# Xylolabs/Ling-3.3-flash-EXL3-3.0bpw

## Resumen

Ling-3.3-flash-EXL3-3.0bpw es una cuantización en formato EXL3 (exllamav3) a 3,0 bits por peso del modelo inclusionAI/Ling-3.3-flash, creada por Xylolabs para su uso en TabbyAPI en modo solo texto. El modelo base es un MoE multimodal nativo de 560.000 millones de parámetros totales y 25.000 millones activos por token, con ventana de contexto de 1 millón de tokens y soporte de texto, imagen y vídeo; esta versión cuantizada conserva únicamente la capacidad de generación de texto en inglés y chino.

La relevancia de esta publicación radica en el compromiso entre tamaño y fidelidad: el repositorio ocupa 225,3 GB, unos 52 GB menos que el GGUF Q3_K_M del mismo modelo, y presenta una divergencia KL en chat de 0,0797 frente a 0,0960 del Q3_K_M, es decir, mejor fidelidad con menor huella de disco. Según la model card, con 32.768 tokens de contexto requiere unos 231 GB de memoria en GPU y alcanza 23,6 tokens por segundo en dos NVIDIA H200.

Se trata de un artefacto destinado a despliegue local en clústeres con múltiples GPUs de gran memoria, no a equipos de consumo. La licencia es MIT, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (etiqueta `bailing_hybrid`) con atención y componentes híbridos; multimodal en el modelo base |
| Parametros totales | 112.634.871.488 (metadatos del Hub, pesos cuantizados a 3,0 bpw); 560B en el modelo base original según la model card |
| Parametros activos | 25B por token (modelo base) |
| Longitud de contexto | 1M tokens en el modelo base; 32.768 tokens configurados en el ejemplo de despliegue de la model card |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (exl3, 3-bit, exllamav3) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors con formato EXL3 para exllamav3 |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash es un MoE multimodal nativo de 560B parámetros totales con 25B activos por token, etiquetado como `bailing_hybrid` en el Hub, lo que indica una arquitectura híbrida con atención y componentes recurrentes o de estado. El modelo acepta entradas de texto, imagen y vídeo en una ventana de 1M tokens. Esta versión de Xylolabs es una cuantización de solo texto: se han eliminado los componentes de visión y se ha aplicado cuantización EXL3 a 3,0 bpw, generando 112.634.871.488 parámetros almacenados en un repositorio de 225,5 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, dado que la model card del cuantizador no los detalla. La model card del modelo base sí reporta mejoras sustanciales en razonamiento científico, automatización y fiabilidad factual respecto a Ling-3.2-flash, lo que sugiere etapas de post-entrenamiento orientadas a razonamiento y reducción de alucinación, pero no se especifica el método. La cuantización EXL3 permite cargar el modelo en ExLlamaV3; según la model card, la versión 1.7.6 de ExLlamaV3 no puede cargar este modelo y se requiere la rama `ling-3.3` del fork de Xylolabs.

## Capacidades

- Generación de texto conversacional y de razonamiento, con modo de pensamiento activable o desactivable mediante `enable_thinking` en `chat_template_kwargs`.
- Razonamiento científico y resolución de problemas complejos, con mejoras reportadas en Terminal-Bench-Science 0.1 y HLE Diamond frente a Ling-3.2-flash.
- Automatización de flujos de trabajo multi-paso, con puntuación de 78,7 en AutomationBench-AA.
- Comprensión de documentos profesionales y fiabilidad factual mejorada, con reducción del 40 % en tasa de alucinación en AA-Omniscience.
- Soporte de tool calling y agentes según las etiquetas del Hub (`reasoning`) y el uso previsto en instrucciones para agentes de código.
- Multilingüe limitado a inglés y chino.
- En esta versión cuantizada no hay soporte de visión ni vídeo: es solo texto.

## Casos de uso

- Atención al cliente automatizada en inglés y chino: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto en el despliegue recomendado, suficiente para historiales largos e integración de documentación de producto.
- Generación y revisión de código en pipelines de CI/CD: el soporte de tool calling y razonamiento multi-paso permite integrarlo como agente que ejecuta pruebas, interpreta errores y propone parches.
- Automatización de flujos de trabajo complejos: su puntuación de 78,7 en AutomationBench-AA lo hace adecuado para orquestar tareas encadenadas con múltiples llamadas a herramientas.
- Análisis de documentos profesionales: la mejora en GDP.pdf (38,0 % de tareas con todos los requisitos cumplidos) lo hace útil para extracción y verificación de información en informes técnicos y financieros.
- Asistente de investigación científica: el incremento en Terminal-Bench-Science 0.1 (de 19,1 % a 39,0 %) permite usarlo como apoyo en razonamiento científico y resolución de problemas complejos.
- Generación de texto a gran escala con requisitos de fidelidad: la divergencia KL de 0,0797 en chat y el 91,1 % de coincidencia top-1 frente al original lo hacen viable para tareas donde la cuantización agresiva a 3 bits no degrada en exceso la calidad.
- Despliegue en entornos con memoria limitada a 231 GB: frente al GGUF Q3_K_M (277,7 GB) ahorra unos 52 GB con mejor KL, lo que facilita ejecutarlo en dos H200.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL respecto al modelo original y coincidencia top-1 en chat), no benchmarks de tareas:

| Cuantizacion | Tamano | KL chat | KL WikiText-2 | KL held-out | KL 32K | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q5_K_M (GGUF) | 406,0 GB | 0,0410 | 0,0144 | 0,0156 | 0,0123 | 94,2 % |
| NVFP4 | 341,8 GB | 0,0642 | 0,0337 | 0,0255 | 0,0286 | 92,7 % |
| Q4_K_M (GGUF) | 336,9 GB | 0,0575 | 0,0278 | 0,0248 | 0,0238 | 93,1 % |
| MLX 4-bit | 325,7 GB | 0,0568 | 0,0321 | 0,0261 | 0,0282 | 93,0 % |
| Q3_K_M (GGUF) | 277,7 GB | 0,0960 | 0,0670 | 0,0460 | 0,0608 | 90,8 % |
| MLX 3-bit | 257,2 GB | 0,0974 | 0,0926 | 0,0614 | 0,0837 | 90,1 % |
| IQ3_M (GGUF) | 255,2 GB | 0,1273 | 0,0903 | 0,0639 | 0,0991 | 89,4 % |
| EXL3 3,0 bpw | 225,3 GB | 0,0797 | 0,0634 | 0,0432 | 0,0570 | 91,1 % |
| IQ2_M (GGUF) | 194,4 GB | 0,2137 | 0,2223 | 0,1361 | 0,1899 | 85,6 % |
| V3sr IQ2_XS-Q6p | 173,5 GB | 0,3153 | 0,3745 | 0,2372 | 0,6223 | 81,8 % |
| IQ2_S (GGUF) | 171,0 GB | 0,2681 | 0,3267 | 0,1743 | 0,2592 | 84,1 % |
| IQ1_M (GGUF) | 139,1 GB | 0,4259 | 0,6822 | 0,3596 | 0,5224 | 78,9 % |

Resultados del modelo base Ling-3.3-flash reportados en la model card (frente a Ling-3.2-flash):

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1 % | 39,0 % |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas completas) | 24,8 % | 38,0 % |
| AA-Omniscience (tasa de alucinación) | 34,7 % | 20,8 % |
| AA-Omniscience (precisión) | 31,8 % | 34,0 % |

## Requisitos de hardware

- VRAM estimada: 231 GB en GPU con 32.768 tokens de contexto y caché de 32.768, según la model card; el repositorio ocupa 225,5 GB en disco.
- GPUs recomendadas: dos NVIDIA H200 son la configuración de referencia para alcanzar 23,6 tokens por segundo con 32.768 tokens de contexto.
- No cabe en GPUs de consumo: incluso las RTX 4090 (24 GB) quedarían muy lejos de los 231 GB necesarios.
- Opciones de despliegue: TabbyAPI con la rama `ling-3.3` del fork de ExLlamaV3 de Xylolabs (commit `e3fead4f08` de TabbyAPI y commit `4e7b1ed980` de exllamav3-ling); se requiere Python 3.10 a 3.14.
- Latencia y throughput: 23,6 tokens por segundo con 32.768 tokens de contexto en dos H200.
- ExLlamaV3 1.7.6 no puede cargar el modelo; es obligatorio aplicar el parche de la rama `ling-3.3`.

## Comparativa con modelos similares

| Modelo | Tamano | Parametros | Contexto | Licencia | Calidad de cuantizacion (KL chat) |
|---|---|---|---|---|---|
| EXL3 3,0 bpw (este) | 225,3 GB | 112.634.871.488 almacenados (560B base) | 32.768 configurado (1M en el base) | MIT | 0,0797 |
| Q3_K_M GGUF | 277,7 GB | 560B base | no disponible | MIT (el base) | 0,0960 |
| MLX 3-bit | 257,2 GB | 560B base | no disponible | MIT (el base) | 0,0974 |
| IQ3_M GGUF | 255,2 GB | 560B base | no disponible | MIT (el base) | 0,1273 |
| IQ2_M GGUF | 194,4 GB | 560B base | no disponible | MIT (el base) | 0,2137 |

No se dispone de información sobre modelos comparables de otros desarrolladores con la misma arquitectura y escala.

## Limitaciones y advertencias

- Solo texto: los componentes de visión y vídeo del modelo base no están presentes en esta cuantización.
- Idiomas: únicamente inglés y chino; no hay soporte declarado de castellano.
- Riesgo de alucinación: la tasa del modelo base en AA-Omniscience es del 20,8 %, aunque mejora respecto al 34,7 % de Ling-3.2-flash.
- Divergencia de cuantización: la KL en chat de 0,0797 y el 91,1 % de coincidencia top-1 suponen una degradación medible frente al modelo original; para aplicaciones sensibles a la precisión exacta conviene validar esta versión.
- Dependencia de un fork: requiere el parche de Xylolabs a ExLlamaV3 (rama `ling-3.3`); ExLlamaV3 1.7.6 no carga el modelo. Esto puede complicar el mantenimiento a largo plazo.
- Hardware: 231 GB de memoria en GPU para 32.768 tokens de contexto; no es desplegable en infraestructura de consumo.
- Licencia MIT: permite uso comercial, pero conviene revisar NOTICE del repositorio por si incluye atribuciones adicionales.
- Modelo muy reciente: el repositorio tiene cero descargas y cero likes en el momento de redactar la ficha; la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-EXL3-3.0bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Modelo base anterior: https://huggingface.co/inclusionAI/Ling-3.2-flash
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Perfil de inclusionAI: https://huggingface.co/inclusionAI
- FORK de ExLlamaV3: https://github.com/XylolabsInc/exllamav3/tree/ling-3.3
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Comparativa GGUF de V3sr: https://huggingface.co/V3sr/Ling-3.3-flash-chonk-GGUF
- Metodología de benchmarks: BENCHMARKS.md en el repositorio
- NOTICE de licencia: NOTICE en el repositorio
