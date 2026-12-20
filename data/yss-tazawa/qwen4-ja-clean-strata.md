# yss-tazawa/qwen4-ja-clean-strata

## Resumen

`yss-tazawa/qwen4-ja-clean-strata` es un paquete de conversion no oficial que adapta los GGUF cuantizados IQ4_XS e IQ3_M de `satost112/Qwen4-35B-A3B-ja-clean` al formato propietario de Strata (motor Qwen4, forma `q4_lite` 0.1.79). El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.037.607.040 parametros totales, afinado para japones limpio por Skillbridge / satost112 y derivado del Qwen4-35B-A3B oficial de Alibaba Cloud.

El paquete resuelve un problema de despliegue concreto: permitir ejecutar el modelo cuantizado en Strata, un runtime que separa los pesos en un fichero `trunk40.gguf` y un directorio `pack/` con densos y expertos, sin modificar los bytes de los expertos ni de las tablas PLE. Es relevante porque demuestra un flujo de conversion reproducible para MoE de 35B en GPUs de consumo (12 GB de VRAM, 64 GB de RAM) con contexto configurable hasta 1.048.576 tokens.

No es un modelo nuevo ni un afinado adicional: la cuantizacion se realiza aguas arriba y este repositorio solo reempaqueta. El autor declara explicitamente que no cuenta con el respaldo de Qwen, Skillbridge, satost112 ni Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `arch: qwen4exp` en Strata) |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 262.144 tokens de contexto de entrenamiento; perfil de ejemplo con `--max-context 1048576`; maximo medido 357.658 tokens |
| Tipos de cuantizacion | IQ4_XS (4 bits, recomendada) e IQ3_M (3 bits) |
| Idiomas soportados | japones (`ja`); se reporta contaminacion ocasional de ingles y chino en el razonamiento |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`trunk40.gguf`) + `pack/` (dense.bin, expertos, tokenizer); requiere `--ple-gguf` del GGUF oficial e `mmproj` BF16 para vision |
| Tamano del repo | 37,4 GB |
| Tamano IQ4_XS | trunk40.gguf 18,18 GiB + pack 16,66 GiB (dense 0,72 GiB + expertos 15,94 GiB) |
| Tamano IQ3_M | trunk40.gguf 15,17 GiB + pack 13,81 GiB (dense 0,75 GiB + expertos 13,06 GiB) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con enrutado por token, etiquetado como `qwen4exp` en el motor Strata. El paquete separa los pesos en un tronco denso (`trunk40.gguf`) y un `pack/` con `dense.bin`, expertos nativos, `conversions.json`, `compat-bf16.json` y el tokenizer (vocab, merges, tokenizer.json, token_type.json, chat_template.jinja). Las tablas PLE (`per_layer_token_embd`) no se incluyen y deben aportarse en tiempo de arranque mediante `--ple-gguf` apuntando al GGUF oficial IQ4_XS o IQ3_M de `satost112/Qwen4-35B-A3B-ja-clean-GGUF`.

El entrenamiento no se describe en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. El modelo base es Qwen4-35B-A3B de Qwen / Alibaba Cloud y el afinado `ja-clean` es obra de Skillbridge / satost112, ambos bajo Apache-2.0. La innovacion tecnica destacable de este paquete es de despliegue, no de modelado: la conversion con `tools/qwen4_split_gguf.py` e `tools/iq_pack.py` de Strata control 0.1.82, que preserva intactos los bytes de expertos y PLE, y la decodificacion especulativa por prompt-lookup (`--spec 2`) que el autor reporta con un aumento del 20-24 % en velocidad de generacion sin cambio de calidad.

## Capacidades

- Generacion de texto conversacional en japones, con modo de razonamiento (`thinking: on`) y `effort: high` en el perfil de ejemplo.
- Razonamiento multi-paso y cadenas de pensamiento; el autor distingue entre contenido (`content`) y razonamiento (`reasoning`) en sus chequeos de calidad.
- Generacion de codigo en JS, Python y bash; el autor reporta 9/9 comprobaciones de sintaxis correctas en pruebas de codigo corto y medio.
- Entrada de imagen opcional mediante `mmproj-Qwen4-35B-A3B-BF16.gguf` y `strata-vision.exe`; el autor reporta una prueba con una imagen de figura y numero "42" descrita correctamente.
- Contexto largo: hasta 357.658 tokens medidos, con cache de conversacion (`--conversation-cache-mib 8192`) y KV en int8.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a japones como idioma declarado; el autor advierte de contaminacion ocasional de ingles y chino en el razonamiento.

## Casos de uso

- Asistencia conversacional en japones: el modelo mantiene conversaciones multi-turno con hasta 357.658 tokens medidos y cache de conversacion de 8 GiB, adecuado para agentes de atencion al cliente o asistentes internos en japones.
- Analisis de documentos largos en japones: con `--max-context 1048576` y KV en int8, se pueden cargar informes, manuales o expedientes extensos y hacer preguntas sobre ellos, con prefill medido de 1.224,8 tok/s en el tramo nuevo de una entrada de 357k tokens.
- Generacion de codigo asistida en produccion: el autor valida sintaxis en JS, Python y bash; el modelo puede integrarse en editores o pipelines de revision con sampling 0.7 / 0.8 / 20 y presence_penalty 0.7.
- Descripcion de imagenes y documentos escaneados: con `--vision` y el mmproj BF16, el modelo procesa imagenes en CPU (`strata-vision.exe`) y puede describir figuras, numeros o diagramas, util en digitalizacion de formularios.
- Despliegue en estaciones de trabajo con GPU de consumo: con 12 GB de VRAM (RTX 3060 12GB verificado) y 64 GB de RAM, el paquete IQ4_XS permite servir el modelo en local para prototipos, pruebas de concepto o entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repo incluye perfiles IQ4_XS e IQ3_M con benchmarks medidos, util para equipos que necesitan decidir entre velocidad de prefill y huella de memoria.
- Servicio de inferencia con API compatible: el perfil `config-example-1m.json` arranca con `strata.cmd serve --port 18080`, lo que permite exponer el modelo a aplicaciones internas mediante endpoints HTTP.

