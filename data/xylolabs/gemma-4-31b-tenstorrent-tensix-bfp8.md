# Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma 4 31B es un modelo multimodal de Google (familia Gemma) publicado en 2026, y esta ficha concreta es una cuantizacion del mismo realizada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El repositorio contiene los pesos del modelo base `google/gemma-4-31B` reempaquetados en formatos de coma flotante por bloques (BFP4 y BFP8) compatibles con el stack `tt-metal`/`ttnn`/`tt-forge`, de modo que puedan cargarse directamente en el hardware sin conversion en tiempo de ejecucion.

El modelo base resuelve tareas de generacion de texto e imagen-a-texto (pipeline `image-text-to-text`), con 32.682.375.020 parametros reales segun los safetensors del repositorio. La relevancia de esta version no esta en el modelo en si, sino en el formato: permite desplegar un modelo de ~32,7 mil millones de parametros en aceleradores de inferencia de bajo consumo energetico con una degradacion de calidad medida y documentada (KL medio de 0,00154 para BFP8 y 0,02813 para BFP4 frente a BF16).

El repositorio ocupa 124 GB e incluye dos carpetas de cuantizacion (`bfp4/` y `bfp8/`), scripts de empaquetado y verificacion, y metadatos de que capa usa que formato. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), detalles no disponibles en la informacion proporcionada |
| Parametros totales | 32.682.375.020 (32,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16); block floating point |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con indice `model.safetensors.index.json`), empaquetado para `ttnn` |

Datos adicionales del repositorio:

| Metrica | bfp4 | bfp8 | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 23,534 | 33,938 | 61,39 | 18,687 |
| KL medio frente a BF16 | 0,02813 | 0,00154 | 0 | 0,03187 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Se sabe que es un modelo multimodal (procesa imagen y texto, pipeline `image-text-to-text`) de la familia Gemma 4 de Google, con 32,7 mil millones de parametros, y que existe un informe tecnico referenciado como arXiv:2607.02770 ("Gemma 4 Technical Report"). Los detalles sobre tipo de atencion, composicion del dataset de entrenamiento, numero de tokens o tecnicas de alineacion (RLHF/DPO) no estan disponibles en la model card de esta cuantizacion.

La innovacion tecnica de esta ficha es el esquema de cuantizacion por bloques (block floating point) con precision heterogenea por capa: en BFP4 las capas MLP usan `bfloat4_b` mientras que la atencion se mantiene en `bfloat8_b` y el resto en bf16, una asignacion selectiva que preserva las partes mas sensibles del modelo. El repositorio incluye un fichero `quant4.json` que declara el formato de cada matriz, y scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar la ida y vuelta de los pesos en el dispositivo Tensix.

## Capacidades

