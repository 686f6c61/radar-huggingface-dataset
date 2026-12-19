# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF es una cuantización en formato GGUF del modelo OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16, un ajuste fino mediante LoRA del modelo base Qwen2.5-Coder-7B de Alibaba, especializado en generación de código Rust con relleno de huecos (fill-in-the-middle, FIM). Lo publica el proyecto OpenInline, orientado a autocompletado de código en el editor VS Code con inferencia local. La versión GGUF está pensada para ejecutarse con llama.cpp y llama-server, sin servicios en la nube.

El modelo tiene 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y se distribuye en dos cuantizaciones: Q4_K_M (4,68 GB) y Q8_0 (8,10 GB). Su propósito es resolver el problema del autocompletado inline de alta calidad en Rust, un lenguaje con requisitos estrictos de tipos y préstamos, donde los modelos generalistas suelen ofrecer sugerencias incorrectas o incompletas. El ajuste se realizó sobre un conjunto de datos FIM propio (OpenInline/OpenInline-FIM) con 12.514 ejemplos.

Es relevante porque combina un modelo base ampliamente validado (Qwen2.5-Coder) con un entrenamiento específico de dominio (Rust FIM) y una distribución en GGUF lista para entornos de desarrollo locales, lo que permite integrarlo en flujos de trabajo sin enviar código a terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B) con LoRA de rango 16 |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (4,68 GB), Q8_0 (8,10 GB) |
| Idiomas soportados | No disponible (el modelo está orientado a código Rust) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base, un transformer decoder-only denso de 28 capas con 7,6 mil millones de parámetros. Sobre él se aplicó un LoRA de rango 16 en las siete proyecciones de las 28 capas. El entrenamiento se realizó con el conjunto OpenInline-FIM, que en el checkpoint seleccionado (RS2-B, paso 160 tras 40 actualizaciones de warm-up) incluía 12.514 ejemplos, de los cuales 2.050 eran ejercicios originales.

La especialización es en fill-in-the-middle (FIM) para Rust: el modelo recibe código antes y después del cursor usando los marcadores nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y genera el fragmento intermedio. El proyecto también publica variantes LoRA, BF16 y MLX (8-bit y 4-bit), lo que indica un enfoque de despliegue multiplataforma. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de código Rust con relleno de huecos (FIM) mediante marcadores específicos.
- Autocompletado inline en editores compatibles con el protocolo de llama-server (extensión OpenInline para VS Code).
- Generación de texto conversacional (tag `conversational` en los metadatos del Hub).
- Capacidad de detenerse correctamente cuando falta información (el modelo aprende a no inventar valores ausentes, según la evaluación del autor).
- Edición parcial y de sufijo de código existente.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Autocompletado en VS Code con inferencia local: el modelo se conecta a llama-server en el endpoint `/v1` con la plantilla `qwen`; el código nunca sale de la máquina, lo que es adecuado para entornos con requisitos de privacidad.
- Generación de funciones Rust a partir de contexto: dado un esqueleto con firma y cuerpo parcial, el modelo completa la implementación respetando tipos y préstamos, gracias al entrenamiento específico en FIM.
- Integración en pipelines de CI/CD para revisión de código: puede generar fragmentos de test o completar stubs en tareas automatizadas, aunque requiere validación posterior.
- Asistencia a desarrolladores en migraciones o refactorizaciones: el modelo completa expresiones y bloques en archivos Rust existentes usando el contexto anterior y posterior.
- Prototipado rápido de código Rust en entornos sin conexión: al ejecutarse con llama.cpp en local, es útil en máquinas aisladas o con restricciones de red.
- Evaluación comparativa de modelos de código en Rust: el autor publica métricas reproducibles (OQS, OQS-250) que permiten medir mejoras frente al modelo base en tareas de editor.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados. El primero corresponde a una evaluación de 720 prompts por build con llama.cpp y las cuantizaciones GGUF:

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base Q8_0 | 70 | 111 | 151 | 0 |
| Q8_0 | 99 | 128 | 223 | 0 |
| Base Q4_K_M | 69 | 112 | 159 | 0 |
| Q4_K_M | 94 | 127 | 224 | 0 |

El segundo es la comparación de desarrollo con MLX 8-bit sobre 2.256 casos Rust puntuados, usando OpenInline Quality Score (OQS) y OQS-250 (decisión correcta en menos de 250 ms):

| Model | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 57,6 | 51,7 |
| Rust v0.1.0 | 65,7 | 59,5 |

El desglose por tarea del panel de desarrollo muestra: Functional /160 (131 base frente a 148 v0.1.0), Natural exact /512 (194 frente a 240), Supported facts /864 (432 frente a 438), Edits /192 (102 frente a 118), Missing information stops /432 (0 frente a 23) e Intact stops /96 (77 frente a 87). La mejora en OQS es de +8,11 puntos (IC 95%: +5,41 a +10,91) y en OQS-250 de +7,78 puntos (IC 95%: +5,17 a +10,46). El autor advierte que una sola semilla de entrenamiento y un conjunto fijo de tareas limitan la generalización de estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,7 GB con Q4_K_M y 8,1 GB con Q8_0, más overhead del runtime de llama.cpp.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, caben en GPU de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) para Q4_K_M, y en GPU de 12 GB o más para Q8_0.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB y con Q8_0 en tarjetas de 12 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion), extensión OpenInline para VS Code; el autor también publica variantes MLX para Apple Silicon.
- Latencia y throughput estimados: el autor reporta OQS-250 (decisiones correctas en menos de 250 ms) en un Mac Studio con OpenInline 0.11.0 y oMLX 0.8.5, una petición a la vez y caché desactivada; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Rust FIM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM (GGUF) | 7,6 B | No disponible | OQS 65,7; OQS-250 59,5 | Apache 2.0 | Hugging Face, GGUF, LoRA, BF16, MLX |
| Qwen2.5-Coder-7B Base | 7,6 B | No disponible | OQS 57,6; OQS-250 51,7 | Apache 2.0 | Hugging Face |
| Alternativas de código 7B (por ejemplo, CodeLlama-7B, DeepSeek-Coder-7B) | 7 B | No disponible | No disponible en la información proporcionada | Licencias variables | Hugging Face |

La comparativa directa solo está disponible frente al modelo base Qwen2.5-Coder-7B, sobre el que el ajuste mejora entre 7,8 y 8,1 puntos en las métricas del autor. No se dispone de datos comparativos con otros modelos de código en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiende a ofrecer código cuando falta un valor requerido; el autor recomienda verificar las expectativas de los tests contra evidencia independiente.
- Una expresión repetida puede hacer que una aserción pase independientemente de su corrección; conviene revisar comparaciones booleanas y overrides explícitos, especialmente cuando hay un valor por defecto a la vista.
- La cuantización de 4 bits puede alterar las completaciones; se recomienda Q8_0 cuando la memoria lo permita.
- Riesgo de alucinación en código: las sugerencias deben validarse ejecutando tests, especialmente en ediciones cerca de código existente.
- La evaluación se basa en una sola semilla de entrenamiento y un conjunto fijo de tareas, lo que limita la generalización de las métricas publicadas.
- El conjunto de evaluación incluye propietarios de código también presentes en el entrenamiento, según el propio autor.
- No se documentan idiomas soportados ni longitud de contexto; el uso previsto es código Rust, no conversación general.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Documentación de OpenInline: https://docs.openinline.dev/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentación de evaluación OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
