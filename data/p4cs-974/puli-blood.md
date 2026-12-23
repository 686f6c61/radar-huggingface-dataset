# p4cs-974/puli-blood

## Resumen

puli-blood es un paquete de inferencia publicado por el usuario p4cs-974 que reúne los pesos ternarios sin modificar de LoyalAI/Loyal-Puli-30B (6,9 GB) junto con un drafter cuantizado a 4 bits (`drafter.safetensors`, 1,5 GB) derivado de z-lab/Muse-Glimmer-30B-DFlash2, pensado para ejecutar el modelo en Macs con Apple Silicon mediante el motor propio Blood + Metal 4. No es un modelo nuevo entrenado desde cero, sino un bundle de pesos y artefactos de decodificación especulativa orientado a un runtime concreto (macOS arm64, servidor compatible con la API de OpenAI en el puerto 8789).

El modelo subyacente es Loyal Puli 30B, de Loyal (LoyalAI), con pesos ternarios y 30.000 millones de parámetros nominales, y el modelo base de la familia es meta-models/Muse-Glimmer-30B, de Meta, bajo Apache 2.0. La relevancia práctica del repositorio está en que demuestra la ejecución de un modelo de 30B en memoria unificada de 24 GB con contexto de 128k y decodificación especulativa, con métricas publicadas de velocidad de prefill y decode en un M4 Pro.

