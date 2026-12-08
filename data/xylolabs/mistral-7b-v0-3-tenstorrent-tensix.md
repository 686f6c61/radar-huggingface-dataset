# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix es una distribucion cuantizada del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs y optimizada para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El repositorio no entrena un modelo nuevo: parte de los pesos originales de Mistral 7B v0.3 y los reempaqueta en formatos de coma flotante por bloques (block-floating-point, BFP) compatibles con el stack tt-metal, ttnn y tt-forge.

La propuesta de valor es el despliegue eficiente en hardware no-GPU. Ofrece dos variantes empaquetadas: una en bfloat4_b (BFP4) de 4,463 GB y otra en bfloat8_b (BFP8) de 7,953 GB, ambas con las capas de atencion y MLP cuantizadas y el resto de pesos en bf16. Cada carpeta incluye metadatos de cuantizacion (quant4.json), scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py).

El modelo hereda la arquitectura y capacidades del Mistral 7B v0.3 original, un transformer decoder-only de 7.000 millones de parametros con ventana de contexto de 32.768 tokens y licencia Apache 2.0. Es relevante para equipos que trabajan con silicio de Tenstorrent y necesitan un modelo de generacion de texto de tamano medio con pesos listos para cargar en DRAM del dispositivo mediante ttnn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral 7B v0.3); pesos empaquetados en BFP para Tensix |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el modelo base Mistral 7B v0.3) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; BFP8 (bfloat8_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado BFP; carpetas bfp4/ y bfp8/; metadatos quant4.json e index.json |

## Arquitectura y entrenamiento

El modelo base Mistral 7B v0.3 es un transformer decoder-only de 7.000 millones de parametros con atencion de ventana deslizante (sliding window attention), GQA y contexto extendido a 32.768 tokens respecto a versiones anteriores. Xylolabs no aporta entrenamiento adicional: la contribucion es un pipeline de cuantizacion post-entrenamiento (GPTQ con formatos block-floating-point) que reempaqueta las matrices de atencion y MLP en bfloat4_b o bfloat8_b, manteniendo el resto de tensores en bf16.

La innovacion tecnica esta en el empaquetado nativo para Tensix: cada matriz se almacena con un formato declarado en quant4.json, se indexa mediante model.safetensors.index.json y se carga en el dispositivo con ttnn.as_tensor usando layout TILE_LAYOUT y DRAM_MEMORY_CONFIG. El repositorio incluye utilidades para empaquetar (pack_tensix.py), verificar la rejilla de cuantizacion (verify_grid.py) y comprobar el round-trip de valores empaquetados contra el tensor original. La fidelidad se mide con divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto autoregresiva: el modelo es de tipo base (pretrained), continua texto y no incluye plantilla de chat.
- Razonamiento y conocimiento general heredados de Mistral 7B v0.3.
- Generacion de codigo y matematicas propias del modelo base (sin ajuste especifico documentado en esta distribucion).
- Capacidades multilingues del modelo base; la evaluacion de cuantizacion cubre ingles y coreano.
- Ejecucion en NPU Tensix mediante ttnn, con carga de pesos en DRAM del dispositivo.
- Soporte de dos precisiones seleccionables (BFP4 y BFP8) en una misma descarga.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en esta distribucion.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Wormhole o Blackhole: cargar la carpeta bfp8/ o bfp4/ en DRAM del dispositivo con ttnn para servir generacion de texto sin GPU, aprovechando el empaquetado nativo en TILE_LAYOUT.
- Prototipado de inferencia de bajo consumo: la variante BFP4 (4,463 GB empaquetados) reduce la huella de memoria y permite ejecutar un modelo de 7B en dispositivos con DRAM limitada, aceptando un KL medio de 0,01882 frente a BF16.
- Servicio de generacion de texto de calidad alta en hardware Tensix: la variante BFP8 mantiene un KL medio de 0,00040 frente a BF16, adecuada cuando la fidelidad respecto al modelo original es prioritaria.
- Investigacion en cuantizacion block-floating-point: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar la rejilla de cuantizacion sobre otras matrices o modelos.
- Evaluacion comparativa de precisiones: al incluir BFP4 y BFP8 en el mismo repositorio, se puede medir el impacto de la precision en la calidad de salida sobre el mismo modelo base.
- Pipelines de continuacion de texto y generacion de documentos: al ser un modelo base sin plantilla de chat, encaja en tareas de completado, resumen o redaccion donde se controla el prompt manualmente.
- Integracion en flujos de CI para validacion de pesos: verify_grid.py y el round-trip con --device permiten comprobar la integridad de los pesos empaquetados antes de desplegar.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion (KL media frente a BF16 sobre 8.184 posiciones de ingles y coreano):

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP; resto bf16 | 4,463 | 0,01882 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP; resto bf16 | 7,953 | 0,00040 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix (Wormhole, Blackhole); no esta pensado para GPU convencional, aunque la model card muestra un ejemplo con transformers y device_map="auto" en bf16.
- Huella de pesos: 4,463 GB (BFP4) y 7,953 GB (BFP8) empaquetados; el resto de tensores en bf16 anaden memoria adicional.
- Memoria del dispositivo: los pesos se cargan en DRAM del Tensix con ttnn.DRAM_MEMORY_CONFIG; se requiere capacidad de DRAM suficiente para la variante elegida.
- GPU consumer: no aplica como destino principal; en el ejemplo de transformers se usa bf16, lo que requiere aproximadamente 14 GB de VRAM para los 7B parametros, por lo que cabria en GPUs de 16 GB o mas.
- Opciones de despliegue: ttnn (tt-metal) para Tensix; transformers como via de referencia para cargar los pesos; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix | 7B | 32.768 | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face (163 descargas) |
| mistralai/Mistral-7B-v0.3 | 7B | 32.768 | safetensors bf16/fp16 | Apache 2.0 | Hugging Face (modelo base) |
| Mistral 7B v0.2 | 7B | 32.768 | safetensors bf16/fp16 | Apache 2.0 | Hugging Face (version anterior) |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base (pretrained): no incluye plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional sin formateo adicional.
- La cuantizacion BFP4 introduce una divergencia de KL media de 0,01882 frente a BF16, superior a la de BFP8 (0,00040); puede degradar la calidad en tareas sensibles.
- La evaluacion de fidelidad se limita a 8.184 posiciones de ingles y coreano; no hay garantias documentadas para otros idiomas.
- Riesgo de alucinacion y sesgos heredados del modelo base Mistral 7B v0.3, no reevaluados en esta distribucion.
- Dependencia de hardware Tenstorrent y del stack tt-metal/ttnn/tt-forge; no es portable directamente a GPU o CPU sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y la atribucion al modelo base.
- El repositorio ocupa 28,5 GB por incluir ambas variantes y utilidades; conviene descargar solo la carpeta necesaria con --include.
- No se documentan garantias de soporte, mantenimiento ni resultados de benchmarks de tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
