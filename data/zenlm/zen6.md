# zenlm/zen6

## Resumen

Zen 6 27B es un modelo denso de lenguaje y vision (image-text-to-text) de 27.000 millones de parametros derivado de Qwen/Qwen3.8-27B y distribuido por zenlm. Se empaqueta con cuantizacion mixta NVFP4 y FP8 (ModelOpt) pensada para GPUs NVIDIA, e incluye un modelo borrador de decodificacion especulativa DFlash2 para acelerar la inferencia. La arquitectura combina 64 capas de texto (`qwen3_5_text`) con un codificador de vision integrado y una ventana maxima de 262.144 posiciones.

El modelo resuelve el problema de desplegar un VLM denso de 27B en produccion con requisitos de memoria reducidos y baja latencia: la cuantizacion NVFP4/FP8 y el drafter especulativo reducen los bytes movidos por token y el numero de pasos de decodificacion, con integracion declarada para vLLM, SGLang y el motor Hanzo Engine. Es relevante porque mantiene la licencia Apache 2.0 heredada del modelo base y ofrece ediciones complementarias para Apple Silicon (MLX) y GGUF ternario, cubriendo tanto servidor como equipos de consumo. No se ha publicado informacion sobre el proceso de entrenamiento ni resultados de benchmarks en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`qwen3_5_text`, 64 capas de texto + codificador de vision integrado) |
| Parametros totales | 27B (segun denominacion del modelo); numero exacto no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 posiciones maximas |
| Tipos de cuantizacion | NVFP4 y FP8 (cuantizacion mixta ModelOpt: 193 modulos NVFP4, 208 modulos FP8); edicion GGUF ternaria y MLX en repositorios complementarios |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2.194 tensores en 3 shards, 21.921.697.280 bytes) + drafter DFlash2 en safetensors (3.848.817.896 bytes) |

## Arquitectura y entrenamiento

Zen 6 27B es un modelo denso multimodal con 64 capas de texto de tipo `qwen3_5_text` y un codificador de vision integrado, con una ventana de contexto de hasta 262.144 posiciones segun su `config.json`. Sobre el modelo base Qwen/Qwen3.8-27B se aplica cuantizacion mixta de precision reducida con ModelOpt: 193 modulos en NVFP4 y 208 en FP8, lo que reduce el tamaño de los pesos a unos 21,9 GB en tres shards safetensors. Se acompaña de un modelo borrador DFlash2 (`dflash2/model.safetensors`, 3,85 GB) para decodificacion especulativa.

La cuantizacion NVFP4 proviene de RadixArk y el drafter especulativo se construye sobre incoai/Qwen3.8-27B-DFlash2, segun la propia model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion del modelo base; esos datos corresponden a Qwen y no se detallan en esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multilingue adicional.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`): descripcion, respuesta a preguntas visuales y conversaciones sobre imagenes.
- Ventana de contexto de 262.144 posiciones, apta para documentos o conversaciones extensas.
- Decodificacion especulativa mediante el drafter DFlash2 incluido, orientada a reducir latencia en GPUs NVIDIA Blackwell.
- Inferencia optimizada con vLLM y SGLang (etiquetas del repositorio), mas el motor propietario Hanzo Engine.
- Capacidades de tool calling, agentes, razonamiento o modo thinking: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) aprovechando la ventana de 262.144 tokens para mantener historial largo y contexto de cuenta.
- Analisis de documentos e imagenes: extraccion y resumen de informacion de PDF escaneados o capturas, combinando el codificador de vision con el razonamiento del texto en un unico modelo.
- Despliegue en servidor NVIDIA con vLLM o SGLang: la cuantizacion NVFP4/FP8 reduce huella de memoria y el drafter DFlash2 reduce latencia, adecuado para APIs de inferencia de alto trafico en GPUs Blackwell.
- Asistentes bilingues ingles/chino: para productos con usuarios en ambos mercados, con soporte multilingue adicional y sin necesidad de dos modelos separados.
- Generacion asistida sobre imagenes en entornos de desarrollo: descripcion de diagramas, mockups o capturas de errores para generar documentacion o tickets tecnicos.
- Prototipado en Apple Silicon: la edicion zenlm/zen6-mlx permite probar el modelo localmente en Mac antes de escalar a GPU de servidor.
- Evaluacion con despliegue ligero: la edicion GGUF ternaria (zenlm/zen6-gguf) facilita pruebas en hardware de menor capacidad con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos principales ocupan unos 21,9 GB en safetensors NVFP4/FP8; el drafter DFlash2 añade unos 3,85 GB. El repo completo ocupa 25,8 GB.
- VRAM estimada para inferencia: no disponible de forma oficial; el tamaño de pesos sugiere que no cabe en GPUs de consumo de 16 GB, y en modelos de 24 GB (RTX 4090) habria que valorar el margen para KV cache y activaciones, especialmente con contexto largo (262.144 posiciones).
- GPUs recomendadas: NVIDIA con soporte de NVFP4/FP8. La model card menciona especificamente Blackwell; las etiquetas incluyen sglang, vllm y blackwell.
- Opciones de despliegue: vLLM (`vllm serve zenlm/zen6 --trust-remote-code`), SGLang, Hanzo Engine (`hanzo-engine serve -m zenlm/zen6 --port 36900`). Para hardware sin soporte NVFP4, existen ediciones MLX (Apple Silicon) y GGUF ternaria.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| zenlm/zen6 | 27B denso | 262.144 | Texto + imagen | Apache 2.0 | Hugging Face (264 descargas) | No disponible |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible | Texto (base) | No disponible en esta ficha | Hugging Face | No disponible |
| zenlm/zen6-mlx | 27B | No disponible | Texto + imagen | Apache 2.0 (edicion de zen6) | Hugging Face | No disponible |
| zenlm/zen6-gguf | 27B (ternario) | No disponible | Texto + imagen | Apache 2.0 (edicion de zen6) | Hugging Face | No disponible |

Comparativa con modelos de terceros de la misma categoria: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes de calidad; no se puede verificar el rendimiento frente al modelo base Qwen3.8-27B.
- La cuantizacion NVFP4/FP8 puede introducir perdida de precision en tareas sensibles (matematicas, codigo, vision detallada); no se documenta el impacto.
- El contexto maximo de 262.144 posiciones puede no ser alcanzable en GPUs de menor VRAM por el coste de la KV cache.
- La model card declara solo en y zh como idiomas principales; el soporte real en castellano u otros idiomas multilingues no esta documentado y deberia validarse.
- Riesgo de alucinacion: no se documentan mitigaciones especificas; corresponde al modelo base Qwen.
- El repositorio incluye codigo/ejecucion con `--trust-remote-code` en vLLM, lo que implica revisar el codigo antes de ejecutar en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el NOTICE y las licencias del modelo base y de los componentes de terceros (cuantizacion de RadixArk, drafter de incoai).
- El numero de descargas (264) y likes (1) es bajo, por lo que la adopcion y el soporte de la comunidad son limitados.
- El proyecto esta vinculado a entidades (Hanzo AI, Zoo Labs Foundation) con liderazgo identificado en la model card; no hay informacion sobre soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizacion NVFP4: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Drafter especulativo: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Edicion MLX: https://huggingface.co/zenlm/zen6-mlx
- Edicion GGUF: https://huggingface.co/zenlm/zen6-gguf
- Licencia: https://huggingface.co/zenlm/zen6/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6/raw/main/NOTICE
- SHA256SUMS: https://huggingface.co/zenlm/zen6/raw/main/SHA256SUMS
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
