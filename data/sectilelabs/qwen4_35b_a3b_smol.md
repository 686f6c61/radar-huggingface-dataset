# SectileLabs/qwen4_35b_a3b_smol

## Resumen

Qwen4-35B-A3B, GInfer SMOL es un paquete de inferencia empaquetado en un único fichero por Sectile Labs, derivado del modelo base Qwen/Qwen4-35B-A3B. No es un modelo nuevo, sino una redistribución cuantizada y optimizada para su motor propietario GInfer, orientado a GPUs NVIDIA Blackwell. El paquete combina pesos cuantizados (mayoritariamente 2 bits sin datos para los expertos enrutados, con AutoRound de 4 bits retenido en ocho capas) y un drafter de decodificación especulativa (DFlash2 en BF16 o MTP) para acelerar la generación.

El modelo subyacente es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que permite una inferencia mucho más económica que un modelo denso del mismo tamaño. La relevancia de este paquete radica en que reduce el peso a unos 28 GB (frente a los ~70 GB en BF16 de un modelo de 35B), permitiendo su despliegue en GPUs de consumo de gama alta como la RTX 5090 de 32 GB, aunque con desbordamiento a RAM del sistema en tarjetas por debajo de 32 GB.

La licencia es Apache 2.0, heredada del modelo base y del drafter, lo que facilita el uso comercial. Sin embargo, el formato propietario `.ginfer` solo funciona en GInfer y GChat, lo que limita su portabilidad frente a cuantizaciones GGUF o safetensors estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (aproximado, según nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits data-free en expertos enrutados + AutoRound 4 bits en 8 capas; drafter DFlash2 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ginfer` (propietario, solo GInfer/GChat) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sectile Labs no ha entrenado el modelo desde cero, sino que ha aplicado una cuantización agresiva: 2 bits data-free para la mayoría de expertos enrutados y AutoRound de 4 bits retenido en ocho capas, presumiblemente para preservar precisión en capas críticas. El paquete incorpora además un drafter de decodificación especulativa: DFlash2 en BF16 (por defecto) o MTP (versión previa). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica principal de este paquete es la combinación de cuantización extrema con decodificación especulativa en un único fichero ejecutable por GInfer. El motor detecta automáticamente la memoria disponible en GPU y RAM del sistema, y en tarjetas con menos de 32 GB mantiene algunos expertos en RAM del sistema, lo que ralentiza las respuestas. Se ofrecen variantes con tensor-parallel size 1, 2 y 4 para escalar en múltiples GPU.

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen4-35B-A3B).
- Procesamiento de imágenes: el paquete se ha probado con prompts que incluyen imagen en configuraciones multi-GPU y en RTX PRO 6000 Blackwell, lo que indica soporte multimodal de entrada.
- Decodificación especulativa mediante drafter DFlash2 o MTP para reducir latencia.
- Ejecución en modo multi-chat: probado con ocho chats simultáneos en configuraciones de 2 y 4 GPU.
- Soporte de tensor-parallel para escalar en 2 o 4 GPU idénticas.
- No se dispone de información sobre tool calling, function calling, agentes, modo thinking ni capacidades multilingües específicas.

## Casos de uso

- Despliegue en estación de trabajo con una RTX 5090 (32 GB): el fichero por defecto (`qwen4_35b_a3b_smol_df2.ginfer`, ~28 GB) cabe casi por completo en VRAM, permitiendo inferencia local de un MoE de 35B con decodificación especulativa y latencia reducida.
- Servicio de chat multiusuario en clúster de 2 o 4 GPU: las variantes `tp2` y `tp4` están diseñadas para repartir el modelo entre tarjetas idénticas y se han validado con ocho chats concurrentes, un prompt de 2.200 tokens y una imagen, lo que encaja en un servicio de atención al cliente o asistente interno con carga moderada.
- Procesamiento de documentos con imagen: al haberse probado con prompts que incluyen imagen, el paquete es adecuado para tareas de extracción de información de capturas, formularios o diagramas en un entorno controlado con GPU Blackwell.
- Prototipado rápido de aplicaciones de razonamiento en local: la cuantización a 2 bits reduce el peso a ~28 GB, permitiendo experimentar con un modelo de 35B en hardware de consumo sin depender de la nube.
- Evaluación comparativa de cuantizaciones: al convivir en el mismo repositorio las variantes DFlash2 y MTP, es posible medir el impacto del drafter en throughput y calidad sobre el mismo modelo base.
- Integración en GChat: el paquete está pensado para ejecutarse en GChat, el cliente de Sectile Labs, lo que lo hace adecuado para despliegues internos de chat con imagen sobre GPUs NVIDIA Blackwell.
- Inferencia en tarjetas con menos de 32 GB: aunque con penalización de latencia por el desbordamiento de expertos a RAM del sistema, permite ejecutar el modelo en GPUs de gama media cuando no hay alternativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~28 GB para el fichero por defecto (`df2`, 28.215.681.024 bytes); ~27,4 GB para la variante MTP.
- GPU recomendadas: cualquier GPU NVIDIA Blackwell. Probado en RTX PRO 6000 Blackwell (96 GB) con texto, y en GeForce RTX 5090 (32 GB) con texto usando el fichero MTP.
- Configuraciones multi-GPU: los ficheros `tp2` y `tp4` se probaron en NVIDIA CMP 170HX con ocho chats concurrentes, prompt de 2.200 tokens e imagen; no se han probado aún en GPUs Blackwell.
- En tarjetas con menos de 32 GB, GInfer mantiene algunos expertos en RAM del sistema, lo que ralentiza las respuestas.
- Opciones de despliegue: exclusivamente GInfer y GChat (formato `.ginfer` propietario). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B, GInfer SMOL | 35B totales / 3B activos | no disponible | `.ginfer` (propietario) | Apache 2.0 | Solo GInfer/GChat |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face, ecosistema estándar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos + drafter | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |

La diferencia clave frente al modelo base y al drafter de RadixArk es el formato: los originales son portables en el ecosistema estándar, mientras que el paquete de Sectile Labs solo se ejecuta en GInfer. A cambio, ofrece cuantización a 2 bits y empaquetado en un único fichero con drafter integrado.

## Limitaciones y advertencias

- Formato propietario `.ginfer`: solo funciona en GInfer y GChat, lo que impide su uso en vLLM, llama.cpp, Ollama, TGI u otros motores.
- Cuantización muy agresiva (2 bits data-free en la mayoría de expertos): es previsible una degradación de calidad frente al modelo base en BF16, aunque no se publican métricas que la cuantifiquen.
- En GPUs con menos de 32 GB, el desbordamiento de expertos a RAM del sistema ralentiza las respuestas.
- Las variantes `tp2` y `tp4` no se han probado en GPUs Blackwell; solo en CMP 170HX.
- El fichero MTP solo se ha probado con imágenes en RTX PRO 6000 Blackwell, no en RTX 5090.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- Aunque la licencia Apache 2.0 permite uso comercial, las licencias upstream (Qwen y RadixArk) siguen aplicando a los pesos convertidos; conviene revisar `LICENSE` y `LICENSE-DFlash2` en el repositorio.
- Verificar la integridad del fichero con `sha256sum` antes de usarlo, comparando con la tabla de hashes de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SectileLabs/qwen4_35b_a3b_smol
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Licencia DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8/LICENSE
