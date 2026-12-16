# OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16

## Resumen

OpenInline Go FIM 7B · BF16 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B Base, desarrollado por OpenInline, especializado en completado de codigo Go mediante la tecnica fill-in-the-middle (FIM). El modelo recibe un prefijo y un sufijo de codigo alrededor de la posicion del cursor y genera la insercion intermedia, lo que lo hace adecuado para integracion en editores de codigo y asistentes de programacion en linea.

Se distribuye como checkpoint BF16 autonomo (con los pesos del adaptador ya fusionados en la base) y como adaptador LoRA, ademas de variantes MLX-8bit, MLX-4bit y GGUF. El checkpoint BF16 ocupa 15,23 GB de pesos y el repositorio completo 30,5 GB. La licencia es Apache 2.0, la misma que el modelo base.

El modelo esta disenado para editores que soportan prompts FIM de Qwen, en particular la extension OpenInline, y su relevancia radica en ofrecer un completado de codigo Go local y de bajo coste, con mejoras medibles frente al modelo base en inserciones exactas sobre un panel de validacion propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, Qwen2ForCausalLM) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), MLX-8bit, MLX-4bit, GGUF, LoRA (adaptador) |
| Idiomas soportados | no disponible (especializado en codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF y MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base, un transformer decoder-only de 7.615.616.512 parametros. Sobre esa base se entreno un adaptador LoRA de rango 16 (alpha 32) aplicado a las proyecciones de atencion de las capas 16 a 27. El adaptador se fusiono en la base en FP32 y se redondeo una sola vez a BF16 para producir este checkpoint autonomo.

El entrenamiento uso un esquema de 20.000 ejemplos y 320 actualizaciones; el checkpoint seleccionado (G07, paso 240) consumio 15.016 ejemplos (229.458 tokens supervisados, incluido EOS) procedentes de 3.406 proyectos. Los datos provienen de OpenInline-FIM (13.533 ejemplos) y de Go Fix SFT (1.483 ejemplos retenidos). El prompt utiliza las etiquetas FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`) para delimitar prefijo, sufijo e insercion.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle a partir de prefijo y sufijo.
- Completado de expresiones, identificadores y fragmentos de codigo en la posicion del cursor.
- Soporte de prompts FIM nativos de Qwen, compatibles con editores que implementan ese formato.
- Distribucion en multiples formatos (BF16, LoRA, MLX-8bit, MLX-4bit, GGUF) para distintos entornos de inferencia.
- Capacidad conversacional heredada de la base Qwen2.5-Coder (tag `conversational`).
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Autocompletado en editores de codigo: el modelo recibe el prefijo y el sufijo del fichero Go y sugiere la insercion en el cursor, integrandose en extensiones tipo OpenInline con prompts FIM de Qwen.
- Asistente de refactorizacion local: al proporcionar el contexto circundante, puede proponer fragmentos coherentes con el codigo existente, revisables por el desarrollador antes de aceptar.
- Generacion de tests y funciones auxiliares en Go: dado un prefijo con la firma y un sufijo con el cierre, completa el cuerpo de la funcion.
- Integracion en pipelines de revision de codigo: como sugeridor de parches en herramientas internas, siempre con revision humana dado que el modelo puede inventar APIs.
- Desarrollo offline en entornos sin acceso a la nube: las variantes GGUF y MLX permiten ejecucion local en portatiles y estaciones de trabajo.
- Prototipado de asistentes de programacion especializados: el adaptador LoRA y el checkpoint BF16 sirven como base para nuevos ajustes sobre dominios Go concretos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la validacion propia del autor sobre 1.536 huecos de validacion de 219 propietarios de repositorios, con generacion serial greedy y el procesador de completado OpenInline 0.7.0:

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 594 | 38,67% | 1529 |
| Q8 base + G06 | 665 | 43,29% | 1533 |
| Q8 base + G07 | 710 | 46,22% | 1534 |

G07 mejora en 2,93 puntos porcentuales sobre G06 v0.1.0-rc1 (intervalo bootstrap pareado por propietario al 95%: +1,59 a +4,27 puntos).

Comprobacion de formato con el procesador OpenInline 0.10.0 y limite de 128 tokens:

| Modelo | Natural /200 | Short /96 | No deseados /21 | Con evidencia /144 | Adivinanzas /72 |
|---|---:|---:|---:|---:|---:|
| Q8 base | 81 | 80 | 2 | 66 | 72 |
| Q8 base + G06 | 89 | 84 | 1 | 63 | 72 |
| Q8 base + G07 | 89 | 85 | 0 | 56 | 72 |
| BF16 | 90 | 85 | 0 | 58 | 72 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 20-24 GB de VRAM.
- VRAM estimada en cuantizaciones: MLX-8bit y GGUF Q8 en torno a 8-9 GB; MLX-4bit y GGUF Q4 en torno a 4-5 GB.
- GPU recomendadas: A100, H100 o L40S para BF16 en produccion; RTX 4090 (24 GB) para BF16 en single-GPU; RTX 3090/4080 o Apple Silicon con MLX para cuantizaciones.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion 4-8 bit.
- Opciones de despliegue: Transformers, text-generation-inference (TGI), llama.cpp (GGUF), MLX en Apple Silicon; el tag `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B BF16 | 7,6B | no disponible | FIM en Go | Apache 2.0 | Hugging Face (BF16, LoRA, MLX, GGUF) |
| Qwen2.5-Coder-7B Base | 7,6B | no disponible | Codigo general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B Instruct | 7,6B | no disponible | Codigo conversacional | Apache 2.0 | Hugging Face |

El modelo de OpenInline hereda tamano y licencia de la familia Qwen2.5-Coder-7B y se diferencia por el ajuste especifico para FIM en Go. No se dispone de datos comparativos con otros modelos FIM especializados en la informacion disponible.

## Limitaciones y advertencias

- El modelo puede inventar APIs, endpoints de red y cambios de semantica; revisar cada sugerencia antes de aceptar.
- Puede omitir espacios iniciales, repetir codigo cercano y reproducir texto fuente; verificar identificadores, URLs, espacios en blanco y flujo de control.
- En el panel de validacion, el adaptador adivino en todos los casos con informacion ausente; no debe usarse para ediciones desatendidas.
- Las mediciones del autor no establecen compilacion correcta, aceptacion del usuario ni latencia interactiva.
- No adjuntar el adaptador LoRA a este checkpoint autonomo: se aplicaria la actualizacion dos veces. El adaptador debe usarse con la base original.
- Los adaptadores de otras tallas o de modelos instruct son incompatibles.
- Sesgos conocidos y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Adaptador LoRA v0.2.0: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.2.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/tree/v0.2.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/tree/v0.2.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Herramientas de entrenamiento: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
