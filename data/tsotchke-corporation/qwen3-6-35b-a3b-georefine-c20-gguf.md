# Tsotchke-Corporation/Qwen3.6-35B-A3B-GeoRefine-C20-GGUF

## Resumen

Qwen3.6-35B-A3B-GeoRefine-C20-GGUF es una cuantizacion GGUF de precision mixta, de caracter experimental, derivada del modelo base Qwen/Qwen3.6-35B-A3B y de la variante sin censura ericpandev/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16. La publica Tsotchke-Corporation como candidata a inspeccion y evaluacion, con un total de 34.660.610.688 parametros y un archivo de pesos de 19.998.783.936 bytes (18,63 GiB). El modelo pertenece a la familia Qwen3.6 MoE, con arquitectura qwen3_5_moe segun los metadatos del repositorio.

Su relevancia es doble: por un lado, ofrece una via de despliegue local en formatos compatibles con llama.cpp, Ollama y LM Studio; por otro, la propia model card documenta que el artefacto esta sin certificar y que registro un fallo en la puerta de calidad de codigo (83,28 % frente al 83,73 % del modelo padre en 664 problemas, delta de -0,45 puntos porcentuales con intervalo del 95 % de [-2,1084, +1,2048], por debajo del umbral de -2 puntos). Es, por tanto, un artefacto interesante para investigacion y pruebas controladas, no para produccion sin una recertificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE, etiqueta de libreria `qwen3_5_moe`; el loader nativo qLLM maneja el layout GGUF DeltaNet) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ4_XS dominante (85,19 % de los elementos almacenados), Q5_K, Q6_K, Q8_0 y F32 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo, 733 tensores) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de precision mixta de un modelo MoE de la familia Qwen3.6. El manifiesto de tensores describe 733 tensores con tipos GGUF heterogeneos: expertos enrutados en Q5_K/IQ4_XS, expertos compartidos y readout en Q8_0, y router, normalizacion y tensores de estado en F32. La model card advierte explicitamente de que no es un cuatro bits uniforme y de que el manifiesto de tensores es la fuente autoritativa para la precision de cada tensor. El nombre canonico del archivo es `Qwen3.6-35B-A3B-GeoRefine-C20-MIXED-IQ4_XS.gguf`, aunque el manifiesto original conserva el nombre logico `C20.gguf`, que es el que espera el loader nativo qLLM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo padre. La model card si detalla el proceso de verificacion: se publica un script `verify_c20.py` que comprueba tamano exacto y SHA-256 por bloques acotados, sin cargar el modelo ni invocar GPU. La evaluacion historica del modo nativo `gguf-c20` ejercito las 40 capas y genero texto, pero la puerta de calidad de codigo queda registrada como fallida y no existe certificado completo de capacidades, de equivalencia con el padre, de comportamiento sin perdidas, de contexto largo, multimodal ni de runtime portable.

## Capacidades