El proyecto es independiente y no está respaldado por Loyal. La licencia de los pesos (No Anthropic License v1.0) impone restricciones de uso e integración con productos de Anthropic y exige atribución, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (según tags del repositorio; detalles de capas no disponibles) |
| Parametros totales | 30B (nominales, según nombre del modelo base Loyal-Puli-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (según benchmarks publicados en la model card) |
| Tipos de cuantizacion | Pesos ternarios (6,9 GB); drafter cuantizado a 4 bits (capas lineales 4-bit grupo 64, norms/convs FP32, codebooks FP16) |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (NAL) para los pesos; Apache 2.0 para el drafter y el modelo base; MIT para el código del motor |
| Formato de pesos | safetensors con ficheros por capa (`embedding.st`, `head.st`, `scales.st`, `layer-00.st`–`layer-51.st`), más `drafter.safetensors` |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de Loyal Puli 30B: los pesos se incluyen sin cambios desde LoyalAI/Loyal-Puli-30B. Los tags indican pesos ternarios, lo que reduce el tamaño en disco a 6,9 GB para un modelo de 30B, y la nomenclatura de ficheros (`layer-00.st` a `layer-51.st`, más `embedding.st`, `head.st` y `scales.st`) sugiere 52 bloques de transformer con escalas por capa, coherente con una cuantización ternaria con factores de escala. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica principal del bundle es la decodificación especulativa: se acompaña un drafter de 1,5 GB derivado de Muse-Glimmer-30B-DFlash2, cuantizado a 4 bits, que propone tokens verificados por el modelo principal. El motor `puli-blood` (Blood + Metal 4) implementa además caché de prompt en disco y gestión de herramientas en conversaciones activas. El modelo base declarado de la familia, Muse-Glimmer-30B, es de Meta y se distribuye bajo Apache 2.0.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Razonamiento (`reasoning`) y uso de herramientas (`tool-use`), con soporte de function calling a través de la API compatible con OpenAI del servidor.
- Ejecución de agentes con inserción de herramientas a mitad de conversación (la model card mide el coste de añadir una tool en 2,1 s).
- Contexto largo de hasta 128k tokens, con caché de prompt persistente en disco.
- Decodificación especulativa para acelerar la generación con el drafter DFlash2.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistentes conversacionales locales en Mac: el servidor expone un endpoint compatible con OpenAI en `http://127.0.0.1:8789/v1`, de modo que cualquier cliente existente puede conectarse sin cambios y mantener conversaciones multi-turno con contexto de 128k.
- Agentes con herramientas en escritorio: el soporte de tool calling y la capacidad de añadir herramientas a mitad de chat permiten construir agentes que consultan APIs locales o ficheros del sistema con una latencia de cambio de herramienta de unos 2,1 s.
- Procesamiento de documentos largos: con 128k de contexto y caché de prompt en disco, el modelo es adecuado para resumir o consultar repositorios de documentación; la model card reporta 0,39 s de espera al reutilizar la caché de un prompt de 3.745 tokens.
- Prototipado de razonamiento en local sin GPU dedicada: en un M4 Pro de 24 GB se obtienen 34,3 tok/s de decode en prompts cortos y 24,0 tok/s con prompts de 3.969 tokens, suficiente para desarrollo interactivo.
- Evaluación de cuantización ternaria: el bundle sirve como referencia reproducible para medir el impacto de pesos ternarios más decodificación especulativa frente a alternativas MLX (`puli_mlx.py`), con tokens greedy idénticos en todos los prompts probados.
- Servidor de inferencia personal en red local: el binario `puli-blood serve` en macOS arm64 permite atender peticiones de varios clientes en una máquina de escritorio con 13 GB de memoria libre y 9 GB de disco.

## Benchmarks y rendimiento

Rendimiento medido en un M4 Pro (16 núcleos GPU, 24 GB) con contexto de 128k y el drafter DFlash2, media de dos ejecuciones alternas, 96 tokens generados:

| Prompt | Decode tok/s (puli-blood / puli_mlx.py) | Aceleración | Prefill tok/s (puli-blood / puli_mlx.py) |
|---|---:|---:|---:|
| 77 tokens | 34,3 / 27,4 | 1,25× | 81,3 / 51,7 |
| 1.019 tokens | 27,9 / 21,9 | 1,28× | 102,2 / 101,4 |
| 3.969 tokens | 24,0 / 15,0 | 1,60× | 95,9 / 93,9 |

Memoria GPU máxima con contexto de 128k y drafter: 12,5 GB (12.820 MB).

Tiempo hasta el primer token con `puli-blood serve` sobre un prompt de sistema y herramientas de 3.745 tokens:

| Escenario | Espera |
|---|---:|
| Primer chat de la sesión | 40,8 s |
| Chat nuevo con caché de prompt en disco | 0,39 s |
| Siguiente mensaje | 0,38 s |
| La aplicación añade una herramienta a mitad de chat | 2,1 s |
| Chat nuevo con el modelo sin cargar | 3,5 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: unos 13 GB libres en macOS arm64 y 9 GB de disco para el bundle completo; pico de GPU de 12,5 GB con contexto de 128k y drafter.
- Hardware probado: Apple M4 Pro con 16 núcleos GPU y 24 GB de memoria unificada, con macOS 27.2.
- GPU de PC (A100, H100, RTX 4090): no disponible; el motor distribuido es exclusivo de Apple Silicon (Blood + Metal 4) y los pesos ternarios no están en formato GGUF.
- Despliegue: binario `puli-blood-macos-arm64` desde GitHub Releases, con `puli-blood serve` como servidor compatible con OpenAI; existe además una implementación de referencia `puli_mlx.py` para comparación.
- Latencia y throughput: 34,3 tok/s de decode y 81,3 tok/s de prefill en prompts de 77 tokens; 24,0 y 95,9 tok/s respectivamente en prompts de 3.969 tokens, según la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| puli-blood (bundle) | 30B nominales, pesos ternarios de 6,9 GB | 128k | NAL v1.0 para pesos; Apache 2.0 para drafter; MIT para motor | Hugging Face y GitHub |
| LoyalAI/Loyal-Puli-30B | 30B nominales, pesos ternarios | no disponible | NAL v1.0 | Hugging Face |
| meta-models/Muse-Glimmer-30B | 30B | no disponible | Apache 2.0 | Hugging Face |
| z-lab/Muse-Glimmer-30B-DFlash2 | drafter | no disponible | Apache 2.0 | Hugging Face |

La comparativa de rendimiento frente a modelos de 30B de otros fabricantes no está disponible en la información proporcionada. La única comparación cuantitativa publicada es interna: `puli-blood` frente a `puli_mlx.py`, con aceleraciones de 1,25× a 1,60× en decode.

## Limitaciones y advertencias

- Licencia restrictiva: la No Anthropic License v1.0 restringe el uso o la integración con productos de Anthropic (incluidos Claude y Claude Code) en su sección 11, y exige atribución ("Powered by Loyal Puli 30B by Loyal") en la sección 10. Revisar `LICENSE-NAL.txt` antes de cualquier uso comercial.
- Proyecto independiente: Loyal no ha creado ni respaldado este repositorio; no hay garantía de soporte ni de mantenimiento.
- Exclusivo de Apple Silicon: el motor y el procedimiento de arranque documentados solo cubren macOS arm64; no se ofrece ruta de despliegue para GPU NVIDIA ni formatos GGUF.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento en castellano sin evaluación propia.
- Riesgo de alucinación y sesgos: no hay documentación sobre evaluación de sesgos, seguridad o tasas de alucinación del modelo base.
- Primer arranque lento: 40,8 s hasta el primer token en el primer chat de la sesión con un prompt de 3.745 tokens; el rendimiento depende de la caché de prompt en disco.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que los problemas estén resueltos por la comunidad.
- Detalles de arquitectura y entrenamiento ausentes: no se documentan número de capas verificable, datos de entrenamiento ni proceso de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/p4cs-974/puli-blood
- Página del proyecto: https://p4cs.com.br/puli
- GitHub del motor: https://github.com/p4cs-974/puli-blood
- Modelo base Loyal Puli 30B: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Modelo base de la familia: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Drafter DFlash2: https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2
- Licencia NAL: https://huggingface.co/p4cs-974/puli-blood/blob/main/LICENSE-NAL.txt
