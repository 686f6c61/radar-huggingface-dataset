# shubhamg2208/opf-metal-megakernel

## Resumen

`opf-metal-megakernel` es un paquete de kernels nativos para Apple Metal desarrollado por el usuario shubhamg2208, no un modelo de lenguaje en sentido estricto. Implementa el filtro de privacidad de OpenAI (`openai/privacy-filter`) como un megakernel fusionado que ejecuta las ocho capas de atencion y MoE del modelo junto con el clasificador en un unico dispatch por lote nativo, leyendo directamente el checkpoint original en safetensors y devolviendo etiquetas de token, spans de PII y texto redactado.

El repositorio no contiene pesos: incluye shaders compilados, librerias nativas (`.dylib`, `.metallib`), codigo de carga en Python y dos runtimes optimizados opcionales (v63 y v101) que combinan los parametros densos BF16 originales con los coeficientes de expertos MXFP4 del checkpoint `mlx-community/openai-privacy-filter-mxfp4`. Su proposito es acelerar la inferencia del filtro de privacidad en Apple Silicon sin depender de MLX ni de frameworks de servicio convencionales.

La relevancia actual es limitada pero tecnica: demuestra que un megakernel Metal puede superar a las implementaciones MLX cuantizadas en el mismo hardware (M4 Pro de 48 GB) con una ganancia geometrica de 1,43x en seis perfiles, aunque sin alcanzar el objetivo declarado de 2x. El desarrollo esta pausado segun la propia model card y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 8 capas con mezcla de expertos (MoE) y clasificador de tokens, fusionados en un megakernel Metal |
| Parametros totales | No disponible (el checkpoint base es `openai/privacy-filter`; el runtime codifica 1.258.291.200 coeficientes de expertos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks usan entradas de hasta 512 tokens) |
| Tipos de cuantizacion | BF16 denso + MXFP4 para coeficientes de expertos (v101 usa representacion de bytes sin perdida de los mismos coeficientes MXFP4) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors de origen; artefactos propios: `.dylib` (Metal), `.metallib`, manifiestos con checksums y archivo derivado de 1.336.935.232 bytes |

## Arquitectura y entrenamiento

El modelo subyacente (`openai/privacy-filter`) es un transformer de ocho capas con componentes de mezcla de expertos y una cabeza de clasificacion por token, orientado a la deteccion de informacion personal identificable (PII). Este repositorio no entrena ni ajusta el modelo: reimplementa su forward pass como un megakernel Metal que fusiona todas las capas y el clasificador en una sola secuencia de dispatch. La variante empaquetada para el loader `kernels` ejecuta un unico dispatch en BF16; los runtimes nativos optimizados (v63 y v101) ejecutan 98 dispatches distribuidos en 17 compute encoders dentro de un mismo command buffer.

