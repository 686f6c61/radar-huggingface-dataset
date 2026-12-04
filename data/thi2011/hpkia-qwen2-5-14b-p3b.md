# Thi2011/HPKIA-Qwen2.5-14B-p3b

## Resumen

HPKIA-Qwen2.5-14B-p3b es un cartucho comprimido del modelo Qwen2.5-14B-Instruct de Alibaba, empaquetado con el motor de compresion HPKIA v2.0 desarrollado por Thi2011. No se trata de un modelo nuevo entrenado desde cero, sino de una recompresion del checkpoint original de 14 mil millones de parametros en un formato binario propietario (`.hpkia v2.0`) que combina transformada de Hadamard rapida (FWHT128), cuantizacion vectorial residual asimetrica (RVQ) y un runtime Triton consciente del hardware. El objetivo es reducir el peso en disco del modelo (5,7 GB de repositorio, con un unico fichero de 5.418,57 MB) para hacerlo ejecutable en GPUs de consumo con poca VRAM.

La relevancia de este artefacto radica en su propuesta de eficiencia extrema: segun la model card, el modelo comprimido se ejecuta en una RTX 5060 de 8 GB bajo Windows WDDM con una velocidad de decodificacion de 23,59 tok/s en solitario y hasta 26,2 tok/s con KV en FP8 y `max_seq=256`, ademas de un prefill de 405 tok/s para 512 tokens. Mantiene la arquitectura `qwen2` original y la licencia Apache-2.0 del modelo base, aunque el formato de pesos requiere el motor HPKIA para su uso.

El modelo hereda las capacidades de Qwen2.5-14B-Instruct (generacion de texto, razonamiento, codigo, matematicas, tool calling y contexto largo de 32K tokens en el original), pero la informacion proporcionada no detalla la preservacion exacta de estas capacidades tras la compresion. Es un proyecto de investigacion con cero descargas y cero likes en el momento de la ficha, orientado a experimentacion con tecnicas de cuantizacion binaria y despliegue en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (transformer decoder-only, base Qwen2.5-14B-Instruct) |
| Parametros totales | 14B (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta 32K tokens) |
| Tipos de cuantizacion | compresion binaria HPKIA v2.0: FWHT128 + RVQ asimetrica (perfil p3b: RVQ G=4 L=3 en atencion, RVQ G=8 L=2 en FFN/output, calibracion RMS) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (motor Apache-2.0; pesos base sujetos a la licencia upstream apache-2.0) |
| Formato de pesos | `.hpkia` v2.0 (cartucho binario, zero pickle, mmap-ready); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2 con 14 mil millones de parametros, entrenado por Alibaba con datos multilingues, codigo y matematicas, e instruido mediante fine-tuning supervisado y optimizacion por preferencias. La informacion proporcionada no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset del modelo base.

La innovacion de este artefacto no esta en el entrenamiento sino en la compresion: HPKIA v2.0 aplica una transformada de Hadamard rapida de dimension 128 (FWHT128) para rotar los pesos y facilitar su cuantizacion, seguida de cuantizacion vectorial residual asimetrica (RVQ) con distintos parametros para atencion (G=4, L=3) y para FFN/salida (G=8, L=2), junto con calibracion RMS. El resultado se empaqueta en un cartucho binario sin pickle y listo para `mmap`, y se ejecuta mediante un runtime Triton consciente del hardware. La model card no especifica si se aplico RLHF o DPO adicional sobre el modelo comprimido, ni cuantos tokens de calibracion se usaron.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen2.5-14B-Instruct, aunque la model card no documenta evaluaciones de calidad tras la compresion.
- Generacion de codigo y matematicas: capacidades del Qwen2.5-14B-Instruct original; no se han publicado resultados especificos del cartucho comprimido.
- Tool calling / function calling: el modelo base lo soporta; la preservacion de esta capacidad tras la compresion binaria no esta verificada en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no documentado para el cartucho comprimido.
- Capacidades multilingues: el modelo base es multilingue, pero la model card no especifica idiomas soportados tras la compresion.
- Contexto largo: la model card reporta un 100% (12/12) en RULER 8K, lo que indica preservacion del manejo de contexto de al menos 8K tokens.
- Modo thinking, vision o audio: no disponible (el modelo base es solo texto).
- Ejecucion en hardware de consumo: capacidad destacada del artefacto, con runtime Triton y KV en FP8 opcional.

## Casos de uso

