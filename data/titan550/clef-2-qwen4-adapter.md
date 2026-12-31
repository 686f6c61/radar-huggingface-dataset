# titan550/clef-2-qwen4-adapter

## Resumen

Clef-2 Qwen4 Adapter es un adaptador LoRA en formato MLX acompañado de una cabeza de decisión conjunta ("joint decision head") extraído del paquete Clef-2 (mlx-community/clef-2-8bit, licencia Apache 2.0) y publicado por el usuario titan550. Su propósito es permitir que un modelo base Qwen4-35B-A3B en repack MLX de 8 bits responda decisiones tipadas (`noul`, `choice`, `score`) sin necesidad de cargar el paquete Clef-2 completo ni un servidor externo.

El adaptador se obtiene descomponiendo la delta entre el modelo Clef-2 fusionado y el modelo base Qwen4-35B-A3B mediante dos etapas de SVD aleatorizado por tensor: la primera cubre atención (`q/k/v/o`), experto compartido (`gate/up/down`) y proyecciones de `linear_attn` del módulo GDN; la segunda cubre los expertos enrutados (`gate_up_proj`, `down_proj`). Los factores A/B resultantes se almacenan en bf16.

Es relevante porque ofrece una vía ligera (adaptador de 6,8 GB en el repo) para añadir salidas estructuradas y toma de decisiones tipada sobre un modelo MoE de 35B con 3B activos, pensado para entornos de inferencia en Apple Silicon mediante MLX. No obstante, la extracción de los expertos enrutados es aproximada y el adaptador está acoplado específicamente al repack de 8 bits, no validado sobre el checkpoint BF16 canónico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MoE Qwen4-35B-A3B (MLX, con modulo GDN `linear_attn`); incluye joint decision head |
| Parametros totales | No disponible de forma explícita; modelo base Qwen4-35B-A3B (35B totales) |
| Parametros activos | 3B (heredado del base A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en MLX affine 8-bit; adaptador en bf16; version 8-bit del adaptador en subcarpeta `8bit` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), formato MLX; PEFT-style names pero formato propio `clef-lora`, no cargable con PEFT estándar |

## Arquitectura y entrenamiento

El adaptador actúa sobre la arquitectura del modelo base Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos, que incorpora proyecciones `linear_attn` correspondientes a un módulo GDN (gated delta network). El adaptador no entrena desde cero: se extrae mediante cálculo de la delta `clef - base` en float32 (previa desquantización de ambos packs de 8 bits) y descomposición SVD aleatorizado por tensor, reteniendo los r singulares principales y almacenando los factores A/B en bf16. Se generan dos reportes: `extraction_report.json` (etapa 1) y `extraction_report_routed.json` (etapa 2).

La etapa 1 cubre atención, experto compartido y proyecciones `linear_attn`, con 90 tensores de rango 256 y 60 de rango 32. La etapa 2 cubre los expertos enrutados con rango 32 configurable. Al cargar, `load` pliega la delta en los pesos del base: sobre base cuantizado desquantiza, suma y recuantiza sobre la rejilla de cuantización del base; sobre base bf16 suma directamente. La cabeza conjunta ejecuta el mismo forward que `clef_mlx.py` del paquete Clef-2. No se especifican datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) porque no se ha entrenado un modelo nuevo, sino extraído un delta aproximado.

## Capacidades

