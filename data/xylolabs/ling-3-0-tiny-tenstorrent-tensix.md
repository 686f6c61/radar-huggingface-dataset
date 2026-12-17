# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix es una cuantizacion de los pesos de inclusionAI/Ling-3.0-tiny realizada por Xylolabs para su despliegue en NPUs Tenstorrent Tensix (Wormhole y Blackhole). El modelo emplea una arquitectura hibrida de tipo "bailing_hybrid" (combinacion de atencion lineal/KDA y MLA) y se distribuye en formato block-floating-point bfloat4_b, con el resto de capas en bf16 o float32. El repositorio ocupa 15,8 GB, aunque el conjunto empaquetado bfp4 ocupa 4,794 GB.

La relevancia de esta ficha radica en que es un ejemplo de cuantizacion de bajo bit-width orientada a aceleradores no-GPU, con una metodologia de evaluacion explicita basada en divergencia KL frente a BF16 sobre texto en ingles y coreano. El modelo base es Ling-3.0-tiny de inclusionAI, y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida "bailing_hybrid" (KDA y MLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (block-floating-point) en KDA, MLA, MLP denso, expertos y LM head; bf16/float32 en el resto |
| Idiomas soportados | no disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado bfp4) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura hibrida denominada "bailing_hybrid", que combina mecanismos de atencion lineal (KDA) con atencion multi-cabeza latente (MLA). La cuantizacion aplicada por Xylolabs usa block-floating-point bfloat4_b sobre las proyecciones KDA y MLA, las MLP densas, los expertos y el LM head, manteniendo el resto de tensores en bf16 o float32. El conjunto empaquetado ocupa 4,794 GB y presenta una divergencia KL media de 0,0903 frente a BF16, medida sobre 16.276 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat.

La cuantizacion incluye excepciones de empaquetado para q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23: en q_b_proj se conservan las primeras 128 filas por cabeza y se reordenan las ultimas 64 en filas pares seguidas de impares; en kv_a_proj_with_mqa se conservan las primeras 512 filas y se aplica la misma permutacion par/impar a las ultimas 64. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en el pipeline text-generation.
- Razonamiento y codigo: capacidades inferidas del modelo base Ling-3.0-tiny, no documentadas en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano; no se documenta la lista completa de idiomas.
- Capacidad especial: cuantizacion block-floating-point bfloat4_b optimizada para NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.

## Casos de uso

- Despliegue en NPUs Tenstorrent Wormhole y Blackhole: el modelo esta empaquetado especificamente para el stack tt-metal/ttnn/tt-forge, lo que permite ejecutar inferencia de Ling-3.0-tiny en aceleradores Tensix con un conjunto de pesos de 4,794 GB.
- Inferencia de bajo consumo en hardware no-GPU: la cuantizacion bfloat4_b reduce el peso empaquetado a 4,794 GB frente a los 15,8 GB del repositorio completo, adecuado para entornos con memoria limitada en NPU.
- Evaluacion de calidad de cuantizacion: la divergencia KL de 0,0903 frente a BF16 sobre 16.276 posiciones permite validar el impacto de la cuantizacion en ingles y coreano antes de desplegar.
- Generacion de texto en produccion con Transformers 4.57.1 y flash-linear-attention 0.4.2: el modelo se carga con trust_remote_code=True usando el codigo original, adecuado para pipelines que ya integran el modelo base.
- Investigacion en cuantizacion block-floating-point: el repositorio documenta el esquema de empaquetado y las permutaciones de filas, util como referencia para reproducir la tecnica en otros modelos hibridos.
- Prototipado de modelos hibridos KDA/MLA: al conservar la arquitectura original, sirve para experimentar con atencion lineal y MLA en entornos Tensix.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,0903 |
| Posiciones evaluadas | 16.276 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano, texto plano y plantilla de chat |
| Limite de referencia | 1,5 veces la KL de Q4_K_M |
| Tamano empaquetado bfp4 | 4,794 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,794 GB para el conjunto empaquetado bfp4; 15,8 GB para el repositorio completo.
- GPU recomendadas: no aplica como destino principal; el modelo esta orientado a NPUs Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU consumer: el quickstart requiere las dependencias CUDA/FLA del codigo original, pero no se documenta compatibilidad con GPUs consumer concretas.
- Opciones de despliegue: Transformers 4.57.1 con trust_remote_code=True y flash-linear-attention 0.4.2; scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion; stack tt-metal, ttnn y tt-forge para Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix | no disponible | no disponible | bfloat4_b (bfp4) | MIT | Hugging Face, 138 descargas |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | BF16 original | no disponible | Hugging Face (modelo base) |
| Referencia Q4_K_M | no disponible | no disponible | Q4_K_M | no disponible | usada como limite de KL (1,5x) |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion bfloat4_b introduce una divergencia KL media de 0,0903 frente a BF16, con posible degradacion en tareas sensibles a precision.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- La evaluacion KL solo cubre ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- El modelo requiere codigo personalizado con trust_remote_code=True y dependencias CUDA/FLA del modelo original, lo que limita su portabilidad fuera de ese entorno.
- El empaquetado bfp4 impone permutaciones especificas de filas en q_b_proj y kv_a_proj_with_mqa en capas concretas; una implementacion debe respetar ese orden para no degradar la salida.
- Licencia MIT para los pesos; el archivo de modelado original conserva cabecera Apache-2.0 y los scripts de Xylolabs tienen su propia licencia en LICENSE-CODE.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No hay datos de latencia, throughput ni requisitos de memoria en NPU mas alla del tamano empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de scripts: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
