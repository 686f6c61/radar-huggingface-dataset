# ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4

## Resumen

V100 Mega Speed Honeypot V-4 es un checkpoint convertido de DeepSeek-V4.1-Flash-1214, un modelo MoE de la familia DeepSeek, publicado por el usuario ProprietaryLegal (Nick Mermiges, PLI Labs) el 26 de diciembre de 2026. No es un modelo entrenado desde cero: es una redistribución de pesos cuantizados a NVFP4 orientada a ejecutar el modelo completo en un nodo con cuatro GPU Tesla V100-SXM2 de 32 GB conectadas por NVLink, con todos los expertos en memoria del sistema y descarga parcial a CPU.

El problema que resuelve es concreto: DeepSeek-V4.1-Flash-1214 tiene 15.360 expertos enrutados que ocupan 260 GiB a 4 bits, mientras que cuatro V100 suman 128 GiB de VRAM. El checkpoint reparte los expertos por capa y por tarjeta, mantiene en cada GPU una parte "hot" y deja el resto en RAM anfitriona, con Engram (dos tablas de memoria) en 110,6 GB adicionales y el resto de pesos densos en GGUF y safetensors FP8. Es relevante porque demuestra que hardware Volta (SM70) de 2018 puede servir contextos de hasta 524.288 tokens con decodificación especulativa, aunque solo con el motor propietario del autor.

