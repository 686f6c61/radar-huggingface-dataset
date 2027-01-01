# zeekay/zen6-nano-mlx

## Resumen

Zen 6 Nano 0.8B — MLX 8-bit es una version cuantizada en formato Apple MLX de un modelo de lenguaje multimodal denso y ultraligero de la familia Zen 6, desarrollada por Hanzo AI, Inc. y la Zoo Labs Foundation. El repositorio `zeekay/zen6-nano-mlx` es un fork de investigacion personal de Zach Kelling (zeekay), derivado del checkpoint canonico `zenlm/zen6-nano-mlx`, pensado para ejecucion on-device en Apple Silicon.

El modelo combina texto y vision en 0,8B parametros densos con una arquitectura hibrida Gated DeltaNet Transformer de 24 capas y 1.024 de dimension oculta, y una ventana de contexto de hasta 262.144 tokens. Se distribuye en un unico archivo safetensors de 1,28 GB con cuantizacion MLX affine de 8 bits (`group_size=64`), lo que lo hace apto para inferencia local en memoria unificada de equipos Mac.

Su relevancia radica en el equilibro entre capacidad de contexto muy larga, modalidad vision y huella de memoria inferior a 1,3 GB, bajo licencia Apache 2.0, lo que simplifica su integracion en pipelines de inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Nano 0.8B Multimodal Hybrid Gated DeltaNet Transformer |
| Parametros totales | 0,8B densos (multimodal texto + vision) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 262.144 tokens |
| Tipos de cuantizacion | Apple MLX affine 8-bit (group_size=64); checkpoint original en BF16 16-bit |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo de 1,28 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida Gated DeltaNet Transformer, una variante de atencion lineal combinada con bloques Transformer clasicos, con 24 capas y dimension oculta de 1.024. Esta combinacion esta orientada a sostener ventanas de contexto de hasta 262.144 tokens manteniendo un coste de atencion subcuadratico, lo que explica que un modelo de solo 0,8B parametros pueda manejar contextos que en transformers densos convencionales exigirian memorias mucho mayores. El modelo es multimodal, con soporte declarado para texto y vision.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO u otros metodos de alineacion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa. La version distribuida en este repositorio es una cuantizacion affine de 8 bits (`group_size=64`) del checkpoint canonico en BF16 de `zenlm/zen6-nano-mlx`, con un tamano final de 1,28 GB.

## Capacidades