- Experimentacion con cuantizacion binaria: investigadores que estudian tecnicas RVQ y Hadamard pueden usar este cartucho como referencia reproducible para medir la degradacion de calidad frente al modelo original de 14B.
- Despliegue en GPUs de consumo con 8 GB: la model card demuestra ejecucion en una RTX 5060 de 8 GB con 23-26 tok/s de decodificacion, lo que permite probar un modelo de 14B en hardware que normalmente no lo soportaria en FP16.
- Evaluacion de contexto largo en hardware limitado: el resultado de RULER 8K al 100% sugiere su uso para tareas de recuperacion y resumen de documentos largos en equipos modestos, aunque conviene validar con datos propios.
- Prototipado de asistentes conversacionales: con 23-26 tok/s de decodificacion, es viable para demos interactivas de chat multi-turno en local, siempre que se acepte la perdida de calidad potencial por la compresion.
- Benchmarking de motores de inferencia: el runtime HPKIA v2.0 con Triton y KV FP8 sirve para comparar throughput y latencia frente a vLLM, llama.cpp u Ollama en el mismo hardware.
- Educacion y docencia: permite ilustrar en un aula como funciona la cuantizacion vectorial residual y la transformada de Hadamard sobre un modelo real de 14B sin necesidad de GPUs de datacenter.
- Pipelines de CI/CD para validacion de formatos: util para probar la integracion del formato `.hpkia` en herramientas de empaquetado y despliegue antes de adoptarlo en produccion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion proporcionada son mediciones de rendimiento del runtime, no de calidad del modelo:

| Metrica | Valor | Entorno |
|---|---|---|
| Prefill (512 tokens, Chunk512) | 1,26 s (405 tok/s) | RTX 5060 8 GB, Windows WDDM |
| Decodificacion (solo) | 23,59 tok/s | RTX 5060 8 GB, Windows WDDM |
| Decodificacion (max_seq=256, KV FP8) | 25,2 – 26,2 tok/s | RTX 5060 8 GB, Windows WDDM |
| RULER 8K | 100,0% (12/12) | no especificado |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el cartucho ocupa 5.418,57 MB en disco y la model card demuestra ejecucion en una GPU de 8 GB, por lo que se estima un uso de VRAM en torno a 6-8 GB segun la configuracion de KV cache.
- GPU recomendadas: RTX 5060 8 GB (verificada en la model card); previsiblemente cualquier GPU con 8 GB o mas y soporte Triton (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, al menos en la RTX 5060 de 8 GB documentada; en GPUs con menos de 8 GB no esta verificado.
- Opciones de despliegue: exclusivamente el motor HPKIA v2.0 (`python -m engine.v2_triton chat ...`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.hpkia` es propietario.
- Latencia y throughput: prefill de 405 tok/s y decodificacion de 23,59-26,2 tok/s en RTX 5060 8 GB bajo Windows WDDM, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen2.5-14B-p3b | 14B | no disponible (base 32K) | `.hpkia` v2.0 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-14B-Instruct | 14B | 32K | safetensors | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-14B-Instruct-GGUF (cuantizaciones de la comunidad) | 14B | 32K | GGUF (Q4, Q5, Q8) | apache-2.0 | Hugging Face, ecosistema llama.cpp |
| Qwen2.5-7B-Instruct | 7B | 32K | safetensors, GGUF | apache-2.0 | Hugging Face |

La comparativa de rendimiento de calidad entre el cartucho HPKIA y las cuantizaciones GGUF equivalentes no esta disponible en la informacion proporcionada. La ventaja declarada del cartucho es el tamano (5,4 GB para 14B) y la ejecucion en 8 GB de VRAM; la desventaja es la dependencia exclusiva del motor HPKIA.

## Limitaciones y advertencias

- La compresion binaria con RVQ puede degradar la calidad de generacion respecto al Qwen2.5-14B-Instruct original; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- El formato `.hpkia` es propietario y solo se ejecuta con el motor HPKIA v2.0; no hay soporte en vLLM, llama.cpp, Ollama, TGI ni transformers estandar.
- Proyecto con cero descargas y cero likes en el momento de la ficha, lo que implica ausencia de validacion independiente y riesgo de abandono del mantenimiento.
- La model card no documenta sesgos, tasas de alucinacion ni comportamiento multilingue tras la compresion; se heredan los sesgos del modelo base sin verificar su preservacion.
- La longitud de contexto efectiva tras la compresion no esta documentada mas alla del resultado en RULER 8K; no se confirma el mantenimiento de los 32K del modelo base.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos del motor HPKIA y del modelo base upstream antes de un uso comercial.
- Las mediciones de rendimiento se realizaron en un unico entorno (RTX 5060 8 GB, Windows WDDM) y pueden no extrapolarse a otras GPUs o sistemas operativos.
- No se especifican requisitos de version de Triton, CUDA ni Python, lo que puede complicar la reproducibilidad del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen2.5-14B-p3b
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
- Modelo base Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
