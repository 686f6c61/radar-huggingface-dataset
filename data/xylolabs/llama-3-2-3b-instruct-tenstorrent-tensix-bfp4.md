# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y los pesos del Llama 3.2 3B Instruct original, pero las capas de atencion y MLP se almacenan en formato block-floating-point de 4 bits (bfloat4_b), mientras que el resto de componentes permanece en bf16. El repositorio incluye tambien una variante en bfloat8_b (BFP8) dentro de la carpeta `bfp8/`.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 3.200 millones de parametros en hardware de inferencia no convencional (NPU Tensix) con un peso empaquetado de solo 2,374 GB para la variante BFP4, frente a los aproximadamente 6-7 GB de una version bf16 equivalente. La penalizacion de calidad medida como divergencia KL media respecto a bf16 es de 0,0442 para BFP4 y de 0,0008 para BFP8, lo que ofrece al desarrollador una eleccion explicita entre compresion y fidelidad.

El modelo base es un transformer decoder-only de Meta con 3.212.749.824 parametros, plantilla de chat instructiva y soporte de herramientas. La licencia es la Llama 3.2 Community License, que impone restricciones de uso comercial y requiere atribucion a Meta. La ficha se centra en la variante BFP4, aunque se menciona la BFP8 cuando aporta contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos cuantizados en block-floating-point para Tensix |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Llama 3.2 3B Instruct base: 128.000 tokens segun la model card de Meta, no confirmado en esta ficha) |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion y MLP; bfloat8_b (BFP8) en carpeta alternativa; resto en bf16 |
| Idiomas soportados | en, ko (segun tags del repositorio) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors; carpetas `bfp4/` y `bfp8/`; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado en Tensix |
| Tamano empaquetado | 2,374 GB (BFP4); 3,783 GB (BFP8) |
| Divergencia KL media a BF16 | 0,0442 (BFP4); 0,0008 (BFP8) |
| Tamano del repo | 12,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3.200 millones de parametros, identico en estructura al Llama 3.2 3B Instruct de Meta. No se ha reentrenado ni ajustado: la publicacion de Xylolabs es exclusivamente un proceso de cuantizacion post-entrenamiento (PTQ) mediante la herramienta tensix-bfp-gptq v0.1.0. Las capas de atencion y las capas MLP se convierten a block-floating-point de 4 bits (bfloat4_b), un formato nativo de las NPU Tensix que agrupa bloques de valores con un exponente compartido y mantiene la mantisa reducida. El resto de tensores (embeddings, capas norm, cabezas) permanecen en bf16.

El proceso de cuantizacion se apoya en GPTQ para calibrar los pesos antes de empaquetarlos en el formato block-floating-point. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar los pesos al formato Tensix y verificar el round-trip de los valores empaquetados, con la opcion `--device` para ejecutar la verificacion sobre la propia NPU. La calidad se mide como divergencia KL media frente a la salida en bf16: 0,0442 para BFP4 y 0,0008 para BFP8, lo que cuantifica la perdida de fidelidad de la cuantizacion a 4 bits. No se documentan en la informacion disponible datos sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO en el modelo original (se heredan del Llama 3.2 3B Instruct de Meta, pero no se detallan aqui).

## Capacidades

