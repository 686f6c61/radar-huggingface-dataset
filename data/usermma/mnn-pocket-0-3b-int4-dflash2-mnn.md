# usermma/MNN-Pocket-0.3B-INT4-DFlash2-MNN

## Resumen

MNN-Pocket-0.3B INT4-DFlash2-MNN es un paquete de inferencia listo para ejecutar que combina el modelo objetivo taobao-mnn/MNN-Pocket-0.3B, cuantizado a INT4 en formato MNN, con su borrador de decodificacion especulativa DFlash2. Lo publica el usuario usermma como exportacion derivada de los repositorios originales de taobao-mnn (Alibaba). El paquete resuelve un problema practico: permite desplegar en un solo directorio tanto el modelo como el modulo de decodificacion especulativa, sin necesidad de ensamblar artefactos ni renombrar ficheros.

El modelo objetivo es un transformer Qwen3ForCausalLM de 28 capas, dimension oculta 896 y vocabulario de 65536 tokens, con aproximadamente 0,3 mil millones de parametros. El borrador DFlash2 es una red de 3 capas que propone bloques de 8 tokens por pasada y comparte el embedding de tokens y la cabeza LM del objetivo. La exportacion esta pensada para el runtime de decodificacion especulativa de MNN (Alibaba), con cuantizacion W4 en bloques de 64.

Su relevancia actual radica en que ofrece aceleracion de decodificacion en dispositivos de borde y moviles con un consumo de almacenamiento minimo (el repositorio ocupa 0,2 GB). Es una pieza de infraestructura para quien quiera probar decodificacion especulativa sobre un modelo pequeno en CPU o hardware movil sin montar el pipeline de exportacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) con borrador especulativo DFlash2 (3 capas) |
| Parametros totales | Aproximadamente 0,3 mil millones (modelo objetivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (W4, tamano de bloque 64) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (llm.mnn, dflash.mnn, dflash_fc.mnn, dflash_kvmat.mnn y sus ficheros .weight) |

## Arquitectura y entrenamiento

El modelo objetivo sigue la arquitectura Qwen3: 28 capas, dimension oculta 896 y vocabulario de 65536 tokens, exportado desde pesos BF16 en safetensors a MNN INT4. El modulo DFlash2 es un borrador de decodificacion especulativa de 3 capas que propone un bloque de B = 8 tokens por pasada y reutiliza el embedding de tokens y la cabeza LM del objetivo (no tiene cabeza propia). El exportador anade el cableado en config.json: speculative_type dflash, dflash_block_size 8, dflash_mask_token_id 65521, dflash_target_layer_ids [1, 7, 13, 19, 25], dflash_shift_label false y dflash_shared_lmhead_input apuntando a la salida de la capa de normalizacion final.

La conversion se realizo con llmexport.py de alibaba/MNN (commit b6a32165e2855106b76852fba80793d58a829663) y pymnn 3.6.2 para la conversion ONNX a MNN, a partir de los pesos BF16 originales sin modificar. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion destacable es la decodificacion especulativa con bloques de 8 tokens y verificacion/rollback en el runtime MNN.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Decodificacion especulativa con el borrador DFlash2 (bloques de 8 tokens, verificacion y rollback).
- Modo thinking desactivado por el cargador del borrador DFlash (perjudica la aceptacion del borrador en Qwen3).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision o audio: no disponible.

## Casos de uso

- Pruebas de decodificacion especulativa en movil: desplegar el par objetivo y borrador en un iPad Pro (M5) o Snapdragon 8 Gen 5 para medir la aceleracion real (1,65x y 1,15x reportados por el upstream) sin montar el pipeline de exportacion.
- Prototipado en CPU de escritorio: ejecutar llm_demo contra el directorio para validar generacion INT4 y el cableado especulativo antes de integrar en una aplicacion mayor.
- Aplicaciones de texto en ingles con recursos limitados: el paquete de 0,2 GB cabe en almacenamiento de dispositivos de borde y sirve para generacion de texto corta.
- Evaluacion de la relacion coste/beneficio del borrador: comparar la ejecucion AR (sin claves especulativas) con la DFlash2 en el mismo hardware para decidir si el overhead del borrador compensa.
- Base para fine-tuning o destilacion: partir del objetivo INT4 o de los pesos BF16 originales para adaptar el modelo a una tarea concreta en ingles.
- Integracion en el runtime MNN de Alibaba: usar el paquete como referencia de configuracion (speculative_type, dflash_block_size, dflash_target_layer_ids) para exportar otros pares objetivo-borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de velocidad de decodificacion:

| Medicion | Valor | Contexto |
|---|---|---|
| Decodificacion AR (objetivo INT4, sin especulacion) | 52,5 tok/s | VM x86-64 de prueba |
| Aceleracion DFlash2 en iPad Pro (M5) | 1,65x de media | Reportado por upstream |
| Aceleracion DFlash2 en Snapdragon 8 Gen 5 | 1,15x | Reportado por upstream |
| Estabilidad | 96/96 tokens sin errores | Multiples rondas draft/verify/rollback |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,2 GB; el objetivo INT4 pesa 163 MB y el borrador 15 MB, mas los modulos fc (16 MB) y kvmat (380 KB). La inferencia en CPU es viable con poca memoria; no se especifica requisito de VRAM para GPU.
- GPU recomendadas: no disponible; la verificacion se hizo en CPU x86-64.
- Cabe en GPU de consumo: no se proporcionan datos especificos; por tamano (0,3B INT4) es plausible en cualquier GPU moderna, pero no esta verificado en la informacion.
- Opciones de despliegue: runtime MNN (llm_demo) con MNN_BUILD_LLM, MNN_LLM_BUILD_DEMO, MNN_SUPPORT_TRANSFORMER_FUSE y MNN_LOW_MEMORY. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,5 tok/s en decodificacion AR en VM x86-64; la aceleracion especulativa depende del dispositivo y en una VM x86 debil el overhead del borrador puede superar el beneficio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B INT4-DFlash2-MNN | ~0,3B | No disponible | Apache 2.0 | MNN INT4 | Paquete objetivo + borrador especulativo |
| taobao-mnn/MNN-Pocket-0.3B | ~0,3B | No disponible | Apache 2.0 | BF16 safetensors | Modelo base sin borrador |
| taobao-mnn/MNN-Pocket-0.3B-DFlash2 | No disponible | No disponible | Apache 2.0 | BF16 safetensors | Solo el borrador DFlash2 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card.
- La longitud de contexto no esta documentada; no se debe asumir una ventana larga.
- El modo thinking esta desactivado por el cargador del borrador DFlash, por lo que no se puede usar el razonamiento extendido de Qwen3 con este paquete.
- La aceleracion especulativa es dependiente del dispositivo; en hardware x86 debil el overhead del borrador puede superar el beneficio.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de calidad.
- El paquete esta atado al runtime MNN; no es directamente usable en vLLM, llama.cpp u otros motores sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero se hereda de los repositorios upstream y conviene revisar LICENSE.txt.
- El autor del repositorio es un usuario individual (usermma); la verificacion se limita a pruebas con llm_demo en CPU x86-64.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/usermma/MNN-Pocket-0.3B-INT4-DFlash2-MNN
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Borrador DFlash2: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-DFlash2
- Runtime MNN: https://github.com/alibaba/MNN
