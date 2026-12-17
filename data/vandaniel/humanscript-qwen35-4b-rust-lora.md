# vanDaniel/humanscript-qwen35-4b-rust-lora

## Resumen

`vanDaniel/humanscript-qwen35-4b-rust-lora` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario vanDaniel. Su proposito es especializar al modelo en la traduccion de HumanScript (`.hs`) a Rust, una tarea de generacion de codigo entre lenguajes que requiere tanto comprension semantica como correccion sintactica verificable.

El adaptador se entrena en dos fases: un ajuste supervisado (SFT) consciente de cuantizacion Q4G64 sobre el dataset `vanDaniel/humanscript-rust-dataset`, seguido de GRPO con recompensa verificable (RLVR) ejecutando `rustc` para compilar la salida. Este enfoque de recompensa ejecutable es relevante porque alinea el modelo con codigo Rust que compila de verdad, no solo con texto plausible.

El repositorio incluye el adaptador PEFT en la raiz, sidecars de runtime FP16 sin perdida en `hslora/` para la herramienta `hs-qwen-metal` en Apple Silicon (Metal), y checkpoints de etapas previas de entrenamiento. La licencia es Apache 2.0 y el modelo base soporta ocho idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; rango r=32, alpha=64 |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; tamano del repo 1,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SFT consciente de Q4G64; sidecars FP16 sin perdida (`.hslora`) |
| Idiomas soportados | vi, en, ja, zh, es, ko, fr, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`); sidecars `.hslora` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B` mediante LoRA con rango r=32 y alpha=64. El entrenamiento combina dos etapas: primero un SFT consciente de cuantizacion Q4G64 sobre el dataset `vanDaniel/humanscript-rust-dataset`, y despues GRPO con recompensa verificable (RLVR) que invoca `rustc` para compilar la salida generada. La recompensa ejecutable penaliza codigo que no compila, lo que empuja al modelo hacia Rust sintacticamente valido.

El repositorio conserva checkpoints de etapas anteriores (`sft-r16-colab`, `sft-r32-full-2ep`, `grpo-r32-v1`, `q4aware-sft-r32`) y la version mas reciente `q4aware-grpo-r32-best` en la raiz. Ademas incluye sidecars de runtime FP16 sin perdida (`.hslora`) pensados para `hs-qwen-metal`, una herramienta de inferencia para Apple Silicon (Metal).

## Capacidades

- Traduccion de HumanScript (`.hs`) a Rust, con verificacion de compilacion mediante `rustc` durante el entrenamiento.
- Generacion de codigo en Rust a partir de una representacion intermedia de alto nivel.
- Capacidades heredadas del modelo base Qwen3.5-4B (razonamiento, generacion de texto, codigo) aunque el adaptador esta especializado en la tarea de traduccion.
- Soporte multilingue de ocho idiomas (vi, en, ja, zh, es, ko, fr, de) a nivel de modelo base.
- Integracion con runtime especifico para Apple Silicon via `hs-qwen-metal` y sidecars `.hslora`.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Migracion de proyectos HumanScript a Rust: el adaptador traduce ficheros `.hs` a Rust compilable, aprovechando que el entrenamiento RLVR verifica la compilacion con `rustc`.
- Integracion en pipelines de CI: al producir codigo que compila, la salida puede pasar directamente a `cargo build` sin revision manual extensa.
- Prototipado en Apple Silicon: con `hs-qwen-metal` y los sidecars `.hslora`, se puede ejecutar inferencia local en Mac con Metal sin reentrenar.
- Generacion asistida de bindings o modulos Rust a partir de especificaciones HumanScript en entornos de desarrollo.
- Educacion y documentacion: convertir ejemplos HumanScript a Rust para mostrar equivalencias entre lenguajes.
- Evaluacion de tecnicas RLVR: el repositorio sirve como referencia reproducible de GRPO con recompensa ejecutable aplicada a traduccion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el modelo base es de 4B y el adaptador LoRA ocupa 1,4 GB en el repositorio.
- GPU recomendadas: no disponible; el autor apunta a Apple Silicon (Metal) mediante `hs-qwen-metal`.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: `hs-qwen-metal` (Apple Silicon/Metal) con sidecars `.hslora`; PEFT estandar con `adapter_model.safetensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA de traduccion HumanScript a Rust sobre Qwen3.5-4B) en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta orientado a HumanScript a Rust; su rendimiento fuera de esa tarea no esta documentado.
- Riesgo de alucinacion en codigo: aunque el RLVR con `rustc` reduce errores de compilacion, no garantiza correccion semantica ni ausencia de bugs logicos.
- Longitud de contexto no disponible: no se puede confirmar la ventana efectiva del modelo base en esta ficha.
- Dependencia del runtime: la ruta recomendada (`hs-qwen-metal`) esta orientada a Apple Silicon; el despliegue en GPU NVIDIA no esta documentado.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen3.5-4B tiene sus propios terminos que deben verificarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/vanDaniel/humanscript-qwen35-4b-rust-lora
- Dataset: https://huggingface.co/datasets/vanDaniel/humanscript-rust-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio HumanScript / hs-qwen-metal: https://github.com/daolvd/HumanScript/tree/main/tools/hs-qwen-metal