- Generacion de texto instructiva: el modelo base esta ajustado para seguir instrucciones y mantener conversaciones multi-turno mediante plantilla de chat.
- Razonamiento y matematicas basicas: capacidades heredadas del Llama 3.2 3B Instruct, aunque degradadas por la cuantizacion a 4 bits en atencion y MLP.
- Generacion de codigo: soportada por el modelo base, con la precision reducida por la cuantizacion BFP4.
- Tool calling / function calling: el Llama 3.2 3B Instruct soporta plantillas de herramientas; esta version las conserva, aunque la fiabilidad puede verse afectada por la cuantizacion.
- Capacidades multilingues: limitadas a ingles y coreano segun los tags del repositorio; no se declaran otros idiomas.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada (el Llama 3.2 3B no incorpora etiquetas think nativas).
- Vision: no disponible; el modelo es solo texto.
- Audio: no disponible.
- Ejecucion en NPU Tensix: capacidad diferencial de esta publicacion, con empaquetado y verificacion nativos para Wormhole y Blackhole.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en NPU Wormhole o Blackhole usando los scripts `pack_tensix.py` y `verify_grid.py`, aprovechando el formato block-floating-point nativo para reducir el peso a 2,374 GB y liberar memoria en el acelerador.
- Prototipado en entornos con memoria limitada: la variante BFP4 permite cargar un modelo de 3B en dispositivos con poca memoria, a costa de una divergencia KL de 0,0442 frente a bf16, aceptable para tareas de baja exigencia.
- Asistentes conversacionales en ingles o coreano: el modelo mantiene la plantilla de chat del Llama 3.2 3B Instruct y puede gestionar dialogos multi-turno en esos dos idiomas.
- Generacion de codigo asistida en pipelines internos: util para autocompletado o generacion de fragmentos en herramientas de desarrollo, siempre que se validen las salidas por la perdida de precision de la cuantizacion.
- Clasificacion y extraccion de informacion: tareas de etiquetado, resumen o extraccion de entidades en ingles, donde la tolerancia a pequenas desviaciones es alta.
- Evaluacion comparativa de cuantizaciones: la coexistencia de BFP4 y BFP8 en el mismo repositorio permite medir el impacto de la cuantizacion en un pipeline concreto antes de elegir formato en produccion.
- Educacion e investigacion en hardware alternativo: estudio del rendimiento de modelos Llama en NPU Tensix y comparacion con despliegues en GPU.

## Benchmarks y rendimiento

La informacion proporcionada solo incluye metricas de fidelidad de cuantizacion respecto a bf16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Divergencia KL media a BF16 | 0,0442 | 0,0008 |
| Tamano empaquetado (GB) | 2,374 | 3,783 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB para pesos BFP4 empaquetados; el modelo se carga en transformers con `dtype="bfloat16"`, por lo que en GPU el consumo real de memoria se aproxima al de un modelo bf16 (en torno a 6-7 GB) salvo que se ejecute el pipeline Tensix nativo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la carga en transformers (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). Para el formato Tensix nativo se requiere una NPU Tenstorrent Wormhole o Blackhole.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM cuando se carga en bf16; el peso empaquetado BFP4 de 2,374 GB esta pensado para la NPU Tensix.
- Opciones de despliegue: transformers (carga directa con `AutoModelForCausalLM`), scripts `pack_tensix.py` y `verify_grid.py` para Tensix; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 | 3.212.749.824 | no disponible | BFP4 / BFP8 para Tensix | llama3.2 | Hugging Face, 116 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens (segun model card de Meta) | bf16 original | llama3.2 | Hugging Face, ampliamente disponible |
| Otras cuantizaciones GGUF/AWQ del Llama 3.2 3B Instruct | 3.212.749.824 | heredado del base | Q4_K_M, Q8_0, AWQ, etc. | llama3.2 | Hugging Face, ecosistema amplio |

La comparativa directa con alternativas de cuantizacion no esta disponible en la informacion proporcionada; la diferencia clave de esta publicacion es el formato block-floating-point nativo de Tensix, que no es portable a GPU sin reconversion.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,0442 frente a bf16, lo que puede degradar tareas sensibles a la precision como matematicas, codigo o razonamiento multi-paso.
- La variante BFP8 reduce la divergencia a 0,0008, pero ocupa 3,783 GB y sigue siendo especifica de Tensix.
- El modelo esta pensado para NPU Tensix (Wormhole, Blackhole); fuera de ese hardware, la carga en transformers con `dtype="bfloat16"` no aprovecha la compresion y el rendimiento puede no justificar el uso de esta publicacion frente al modelo base.
- Idiomas limitados a ingles y coreano segun los tags; no se declara soporte de castellano.
- Licencia Llama 3.2 Community License: impone restricciones de uso comercial, requiere atribucion a Meta y esta sujeta a la Acceptable Use Policy; revisar `LICENSE` y `USE_POLICY.md` antes de un despliegue en produccion.
- Riesgo de alucinacion inherente al modelo base de 3B, agravado por la cuantizacion a 4 bits.
- No se documentan sesgos especificos en la informacion proporcionada; se heredan los del Llama 3.2 3B Instruct de Meta.
- El repositorio tiene 116 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- No se documentan integraciones con motores de inferencia habituales (vLLM, llama.cpp, TGI), lo que limita su adopcion fuera del ecosistema Tensix.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia Llama 3.2: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face (ruta relativa indicada en la model card)
