# Xylolabs/KV1-1.2B-tt-model

## Resumen

KV1-1.2B-tt-model es un bundle de despliegue publicado por Xylolabs que empaqueta el modelo de lenguaje klein-ml/KV1-1.2B (1.200 millones de parametros) para ejecutarse sobre aceleradores Tenstorrent Blackhole, en concreto en una unica chip P150. No es un modelo entrenado desde cero: es un export optimizado que incluye manifiesto, scripts de instalacion y pesos cuantizados en formato bfp8 (2,35 GB) cargados desde Xylolabs/KV1-1.2B-Tenstorrent-Tensix, junto con un servidor HTTP compatible con la API de OpenAI.

El modelo base emplea la arquitectura LFM2 (familia de transformers hibridos ligeros de Liquid AI), y esta pensado para inferencia de texto de baja latencia en hardware de Tenstorrent. La relevancia de este export radica en que demuestra la puesta en produccion de un modelo de 1,2B sobre hardware no-GPU con throughput medido de 194,89 tokens/s en generacion y 13.841,5 tokens/s en prefill con una unica peticion.

Las especificaciones exactas del modelo base (parametros activos, contexto original, dataset de entrenamiento) no estan detalladas en la informacion proporcionada. El export limita la longitud maxima a 4.224 tokens y desactiva el KV cache entrenado en 2 bits del modelo original (`kv1_enabled: false`), usando en su lugar claves y valores en BF16. La licencia de los pesos es lfm1.0, mientras que los scripts del bundle son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido LFM2 (familia LFM2, no se detalla la composicion exacta de capas) |
| Parametros totales | 1.200 millones (1,2B, segun nombre y modelo base) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion) |
| Longitud de contexto | 4.224 tokens (limite del servidor: `max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (Block Floating Point 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 para pesos; Apache-2.0 para scripts y manifiesto del bundle |
| Formato de pesos | pesos Tenstorrent Tensix (bfp8), 2,35 GB; servidor OpenAI-compatible |
| Concurrencia | 1 peticion simultanea (`max_num_seqs = 1`) |
| Hardware objetivo | 1 chip Tenstorrent Blackhole P150 (QuietBox 2 / 4x p300c) |
| Runtime | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`, `tt-model-manager` |
| Cache KV | BF16 (el KV cache entrenado en 2 bits del modelo base esta desactivado) |

## Arquitectura y entrenamiento

El modelo base, klein-ml/KV1-1.2B, pertenece a la familia LFM2 de Liquid AI, una linea de transformers pequenos disenados para inferencia eficiente en dispositivos. La model card del export no detalla el numero de capas, la atencion empleada ni la composicion del dataset de entrenamiento, por lo que no se puede confirmar si hubo fases de SFT, RLHF o DPO ni el volumen de tokens de entrenamiento.

La contribucion tecnica del export de Xylolabs es la compilacion y empaquetado del modelo para el stack Tenstorrent: pesos cuantizados a bfp8 (formato de punto flotante en bloques propio del silicio Tensix), kernels compilados con `tensix-kernels` y ejecutados por `tensix-runner` sobre `ttnn`. La primera ejecucion compila los kernels TT-NN; la segunda arranca en 33 segundos sobre 4 nucleos de un Ryzen 9 9950X. El servidor expone una API HTTP compatible con OpenAI con soporte de tool calling, incluyendo una correccion que preserva los tipos de argumentos en las llamadas a herramientas y que oculta las cadenas de parada en los modos de streaming.

## Capacidades

- Generacion de texto autoregresiva en una unica secuencia (`max_num_seqs = 1`).
- Tool calling / function calling con HTTP compatible con OpenAI; el bundle expone `tt-model check --tools` para validar el soporte.
- Streaming de respuestas con gestion de cadenas de parada.
- Servidor HTTP compatible con la API de OpenAI, lo que permite integrarlo via SDK estandar de OpenAI.
- Mantenimiento de conversaciones multi-turno dentro de la ventana de 4.224 tokens.
- Capacidades multilingues: no disponibles (idiomas no especificados en la model card).
- No se documentan capacidades de vision, audio, razonamiento extendido ni modo thinking en la informacion disponible.

## Casos de uso

- **Asistente conversacional local en hardware Tenstorrent**: con una ventana de 4.224 tokens y concurrencia de 1 peticion, el bundle encaja en entornos de un solo usuario o demostraciones en QuietBox 2 donde el objetivo es baja latencia (TTFT de 37,0 ms con ISL 512) y no el agregado multi-usuario.
- **Prototipado de aplicaciones con API OpenAI sobre hardware no-GPU**: al exponer un servidor compatible con OpenAI, permite apuntar el SDK oficial a `localhost:20000` y reutilizar codigo existente sin cambios en la capa de cliente.
- **Pruebas de tool calling en pipelines de automatizacion**: el soporte de function calling y la validacion `tt-model check --tools` permite probar agentes sencillos que invocan APIs externas y devuelven argumentos tipados.
- **Despliegue en entornos de borde con bajo consumo energetico**: el perfil medido usa 54,0 W y 0,262 J/token, lo que hace viable ejecutar un modelo de 1,2B en un nodo aislado alimentado por energia limitada, como un armario de laboratorio.
- **Evaluacion de portabilidad de modelos LFM2 a silicon Tensix**: el bundle sirve como referencia reproducible (con manifiesto y scripts versionados) para medir el coste de llevar otro modelo de la familia LFM2 a Blackhole.
- **Generacion de texto en lote de baja concurrencia para tareas offline**: con 13.841,5 tokens/s de prefill y 194,89 tokens/s de generacion, es adecuado para resumir documentos o clasificar entradas en un unico flujo secuencial sin requisitos de paralelismo.
- **Entornos de investigacion sin GPU**: investigadores con acceso a un P150 y sin GPUs dedicadas pueden ejecutar un modelo de 1,2B mediante `tt-model pull/serve`, usando el bundle como base de experimentos de cuantizacion bfp8.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Generacion (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 37,0 | 13.841,5 | 194,89 | 54,0 | 0,262 | 1 chip Blackhole, bfp8; 205,82 tok/s sobre 512 tokens nuevos |

Las mediciones se realizaron en QuietBox 2 (4x Blackhole p300c, 180 W TDP) con `ttnn==0.83.0`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **Acelerador**: 1 chip Tenstorrent Blackhole P150; el export no esta preparado para GPU NVIDIA/AMD.
- **Memoria**: pesos bfp8 de 2,35 GB; con cache KV en BF16 y contexto de 4.224 tokens el consumo adicional de memoria es acotado, pero no se proporciona cifra exacta.
- **Sistema**: Linux x86_64 con TT-KMD >= 2.11 y `tt-model-manager` (`tt-model` CLI).
- **Consumer GPU**: no aplica; el bundle esta ligado al silicio Tensix y no se documenta ruta GGUF ni llama.cpp.
- **Opciones de despliegue**: `tt-model serve` (servidor OpenAI-compatible en el puerto configurado, por defecto 20000) y los repositorios `tensix-runner` y `tensix-kernels`; el tag `vllm` aparece en el bundle, pero la model card describe el servidor propio basado en `tensix-runner`, no vLLM.
- **Latencia y throughput**: TTFT 37,0 ms con ISL 512; 194,89 tok/s en generacion; 13.841,5 tok/s en prefill; 205,82 tok/s de media sobre 512 tokens nuevos; 0,262 J/tok a 54 W.
- **Arranque**: la primera ejecucion compila kernels TT-NN; la segunda tardo 33 s en un Ryzen 9 9950X (4 nucleos).
- **Concurrencia**: limitada a una peticion simultanea (`max_num_seqs = 1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/KV1-1.2B-tt-model | 1,2B | 4.224 tokens | Tenstorrent Blackhole P150 | lfm1.0 (pesos) / Apache-2.0 (scripts) | Export bfp8, 1 peticion concurrente |
| klein-ml/KV1-1.2B | 1,2B | no disponible | GPU generica | lfm1.0 | Modelo base; conserva el KV cache entrenado en 2 bits |
| Xylolabs/KV1-1.2B-Tenstorrent-Tensix | 1,2B | no disponible | Tenstorrent Blackhole | no disponible en la informacion | Pesos bfp8 (2,35 GB) referenciados por el bundle |

No se dispone de datos de benchmarks ni de comparaciones con otros modelos LFM2 de 1,2B en la informacion proporcionada.

## Limitaciones y advertencias

- **Concurrencia unitaria**: `max_num_seqs = 1` impide servir a varios usuarios simultaneamente; no es apto como backend de produccion multi-tenant.
- **Contexto reducido**: 4.224 tokens es una ventana corta si se compara con modelos de la misma epoca; limita conversaciones largas y documentos extensos.
- **KV cache no optimizado**: el export desactiva el KV cache entrenado en 2 bits (`kv1_enabled: false`), por lo que pierde la ventaja de memoria del modelo base y usa BF16, con mayor huella en contexto largo.
- **Sesgos y alucinaciones**: no se documentan evaluaciones de sesgo ni tasas de alucinacion; al ser un modelo pequeno, el riesgo de errores factuales en codigo, matematicas y conocimiento general es alto y debe verificarse en cada caso de uso.
- **Idiomas**: no se especifica el soporte multilingue; no se debe asumir calidad en castellano sin evaluacion previa.
- **Licencia**: los pesos siguen lfm1.0, no Apache-2.0; las condiciones de uso comercial deben verificarse en `LICENSE-MODEL` antes de desplegar. Los scripts y el manifiesto si son Apache-2.0.
- **Encadenamiento de dependencias**: el bundle fija commits concretos de `tensix-runner` y `tensix-kernels`, y requiere `ttnn==0.83.0`; actualizar el stack puede romper la reproducibilidad.
- **Aislamiento de plataforma**: no es portable a GPU ni a CPU; el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni patrocinado por Tenstorrent Inc.
- **Arranque lento en frio**: la primera compilacion de kernels TT-NN añade latencia considerable antes de poder servir peticiones.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-tt-model
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix
- Licencia de pesos: https://huggingface.co/Xylolabs/KV1-1.2B-tt-model/blob/main/LICENSE-MODEL
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kv1-1.2b-tt-model/
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion bfp/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