La innovacion tecnica principal es la fusion agresiva de operaciones y el uso de coeficientes de expertos en MXFP4 con una codificacion de bytes sin perdida (v101), que anade 1,171875 GiB de RAM en tiempo de carga sin fichero de pesos adicional y verifica los 1.258.291.200 coeficientes al crear el modelo. Los 27 arrays de logits FP32 de fixtures fijos son identicos bit a bit entre v63 y v101, y las 139.654 etiquetas decodificadas sobre las 127 documentos del split de test TAB coinciden. No se documenta el proceso de entrenamiento original (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Clasificacion de tokens para deteccion de PII sobre texto de entrada.
- Extraccion de spans de PII y generacion de texto redactado a partir de las etiquetas.
- Ejecucion nativa en Apple Silicon mediante Metal, con adaptadores tensoriales para PyTorch MPS y MLX.
- Integracion con servidores HTTP mediante plugins para SGLang y vLLM-Metal; baseRT requiere un proxy complementario.
- Carga del kernel a traves del loader `kernels` (PyTorch 2.13, macOS 26, Apple Silicon) con `get_local_kernel()` y `get_kernel()`.
- Procesamiento por lotes nativo (`max_batch` configurable) y longitudes variables mediante arrays de longitudes.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni modo thinking.

## Casos de uso

- Redaccion de PII en pipelines locales de macOS: el motor `NativeEngine` permite procesar lotes de documentos en Apple Silicon sin salir del equipo, leyendo el checkpoint original y devolviendo texto redactado, lo que encaja en flujos de cumplimiento donde los datos no deben salir del dispositivo.
- Preprocesamiento de corpus para entrenamiento: dado que clasifica tokens y devuelve spans, puede usarse como etapa previa que elimine nombres, direcciones o identificadores antes de incorporar textos a un dataset.
- Servicio HTTP de filtrado con vLLM-Metal o SGLang: los plugins permiten exponer el filtro como endpoint compatible con esos servidores, util para integrarlo en arquitecturas de microservicios existentes.
- Evaluacion comparativa de kernels en hardware Apple: los runtimes v63 y v101 sirven como referencia reproducible (fixtures FP32 identicos bit a bit) para medir latencia de megakernels frente a MLX.
- Investigacion sobre fusion de operadores: el codigo fuente y los manifiestos con checksums permiten estudiar como se estructura un forward de 98 dispatches en 17 encoders dentro de un command buffer.
- Procesamiento por lotes de baja latencia en local: con latencias de 3,018 ms para entradas cortas en batch 1 y 7,109 ms en batch 8 sobre M4 Pro, es adecuado para aplicaciones interactivas que redactan texto en tiempo real en el escritorio.

## Benchmarks y rendimiento

Resultados medidos en Apple M4 Pro con 48 GB de memoria, comparando v101 con la linea base MLX de 4 bits mas rapida registrada (medianas agrupadas de dos campanas de 24 llamadas por perfil; el limite medido va de IDs de token en host a logits FP32 en host, excluyendo carga, tokenizacion y decodificacion de etiquetas):

| Perfil | Latencia v101 | Latencia MLX mas rapida | Ratio MLX / v101 |
|---|---:|---:|---:|
| Entradas cortas, batch 1 | 3,018 ms | 3,944 ms | 1,31x |
| Entradas cortas, batch 8 | 7,109 ms | 12,849 ms | 1,81x |
| 128 tokens, batch 1 | 6,904 ms | 10,919 ms | 1,58x |
| 128 tokens, batch 8 | 25,783 ms | 33,363 ms | 1,29x |
| 512 tokens, batch 1 | 15,597 ms | 21,541 ms | 1,38x |
| 512 tokens, batch 8 | 97,992 ms | 124,341 ms | 1,27x |

La ganancia geometrica es de 1,43x y ninguno de los seis perfiles alcanza el objetivo de 2x declarado por el autor. La calidad medida es un F1 de caracteres del 34,42 % sobre el split de test TAB (127 documentos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la tarea del modelo es clasificacion de tokens, no generacion.

## Requisitos de hardware

- Hardware validado: Apple M4 Pro con 48 GB de memoria unificada; el paquete de kernel esta compilado para Apple Silicon con macOS 26 y PyTorch 2.13.
- VRAM/RAM estimada: no disponible de forma agregada; el runtime v101 anade 1,171875 GiB de RAM en carga para la codificacion de coeficientes, ademas del checkpoint base y el archivo derivado de 1.336.935.232 bytes generado por `prepare_mxfp4_native.py`.
- GPU recomendadas: exclusivamente Apple Silicon (Metal). No hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en chips Apple M-series con memoria unificada suficiente; no aplica a GPU discretas NVIDIA o AMD.
- Opciones de despliegue: CLI nativa, adaptadores tensoriales PyTorch MPS y MLX, plugins HTTP para SGLang y vLLM-Metal, y proxy complementario para baseRT. El loader `kernels` 0.17.2 descarga solo `build/<variant>/*` (unos 160 KiB de ficheros de runtime).
- Latencia y throughput: ver tabla de benchmarks; el rendimiento escala de forma sublineal con el lote (batch 8 tarda entre 2,4x y 6,3x mas que batch 1 segun el perfil).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| opf-metal-megakernel (v101) | Megakernel Metal para filtro PII | No disponible (1.258.291.200 coeficientes de expertos codificados) | No disponible | 1,43x geometrico frente a MLX 4-bit en M4 Pro | No disponible | Hugging Face, 0 descargas |
| mlx-community/openai-privacy-filter-mxfp4 | Implementacion MLX cuantizada del mismo modelo base | No disponible | No disponible | Linea base de comparacion (3,944 ms en entradas cortas batch 1) | No disponible | Hugging Face, revision fijada `ebfebd6` |
| openai/privacy-filter | Modelo original en safetensors (BF16) | No disponible | No disponible | Referencia de calidad; no comparable directamente en latencia | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El desarrollo esta pausado segun la model card; los candidatos posteriores de layout GPU y tablas de busqueda fueron rechazados, y las pruebas de solapamiento CPU SME/GPU quedan como experimentos de etapa sin integracion completa.
- La integracion de los runtimes nativos optimizados en el adaptador tensorial PyTorch MPS empaquetado esta inacabada; solo el paquete de kernel BF16 de dispatch unico esta integrado en `get_local_kernel()`.
- Los resultados no establecen paridad con todas las variantes de cuantizacion MLX ni con el modelo completo en BF16; la comparacion se limita a la linea base MLX de 4 bits mas rapida registrada.
- El F1 de caracteres del 34,42 % sobre TAB es bajo en terminos absolutos y debe tenerse en cuenta antes de usar el filtro en produccion sin validacion adicional sobre el dominio objetivo.
- No se incluyen pesos ni datasets de benchmark en el repositorio; la descarga del checkpoint original y del checkpoint MXFP4 es una operacion manual y separada, con revisiones fijadas.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial del paquete ni de los pesos subyacentes.
- Dependencia de versiones concretas (PyTorch 2.13, macOS 26, `kernels` 0.17.2) que limita la portabilidad.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base en la documentacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shubhamg2208/opf-metal-megakernel
- Modelo base: https://huggingface.co/openai/privacy-filter
- Checkpoint MXFP4 de referencia: https://huggingface.co/mlx-community/openai-privacy-filter-mxfp4 (revision `ebfebd612ced6f3d4f9a02f936f5c90e57485bfb`)
- Documentacion del paquete de kernel: `docs/HUGGING_FACE_KERNEL.md` dentro del repositorio
- Runtimes optimizados: `optimized/v63` y `optimized/v101` dentro del repositorio
