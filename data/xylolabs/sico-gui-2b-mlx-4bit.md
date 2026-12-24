# Xylolabs/Sico-GUI-2B-MLX-4bit

## Resumen

Sico-GUI-2B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX de Sico-GUI-2B, un modelo multimodal de tipo image-text-to-text desarrollado por Microsoft Sico y orientado a la actuación como agente GUI en Android. El modelo original es un decoder-only multimodal de 2B de parámetros, fine-tuneado desde Qwen3.5-2B, que observa la pantalla del dispositivo mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

Esta variante concreta la publica Xylolabs y aplica cuantización de 4 bits con OBS sobre los pesos, manteniendo el codificador de visión en BF16. El resultado es un repositorio de 1,9 GB (1,88 GB según la tabla de precisión publicada) pensado para ejecutarse con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon, lo que facilita probar un agente GUI de 2B en equipos locales sin GPU dedicada.

Su relevancia actual radica en dos factores: por un lado, el proyecto Sico propone un bucle de co-evolución datos-modelo aplicado al dominio GUI, con siete rondas de entrenamiento; por otro, esta cuantización reduce el peso del modelo a menos de 2 GB con una degradación medida frente a BF16 (KL de 0,044 en WikiText-2 y 88,77 % de acuerdo top-1), lo que habilita experimentación local con agentes de interfaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto -> texto), familia Qwen3.5 (tag `qwen3_5`) |
| Parametros totales | 2B (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (esta variante, cuantizada con OBS); el codificador de visión permanece en BF16. Existen variantes de 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un LM multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Está fine-tuneado desde Qwen3.5-2B (identificador de revisión `35e4b1941e5b` citado en la model card) y se entrenó entre octubre y diciembre de 2026 en 8 NVIDIA H20 durante 3,2 días repartidos en siete rondas.

El entrenamiento sigue el enfoque de co-evolución datos-modelo del proyecto Sico: en cada ronda, un modelo más fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación, y esas trayectorias se convierten en ejemplos de entrenamiento y en tareas de corrección y cobertura para la ronda siguiente. La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO; únicamente describe el bucle de recogida de trayectorias, extracción de ejemplos y fine-tuning acumulado.

La variante MLX-4bit no modifica la arquitectura: convierte y cuantiza los pesos del modelo base a 4 bits mediante OBS, dejando el codificador de visión en BF16. La verificación de precisión se realizó en una NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch y comparando frente a BF16 en WikiText-2, chat en texto plano sin plantilla de chat y texto reservado.

## Capacidades

- Percepción visual de interfaces: interpreta capturas de pantalla como entrada principal.
- Generación de acciones estructuradas: emite bloques de llamada a herramienta con acciones JSON etiquetadas en XML (tap, type, scroll, navigate, answer).
- Razonamiento por pasos: produce un bloque de razonamiento y un resumen de paso antes de la acción, lo que aporta trazabilidad en tareas multi-paso.
- Actuación como agente: gestión de tareas de extremo a extremo con historial de pasos previos resumido.
- Uso de herramientas (tool calling): el propio formato de salida es una llamada a herramienta.
- Conversación multiturno: pipeline `image-text-to-text` con etiqueta `conversational`.
- Contexto largo: 262.144 tokens, útil para mantener el historial de interacción y las observaciones acumuladas.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recibir una captura y una instrucción y emitir la secuencia de taps y scrolls necesaria para recorrer un flujo, integrándose en un banco de pruebas que sustituya o complemente scripts de UI.
- Asistente de accesibilidad en el dispositivo: dada una pantalla y una tarea del usuario ("responde a este mensaje"), el modelo emite la acción correspondiente, útil en entornos donde el usuario necesita delegar interacciones completas.
- Generación de trayectorias para entrenamiento de agentes: como el modelo pertenece a la familia Sico, puede usarse para producir trayectorias que alimenten el State Machine Graph y sirvan de ejemplos para modelos mayores.
- Prototipado local en Mac: con 1,88 GB de pesos y soporte de `mlx-lm`/`mlx-vlm`, es adecuado para experimentar con un agente GUI en Apple Silicon sin infraestructura GPU dedicada.
- Investigación sobre cuantización multimodal: al existir variantes de 3, 6 y 8 bits con métricas KL y top-1 publicadas, sirve para estudiar el impacto de la cuantización en el rendimiento de tareas visuales.
- Evaluación sobre AndroidWorld: el modelo base se evalúa con tasa de éxito en 116 tareas de AndroidWorld, por lo que puede reproducirse esa evaluación para comparar configuraciones de cuantización.
- Automatización de tareas administrativas en móvil: secuencias como rellenar formularios o navegar entre ajustes encajan con la salida estructurada del modelo y su ventana de contexto amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat texto plano KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

El modelo base indica una evaluación por tasa de éxito de tareas en AndroidWorld (116 tareas), pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 1,9 GB; el shard de pesos de 4 bits mide 1,88 GB. No se publica una estimación de memoria de inferencia en la model card.
- Hardware objetivo: Apple Silicon, dado que el formato es MLX y las instrucciones usan `mlx_lm.generate` y `mlx-vlm`. El modelo base se validó en NVIDIA H200 solo para medir fidelidad tras des-cuantizar.
- GPU dedicada: las métricas se obtuvieron en H200; la model card no especifica GPUs recomendadas ni compatibilidad con CUDA para esta variante.
- Despliegue: `mlx-lm` y `mlx-vlm`; la guía de ejecución está en el Model Zoo de Xylolabs y en `Neywa-Labs/mlx-vlm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sico-GUI-2B-MLX-4bit | 2B | 262.144 | MIT | Cuantización 4 bits MLX; 1,88 GB; top-1 88,77 % vs BF16 |
| microsoft/Sico-GUI-2B | 2B | 262.144 | MIT | Modelo base en BF16; referencia para comparar cuantización |
| Xylolabs/Sico-GUI-2B-MLX-8bit | 2B | 262.144 | MIT | 2,66 GB; top-1 97,77 % vs BF16 |
| Xylolabs/Sico-GUI-2B-MLX-3bit | 2B | 262.144 | MIT | 1,75 GB; top-1 81,45 % vs BF16 |

Otras alternativas de la familia Sico (0.8B, 4B, 9B) están publicadas por Microsoft, pero no se dispone de sus especificaciones en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo está especializado en actuación GUI en Android; su comportamiento fuera de ese dominio (texto general, código, matemáticas) no está documentado.
- Idiomas: no se especifican los idiomas soportados.
- Sesgos: no hay información sobre sesgos conocidos.
- Alucinación: no se documenta el riesgo de alucinación en acciones o razonamiento; en agentes GUI, una acción errónea puede tener efectos reales sobre el dispositivo.
- Formato de salida: el modelo emite acciones etiquetadas en XML, por lo que el consumidor debe validar y parsear estrictamente esa estructura, incluidas las etiquetas think si el modelo las produce.
- Cuantización: la variante 4 bits pierde aproximadamente un 11 % de acuerdo top-1 frente a BF16; para tareas sensibles conviene considerar las variantes de 6 u 8 bits.
- Licencia: MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B y del modelo original de Microsoft.
- Hardware: la variante MLX no incluye guía de despliegue en GPU CUDA; su uso está orientado a Apple Silicon.
- Los parámetros no han sido verificados por recuento; el tamaño de 2B procede de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-4bit/
- Neywa-Labs/mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness de código: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Familia Sico-GUI: https://huggingface.co/microsoft/Sico-GUI-0.8B · https://huggingface.co/microsoft/Sico-GUI-4B · https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- AndroidWorld: https://github.com/google-research/android_world
