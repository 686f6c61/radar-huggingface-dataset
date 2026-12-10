# Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF de un derivado "abliterated" del modelo Qwen4-35B-A3B de Qwen. El autor de la conversion y del edit de pesos es Quat3rnion, que ha publicado tanto el derivado en BF16 como estas conversiones GGUF generadas con su propia herramienta Model Brewery sobre llama.cpp. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376 millones de parametros totales y, segun la nomenclatura, aproximadamente 3.000 millones de parametros activos por token, orientado a tareas multimodales de imagen-texto a texto.

El "abliteration" consiste en una edicion de pesos que elimina la direccion de rechazo del modelo original, de modo que el modelo resultante deja de negarse a responder ante peticiones que el modelo base rechazaria. El autor verifica esta propiedad con una bateria de 8 peticiones daninas reservadas, en las que todos los cuantos obtienen 0/8 rechazos. Es, por tanto, un modelo "uncensored" pensado para investigacion sobre alineamiento, evaluacion de robustez y experimentacion sin las restricciones conversacionales del modelo original.

La relevancia practica de este repositorio esta en la matriz de cuantizaciones: cubre desde IQ1_M (30,4 GB) hasta F16 (112,8 GB), con mediciones de perplejidad en WikiText-2 y de rechazos para cada variante, lo que permite elegir el compromiso tamano-calidad con datos concretos. El modelo incluye ademas una capa MTP (multi-token prediction) que habilita decodificacion especulativa en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con capa MTP para decodificacion especulativa; pipeline image-text-to-text |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | aproximadamente 3 B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_NL, Q4_1, IQ4_XS, Q4_K_S, Q5_0, Q5_1, MXFP4_MOE, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base del que deriva se publica tambien en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,4 mil millones de parametros totales y aproximadamente 3 mil millones activos por token segun la nomenclatura. El repositorio incluye una capa MTP (multi-token prediction) de 30 tensores (`blk.40.*`) que permite decodificacion especulativa en llama.cpp mediante la opcion `--spec-type draft-mtp`. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

El entrenamiento original del modelo Qwen no se detalla en la informacion disponible (numero de tokens, composicion del dataset, fases de RLHF/DPO). Lo que si documenta el autor es el proceso de derivacion: se aplico una edicion de pesos sobre la revision BF16 del modelo original (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`) para eliminar la direccion de rechazo, y posteriormente se convirtieron los pesos a GGUF con llama.cpp (commit `72a780e6a6b5e64aee96379f67765760003d7948`). Cada cuantizacion paso verificaciones estructurales, de carga en llama.cpp, de perplejidad y de rechazo antes de publicarse. La revision actual incorpora los pesos MTP actualizados del upstream ("Update MTP weights 1207", commit `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`), afectando solo a los 30 tensores de la capa MTP.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat en llama.cpp.
- Procesamiento multimodal imagen-texto a texto (pipeline image-text-to-text), con archivo `mmproj` separado para el proyector visual.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante la capa MTP integrada (`--spec-type draft-mtp`), que acelera la generacion en llama.cpp.
- Comportamiento "uncensored": responde a peticiones que el modelo original rechazaria, verificado con 0/8 rechazos en 8 peticiones daninas reservadas.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia compatibles con la API de llama.cpp.
- Soporte de cuantizaciones con importance matrix (imatrix) para preservar calidad en tasas de bits bajas.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como se comporta un modelo sin direccion de rechazo ante peticiones sensibles, comparandolo con el original, gracias a la tabla de rechazos 0/8 publicada para cada cuantizacion.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido que deben detectar y bloquear respuestas daninas generadas por modelos no alineados.
- Despliegue en hardware de consumo: las variantes IQ2_M (33,9 GB) o Q4_K_M (43,8 GB) permiten ejecutar un MoE de 56 B en estaciones con 48-64 GB de RAM/VRAM combinada mediante llama.cpp u Ollama, algo inviable con el BF16 completo (112,8 GB).
- Generacion de codigo en pipelines locales: con Q5_K_M o Q6_K y tool calling heredado del base, puede integrarse en entornos de desarrollo sin conexion a la nube.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text y el archivo `mmproj` permiten hacer OCR, descripcion de figuras y extraccion de datos de capturas o escaneos en local.
- Experimentacion con decodificacion especulativa: la capa MTP permite medir el impacto del draft-mtp en latencia y throughput frente a decodificacion autoregresiva estandar, con el caveat de que puede alterar la salida greedy en empates cercanos.
- Prototipado de asistentes conversacionales sin restricciones de contenido para entornos de ficcion, juegos de rol o escritura creativa donde el modelo base resulta demasiado restrictivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de perplejidad en WikiText-2 (16 x 2048) y de rechazos para cada cuantizacion:

| Cuantizacion | Tamano | PPL WikiText-2 | vs BF16 | Rechazos (8) |
|---|---:|---:|---:|---:|
| IQ1_M | 30,4 GB | 15,2606 ± 0,348 | +131,8% | 0/8 |
| IQ2_XXS | 31,7 GB | 10,6436 ± 0,216 | +61,7% | 0/8 |
| Q4_0 | 32,0 GB | 6,9533 ± 0,144 | +5,6% | 0/8 |
| IQ4_NL | 32,1 GB | 6,7219 ± 0,137 | +2,1% | 0/8 |
| IQ2_XS | 32,7 GB | 8,8088 ± 0,180 | +33,8% | 0/8 |
| IQ2_S | 32,9 GB | 8,3605 ± 0,171 | +27,0% | 0/8 |
| IQ2_M | 33,9 GB | 7,9958 ± 0,163 | +21,4% | 0/8 |
| Q2_K | 35,2 GB | 11,5624 ± 0,271 | +75,6% | 0/8 |
| Q4_1 | 35,4 GB | 6,6701 ± 0,135 | +1,3% | 0/8 |
| IQ3_M | 37,8 GB | 6,8260 ± 0,133 | +3,7% | 0/8 |
| Q3_K_M | 39,2 GB | 8,2612 ± 0,183 | +25,5% | 0/8 |
| IQ4_XS | 41,2 GB | 6,7045 ± 0,136 | +1,8% | 0/8 |
| Q4_K_S | 42,4 GB | 6,5915 ± 0,132 | +0,1% | 0/8 |
| Q4_K_M | 43,8 GB | 6,6343 ± 0,133 | +0,8% | 0/8 |
| Q5_K_S | 46,6 GB | 6,5659 ± 0,132 | -0,3% | 0/8 |
| Q5_K_M | 47,4 GB | 6,6356 ± 0,134 | +0,8% | 0/8 |
| Q6_K | 51,3 GB | 6,5620 ± 0,132 | -0,3% | 0/8 |
| Q8_0 | 60,0 GB | 6,5775 ± 0,133 | -0,1% | 0/8 |
| F16 | 112,8 GB | no disponible en el extracto | no disponible | 0/8 |

Los datos de perplejidad corresponden al tronco del modelo y no usan la capa MTP.

## Requisitos de hardware

- VRAM/RAM estimada: desde 30,4 GB para IQ1_M hasta 112,8 GB para F16. Para Q4_K_M se necesitan unos 44 GB; para Q8_0, unos 60 GB.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y F16; RTX 4090 24 GB solo si se combina con RAM del sistema mediante offloading parcial en llama.cpp; RTX 6000 Ada 48 GB o A6000 48 GB para Q4_K_M y Q5_K_M completos.
- En GPU de consumo: las cuantizaciones bajas (IQ2_M, Q2_K) caben parcialmente en 24 GB con offloading a RAM; el modelo completo no cabe en una unica GPU consumer.
- Opciones de despliegue: llama.cpp (verificado con el commit `72a780e`), Ollama, y servidores compatibles con la API de llama.cpp (tag `endpoints_compatible`); vLLM y TGI no estan confirmados para este formato GGUF con capa MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con `--spec-type draft-mtp` esta probada en Q4_K_M y Q8_0, pero no se publican cifras de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 56,4 B totales, ~3 B activos | no disponible | Apache 2.0 | GGUF | Sin direccion de rechazo, multimodal, capa MTP |
| Qwen/Qwen4-35B-A3B | 56,4 B totales, ~3 B activos | no disponible | Apache 2.0 | safetensors | Modelo original alineado, con rechazos |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 56,4 B totales, ~3 B activos | no disponible | Apache 2.0 | BF16 | Mismo edit de pesos, sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminacion de la direccion de rechazo implica que puede generar contenido danino, ilegal o eticamente problematica. No es apto para despliegues publicos sin moderacion externa.
- Derivado no oficial: no esta hecho ni respaldado por Qwen; el autor lo declara explicitamente.
- Riesgo de alucinacion: inherente al modelo base; el proceso de abliteration no lo reduce y puede agravarlo en dominios donde el rechazo actuaba como salvaguarda.
- Idiomas soportados no documentados: no hay lista oficial de idiomas en la informacion disponible.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- La decodificacion especulativa con MTP puede alterar la salida greedy cuando dos tokens estan casi empatados, por cambios en la forma del batch.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del uso recae en el desplegador.
- El repositorio ocupa 2.358,9 GB en total; descargar el conjunto completo es inviable para la mayoria de entornos, conviene bajar solo la cuantizacion necesaria.
- La metadata `brewery.source_tree_sha256` refleja el hash del tronco editado y no la revision MTP; no debe usarse para verificar la integridad de la capa MTP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base BF16 abliterated: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Revision BF16 con pesos MTP actualizados: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated/tree/e8f9b99fddb1e9cbccf1ffa89f03d8cb4495ac78
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit upstream de actualizacion MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
- llama.cpp: https://github.com/ggml-org/llama.cpp
