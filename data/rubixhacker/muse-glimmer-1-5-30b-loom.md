# rubixhacker/muse-glimmer-1.5-30b-loom

## Resumen

Muse-Glimmer-1.5-30B-Loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario `rubixhacker` para el checkpoint GGUF `meta-models/Muse-Glimmer-1.5-30B-GGUF`, en su variante `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`. No es un modelo entrenado desde cero, sino una redistribución optimizada del checkpoint base con presets específicos para las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB), pensada para el runtime `loom-serve` de `hrx-loom` 0.3.0.

El modelo base tiene 30.000 millones de parámetros y una ventana de contexto nativa de 1.048.576 tokens. El paquete aplica decodificación especulativa con un drafter DFlash y ajusta el tamaño del pool de memoria según la GPU: hasta 262.144 tokens por petición en Strix Halo y 32.768 tokens en la R9700. La relevancia de esta ficha radica en que documenta el rendimiento medido frente a llama.cpp ROCm en hardware AMD consumer y de estación de trabajo, un nicho con pocas alternativas de inferencia bien optimizadas.

El repositorio está etiquetado con licencia MIT, pero no incluye pesos propios (tamaño del repo: 0,0 GB); el modelo base referenciado no está verificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 tokens por petición en Strix Halo; 32.768 tokens por petición en R9700 |
| Tipos de cuantizacion | INT4 Q4_K (GGUF); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (tipo de transformer, uso de MoE, atención lineal u otras innovaciones). El paquete Loom no modifica el checkpoint GGUF, según la model card; se limita a empaquetarlo con programas `.loom` y presets de ejecución para `loom-serve`.

La innovación destacable de este paquete es la decodificación especulativa mediante un drafter DFlash con profundidad 3 en configuraciones de un solo stream. En las mediciones publicadas, el 73 % de los tokens propuestos por el drafter fueron aceptados por el modelo. También se documenta el uso de espera activa para completions de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de asignación fija (`--pool_backing=fixed`). No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: prefill medido hasta 32.000 tokens con 591,1 tok/s en Strix Halo.
- Decodificación especulativa con drafter DFlash, con una tasa de aceptación del 73 %.
- Servicio concurrente: 4 streams en paralelo con 56,3 tok/s agregados en Strix Halo.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD: el paquete está diseñado para ejecutarse en Ryzen AI Max+ 395 y Radeon AI PRO R9700 con `loom-serve`, ofreciendo una alternativa optimizada a llama.cpp ROCm con un 42-60 % más de rendimiento en prefill según las mediciones del autor.
- Procesamiento de documentos extensos: con hasta 262.144 tokens por petición en Strix Halo, permite analizar informes, contratos o bases de código completas en una sola ventana sin trocear el contexto.
- Asistentes de chat multiusuario: el soporte de 4 streams concurrentes con 56,3 tok/s agregados lo hace adecuado para equipos pequeños que comparten una única GPU.
- Integración en aplicaciones mediante API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar el modelo a clientes y frameworks existentes sin adaptadores personalizados.
- Prototipado de agentes con contexto largo: la ventana nativa de 1.048.576 tokens (limitada por preset a 262.144 en Strix Halo) facilita mantener historiales de conversación y estado de herramientas extensos.
- Evaluación de decodificación especulativa: el paquete incluye el drafter DFlash y los parámetros para reproducir los benchmarks frente a llama.cpp, útil para investigadores que comparan motores de inferencia en hardware AMD.
- Despliegue en entornos con GPU de 32 GB: la variante `chat-r9700` ajusta el pool de memoria para Radeon AI PRO R9700, permitiendo servir el modelo Q4_K en una tarjeta de gama profesional.

## Benchmarks y rendimiento

Mediciones del autor en Framework Desktop con AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), comparando Loom 0.3.0 frente a llama.cpp ROCm b1408 con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 32,6 | +9 % |
| Decode tok/s, contexto de 2k | 31,7 | +2 % |
| Decode tok/s, contexto de 32k | 25,6 | +4 % |
| Prefill tok/s, documento de 1k | 624,9 | +42 % |
| Prefill tok/s, documento de 2k | 652,3 | +58 % |
| Prefill tok/s, documento de 8k | 637,3 | +55 % |
| Prefill tok/s, documento de 16k | 623,5 | +58 % |
| Prefill tok/s, documento de 32k | 591,1 | +60 % |
| 4 streams, decode agregado tok/s | 56,3 | +20 % |
| Tokens del drafter aceptados | 73 % | n/a |

Notas metodológicas: la comparación usa decodificación especulativa en Loom (DFlash, profundidad 3) y sin drafting en llama.cpp ROCm, por lo que las cifras no son estrictamente equivalentes en configuración. Los valores son medianas de una sesión (tres para 4 streams). Un margen dentro de ±3 % se considera empate. Algunas cifras de decode superan el techo modelado de roofline (228 GB/s efectivos, 44 TFLOP/s sostenidos a 85 W), lo que el autor atribuye a que el techo es una estimación.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es INT4 Q4_K de 30B, y la Radeon AI PRO R9700 tiene 32 GB, lo que sugiere que el modelo cabe en ese espacio junto con el pool de contexto.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no hay datos sobre compatibilidad con RTX 4090, A100, H100 u otras; el paquete está orientado exclusivamente a AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull rubixhacker/muse-glimmer-1.5-30b-loom`). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI con este paquete.
- Latencia y throughput: 32,6 tok/s en decode con prompt corto y 624,9-652,3 tok/s en prefill en Strix Halo; 56,3 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Loom | 30B | 1.048.576 nativo; 262.144 (Strix Halo) / 32.768 (R9700) por petición | 32,6 tok/s decode, 624,9-652,3 tok/s prefill (Strix Halo) | MIT | Paquete Loom en Hugging Face |
| Muse-Glimmer-1.5-30B-GGUF (base) | 30B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| llama.cpp ROCm b1408 con el mismo GGUF | 30B | no disponible | Inferior en prefill (+42-60 % para Loom) y decode (+2-9 % para Loom) | no disponible | Runtime open source |

No se dispone de datos de otros modelos comparables de 30B con contexto de 1M tokens en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos (0,0 GB): es un paquete de configuración que depende del checkpoint base `meta-models/Muse-Glimmer-1.5-30B-GGUF`, cuya disponibilidad y licencia no están verificadas.
- La licencia MIT del paquete no necesariamente cubre el modelo base; conviene verificar los términos del checkpoint original antes de uso comercial.
- El paquete está restringido a GPU AMD específicas (Strix Halo y R9700); no hay soporte documentado para NVIDIA ni para otras arquitecturas AMD.
- La ventana efectiva por petición es mucho menor que la nativa: 262.144 tokens en Strix Halo y 32.768 en R9700, limitada por el tamaño del pool de memoria.
- Las comparativas frente a llama.cpp no usan la misma configuración de decodificación especulativa en ambos motores, lo que sesga la comparación a favor de Loom.
- Las cifras de decode en prompt corto y contexto de 2k superan el techo de roofline estimado, lo que indica que el modelo de rendimiento del autor es aproximado.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni calidad del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 20 de diciembre de 2026; es un paquete reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rubixhacker/muse-glimmer-1.5-30b-loom
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