- Generacion de texto autoregresiva: el modelo es la version preentrenada (no ajustada para chat) y no incluye plantilla de conversacion.
- Procesamiento imagen-a-texto: el pipeline declarado es `image-text-to-text`, por lo que acepta entradas visuales ademas de texto.
- Inferencia en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante `ttnn`, con layouts `TILE_LAYOUT` y memoria DRAM del dispositivo.
- Compatibilidad con `transformers` en CPU/GPU para validacion y uso fuera del acelerador (cargando en `bfloat16`).
- Continuacion de texto sin instrucciones: al ser un modelo base, su uso natural es completar texto, no seguir dialogos.
- Capacidades multilingues: no confirmadas en la informacion; la evaluacion de calidad cubre ingles y coreano.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, modo thinking, audio ni agentes.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` en una NPU Wormhole o Blackhole para servir generacion de texto con un modelo de 32,7 B en 33,9 GB empaquetados, aprovechando el bajo consumo del acelerador.
- Validacion de pipelines de cuantizacion: usar `pack_tensix.py` y `verify_grid.py` para comprobar que el empaquetado BFP reproduce los valores originales antes de pasar a produccion.
- Investigacion sobre cuantizacion por bloques: comparar la degradacion KL de BFP4 (0,02813) y BFP8 (0,00154) frente a BF16 y Q4_K_M en tareas de continuacion de texto, con la metodologia documentada sobre WikiText-2 y Wikipedia en coreano.
- Prototipado de modelos multimodales en hardware no NVIDIA: emplear la variante BFP8 para tareas imagen-a-texto cuando el objetivo es medir el rendimiento del stack `tt-metal` en lugar de la calidad absoluta.
- Generacion de texto por lotes sin dialogo: al ser un modelo base sin plantilla de chat, encaja en tareas de continuacion, resumen o extraccion sobre corpus en ingles, con la ventana de contexto que soporte el modelo base.
- Evaluacion comparativa de formatos: mantener las dos carpetas (`bfp4/` y `bfp8/`) en el mismo repositorio permite alternar formatos segun la restriccion de memoria (23,5 GB frente a 33,9 GB) y medir el impacto en calidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato cuantitativo es la divergencia KL frente a BF16:

| Formato | KL medio frente a BF16 | Tamano (GB) |
|---|---|---|
| bfp8 | 0,00154 | 33,938 |
| bfp4 | 0,02813 | 23,534 |
| Q4_K_M (referencia) | 0,03187 | 18,687 |
| BF16 (base) | 0 | 61,39 |

La medicion cubre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano, con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 23,5 GB para la carpeta `bfp4/` y 33,9 GB para `bfp8/` en formato empaquetado; el modelo BF16 completo ocupa 61,39 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), con el stack `tt-metal`/`ttnn`/`tt-forge`.
- Uso en GPU: la model card muestra carga con `transformers` en `dtype="bfloat16"` y `device_map="auto"`, lo que requiere del orden de 65 GB de memoria para los pesos en bf16, es decir, una A100 80 GB o H100 80 GB; no cabe en GPU de consumo de 24 GB sin cuantizacion adicional.
- Despliegue: `ttnn` sobre Tensix (soporte oficial de este repositorio), `transformers` para validacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI para estas carpetas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-Tenstorrent-Tensix (BFP8) | 32,7 B | no disponible | BFP8 para Tensix; 33,9 GB | Apache 2.0 | Hugging Face (144 descargas) |
| google/gemma-4-31B (BF16) | 32,7 B | no disponible | BF16; 61,39 GB | Apache 2.0 | Hugging Face |
| gemma-4-31B Q4_K_M (llama.cpp) | 32,7 B | no disponible | GGUF Q4_K_M; 18,687 GB | Apache 2.0 | Referencia de cuantizacion citada en la model card |
| Xylolabs gemma-4-31B-Tenstorrent-Tensix (BFP4) | 32,7 B | no disponible | BFP4 para Tensix; 23,5 GB | Apache 2.0 | Hugging Face (mismo repositorio) |

No se dispone de datos de rendimiento por tarea para comparar la calidad funcional entre estas variantes; solo la KL frente a BF16.

## Limitaciones y advertencias

- Modelo base preentrenado: no tiene plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional.
- La cuantizacion introduce degradacion: KL medio de 0,00154 (BFP8) y 0,02813 (BFP4) frente a BF16; BFP4 queda cerca del Q4_K_M de llama.cpp (0,03187) en divergencia.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en castellano no esta medido.
- Los pesos estan empaquetados para Tensix; usarlos fuera de ese hardware requiere el flujo de `transformers` en bf16 y no aprovecha el formato BFP.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero son esperables en un modelo base sin alineacion.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar el fichero `NOTICE` por los cambios introducidos por Xylolabs.
- El repositorio se reorganizo el 2026-11-27 fusionando los antiguos repos BFP4 y BFP8; enlaces o rutas antiguas pueden estar obsoletos.
- No se publican benchmarks de tareas, latencia ni throughput, lo que dificulta estimar el rendimiento real en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix/blob/main/LICENSE