- Generacion de texto conversacional, en linea con las etiquetas del repositorio (`conversational`, `text-generation`).
- Razonamiento (`reasoning`) y generacion de codigo (`coding`), aunque con la salvedad de que la puerta de calidad de codigo registro un fallo.
- Variante sin censura y abliterada (`uncensored`, `abliterated`) heredada del modelo padre de ericpandev.
- Capacidad multilingue con soporte declarado de ingles, chino y otros idiomas (`multilingual`).
- Compatibilidad declarada con LM Studio, Ollama y llama.cpp (`lm-studio`, `ollama`, `llama-cpp`), asi como con endpoints compatibles (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion de cuantizaciones mixtas en investigacion: el modelo sirve para medir el impacto de una asignacion heterogenea de precision (IQ4_XS, Q5_K, Q6_K, Q8_0, F32) sobre la calidad de codigo y la generacion de texto, comparando contra el padre en BF16 con el mismo conjunto de 664 problemas.
- Pruebas de despliegue local en llama.cpp, Ollama o LM Studio: el formato GGUF y el tamano de 18,63 GiB permiten cargar el modelo en equipos con VRAM suficiente o con offload parcial a CPU, siempre que se valide la compatibilidad real del runtime con el layout DeltaNet.
- Experimentacion con modelos abliterados: util para estudiar el comportamiento de modelos sin censura en tareas de generacion abierta, con la advertencia de que no existe certificado de equivalencia con el padre.
- Generacion de codigo en entornos de prueba: aunque la puerta de calidad fallo por 0,1084 puntos, el modelo sigue siendo util para prototipado interno donde no se exija el umbral de certificacion.
- Analisis de reproducibilidad de artefactos: el script de verificacion y el manifiesto de tensores permiten auditar integridad, hashes y tipos por tensor en pipelines de cadena de suministro de modelos.
- Investigacion sobre arquitecturas MoE con DeltaNet: el loader nativo qLLM en modo `gguf-c20` documenta un caso real de carga de un MoE cuantizado con layout DeltaNet en Metal, relevante para quienes desarrollan runtimes propios.
- Conversacion multilingue en ingles y chino: el soporte declarado de ambos idiomas permite prototipos de asistente conversacional, sujeto a la ausencia de certificacion de capacidades.

## Benchmarks y rendimiento

| Benchmark | C20 (este modelo) | Padre (Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16) | Delta | Intervalo 95 % |
|---|---|---|---|---|
| Codigo (664 problemas) | 83,28 % | 83,73 % | -0,45 pp | [-2,1084, +1,2048] |

El umbral registrado para la cota inferior de confianza es mayor que -2 puntos; el resultado lo incumple por 0,1084 puntos. La repeticion del padre obtuvo la misma estimacion de -0,45 puntos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 18,63 GiB; con overhead de contexto y buffers de ejecucion, se necesita aproximadamente 20-24 GB de VRAM para carga completa en GPU, o menos con offload parcial a CPU.
- GPU recomendadas: A100 40 GB, H100, RTX 4090 (24 GB) para carga completa; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) con margen ajustado; en GPUs de 16 GB requeriria offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y el loader nativo qLLM en modo `gguf-c20` con Metal. La model card advierte de que una extension GGUF no garantiza compatibilidad con un runtime arbitrario y que la receta publica y fijada para C20 en maquina limpia esta pendiente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-GeoRefine-C20-GGUF | 34,66 B (MoE) | no disponible | 83,28 % en codigo (664 problemas); puerta fallida | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.6-35B-A3B (padre) | 34,66 B (MoE) | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| ericpandev/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16 | no disponible | no disponible | 83,73 % en codigo (664 problemas) | Apache-2.0 | Hugging Face (BF16) |
| Qwen3.8-27B-GeoRefine-TBE | 27 B | no disponible | no disponible | no disponible | Paquete TBE separado con su propio loader |

## Limitaciones y advertencias

- Estado de candidato sin certificar: la model card declara explicitamente `candidate` y `uncertified`, y no existe certificado completo de capacidades.
- Puerta de calidad de codigo fallida: la cota inferior de confianza incumple el umbral por 0,1084 puntos; el uso interno en produccion no cambia ese veredicto.
- Sin certificado de equivalencia con el padre, de comportamiento sin perdidas, de contexto largo, multimodal ni de runtime portable.
- La receta publica y fijada para ejecutar C20 en maquina limpia esta pendiente; el loader TBE de GeoRefine no es un loader de C20.
- El loader nativo qLLM espera el nombre local `C20.gguf`; si se usa, hay que renombrar el archivo o crear un enlace simbolico.
- La cuantizacion mixta implica que la precision varia por tensor; no asumir cuatro bits uniformes.
- Variante abliterada y sin censura: puede producir contenido que otros modelos rechazarian, con implicaciones de sesgo y seguridad.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache-2.0: al ser un derivado modificado y cuantizado, hay que conservar la atribucion del padre y la licencia al redistribuir (ver `NOTICE`).
- Los resultados del paquete TBE de 27B no deben atribuirse a C20.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.6-35B-A3B-GeoRefine-C20-GGUF
- Modelo padre sin censura: https://huggingface.co/ericpandev/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paquete TBE separado: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-TBE
- Revision fijada con el nombre de archivo anterior: https://huggingface.co/Tsotchke-Corporation/Qwen3.6-35B-A3B-GeoRefine-C20-GGUF/tree/141f8b1ae245d31223cc5a2f438a03eb51aec256
- Coleccion Selenite-Qwen4-35B-A3B: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen4-35b-a3b-6b21835578928de6f579d9d7
- Coleccion Selenite-Qwen3.8-27B: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen38-27b-6b2183548286e6dede91dad6
- Coleccion Selenite Clear: https://huggingface.co/collections/Tsotchke-Corporation/selenite-clear-bit-exact-lossless-6b218353034ac9b7321ed056
