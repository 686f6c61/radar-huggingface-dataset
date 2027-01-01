# zeekay/zen6-nano-2b-mlx

## Resumen

Zen 6 Nano 2B MLX 4-bit es un modelo de lenguaje denso de 2.000 millones de parametros, multimodal (texto y vision), desarrollado por Hanzo AI, Inc. y la Zoo Labs Foundation, y publicado como fork de investigacion personal por Zach Kelling (zeekay) a partir del checkpoint canonico `zenlm/zen6-nano-2b-mlx`. Se distribuye ya cuantizado a 4 bits en formato MLX affine (`group_size=64`), con un peso de 1,84 GB en un unico archivo `safetensors`, lo que lo hace directamente ejecutable en Apple Silicon mediante `mlx-lm` o `hanzo-engine`.

El modelo emplea una arquitectura hibrida denominada Zen 6 Nano 2B Multimodal Hybrid Gated DeltaNet Transformer, con 24 capas, dimension oculta de 2.048 y una ventana de contexto declarada de hasta 262.144 tokens. Su propuesta de valor es ofrecer razonamiento y generacion de texto en el borde (edge) con una huella de memoria inferior a 2 GB y una licencia Apache 2.0 permisiva, lo que facilita su integracion en entornos de desarrollo sobre portatiles con chip Apple.

