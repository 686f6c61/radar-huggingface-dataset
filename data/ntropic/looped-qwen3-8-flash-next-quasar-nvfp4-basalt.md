# Ntropic/Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt

## Resumen

Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt es un adaptador de inferencia publicado por Ntropic sobre el modelo base alesha-pro/Looped-Qwen3.8-Flash-Next, una variante "looped" (con pasadas recurrentes sobre las capas) de la familia Qwen3.8-Flash-Next. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: un adaptador cuantizado en NVFP4 (formato de 4 bits en coma flotante para Blackwell) empaquetado para el motor Basalt, junto con una poda de vocabulario orientada a idiomas latinos.

El paquete incluye dos ediciones del adaptador QUASAR NVFP4: una "mixer-only" y otra de adaptador completo que cubre 863 tensores sin tokens de calibración. Ademas, aplica una poda de vocabulario que elimina los tokens de caracteres Han y kanji japoneses, conservando texto latino, sintaxis de programacion y byte fallback, lo que reduce un 42,1% las entradas del vocabulario y 356,9 MiB el checkpoint.

Su relevancia es practica: demuestra como exprimir un modelo looped en una GPU consumer (RTX 5090 de 32 GB) mediante cuantizacion NVFP4, decodificacion especulativa con MTP y poda de vocabulario. El repo pesa solo 0,3 GB, lo que refleja que contiene adaptadores y configuracion, no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (pasadas recurrentes) sobre Qwen3.8-Flash-Next, con adaptador QUASAR NVFP4 |
| Parametros totales | no disponible (el repo de 0,3 GB contiene adaptadores, no pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (adaptador QUASAR, ediciones mixer-only y whole-adapter) |
| Idiomas soportados | no disponible; el vocabulario podado prioriza texto latino y descarta Han/kanji |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime Basalt); archivo empaquetado de 37,9 MiB y checkpoint runtime de 130,5 MiB |
| Modelo base | alesha-pro/Looped-Qwen3.8-Flash-Next |
| Motor de inferencia | Basalt (version parcheada) |
| Tensores cubiertos (whole adapter) | 863 |
| Tokens de calibracion | 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mecanismo "looped": las capas se reutilizan en varias pasadas, lo que aumenta la profundidad efectiva sin incrementar el numero de parametros. El adaptador QUASAR aplica cuantizacion NVFP4 (4 bits en coma flotante, formato nativo de las GPU Blackwell) sobre los tensores del modelo, en dos variantes: una que solo toca los mixers de atencion y otra que cubre el adaptador completo (863 tensores). Segun la model card, el adaptador completo no requiere tokens de calibracion, lo que simplifica el despliegue.

La innovacion principal de este artefacto es la poda de vocabulario "latin-all": se eliminan las entradas correspondientes a caracteres Han chinos y kanji japoneses, manteniendo texto latino, sintaxis de programacion y byte fallback. Esto reduce un 42,1% las entradas del vocabulario y 356,9 MiB el checkpoint. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.8-Flash-Next (no verificables en la informacion disponible).
- Decodificacion especulativa mediante MTP (multi-token prediction) con `spec=8`, segun los benchmarks del autor.
- Inferencia acelerada en GPU Blackwell gracias a la cuantizacion NVFP4.
- Soporte de texto latino, codigo fuente y byte fallback tras la poda de vocabulario.
- Capacidades multilingues limitadas: el vocabulario podado elimina Han y kanji, por lo que el chino y el japones quedan practicamente fuera de alcance.
- Tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU consumer: el adaptador NVFP4 permite ejecutar el modelo looped en una RTX 5090 de 32 GB con mas de 200 tok/s de decodificacion, adecuado para prototipado local.
- Servicio de generacion de codigo en local: la poda conserva sintaxis de programacion y byte fallback, por lo que el modelo sigue siendo util para autocompletado y generacion en entornos de desarrollo sin conexion.
- Inferencia de baja latencia en produccion: con prefill de hasta 2.840 tok/s, encaja en backends de chat que requieren respuestas rapidas en una sola GPU.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar adaptadores mixer-only frente a whole-adapter en terminos de velocidad y calidad.
- Investigacion sobre arquitecturas looped: permite reproducir y medir el comportamiento de un transformer con pasadas recurrentes sin necesidad de infraestructura de datacenter.
- Aplicaciones en idiomas latinos: al eliminar el vocabulario Han/kanji, el checkpoint es mas ligero y adecuado para servicios en castellano, ingles u otras lenguas latinas.

## Benchmarks y rendimiento

Resultados del autor en RTX 5090 (32 GB), Ryzen 9 7950X, 48 GB DDR5, dos pasadas de loop y MTP con `spec=8`:

| Metrica | Original | Pruned |
|---|---:|---:|
| Prefill | 2.503 tok/s | 2.840 tok/s |
| Decodificacion de una peticion | 203,2 tok/s | 203,7 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el adaptador pesa 130,5 MiB en runtime; el modelo base completo requiere VRAM adicional no especificada. Los benchmarks se ejecutaron en una RTX 5090 de 32 GB.
- GPU recomendadas: RTX 5090 (Blackwell, necesaria para NVFP4). Otras GPU Blackwell podrian funcionar; GPU anteriores sin soporte NVFP4 no son compatibles con este adaptador.
- Cabe en GPU consumer: si, al menos en RTX 5090 segun los datos del autor.
- Despliegue: motor Basalt parcheado, con el JSON de configuracion junto al safetensors correspondiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.503-2.840 tok/s y decodificacion de ~203 tok/s en la configuracion indicada.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Prefill (tok/s) | Decode (tok/s) | Licencia |
|---|---|---|---:|---:|---|
| Este adaptador (Pruned) | Adaptador NVFP4 | NVFP4 | 2.840 | 203,7 | MIT |
| Qwen3.8-Flash-Next-Basalt (Original) | Modelo base | Original | 2.503 | 203,2 | MIT |
| Qwen3.8-Flash-Next-Basalt-latin-all (Pruned) | Modelo base podado | Original | no disponible | no disponible | MIT |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario podado elimina caracteres Han y kanji: el modelo no es adecuado para chino, japones ni textos que dependan de esos glifos.
- Requiere el motor Basalt parcheado y mantener el JSON de configuracion junto al safetensors; un uso incorrecto puede impedir la carga.
- La cuantizacion NVFP4 exige GPU Blackwell; no es portable a arquitecturas anteriores sin reconversion.
- No hay datos publicados sobre sesgos, alucinacion o calidad en tareas especificas; deben validarse antes de produccion.
- El repo contiene solo adaptadores (0,3 GB), no los pesos completos: es necesario descargar el modelo base por separado.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base alesha-pro/Looped-Qwen3.8-Flash-Next.
- Los benchmarks son de una unica configuracion de hardware y no garantizan el mismo rendimiento en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Ntropic/Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt
- Modelo base: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Modelo original de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Version podada de referencia: https://huggingface.co/Ntropic/Qwen3.8-Flash-Next-Basalt-latin-all
- Inference Manager (GitHub): https://github.com/Ntropic/inference-manager
- Carpeta mixers: https://huggingface.co/Ntropic/Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt/tree/main/mixers
- Carpeta whole: https://huggingface.co/Ntropic/Looped-Qwen3.8-Flash-Next-QUASAR-NVFP4-Basalt/tree/main/whole
