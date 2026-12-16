# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16 es un ajuste fino (finetune) del modelo Qwen2.5-Coder-1.5B de Qwen, especializado en autocompletado de código Go mediante relleno en medio (fill-in-the-middle, FIM). Lo desarrolla OpenInline, un proyecto orientado a editores de código que integran sugerencias de código en línea. El modelo recibe un prefijo y un sufijo de código Go alrededor de la posición del cursor y genera la inserción que falta.

El checkpoint publicado es un merge en BF16 del adaptador LoRA Go (rango 16, alpha 32) sobre la arquitectura Qwen2.5-Coder-1.5B Base, con 1.543.714.304 parámetros y aproximadamente 3,09 GB de pesos. La relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para asistentes de código locales en editores tipo OpenInline, con versiones paralelas en LoRA, MLX (8 y 4 bits) y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (Qwen2ForCausalLM) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); variantes MLX 8-bit, MLX 4-bit y GGUF en repositorios separados |
| Idiomas soportados | No disponible (el ajuste se centra en codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base, un transformer decoder-only de la familia Qwen2 con 1.543.714.304 parámetros. Sobre esa base se entrenó un adaptador LoRA de rango 16 (alpha 32) aplicado únicamente a las proyecciones de atención de las capas 16 a 27. El adaptador se fusionó en FP32 con la base y se redondeó una sola vez a BF16.

El entrenamiento usó 20.000 ejemplos y 320 actualizaciones; el checkpoint seleccionado (G07, step 320) consumió 20.000 ejemplos (305.884 tokens supervisados, incluido EOS) procedentes de 3.674 proyectos. La composición fue de 18.063 ejemplos de OpenInline-FIM y 1.937 ejemplos retenidos de Go Fix SFT. El modelo emplea el formato de prompt fill-in-the-middle de Qwen con las etiquetas fim_prefix, fim_suffix y fim_middle. La validación se realizó sobre 1.536 huecos de 219 propietarios de repositorio, con generación greedy y el procesador de completado OpenInline 0.7.0.

## Capacidades

- Autocompletado de código Go en la posición del cursor mediante prefijo y sufijo (fill-in-the-middle).
- Generación de texto y código en modo conversacional (pipeline text-generation).
- Sugerencias de expresiones, identificadores cortos y fragmentos de código Go.
- Compatibilidad con editores que soportan prompts FIM de Qwen (OpenInline y otros).
- Integración con Transformers y text-generation-inference (endpoints_compatible).
- Capacidad multilingüe: no disponible; el ajuste está orientado a Go.
- Tool calling, agentes y modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Autocompletado en editores de código: el modelo recibe el prefijo y el sufijo del archivo Go alrededor del cursor y genera la inserción faltante, integrándose en editores que soportan prompts FIM de Qwen como OpenInline.
- Asistencia en línea para desarrolladores Go: al ejecutarse en local con 1,5B parámetros en BF16, permite sugerencias de baja latencia sin enviar código a servicios externos.
- Corrección de fragmentos Go: el ajuste incorpora 1.937 ejemplos de Go Fix SFT, por lo que puede proponer arreglos en huecos identificados por el editor.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar unos 3 GB en BF16, cabe en GPUs de gama media y permite inferencia local en el flujo de edición.
- Generación de bases para conversiones: el checkpoint BF16 sirve como fuente para derivar versiones cuantizadas (GGUF, MLX 4/8 bits) orientadas a portátiles y Apple Silicon.
- Evaluación de pipelines FIM: con el procesador de completado OpenInline y prompts estandarizados, se puede medir la tasa de inserciones exactas en paneles de validación propios.
- Integración en CI/CD de revisión de código: aunque no se recomienda para ediciones desatendidas, puede usarse como generador de sugerencias que un revisor humano valida antes de aplicar.

## Benchmarks y rendimiento

Los datos publicados comparan el adaptador G07 con el adaptador anterior G06 sobre la misma base MLX 8-bit, con generación greedy y 1.536 huecos de validación de 219 propietarios:

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 454 | 29,56% | 1526 |
| Q8 base + G06 | 538 | 35,03% | 1529 |
| Q8 base + G07 | 574 | 37,37% | 1530 |

G07 mejora 2,34 puntos porcentuales sobre G06 (intervalo bootstrap pareado al 95%: +0,97 a +3,73 puntos).

Comprobación de formato con el procesador OpenInline 0.10.0 y límite de 128 tokens:

| Modelo | Natural /200 | Short /96 | No deseados /21 (menor mejor) | Con evidencia /144 | Adivinanzas /72 (menor mejor) |
|---|---:|---:|---:|---:|---:|
| Q8 base | 69 | 70 | 3 | 28 | 72 |
| Q8 base + G06 | 77 | 68 | 3 | 20 | 72 |
| Q8 base + G07 | 78 | 72 | 3 | 18 | 72 |
| BF16 | 78 | 71 | 3 | 19 | 72 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache; alrededor de 4 GB en inferencia.
- VRAM estimada en cuantizaciones: las variantes MLX 8-bit y 4-bit y GGUF reducen el consumo por debajo de 2 GB y 1 GB respectivamente, según el formato.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para un modelo de 1,5B.
- Cabe en GPU consumer: sí, en GPUs de gama media y alta con 4 GB o más; en Apple Silicon mediante las variantes MLX.
- Opciones de despliegue: Transformers, text-generation-inference (endpoints_compatible), llama.cpp/Ollama mediante la variante GGUF, MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16 | 1,54B | No disponible | FIM en Go (finetune) | Apache 2.0 | Hugging Face (BF16, LoRA, MLX, GGUF) |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1,54B | No disponible en la información | Codigo general multilingue | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA (v0.1.0, G06) | 1,54B + LoRA | No disponible | FIM en Go (version anterior) | Apache 2.0 | Hugging Face |

El modelo se distingue de la base Qwen2.5-Coder-1.5B por el ajuste específico a Go y al formato FIM, con una mejora medida de 2,34 puntos porcentuales en tasa de inserciones exactas frente a la versión anterior del adaptador.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte de que el modelo puede inventar APIs y endpoints de red, cambiar la semántica del código, omitir espacios iniciales, repetir código cercano y reproducir texto fuente.
- Adivinanzas ante información ausente: en el panel de validación, el adaptador adivinó en los 72 casos de información faltante; no debe usarse para ediciones desatendidas.
- Validación humana obligatoria: el autor recomienda revisar cada sugerencia, comprobando identificadores, URLs, espacios en blanco y flujo de control antes de aceptarla.
- Incompatibilidad de adaptadores: el adaptador LoRA debe aplicarse a la arquitectura Base original; adjuntarlo a un checkpoint standalone como este aplicaría la actualización dos veces. Los adaptadores de otro tamaño son incompatibles.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: el ajuste se centra en Go; el comportamiento en otros lenguajes o idiomas naturales no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Las métricas publicadas no establecen compilación correcta, aceptación del usuario ni latencia interactiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.2.0
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/tree/v0.2.0
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.2.0
- Version anterior del adaptador (v0.1.0): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Repositorio de OpenInline: https://github.com/OpenInline/OpenInline
- Herramientas de entrenamiento: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