## Benchmarks y rendimiento

Mediciones del autor en RTX 3060 12GB, RAM 64GB, i9-9900K, perfil 1M, sampling 0.7 / 0.8 / 20, thinking high, motor 0.1.79 (antes de introducir presence_penalty 0.7):

| Escenario | IQ4_XS prefill / decode | IQ3_M prefill / decode |
|---|---:|---:|
| 11.743 tok entrada / 512 salida | 1.931,7 tok/s / 78,3 tok/s | 1.916,9 tok/s / 84,9 tok/s |
| 159.913 tok entrada / 4.000 salida | 1.667,9 tok/s / 81,3 tok/s | 1.491,6 tok/s / 82,5 tok/s |
| 357.658 tok entrada (147.926 en cache + 209.732 nuevos) / 4.000 salida | 1.224,8 tok/s en tramo nuevo / 98,3 tok/s | 1.127,3 tok/s en tramo nuevo / 78,7 tok/s |

El prefill de IQ4_XS es superior en todas las condiciones (hasta un 11,8 % mas rapido con 160k tokens de entrada). El autor reporta que la decodificacion especulativa por prompt-lookup (`--spec 2`) aporta un 20-24 % de velocidad de generacion sin perdida de calidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 12 GB recomendados (RTX 3060 12GB verificado por el autor); 8 GB no verificado.
- RAM: 64 GB recomendados; el perfil de 1M usa aproximadamente 10,3 GiB de KV en RAM fijada, mas las tablas PLE aparte.
- GPU probadas: RTX 3060 12GB. No se reportan pruebas en A100, H100 ni RTX 4090.
- Despliegue: Strata control 0.1.82 con motor Qwen4 0.1.79 (`strata.exe`, `strata-vision.exe`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Sistema operativo: Windows 11 (entorno medido); Linux posible si el motor Qwen4 de Strata esta disponible.
- Latencia y throughput: prefill de 1.224,8 a 1.931,7 tok/s y decode de 78,3 a 98,3 tok/s segun cuantizacion y longitud de entrada (ver tabla de benchmarks).
- Ficheros auxiliares obligatorios: `--ple-gguf` con el GGUF oficial IQ4_XS o IQ3_M de `satost112/Qwen4-35B-A3B-ja-clean-GGUF`; `mmproj-Qwen4-35B-A3B-BF16.gguf` solo si se habilita vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `yss-tazawa/qwen4-ja-clean-strata` (este) | 35,04B totales (MoE) | 262.144 de entrenamiento; 1.048.576 configurable | Apache-2.0 | GGUF + pack Strata | Conversion no oficial; requiere motor Strata y PLE aparte |
| `satost112/Qwen4-35B-A3B-ja-clean` | 35,04B totales (MoE) | no disponible | Apache-2.0 | GGUF oficial | Modelo fuente del afinado japones; sin conversion Strata |
| `Qwen/Qwen4-35B-A3B` | 35,04B totales (MoE) | no disponible | Apache-2.0 | Pesos oficiales Qwen | Base multilingue sin afinado `ja-clean` |
| `yss-tazawa/qwen4-ja-clean-heretic-strata` | no disponible | no disponible | no disponible | GGUF + pack Strata | Derivado Heretic del mismo autor; datos no detallados |

## Limitaciones y advertencias

- Paquete no oficial: no cuenta con soporte de Qwen, Skillbridge, satost112 ni Strata; el autor lo declara explicitamente.
- Contaminacion de idioma: el razonamiento puede incluir fragmentos en ingles o chino (por ejemplo `sees` o `以 structure`) en aproximadamente 1 de cada 20 a 1 de cada 40 salidas; el problema pertenece al modelo `ja-clean` de base y no se corrige con esta configuracion.
- Contexto: el motor emite una advertencia de `trained context of 262144` al configurar `--max-context 1048576`; el maximo realmente medido es 357.658 tokens, y los rangos de 500k y cercanos a 1M no estan verificados.
- Dependencias externas: el paquete no incluye las tablas PLE (`per_layer_token_embd`) ni el mmproj; sin `--ple-gguf` no arranca, y sin `--vision` las peticiones de imagen devuelven 400.
- Sampling: el autor recomienda 0.7 / 0.8 / 20 con presence_penalty 0.7 en lugar de los valores por defecto del modelo base (1.0 / 0.95 / 20); con temperatura 1.0 aparecen espacios espurios en identificadores en textos largos.
- Efectos secundarios de presence_penalty 0.7: validado en codigo corto y medio, textos en ingles, JSON, tablas y procedimientos; no verificado en tareas de programacion largas.
- Hardware: no hay mediciones en GPUs de 8 GB ni en A100, H100 o RTX 4090.
- Fragilidad de la interfaz: el autor advierte de que actualizaciones del motor pueden cambiar la especificacion `q4_lite` o las rutas de las herramientas de conversion.
- Licencia: Apache-2.0 permite uso comercial, pero al ser una conversion no oficial conviene revisar los terminos de los modelos base y del runtime Strata antes de desplegar en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/yss-tazawa/qwen4-ja-clean-strata
- GGUF oficial de origen: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Derivado Heretic: https://huggingface.co/yss-tazawa/qwen4-ja-clean-heretic-strata
- Repositorio GitHub con procedimiento y benchmarks: https://github.com/yss-tazawa/qwen4-ja-clean-strata
