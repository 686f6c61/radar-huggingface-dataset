# OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16

## Resumen

OpenInline Go FIM 7B BF16 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-7B de Alibaba, especializado en autocompletado de codigo Go mediante la tarea de fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto que publica modelos y una extension de VS Code para completado inline de codigo con inferencia local. El modelo recibe el texto a ambos lados del cursor y predice la insercion corta que falta, lo que lo hace adecuado como motor de autocompletado en editores.

La version v0.3.0 se distribuye como checkpoint BF16 fusionado (con los pesos del adaptador LoRA ya integrados en el modelo base), con 7.615.616.512 parametros y un tamano de repositorio de 45,7 GB. Se apoya en la arquitectura Qwen2 (transformer decoder-only) del modelo base y hereda su ventana de contexto, aunque la model card no explicita la longitud exacta. El interes actual reside en que ofrece una alternativa local y sin suscripcion para asistencia de codigo Go, con variantes cuantizadas (GGUF, MLX 8-bit y 4-bit) y una evaluacion propia orientada a latencia de editor (OQS-250).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun el modelo base Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este checkpoint); variantes GGUF, MLX 8-bit y MLX 4-bit publicadas por el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards: 4,88 GB, 4,93 GB, 4,33 GB y 1,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B y se ajusta mediante LoRA para la tarea de fill-in-the-middle en Go. El checkpoint publicado es la fusion del adaptador con el modelo base en precision BF16, de modo que puede usarse directamente con Transformers o como origen para otras conversiones. El prompt FIM sigue el formato con tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`, donde el prefijo y el sufijo son el codigo antes y despues del cursor y el modelo genera el fragmento intermedio.

Los datos de entrenamiento declarados son los conjuntos OpenInline/OpenInline-FIM y sumpterc/go-fix-sft. La model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion del autor se centra en decisiones de editor (inserciones exactas, sugerencias no deseadas y latencia), no en benchmarks generales de codigo.

## Capacidades

- Generacion de texto orientada a codigo Go en modo fill-in-the-middle: predice una insercion corta a partir del contexto anterior y posterior al cursor.
- Autocompletado inline para editores: disenado para integrarse en VS Code mediante la extension OpenInline y un servidor local compatible con `/v1/completions`.
- Finalizacion de expresiones, identificadores y fragmentos de funciones Go (segun los ejemplos de la model card: completar `return a +` con ` b`).
- Modo conversacional declarado en los tags del Hub, aunque el uso principal documentado es FIM con formato de chat desactivado.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el ajuste esta especializado en Go.

## Casos de uso

- Autocompletado en VS Code con inferencia local: el modelo se sirve en un endpoint local compatible con `/v1/completions` y la extension OpenInline envia prompts FIM sin formateo de chat; las peticiones no salen de la maquina.
- Asistencia de codigo en entornos con requisitos de privacidad: al ejecutarse en local, permite completar codigo Go sin enviar fuentes a servicios en la nube.
- Relleno de huecos en refactorizaciones: dado un prefijo y un sufijo de codigo, el modelo propone la expresion o sentencia intermedia, util para completar llamadas, condiciones o retornos.
- Generacion de identificadores y operandos en funciones Go: la evaluacion del autor mide aciertos en identificadores (88/96 en v0.3.0), lo que lo hace util para completar nombres y expresiones en codigo existente.
- Integracion en pipelines de edicion asistida: al ser un checkpoint BF16 estandar de Transformers, puede cargarse con `Qwen2ForCausalLM` y servir como base para conversiones a GGUF o MLX.
- Evaluacion y desarrollo de modelos FIM: el checkpoint fusionado sirve como origen para generar nuevas cuantizaciones o adaptadores, segun indica la propia model card.
- Prototipado de servidores de completado de baja latencia: la metrica OQS-250 del autor (decisiones correctas en menos de 250 ms) orienta su uso en escenarios donde la latencia de editor es critica.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Publica en su lugar evaluaciones propias sobre prompts de desarrollo en Go.

Checks del build BF16 (v0.3.0) frente a v0.2.0, sobre 600 prompts de desarrollo en MLX con decodificacion greedy y limite de 128 tokens:

| Check | v0.2.0 | v0.3.0 | Cambio |
|---|---:|---:|---:|
| Natural gaps | 90 / 200 | 94 / 200 | +4 |
| Identifiers | 85 / 96 | 88 / 96 | +3 |
| Edits | 30 / 42 | 27 / 42 | −3 |
| Supported facts | 58 / 144 | 53 / 144 | −5 |
| Unwanted offers (menor es mejor) | 0 / 21 | 1 / 21 | +1 |

Comparativa de desarrollo en MLX 8-bit (2.096 casos Go puntuados), con OpenInline Quality Score v0.1 (0-100, mayor es mejor) y OQS-250 (decision correcta completada en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 55,6 | 33,9 |
| Go v0.2.0 | 57,7 | 37,6 |
| Go v0.3.0 | 57,8 | 36,9 |

El autor senala que no hay un ganador claro entre v0.2.0 y v0.3.0: la v0.3.0 mejora en huecos naturales e identificadores, pero empeora en ediciones y hechos soportados. El checkpoint BF16 fusionado supero las ocho comprobaciones basicas de completado Go en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos (la model card indica 15,23 GB), mas memoria para el contexto y el runtime; en la practica requiere del orden de 16-18 GB.
- GPU recomendadas: A100, H100 o GPUs de consumo con 24 GB o mas (RTX 3090, RTX 4090) para BF16. El checkpoint paso las comprobaciones basicas en CPU, aunque con latencia no documentada.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con 24 GB en BF16; para GPUs con menos memoria existen variantes GGUF, MLX 8-bit y MLX 4-bit publicadas por el autor.
- Opciones de despliegue: Transformers (ejemplo oficial con `Qwen2ForCausalLM`), servidores locales compatibles con `/v1/completions` con formato de chat desactivado, text-generation-inference (tag en el Hub) y variantes GGUF/MLX para llama.cpp y oMLX.
- Latencia y throughput: no se publican cifras de tokens por segundo. La metrica OQS-250 del autor mide decisiones correctas en menos de 250 ms en MLX 8-bit, lo que da una referencia de latencia objetivo para editor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B BF16 | 7,6B | no disponible | OQS 57,8 / OQS-250 36,9 (MLX 8-bit) | Apache 2.0 | Hugging Face (BF16, LoRA, GGUF, MLX 8/4-bit) |
| Qwen2.5-Coder-7B (base) | 7,6B | no disponible | OQS 55,6 / OQS-250 33,9 (MLX 8-bit) | Apache 2.0 | Hugging Face |
| OpenInline Go FIM v0.2.0 | 7,6B | no disponible | OQS 57,7 / OQS-250 37,6 (MLX 8-bit) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor; no hay datos de otros modelos de autocompletado FIM en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion en codigo: el adaptador v0.3.0 acerto en 72 de 72 prompts con informacion faltante, es decir, invento sugerencias cuando faltaban datos; hay que verificar identificadores, operandos y condiciones contra el codigo circundante.
- Una sugerencia puede cambiar el comportamiento del programa aunque sea sintacticamente valida.
- Regresiones respecto a v0.2.0: menos aciertos en ediciones (−3) y hechos soportados (−5), y una sugerencia no deseada sobre codigo completo.
- Problemas de tokenizacion: la variante MLX probada elimino un espacio inicial en una expresion `return`; conviene revisar los limites de tokens antes de insertar texto.
- El modelo esta especializado en Go y FIM; su utilidad fuera de ese caso de uso no esta documentada.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion y las condiciones de la licencia.
- El uso documentado requiere desactivar el formateo de chat y enviar prompts FIM sin procesar; un formateo incorrecto degrada el resultado.
- Evaluacion limitada: los benchmarks propios cubren solo 600 prompts de desarrollo (y 2.096 casos en la comparativa), sin resultados en benchmarks publicos estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.3.0
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/tree/v0.3.0
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/tree/v0.3.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/tree/v0.3.0
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Contrato de API de servidor compatible: https://docs.openinline.dev/providers/compatible/#api-contract
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft
