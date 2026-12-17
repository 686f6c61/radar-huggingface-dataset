# vanDaniel/humanscript-qwen35-9b-rust-lora

## Resumen

HumanScript → Rust LoRA (`Qwen/Qwen3.5-9B`) es un adaptador LoRA desarrollado por el usuario vanDaniel sobre el modelo base Qwen/Qwen3.5-9B. Su propósito específico es traducir código escrito en HumanScript (archivos `.hs`) a Rust compilable, una tarea de transpilación de lenguajes que requiere tanto comprensión semántica del código fuente como conocimiento preciso de la sintaxis y el sistema de tipos de Rust.

El adaptador se entrenó mediante una combinación de SFT con conciencia de cuantización Q4G64, GRPO/RLVR usando `rustc` como verificador de recompensa, y una ronda final de SFT con modo de razonamiento profundo ("Deep-Think"). El resultado es un adaptador de rango 32 con alpha 64 (1,0 GB en el repositorio) que se distribuye en formato PEFT safetensors, acompañado de un sidecar FP16 sin pérdida para el runtime `hs-qwen-metal` orientado a Apple Silicon con Metal.

Su relevancia radica en que ejemplifica el patrón RLVR (Reinforcement Learning with Verifiable Rewards) aplicado a compiladores: el modelo aprende a generar Rust que compila correctamente, no solo Rust sintácticamente plausible, lo que reduce drásticamente las alucinaciones en tareas de generación de código con verificación automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (el adaptador LoRA tiene r=32, alpha=64; el modelo base Qwen3.5-9B tiene ~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | Q4G64-aware (entrenamiento con conciencia de cuantizacion Q4) |
| Idiomas soportados | vi, en, ja, zh, es, ko, fr, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter); sidecar FP16 `.hslora` para `hs-qwen-metal` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros. El LoRA tiene rango 32 y alpha 64, lo que supone una capacidad de adaptación moderada orientada a una tarea muy específica (transpilación HumanScript → Rust) sin degradar las capacidades generales del modelo base.

El entrenamiento combina tres fases: SFT con conciencia de cuantización Q4G64 (para que el adaptador funcione bien cuando el modelo base se cuantiza a 4 bits), GRPO/RLVR usando `rustc` como verificador de recompensa (el modelo recibe señal de recompensa según si el Rust generado compila), y una ronda final de SFT con modo de razonamiento profundo ("Round 4 Deep-Think SFT"). El dataset de entrenamiento es `vanDaniel/humanscript-rust-dataset`. El repositorio incluye checkpoints intermedios de la ronda 3 (`q4aware-sft-r32`, `q4aware-grpo-r32-step40`) y un sidecar FP16 sin pérdida (`qwen35-9b-hs-rust-lora.hslora`) para el runtime `hs-qwen-metal` en Apple Silicon.

## Capacidades

- Transpilación de HumanScript (`.hs`) a Rust compilable.
- Generación de código Rust con verificación de compilación mediante `rustc` (RLVR).
- Modo de razonamiento profundo ("Deep-Think") en la ronda final de entrenamiento.
- Capacidades multilingües heredadas del modelo base (vi, en, ja, zh, es, ko, fr, de).
- Compatible con el runtime `hs-qwen-metal` para Apple Silicon con Metal.
- Entrenado con conciencia de cuantización Q4G64, lo que permite inferencia en 4 bits sin degradación severa.
- No se documentan capacidades de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- **Transpilación de código HumanScript a Rust en pipelines de desarrollo**: el adaptador convierte archivos `.hs` a Rust compilable, integrándose en un flujo de build donde `rustc` valida la salida. Es adecuado porque el entrenamiento con RLVR optimiza directamente la tasa de compilación.
- **Migración de proyectos legacy en HumanScript**: equipos que mantienen código en HumanScript pueden usar el adaptador para generar una base Rust inicial y luego refinar manualmente, reduciendo el coste de reescritura.
- **Generación asistida de código Rust en entornos Apple Silicon**: gracias al sidecar `.hslora` y al runtime `hs-qwen-metal`, puede ejecutarse localmente en Mac con Metal, sin depender de la nube.
- **Investigación en RLVR aplicado a compiladores**: el repositorio incluye checkpoints intermedios de las rondas SFT y GRPO, lo que permite estudiar la evolución del modelo y reproducir el pipeline de entrenamiento.
- **Evaluación de adaptadores LoRA con conciencia de cuantización**: el adaptador sirve como caso de estudio de cómo el entrenamiento Q4G64-aware mitiga la pérdida de calidad al cuantizar el modelo base a 4 bits.
- **Enseñanza de transpilación de lenguajes**: el modelo puede usarse como ejemplo didáctico de cómo un LLM aprende a mapear construcciones de un lenguaje a otro con verificación automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El modelo base Qwen3.5-9B en FP16 requiere aproximadamente 18 GB; en cuantización Q4 (entrenada con Q4G64-aware) se estima alrededor de 5-6 GB, aunque no se confirma en la información proporcionada.
- **GPU recomendadas**: no disponible. El autor orienta el despliegue a Apple Silicon con Metal mediante `hs-qwen-metal`, lo que sugiere ejecución en Mac con memoria unificada.
- **Consumer GPU**: no se confirma compatibilidad con GPUs consumer (RTX 4090, etc.) en la información disponible.
- **Opciones de despliegue**: `hs-qwen-metal` (Apple Silicon, Metal) con el sidecar `.hslora`; el adaptador PEFT estándar es compatible con frameworks que soporten PEFT (no se detallan otros como vLLM, llama.cpp, Ollama o TGI).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de transpilación HumanScript → Rust ni adaptadores LoRA equivalentes sobre Qwen3.5-9B.

## Limitaciones y advertencias

- **Dominio muy restringido**: el adaptador está especializado exclusivamente en transpilación HumanScript → Rust; su uso fuera de esa tarea no está validado.
- **Riesgo de alucinación en Rust**: aunque el RLVR con `rustc` reduce errores de compilación, no se garantiza que el Rust generado sea semánticamente equivalente al HumanScript original.
- **Dependencia del modelo base**: el adaptador requiere Qwen/Qwen3.5-9B; no funciona de forma autónoma.
- **Contexto e idiomas**: la longitud de contexto no se documenta; los idiomas listados (vi, en, ja, zh, es, ko, fr, de) reflejan el modelo base, no necesariamente el entrenamiento del adaptador.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen3.5-9B debe cumplir su propia licencia.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.
- **Runtime específico**: el sidecar `.hslora` está pensado para `hs-qwen-metal` en Apple Silicon; fuera de ese entorno, el despliegue no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/vanDaniel/humanscript-qwen35-9b-rust-lora
- Dataset: https://huggingface.co/datasets/vanDaniel/humanscript-rust-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime `hs-qwen-metal`: https://github.com/daolvd/HumanScript/tree/main/tools/hs-qwen-metal