El repositorio pesa 421 GB y está bajo licencia MIT, pero los archivos están troceados para esa topología concreta: no cargan en Transformers, llama.cpp, Ollama, LM Studio ni vLLM estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (DeepSeek V4.1) con tablas Engram; cuantización mixta NVFP4/FP8, layout específico de 4 tarjetas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens (configuración máxima servida; el autor mide 3 chats simultáneos a esa longitud) |
| Tipos de cuantización | NVFP4/MXFP4 (4 bits por experto, escala de potencia de dos cada 32), FP8 nativo para seis matrices por capa, GGUF para pesos densos |
| Idiomas soportados | inglés (etiqueta `language: en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF y binarios propietarios (`experts/L..-r.-hot.bin`, `engram.bin`, `drafter/`) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (relación: cuantizado) |
| Tamaño del repositorio | 421,0 GB |
| Descargas / likes | 349 / 0 |

Además, el repositorio contiene: 160 archivos `experts/L00-r0-hot.bin` a `L39-r3-hot.bin` de 1,80 GB cada uno (40 capas x 4 tarjetas), `experts/manifest.json`, `engram.bin` y `engram.json` (110,6 GB), `dense.gguf` (7,47 GB), `DeepSeek-V4.1-Flash-1214-dense8.safetensors` (6,12 GB), `drafter/` (7,93 GB, borrador DSpark), `coarse-head/` (55 MB), `base/` (22 MB) y `SHA256SUMS`.

## Arquitectura y entrenamiento

La arquitectura del modelo base no se describe en detalle en la model card, más allá de que emplea mezcla de expertos con 15.360 expertos enrutados en 40 capas y dos tablas Engram en las capas 1 y 14. No se menciona qué es el mecanismo Engram ni su función.

Sobre el entrenamiento: la información disponible no recoge número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de conversión: los expertos enrutados provienen del pack NVFP4 de LibertAIDAI (`cfb4d6fa`), donde cada 32 valores comparten una escala de potencia de dos en lugar de una escala FP8 por cada 16. El autor afirma "nothing is rounded", es decir, que los valores se traducen sin redondeo adicional. Las seis matrices por capa en FP8 se copian con los bytes nativos de DeepSeek, y las tablas Engram se copian desde el mismo pack. La inferencia usa decodificación especulativa con un borrador DSpark de 7,93 GB y una tabla de ranking en `coarse-head/`.

## Capacidades

- Generación de texto en inglés; la model card no detalla tareas específicas (código, matemáticas, razonamiento).
- Visión no soportada: el autor indica explícitamente que "the vision tower is not included".
- Contexto largo de hasta 524.288 tokens; el autor mide 3 conversaciones simultáneas a esa longitud.
- Decodificación especulativa con borrador DSpark integrado.
- Se infiere razonamiento multimodal de texto y código por pertenecer a la familia DeepSeek V4.1, pero la model card no lo confirma.

## Casos de uso

- Procesamiento de documentos largos: el modelo sirve hasta 524.288 tokens de contexto, lo que permite cargar libros completos o expedientes legales sin troceado; en la medición del autor, leer un prompt de 128K tarda 19 segundos.
- Razón legal asistido por computadora sobre hardware reacondicionado: dado el origen del proyecto (PLI Labs, orientado a derecho), encaja en escenarios donde se necesita privacidad y contexto largo sin depender de API externas.
- Demostración y benchmarking de arquitecturas MoE en Volta: sirve para estudiar el trade-off entre offload a CPU y rendimiento especulativo en tarjetas SM70 sin capacidad FP4 nativa.
- Pruebas de cuantización NVFP4: permite validar el esquema de escala por bloque de 32 frente a FP8 por bloque de 16 en un modelo real de gran tamaño.
- Generación en inglés a baja concurrencia: con 3 chats simultáneos a 114-133 tokens/s por chat, es apto para asistencia a un usuario o un pequeño equipo.
- Investigación sobre contextos de 500K en una sola máquina: útil para experimentos de retrieval en prompts muy largos con batch reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Lo único cuantificado es el rendimiento del propio motor en cuatro V100-SXM2 32 GB:

| Métrica | Valor |
|---|---|
| Escritura por tipo de texto | 114 a 133 tokens/s |
| Lectura de prompt de 128K tokens | 19 segundos |
| Primera palabra de seguimiento en chat de 128K (pensamiento off) | 0,33 segundos |
| Chats concurrentes a 524.288 tokens | 3 |

Medido el 26 de diciembre de 2026 sobre cuatro V100-SXM2 32 GB a 200 W, Threadripper PRO de 12 núcleos, temperatura 0.

## Requisitos de hardware

- Cuatro Tesla V100-SXM2 de 32 GB en una sola placa NVLink.
- 308 GiB de memoria del sistema (el autor recomienda 411 GiB).
- Ocho núcleos de CPU con AVX2.
- Driver NVIDIA entre 550 y 580.
- Aproximadamente 455 GB de disco.
- GPU consumer: no compatible. El motor asume V100, SM70 y NVLink; no se menciona soporte en RTX 4090 u otras.
- Opciones de despliegue: solo el motor del repositorio de GitHub; Transformers, llama.cpp, Ollama, LM Studio y vLLM estándar no cargan estos archivos.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Notas |
|---|---|---|---|---|
| V100 Mega Speed Honeypot V-4 (este) | 15.360 expertos routed (totales no disponibles) | 524.288 | MIT | Solo cuatro V100-SXM2 32 GB NVLink |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Checkpoint original |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | no disponible | Pack NVFP4 fuente |

## Limitaciones y advertencias

- No es un checkpoint general: los archivos solo cargan en el motor propietario del repositorio y en la topología de cuatro V100. En otros entornos hay que recurrir al checkpoint original o al pack NVFP4 de LibertAIDAI.
- Solo inglés; no se documenta soporte multilingüe.
- Texto únicamente: la torre de visión no está incluida.
- No se han publicado benchmarks; no hay forma de verificar la calidad de las salidas.
- Los sesgos no se han documentado.
- Aunque la licencia MIT lo permite, el uso comercial está limitado por los requisitos hardware (cuatro V100 en NVLink, más de 300 GiB de RAM) y por la dependencia del motor propietario.
- Al ser un nombre comercial "Honeypot", el autor no aclara si existen restricciones adicionales fuera de la licencia declarada.
- El nombre anterior (Volta 4X AmPLIfy) sigue apuntando a este repositorio; documentos y enlaces antiguos pueden ser engañosos.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4
- Repositorio GitHub: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4
- Tabla completa de velocidades: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4/blob/main/docs/speed.md
- Requisitos: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4#what-it-needs
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack NVFP4 de LibertAIDAI: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- PLI Labs: https://proprietarylegal.ai/labs.html
