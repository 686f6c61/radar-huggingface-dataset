# Xylolabs/Qwen3.5-2B-tt-model

## Resumen

Qwen3.5-2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite servir la ruta de texto de Qwen/Qwen3.5-2B sobre un unico chip Tenstorrent Blackhole. No es un modelo entrenado desde cero: es un export cuantizado en formato bfp4 (block floating point de 4 bits) que el lanzador fija al repositorio Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix, en su carpeta `bfp4-packed/`. El modelo base es un transformer de aproximadamente 2.000 millones de parametros con licencia Apache-2.0.

La relevancia de esta ficha es que demuestra un flujo de inferencia completo sobre aceleradores Tenstorrent (no NVIDIA ni AMD) mediante el gestor `tt-model`, con soporte de API compatible con `/v1/chat/completions`. El autor publica mediciones de velocidad: 7.983 tok/s de prefill con 512 tokens y 202,2 tok/s de decodificacion sobre un chip Blackhole p300c de un TT-QuietBox 2 con limite de 180 W, con un consumo medio de 60 W durante una decodificacion de 512 tokens (0,27 J por token).

El contexto, el numero exacto de parametros activos o totales y los idiomas soportados no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B); export para Tenstorrent Blackhole |
| Parametros totales | no disponible (el nombre indica 2B; sin cifra oficial en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits), export `bfp4-packed` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | export propietario de Xylolabs/Tenstorrent (`bfp4-packed/`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El bundle no incluye informacion sobre el entrenamiento del modelo base. Lo que si se documenta es la arquitectura de despliegue: un export cuantizado en bfp4 (`bfp4-packed/`) que se ejecuta mediante `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`), sobre TT-NN 0.83.0 y SFPI 7.96.0 en Linux x86-64. El lanzador fija el repositorio `Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix` en el commit `92476054f3fd68698b0b5ddd71d202adfdaf4d14`.

El bundle expone la ruta de texto del modelo base a traves de `tt-model serve`, con API compatible con `/v1/chat/completions` y soporte de tool calling (el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de argumento y que el streaming preserva listas y oculta las cadenas de parada). No se documenta si el modelo base emplea decodificacion especulativa, atencion lineal u otras innovaciones.

## Capacidades

- Generacion de texto en la ruta de texto del modelo Qwen3.5-2B.
- Tool calling / function calling, con conservacion de tipos de argumento segun el changelog.
- Streaming de respuestas a traves de `/v1/chat/completions`.
- Servidor compatible con API OpenAI (`/v1/chat/completions`, `/health`).
- Ejecucion sobre un unico chip Blackhole (`tt-model serve`).
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- **Inferencia de texto en hardware Tenstorrent**: desplegar un modelo de ~2B en un TT-QuietBox 2 con un chip Blackhole, usando `tt-model pull` y `tt-model serve`, para experimentar con aceleradores no NVIDIA.
- **Asistente de chat autohospedado**: servir el modelo con `/v1/chat/completions` y usarlo como backend de chat local, aprovechando la latencia medida (202 tok/s de decodificacion).
- **Pruebas de tool calling**: validar pipelines de function calling contra el servidor, ya que el bundle soporta llamadas a herramientas con tipos de argumento conservados.
- **Investigacion en cuantizacion de 4 bits**: usar el export `bfp4-packed` como referencia para evaluar block floating point de 4 bits frente a otras tecnicas de cuantizacion en modelos de ~2B.
- **Evaluacion de eficiencia energetica**: con 60 W medios y 0,27 J por token durante una decodificacion de 512 tokens, el bundle permite medir consumo y rendimiento por vatio en un entorno controlado.
- **Integracion con agentes de codigo**: el prompt de arranque rapido para agentes de codigo permite que un agente instale y sirva el modelo automaticamente en un nodo con Blackhole.

## Benchmarks y rendimiento

Velocidades publicadas por el autor, medidas el 2026-12-28 sobre un chip Blackhole p300c de un TT-QuietBox 2 (limite 180 W), con tensix-runner y tensix-kernels v0.4.0, ttop 0.83.0, un usuario, decodificacion trazada y CPU boost desactivado. Mediana de tres ejecuciones sobre tres textos en prosa, con minimo y maximo entre parentesis.

| Prueba | Tokens/s |
|---|---:|
| Prefill, 512 tokens | 7.983 (7.803 a 8.010) |
| Decodificacion, 128 tokens desde el inicio | 202,2 (202,0 a 202,4) |
| Decodificacion, 128 tokens tras 4.096 tokens | 195,5 (195,4 a 195,6) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **Acelerador**: un chip Tenstorrent Blackhole. El autor referencia un p300c de un TT-QuietBox 2, con limite de 180 W y un consumo medio de 60 W en decodificacion de 512 tokens.
- **Host**: Linux x86-64.
- **Software**: `tt-model` (tenstorrent/tt-model-manager); `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- **GPU convencionales**: no disponible. Este bundle esta pensado para Blackhole, no para GPUs NVIDIA o AMD; no se documenta si el modelo base puede ejecutarse en GPUs consumer.
- **VRAM estimada**: no disponible (no se usa VRAM al no basarse en GPU).
- **Opciones de despliegue**: `tt-model serve` (puerto por defecto 20000) y `tt-model check` para comprobaciones; no se documenta vLLM, llama.cpp, Ollama ni TGI para este bundle.
- **Latencia y throughput**: 202,2 tok/s de decodificacion y 7.983 tok/s de prefill en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-tt-model | ~2B (segun nombre) | no disponible | bfp4 | Apache-2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-2B (base) | ~2B (segun nombre) | no disponible | no disponible | Apache-2.0 | no disponible |
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | no disponible | no disponible | bfp4-packed | Apache-2.0 | Tenstorrent Blackhole |

La comparacion se limita a los repositorios citados en la propia model card; no se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El bundle cubre solo la ruta de texto; no se documentan capacidades multimodales.
- El proyecto es una iniciativa independiente de la comunidad, no afiliada ni respaldada por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requiere hardware Tenstorrent Blackhole y Linux x86-64; no es portable a GPUs convencionales segun la documentacion disponible.
- Los datos de rendimiento son mediciones de un solo usuario, decodificacion trazada y CPU boost desactivado; no se han publicado pruebas de concurrencia ni de carga sostenida.
- No se documentan sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; al tratarse de un export cuantizado en 4 bits, es esperable cierta perdida de calidad frente al modelo base, pero no hay mediciones publicadas que la cuantifiquen.
- La licencia Apache-2.0 permite uso comercial, pero al estar vinculado al modelo base conviene verificar tambien los terminos de Qwen/Qwen3.5-2B.
- No hay pruebas de calidad (benchmarks) en la informacion proporcionada; el autor solo publica metricas de velocidad y consumo energetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-tt-model
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Export bfp4-packed: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/tree/92476054f3fd68698b0b5ddd71d202adfdaf4d14/bfp4-packed
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-tt-model/
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