Es relevante ahora porque combina tres factores poco frecuentes en modelos de este tamano: contexto muy largo, modalidad visual y licencia comercial sin restricciones. No obstante, el repositorio no publica resultados de benchmarks ni detalles del dataset de entrenamiento, y el recuento de parametros figura como no verificado, por lo que cualquier evaluacion de calidad debe realizarse por cuenta propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Nano 2B Multimodal Hybrid Gated DeltaNet Transformer |
| Parametros totales | 2B densos (recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo de 1,84 GB |
| Capas / dimension oculta | 24 capas / 2.048 |
| Libreria | mlx |
| Modelo base | zenlm/zen6-nano-2b-mlx (finetune) |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer hibrido basado en Gated DeltaNet, una variante de atencion lineal con compuertas que sustituye parte de la atencion cuadratica clasica por mecanismos de estado recurrente, lo que permite sostener ventanas de contexto de hasta 262.144 tokens con un coste de memoria subcuadratico. La red tiene 24 capas y una dimension oculta de 2.048, y se presenta como multimodal, es decir, con capacidad de procesar texto e imagen, aunque la model card no detalla el codificador visual ni el numero de parametros dedicados a vision.

El checkpoint publicado es una cuantizacion a 4 bits del checkpoint canonico en BF16 de 16 bits, realizada con el formato affine de MLX y `group_size=64`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa. La model card menciona pesos ternarios GGUF en un modelo hermano (Zen 6 Mini 2B), pero no forman parte de este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con etiqueta `multilingual`.
- Procesamiento multimodal de texto y vision, segun la especificacion de la model card.
- Ventana de contexto de hasta 262.144 tokens, apta para documentos largos y conversaciones multi-turno extensas.
- Capacidad de razonamiento y generacion de codigo (la propia model card incluye ejemplos de generacion de funciones Python).
- Ejecucion local en Apple Silicon mediante `mlx-lm` y `hanzo-engine`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente de codigo local en portatiles Apple Silicon**: con 1,84 GB de pesos y `mlx-lm` se puede ejecutar en un MacBook con 8 GB de RAM unificada para autocompletado y generacion de funciones, como sugiere el ejemplo de `mlx_lm.generate` de la model card.
- **Analisis de documentos muy largos**: la ventana de 262.144 tokens permite cargar contratos, informes o codebases completos en una sola pasada para extraccion de informacion y resumenes sin fragmentacion agresiva.
- **Atencion al cliente multilingue (ingles/chino)**: el soporte declarado de en y zh lo hace adecuado para bots de soporte en mercados internacionales, con conversaciones multi-turno largas gracias al contexto extendido.
- **Procesamiento de documentos escaneados con vision**: al ser multimodal, puede extraer texto e interpretar capturas o PDF renderizados en pipelines de digitalizacion.
- **Prototipado rapido en el borde**: para desarrolladores que necesitan un modelo Apache 2.0 sin friccion de licencia en entornos sin conectividad o con requisitos de privacidad estrictos.
- **Generacion de codigo en pipelines internos**: integrable via `hanzo-engine serve` como endpoint local para tareas de transformacion de codigo o generacion de tests en CI, siempre que se valide previamente la calidad al no haber benchmarks publicados.
- **Evaluacion e investigacion**: al ser un fork de investigacion de zeekay con licencia permisiva, es util como base para experimentos de cuantizacion MLX o fine-tuning ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM para inferencia**: los pesos ocupan 1,84 GB en 4-bit; en la practica se requiere aproximadamente 2,5-4 GB de memoria unificada o VRAM considerando el overhead del runtime MLX y la cache KV, que crece con la longitud de contexto (no se han publicado cifras exactas para la ventana de 262.144 tokens).
- **GPU recomendadas**: Apple Silicon (series M1, M2, M3, M4 en adelante) es el objetivo principal, dado que el formato es MLX affine 4-bit. No hay soporte nativo documentado para CUDA (A100, H100, RTX 4090) en este repositorio.
- **Consumer GPU**: cabe holgadamente en cualquier Mac con 8 GB de memoria unificada o superior; en GPUs NVIDIA no es ejecutable sin reconversion previa.
- **Opciones de despliegue**: `mlx-lm` (generacion directa) y `hanzo-engine serve` (servidor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible (existen pesos GGUF en el modelo hermano Zen 6 Mini 2B).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion distribuida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen6-nano-2b-mlx | 2B densos (sin verificar) | 262.144 tokens | MLX 4-bit (1,84 GB) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| zenlm/zen6-nano-2b-mlx (base) | 2B densos | 262.144 tokens | BF16 / MLX | Apache 2.0 | Hugging Face |
| zenlm/zen6-nano-2b (Mini 2B GGUF) | 2B | no disponible | Ternario GGUF | Apache 2.0 (segun model card) | Hugging Face |

No se dispone de resultados de benchmarks ni de datos de terceros modelos de la misma categoria en la informacion proporcionada, por lo que no es posible una comparativa de rendimiento.

## Limitaciones y advertencias

- **Sin benchmarks publicados**: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad del modelo no esta verificada mas alla de la model card.
- **Recuento de parametros sin verificar**: la ficha de Hugging Face advierte explicitamente de que el tamano no esta confirmado; no debe asumirse como dato duro para planificacion de recursos.
- **Riesgo de alucinacion**: al ser un modelo de 2B sin alineacion documentada (no se menciona RLHF/DPO), es esperable una tasa elevada de alucinaciones en tareas de conocimiento factual.
- **Idiomas limitados**: el soporte declarado se reduce a ingles y chino; el rendimiento en castellano no esta documentado y es probable que sea pobre.
- **Sesgos**: no se han documentado evaluaciones de sesgo ni composicion del dataset de entrenamiento.
- **Ecosistema restringido**: al estar en formato MLX, no se puede desplegar directamente en servidores NVIDIA sin reconversion, lo que limita su uso a entornos Apple.
- **Repositorio con muy poca traccion**: 0 descargas y 0 likes en el momento de la consulta; es un fork personal de investigacion sin garantia de mantenimiento.
- **Contexto nominal**: la ventana de 262.144 tokens es una especificacion declarada; no hay evidencia publicada de su calidad efectiva a longitudes extremas.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones version general, pero conviene revisar el NOTICE del repositorio base para atribuciones de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen6-nano-2b-mlx
- Modelo base: https://huggingface.co/zenlm/zen6-nano-2b-mlx
- Licencia: https://huggingface.co/zenlm/zen6-nano-2b-mlx/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6-nano-2b-mlx/raw/main/NOTICE
- Modelo hermano GGUF: https://huggingface.co/zenlm/zen6-nano-2b
- Organizacion Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio de Zen LM: https://zenlm.io
- Zoo Network: https://zoo.network
- Autor (zeekay): https://zeekay.io
- Blog del autor: https://blog.zeekay.io
