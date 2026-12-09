# nxtlvltech/Qwen4-35B-A3B-B-Line-int8

## Resumen

Qwen4-35B-A3B-B-Line-int8 es una cuantización de 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario nxtlvltech bajo licencia Apache 2.0. Se trata de un bake específico para tarjetas Intel Arc Pro B70 y B65 (arquitectura Battlemage), orientado a obtener respuestas más cercanas al modelo BF16 original que la versión de 4 bits del mismo autor, a cambio de algo de velocidad y de espacio de KV cache.

El modelo conserva la arquitectura MoE del original (40 capas con 256 expertos enrutados por capa) y añade una tabla de embeddings por capa denominada "engram" de 20,5B parámetros. La cuantización aplica int8 simétrico con una escala fp32 por fila de salida (formato "w8r1") a los expertos enrutados y a la tabla engram, mientras que el resto del trunk (atención, proyecciones Gated DeltaNet, experto compartido, mezcladores de hiperconexión, lm_head, router, normas y torre de visión) se guarda en BF16 y B-Line lo convierte a int8 en tiempo de carga.

Su relevancia es doble: por un lado demuestra que es posible servir un modelo MoE de gran tamaño en hardware consumer/prosumer Intel con pérdida de calidad mínima frente a BF16 (KL de 0,0272 frente a 0,0445 del build de 4 bits); por otro, depende de un runtime propio (B-Line, fork de Xenithium) y no funciona en transformers, vLLM, SGLang ni llama.cpp, lo que limita enormemente su adopción fuera del ecosistema Intel Arc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, hiperconexiones y torre de visión (base Qwen4-35B-A3B) |
| Parametros totales | 35B (modelo base) + 20,5B de tabla engram; ~60 GB en disco |
| Parametros activos | 3B (A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (pool KV de 1.853.568 tokens en 2 tarjetas) |
| Tipos de cuantizacion | int8 simétrico por fila (w8r1, W8A16) con round-to-nearest sin calibración; trunk en BF16 convertido a int8 en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (expertos `experts-L00..L39`, trunk `trunk-00/01`, engram `ple-int8-00..07`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, del que se activan aproximadamente 3B parámetros por token. Incorpora proyecciones Gated DeltaNet, mecanismos de hiperconexión (hyper-connection mixers), un experto compartido y una torre de visión, lo que explica su pipeline `image-text-to-text`. Sobre esta base, el bake de nxtlvltech no reentrena: aplica cuantización post-entrenamiento de tipo RTN (round-to-nearest) sin datos de calibración, con una escala fp32 simétrica por fila de salida para los expertos y para la tabla engram.

La innovación técnica del artefacto no está en el modelo sino en el runtime: B-Line, un fork modificado de Xenithium de Niluthon, que ejecuta las matrices densas grandes y el lm_head como int8 por fila convertido en carga, mantiene router, gates, convoluciones y normas en BF16, y conserva la tabla engram en RAM del host (unos 30 GB). El autor reporta verificación bit-exacta del kernel GPU de expertos int8 (628/628 comprobaciones) y resultados idénticos en la comprobación KL con 1 y con 4 filas por paso. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (`image-text-to-text`), gracias a la torre de visión incluida en el trunk.
- Soporte de tool calling / function calling, con corrección específica en B-Line rc4: con `tool_choice: "none"` las herramientas no se renderizan en el prompt y se evitan respuestas vacías.
- Devolución de tool calls escritas dentro del bloque de razonamiento (etiquetas think) cuando la petición incluye herramientas.
- Modo de razonamiento configurable ("effort xhigh" en las pruebas del autor) y presupuesto de tokens de pensamiento (budget 6.144 en los benchmarks).
- Capacidades de agente multi-paso: el autor reporta 18 de 18 ejecuciones correctas en seis tareas de agente.
- Contexto largo: hasta 1M tokens en el pool KV de dos tarjetas.
- Decodificación especulativa mediante un drafter externo (DFlash2 de RadixArk, no incluido en el repo).

## Casos de uso

- Despliegue de un MoE de 35B en estaciones de trabajo con dos Intel Arc Pro B70/B65: el bake permite ejecutar el modelo completo en 64 GB de VRAM repartidos en dos tarjetas, algo imposible con una sola.
- Asistentes de código en local con contexto largo: la ventana de hasta 1M tokens y el soporte de tool calling permiten integrar el modelo en pipelines de revisión de repositorios completos o generación de parches multi-archivo.
- Agentes autónomos con herramientas: las pruebas del autor (18/18 en seis tareas) y el manejo correcto de `tool_choice` lo hacen apto para orquestación de funciones en entornos controlados.
- Análisis de documentos e imágenes: la torre de visión y el pipeline image-text-to-text permiten extracción de información de capturas, diagramas o documentos escaneados junto a texto.
- Chat multi-turno de contexto muy largo: el pool KV de 1,85M tokens admite aproximadamente siete conversaciones simultáneas de 262K tokens, útil para atención al cliente con historial extenso.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de int8 frente a BF16 y 4 bits en un MoE real, con métricas KL y coincidencia de top token publicadas.
- Inferencia por lotes en servidor pequeño: con 16 usuarios concurrentes el autor mide 801 tok/s agregados, adecuado para un servicio interno de baja/media carga.

## Benchmarks y rendimiento

Datos publicados por el autor (2x Arc Pro B70, 5 de diciembre de 2026, temperatura 0,6, effort xhigh, budget 6.144):

| Metrica | 4-bit | 8-bit | BF16 |
|---|---:|---:|---:|
| KL frente a BF16 en tarjetas (2.048 tokens) | 0,0445 | 0,0272 | - |
| Mismo top token que BF16 | 92,0 % | 94,5-94,8 % | - |
| Perplejidad | 3,84 | 3,81 | 3,80 |
| Banco de preguntas B-Line | 253/315 | 253/315 | - |
| Conjunto de código B-Line | 87/108 | 86/108 | - |
| KL en harness CPU (solo expertos) | 0,0615 | 0,0158 | - |
| Mismo top token en harness CPU | 91,56 % | 95,97 % | - |

Rendimiento (tok/s):

| Usuarios | 4-bit | 8-bit |
|---|---:|---:|
| 1 | 424 | 364 (0,86x) |
| 4 simultáneos, total | 675 | 595 |
| 16 simultáneos, total | 839 | 801 |

Prefill medido en rc4: ~9.850 tok/s a 6K y ~10.300 tok/s a 32K. Con una sola tarjeta solo caben 4.643 de 10.240 expertos y el rendimiento cae a 142 tok/s por usuario. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: se necesitan 2 tarjetas Intel Arc Pro B70 o B65 de 32 GB cada una (64 GB totales); una sola tarjeta no aloja todos los expertos.
- RAM de host: unos 30 GB libres, ya que la tabla engram se mantiene en RAM.
- GPU recomendadas: exclusivamente Intel Arc Pro B70 / B65 (Battlemage). No hay soporte para NVIDIA ni AMD en el runtime B-Line.
- Consumer GPU: no cabe en GPU de consumo convencionales; requiere el hardware Intel Arc Pro indicado.
- Runtime: B-Line (fork de Xenithium) commit `7cf0ed9` o posterior, con soporte int8; Intel compute-runtime 26.44. No carga en transformers, vLLM, SGLang ni llama.cpp.
- Almacenamiento: ~60 GB para los pesos; los packs nativos de expertos (unos 32 GB) pueden generarse con `build/xenithium-bake pack-native` para acelerar la carga.
- Latencia/throughput: 364 tok/s con 1 usuario, 595 tok/s con 4 y 801 tok/s con 16 en 2x B70; prefill de ~9.850-10.300 tok/s.
- Nota del autor: la caja de pruebas usa 12 tarjetas en PCIe x8 Gen4; en slots x16 los números podrían ser superiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-B-Line-int8 (este) | 35B + 20,5B engram | 1M | 0,0272 | Apache 2.0 | Solo B-Line / Intel Arc |
| Qwen4-35B-A3B-B-Line-int4 | 35B + 20,5B engram | 1M | 0,0445 | Apache 2.0 | Solo B-Line / Intel Arc |
| Qwen4-35B-A3B (BF16) | 35B + 20,5B engram | 1M | referencia | Apache 2.0 | Ecosistema estándar (según modelo base) |

La comparativa con alternativas de otros fabricantes (por ejemplo, otros MoE de ~30-40B con ~3B activos) no está disponible en la información proporcionada. Frente al build de 4 bits del mismo autor, el de 8 bits es más fiel a BF16 en métricas objetivas (KL 0,0272 frente a 0,0445; perplejidad 3,81 frente a 3,84) pero rinde un 14 % menos con un usuario y reduce el pool KV de 3,4M a 1,85M tokens.

## Limitaciones y advertencias

- Dependencia total del runtime B-Line: no funciona en transformers, vLLM, SGLang ni llama.cpp, lo que excluye su uso en la mayoría de stacks de producción estándar.
- Requiere hardware Intel Arc Pro B70/B65 exclusivamente; no hay soporte para GPU NVIDIA o AMD.
- Necesita dos tarjetas: con una sola, el rendimiento cae a 142 tok/s y solo se alojan 4.643 de 10.240 expertos.
- El autor reconoce que en respuestas normales B-Line va un 3-8 % por detrás de Xenithium upstream a 4-16 usuarios, y que no reclama ser más rápido que upstream en dos tarjetas.
- Las puntuaciones de preguntas y código son iguales dentro del ruido entre 4 y 8 bits: la mejora es de fidelidad numérica, no de calidad medible en esos tests.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas soportados no documentados en la ficha; la cobertura multilingüe depende del modelo base Qwen4.
- La tabla engram en RAM del host añade ~30 GB de requisito de memoria y puede afectar a la latencia en sistemas con poca RAM.
- El drafter DFlash2 y la capa MTP no están incluidos en el repo; el drafter pertenece a RadixArk y debe descargarse por separado conservando su licencia.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción y todos los números provienen de su propia caja de pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits del mismo autor: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Runtime B-Line: https://github.com/nxtlvlyt/b-line
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