- Generacion de texto conversacional en ingles, chino y modo multilingue.
- Procesamiento multimodal con entrada de vision ademas de texto.
- Ventana de contexto de hasta 262.144 tokens, adecuada para documentos extensos y conversaciones de largo alcance.
- Inferencia on-device en Apple Silicon mediante la libreria MLX y herramientas compatibles como `mlx-lm` y `hanzo-engine`.
- Pesos cuantizados a 8 bits con group_size=64, optimizados para memoria unificada en equipos Mac.
- Distribucion verificable con archivo `SHA256SUMS` para comprobacion de integridad de la descarga.
- No se documenta soporte de tool calling, function calling, uso de agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- **Asistente local en Mac para resumen de documentos largos**: gracias a la ventana de 262.144 tokens, el modelo puede ingerir articulos, informes o transcripciones extensas y producir resumenes sin troceado previo, manteniendo toda la inferencia en memoria unificada del equipo.
- **Procesamiento de imagenes con descripcion textual en el borde**: la capacidad multimodal permite ejecutar tareas de captioning, extraccion de texto o respuesta a preguntas sobre imagenes en un portatil Apple Silicon sin depender de la nube.
- **Chatbot multilingue embebido en aplicaciones de escritorio**: la combinacion de 0,8B parametros y licencia Apache 2.0 facilita integrar un asistente conversacional en ingles y chino dentro de apps macOS con distribucion comercial.
- **Clasificacion y extraccion de informacion sobre lotes de documentos**: con 1,28 GB de pesos y contexto largo, el modelo puede recorrer colecciones de PDFs o correos y extraer campos estructurados en una sola pasada de inferencia.
- **Prototipado de pipelines de vision-lenguaje en investigacion**: el fork de zeekay permite experimentar con el checkpoint canonico en MLX 8-bit sin necesidad de GPU dedicada, acelerando iteraciones sobre prompts y evaluacion cualitativa.
- **Generacion de texto en entornos sin conectividad**: para aplicaciones de campo o escenarios con requisitos de privacidad, el modelo puede operar completamente offline, con verificacion de integridad de pesos mediante el archivo `SHA256SUMS`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: el checkpoint 8-bit ocupa 1,28 GB en disco; con overhead de runtime MLX se recomienda al menos 3-4 GB de memoria unificada disponible para la carga completa y generacion con contexto moderado. El contexto maximo de 262.144 tokens incrementa sustancialmente el requisito de memoria (no disponible el valor exacto).
- **GPU recomendadas**: Apple Silicon (familias M1, M2, M3, M4 y variantes Pro/Max/Ultra), que son el objetivo principal al usar MLX. No se documenta ejecucion directa en GPU NVIDIA con estos pesos.
- **Cabe en consumer GPU**: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada para uso con contexto corto.
- **Opciones de despliegue**: `mlx-lm` (generacion via linea de comandos y API Python), `hanzo-engine serve` (servidor local), y descarga mediante `hf download` con verificacion `shasum -a 256 -c SHA256SUMS`.
- **Latencia y throughput estimados**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / libreria |
|---|---|---|---|---|---|
| zeekay/zen6-nano-mlx (este) | 0,8B densos | 262.144 tokens | Si (texto + vision) | Apache 2.0 | MLX safetensors 8-bit |
| zenlm/zen6-nano-mlx (canonico) | 0,8B densos | 262.144 tokens | Si (texto + vision) | Apache 2.0 | MLX safetensors (BF16 16-bit segun la model card) |
| Otros modelos de 0,8B-1B con MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de benchmarks comparativos frente a modelos como Qwen, Llama o Gemma de tamano similar, por lo que la comparativa se limita a la relacion con el checkpoint canonico del que deriva este fork.

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados en la informacion disponible; al estar entrenado principalmente en ingles y chino, cabe esperar sesgos derivados de esos corpora.
- **Riesgo de alucinacion**: no se documenta ninguna evaluacion de fidelidad ni tasas de alucinacion; en un modelo de 0,8B parametros el riesgo es estructuralmente mayor que en modelos de mayor tamano.
- **Idiomas**: soporte declarado para en, zh y multilingue; no se garantiza calidad en castellano ni en otras lenguas distintas del ingles y el chino.
- **Licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero exige conservar avisos de copyright y el archivo NOTICE con atribuciones de terceros.
- **Formato**: al estar cuantizado en MLX y orientado a Apple Silicon, no es directamente utilizable con vLLM, llama.cpp, Ollama o TGI en su estado actual; requeriria conversion.
- **Version no canonica**: este repositorio es un fork personal (zeekay-edition) del modelo base; conviene contrastar con `zenlm/zen6-nano-mlx` antes de usarlo en produccion.
- **Contexto maximo**: los 262.144 tokens declarados no se acompanan de evaluacion publica de degradacion de calidad en contextos tan largos.
- **Cuantizacion 8-bit**: la cuantizacion affine con group_size=64 introduce perdida de precision respecto al checkpoint BF16 original, no cuantificada en la model card.
- **Metadatos de uso**: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de este fork: https://huggingface.co/zeekay/zen6-nano-mlx
- Modelo base canonico: https://huggingface.co/zenlm/zen6-nano-mlx
- Licencia Apache 2.0 del modelo base: https://huggingface.co/zenlm/zen6-nano-mlx/raw/main/LICENSE
- Avisos y atribuciones de terceros: https://huggingface.co/zenlm/zen6-nano-mlx/raw/main/NOTICE
- Sitio web de Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Sitio personal del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Perfil de Zach Kelling: https://www.linkedin.com/in/zeekay/
- Perfil de Antje Worring: https://www.linkedin.com/in/antje-worring/
