# nokeepai/Qwen4-35B-A3B-Unbound-Strata

## Resumen

Qwen4-35B-A3B-Unbound-Strata es un paquete de cuantizacion nativa en formato `.strata` v1.2 del modelo Qwen4-35B-A3B-Unbound, publicado por nokeep labs (usuario nokeepai en Hugging Face). Se trata de una variante "abliterated" y sin censura del modelo Qwen4-35B-A3B, es decir, con la capa de seguridad eliminada, reempaquetada en tres niveles de calidad (Compact, Balanced y Ultra) para ejecutarse en GPUs de consumo de 6 a 32 GB de VRAM o en Macs con Apple Silicon de 16 GB o mas.

El modelo es de arquitectura MoE (mixture of experts) con capacidades multimodales de imagen a texto, segun declara la model card. El repositorio incluye tambien un borrador especulativo MTP (multi-token prediction) de 0,38 GB y tablas de lookup PLE (n-gram) en formato GGUF que residen en RAM del sistema. La licencia declarada es Apache 2.0.

La relevancia actual del modelo radica en su empaquetado para hardware modesto: la variante Balanced (22,64 GB) cabe en una RTX 3090 o 4090 de 24 GB, y la Compact (11,49 GB) arranca en 6 GB de VRAM con streaming. El aviso de seguridad del autor es explicito: el modelo sigue instrucciones daninas que el Qwen4-35B-A3B original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal imagen-texto, con modulo MTP |
| Parametros totales | 20.480.395.008 (segun safetensors); el nombre comercial indica 35B-A3B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | 3B (indicado en el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de arranque (`--max-ctx 65536`) |
| Tipos de cuantizacion | Strata v1.2: S2_E8P, S1.5, S3_K, S4_K (Compact); S4_K, S5_K, S6_K (Balanced); S6_K, S8_K (Ultra); PLE en Q4 y Q8_0 |
| Idiomas soportados | No disponible (verificacion manual en ingles, aleman y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v1.2 nativo, GGUF (tablas PLE), safetensors (modelo base) |

## Arquitectura y entrenamiento

La model card describe un trunk S1 rotado con FWHT-128 y 40x256 expertos enrutados S4, con suavizado por canal `sq_xd_dn`. Incluye un modulo MTP (multi-token prediction) actualizado a la version `1207`, que actua como borrador especulativo para decodificacion especulativa. El paquete conserva intactas las tablas PLE (n-gram lookup) en Q4 y Q8_0, la torre de vision (`model.visual.*`) y el tokenizer. La cuantizacion se realizo directamente desde los pesos BF16 verificados de la version v1.2 del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El proceso de "abliteration" (eliminacion de la capa de rechazo) se aplico en la variante Unbound, de la que este repositorio es una cuantizacion. La innovacion tecnica destacable es el formato Strata, que combina cuantizacion por bloques con decodificacion especulativa mediante MTP y tablas PLE en RAM del host, lo que permite reducir la VRAM necesaria a costa de RAM del sistema.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Procesamiento de imagenes (pipeline image-text-to-text, torre de vision incluida).
- Capacidades multilingues: verificacion manual en ingles, aleman y japones con respuestas correctas en el idioma de la peticion.
- Decodificacion especulativa mediante el borrador MTP `1207` para acelerar la generacion en un solo stream.
- Rol y roleplay: el modelo esta etiquetado como `roleplay` y `uncensored`.
- Seguimiento de instrucciones sin capa de seguridad (el autor advierte que acepta instrucciones daninas).
- No se dispone de informacion sobre tool calling, function calling ni razonamiento agentico multi-paso en la documentacion proporcionada.
- No se dispone de informacion sobre modo "thinking" explicito ni capacidades de audio.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta etiquetado explicitamente para roleplay y carece de capa de rechazo, lo que permite conversaciones de ficcion sin filtros, con contexto de hasta 65.536 tokens para mantener coherencia en sesiones largas.
- Investigacion sobre alineacion y seguridad: util para estudiar el comportamiento de modelos abliterated frente a los originales, comparando respuestas ante prompts que el modelo base rechaza, en un entorno controlado y aislado.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Balanced (22,64 GB) permite servir el modelo en una RTX 3090 o 4090 de 24 GB para tareas de generacion de texto internas, con `strata-q4-lite` como servidor (`--serve`).
- Procesamiento de imagenes con descripcion textual: la torre de vision (0,89 GB) permite tareas de image-to-text como subtitulado o extraccion de informacion de capturas, en equipos con 16 GB o mas de RAM.
- Generacion multilingue: la verificacion en aleman y japones sugiere uso para borradores de contenido en varios idiomas, aunque sin datos formales de cobertura linguistica.
- Prototipado en Apple Silicon: las variantes MLX hermanas y el soporte de Strata en Macs de 16 GB o mas permiten experimentar con un MoE multimodal en portatiles sin GPU dedicada.
- Aceleracion de inferencia en produccion: el borrador MTP `1207` (0,38 GB) permite activar decodificacion especulativa con `--spec 2` para mejorar el throughput en un solo stream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada es la verificacion en una NVIDIA L4: 62,5-62,6 tok/s en decodificacion simple con la variante Compact y PLE-Q4, con sumas de verificacion SHA-256 correctas.

## Requisitos de hardware

- VRAM estimada: 6-12 GB (Compact), 24 GB (Balanced), 32 GB o mas (Ultra).
- GPU recomendadas: RTX 3090, RTX 4090, L4, A10G para Balanced; RTX 5090, RTX PRO 6000 o tarjetas de 48 GB o mas para Ultra.
- Cabe en GPU de consumo: si, la variante Compact en 12 GB y la Balanced en 24 GB; arranque en 6 GB de VRAM con streaming.
- Apple Silicon: Macs de 16 GB o mas (Compact), 32 GB o mas (Balanced), 48 GB o mas (Ultra).
- RAM del sistema: 16-32 GB para PLE-Q4 (11,52 GB) y 32-64 GB o mas para PLE-Q8_0 (21,76 GB).
- Opciones de despliegue: `strata-q4-lite` (CUDA/ROCm) y la aplicacion Strata (version 0.2.26 o superior). El modelo base dispone de variantes para vLLM, SGLang, llama.cpp, LM Studio, Ollama y MLX en repositorios hermanos.
- Throughput conocido: 62,5-62,6 tok/s en NVIDIA L4 con Compact y PLE-Q4 en decodificacion simple.
- Almacenamiento: el repositorio completo ocupa 221,2 GB; cada pack se descarga por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Hardware objetivo |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Strata (este) | 20,48B totales (3B activos segun nombre) | 65.536 | `.strata` v1.2, Apache 2.0 | 6-32 GB VRAM / 16 GB+ Mac |
| Qwen4-35B-A3B-Unbound (BF16) | 20,48B totales | No disponible | safetensors, Apache 2.0 | 96 GB+ VRAM (vLLM/SGLang) |
| Qwen4-35B-A3B-Unbound-FP8 | 20,48B totales | No disponible | FP8 block-128, Apache 2.0 | H100, 2x48 GB, RTX 5090, L40S |
| Qwen4-35B-A3B-Unbound-GGUF | 20,48B totales | No disponible | GGUF, Apache 2.0 | llama.cpp, Ollama, LM Studio |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor; no se dispone de datos de rendimiento comparativo con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Modelo abliterated y sin censura: sigue instrucciones daninas que el Qwen4-35B-A3B original rechaza. El autor advierte explicitamente de no desplegarlo ante usuarios finales sin una capa de moderacion propia.
- Riesgo elevado de contenido danino, sesgado o inapropiado en produccion; no apto para aplicaciones orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que midan la fidelidad factual.
- Discrepancia entre el nombre comercial (35B-A3B) y los parametros reales en safetensors (20,48B); conviene verificar la cifra de parametros activos antes de dimensionar infraestructura.
- Cobertura linguistica no documentada formalmente; solo hay verificacion manual en tres idiomas.
- El formato `.strata` requiere el runtime propietario `strata-q4-lite` o la aplicacion Strata; no es compatible directamente con vLLM, llama.cpp u Ollama, que requieren los repositorios hermanos.
- La decodificacion especulativa MTP solo acelera un unico stream; no se han publicado datos de throughput con batching.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin capa de seguridad implica responsabilidad legal y reputacional para el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Modelo base (BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante MLX 4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX 6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Runtime Strata (GitHub): https://github.com/Niko1221/Strata
- Aplicacion Strata (releases): https://github.com/Niko1221/Strata/releases/latest
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