- Salidas estructuradas y decisiones tipadas: `choice`, `score` y `noul` mediante la joint decision head.
- Respuesta a múltiples preguntas por registro (hasta 64 preguntas y 255 opciones por validación del API `systemone`).
- `predict(record)` devuelve probabilidades por opción en bruto (`{question_id: {option_id: probability}}`).
- `systemone(request)` devuelve el cuerpo de respuesta del contrato System One (requiere `model` y `state`).
- Soporte de estados de texto en CLI; estados de imagen y vídeo mediante API Python (el CLI solo maneja texto).
- Compatibilidad con el modelo base MLX de 8 bits; funciona sin cargar el paquete Clef-2 ni servidor.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Triage de incidencias de pedidos: clasificar un estado textual ("The order arrived with a broken handle") y decidir una acción tipada (`choice` entre refund/no refund) con probabilidad asociada, útil en pipelines de soporte automatizado.
- Selección de herramientas en agentes (tool selection): la smoke check de paridad usa un fila BFCL `BFCL-tool-selection:live_simple...`, lo que indica uso en tareas de decisión sobre función o herramienta a invocar.
- Enrutado de decisiones en flujos multi-paso: usar `score` para puntuar opciones y agregar con la joint decision head antes de derivar a un subagente o acción concreta.
- Filtrado y moderación estructurados: emitir una decisión tipada `noul` o `choice` por registro sobre lotes de texto (hasta 64 preguntas por llamada).
- Evaluación de registros multimodales: mediante la API Python, aplicar decisiones sobre registros con imagen o vídeo junto al estado textual.
- Integración en pipelines de CI/evaluación: comprobar paridad de decisiones entre el paquete Clef-2 completo y el adaptador plegado en el base, usando `predict` para comparar probabilidades.
- Despliegue local en Apple Silicon: inferencia mediante MLX/MLX-VLM sin servidor, adecuada para prototipos y ejecución en estaciones con chip Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única medición aportada es una comprobación de humo de paridad del camino de plegado (una fila del Decision Index, `BFCL-tool-selection:live_simple:live_simple_220-117-12`, solo texto):

| Variante | Probabilidad yes | Probabilidad no |
|---|---|---|
| Paquete Clef-2 8-bit completo | 0.9966 | 0.0034 |
| Adaptador bf16 | 0.996364 | 0.003636 |
| Adaptador 8-bit | 0.996249 | 0.003751 |

Las tres variantes eligen la misma opción. El autor advierte que esto es una comprobación de un solo registro, no un benchmark del camino de plegado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el base es de 35B parámetros totales (3B activos) en cuantización MLX affine 8-bit, lo que implica huella de aproximadamente decenas de GB en memoria unificada.
- GPU recomendadas: no disponibles; el formato MLX está orientado a Apple Silicon (memoria unificada de Apple).
- Compatibilidad con GPU de consumo: no disponible; no se indica soporte en RTX 4090 ni en GPU NVIDIA.
- Opciones de despliegue: MLX (`mlx`, `mlx-vlm`), con script `clef_adapter_mlx.py` y API Python (`clef_adapter_mlx.load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Versiones probadas: MLX 0.33.x y MLX-VLM 0.8.x (los reportes enviados registran MLX 0.33.0 y NumPy 2.5.5); el loader avisa si las versiones instaladas están fuera de esos rangos mayor/menor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Extracción aproximada de los expertos enrutados: errores relativos máximos por capa de 0.526–0.923 en `gate_up` y 0.301–0.889 en `down`. Los errores de la etapa 1 son: atención 0.289/0.175 máx/medio, experto compartido 0.255/0.164, `linear_attn` 0.257/0.109 (mínimo por tensor 2.0e-7). Son medidas sobre factores en float32 antes del cast a bf16, es decir, ligeramente optimistas respecto a los tensores publicados.
- Acoplamiento al repack de 8 bits: la delta es específica de `ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit`; no se ha validado su aplicación sobre el checkpoint BF16 canónico `Qwen/Qwen4-35B-A3B`.
- Formato no estándar: usa nombres PEFT-style pero no es cargable con PEFT estándar; requiere `clef_adapter_mlx.py`. Los expertos enrutados son tensores 3D apilados.
- El adaptador bf16 es almacenamiento bf16 de factores derivados de packs de 8 bits, no conversión desde un checkpoint de 16 bits.
- Validación más estricta que la referencia en `systemone`: máximo 64 preguntas y 255 opciones.
- La smoke check de paridad no constituye un benchmark y no valida el rendimiento global.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base (`Qwen4-35B-A3B`) por separado, ya que no se especifican en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/titan550/clef-2-qwen4-adapter
- Modelo base: https://huggingface.co/ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit
- Paquete Clef-2: https://huggingface.co/mlx-community/clef-2-8bit
