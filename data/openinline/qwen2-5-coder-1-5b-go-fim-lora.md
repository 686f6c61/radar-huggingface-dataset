# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA

## Resumen

OpenInline Go FIM 1.5B LoRA es un adaptador PEFT (LoRA) publicado por OpenInline que se monta sobre el modelo base Qwen/Qwen2.5-Coder-1.5B para especializarlo en autocompletado de código Go en modo fill-in-the-middle (FIM). El adaptador predice la inserción corta que falta entre un prefijo y un sufijo de código, es decir, el caso de uso típico de un asistente de completado inline en un editor como VS Code.

El modelo resuelve un problema muy concreto: que un modelo base generalista de 1,5B parámetros genere inserciones Go correctas sin necesidad de reentrenar los pesos completos. Al ser un adaptador LoRA de 73,9 MB (frente a los pesos completos del base), permite activar y desactivar el comportamiento FIM para Go sobre el modelo original sin modificar este, y se distribuye también en variantes BF16, MLX 8-bit, MLX 4-bit y GGUF.

Es relevante porque demuestra un flujo de especialización de bajo coste (adaptador pequeño, licencia Apache 2.0, ejecución local en Apple Silicon o GPU consumer) para asistentes de código que deben funcionar sin servicios en la nube. La versión documentada es v0.4.0, con métricas propias de evaluación sobre 507 huecos soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA PEFT sobre Qwen2.5-Coder-1.5B |
| Parametros totales | No disponible (el adaptador pesa 73,9 MB; los parámetros del base son 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16, MLX 8-bit, MLX 4-bit, GGUF (variantes publicadas aparte del adaptador LoRA) |
| Idiomas soportados | No disponible (especializado en código Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, 73,9 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2 con 1,5B parámetros. El adaptador LoRA se carga con PEFT sobre el modelo base sin modificar sus pesos, y la model card indica que debe cargarse una sola vez sobre el base original, ya que incluye el warm-up; apilarlo con el adaptador Go anterior cambia el comportamiento del modelo.

El entrenamiento se realizó con dos datasets declarados: `OpenInline/OpenInline-FIM` y `sumpterc/go-fix-sft`. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. El formato de entrenamiento es fill-in-the-middle con las etiquetas especiales `fim_prefix`, `fim_suffix` y `fim_middle`, de modo que el modelo recibe el código a ambos lados del cursor y genera únicamente la inserción intermedia.

## Capacidades

- Autocompletado de código Go en modo fill-in-the-middle: genera la inserción que falta entre un prefijo y un sufijo.
- Predicción de identificadores, expresiones y fragmentos cortos de código Go a partir del contexto circundante.
- Integración con el editor mediante el formato de prompt FIM (`fim_prefix` / `fim_suffix` / `fim_middle`).
- Funcionamiento local: el adaptador se ejecuta sobre el base en servidores locales (por ejemplo, oMLX en Apple Silicon) sin servicio en la nube.
- Compatibilidad con el modelo base Qwen2.5-Coder-1.5B sin modificar, lo que permite activar o desactivar el comportamiento FIM Go.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Autocompletado inline en VS Code: el adaptador se conecta a un servidor local con el endpoint `/v1` y la plantilla `qwen`, y sugiere inserciones Go que el desarrollador acepta con Tab. Es adecuado porque el modelo está entrenado específicamente para FIM y el adaptador pesa solo 73,9 MB.
- Asistencia de código sin conexión en entornos con requisitos de privacidad: al ejecutarse sobre un servidor local, las peticiones de completado no salen de la máquina, lo que encaja en proyectos con código propietario.
- Relleno de funciones Go incompletas: dado un prefijo con la firma y parte del cuerpo y un sufijo con el cierre, el modelo genera la expresión o sentencia intermedia (por ejemplo, el operando que falta tras un `+`).
- Prototipado rápido de extensiones de editor: el adaptador se carga con PEFT y transformers en un script de unas pocas líneas, lo que permite validar el comportamiento FIM antes de integrarlo en un producto.
- Evaluación de calidad de completado en pipelines internos: la model card documenta un protocolo de 600 prompts por build con decodificación greedy y límite de 128 tokens, reutilizable para comparar versiones del adaptador.
- Despliegue en Apple Silicon: las variantes MLX 8-bit y MLX 4-bit permiten ejecutar el modelo en portátiles con chip Apple, con el adaptador adjunto al base en oMLX.
- Corrección asistida de código Go en tareas de edición: el adaptador se evaluó también sobre casos de edición y casos naturales, por lo que puede emplearse para sugerir cambios en sentencias existentes, siempre con verificación humana.

## Benchmarks y rendimiento

La model card publica una comparación interna entre v0.3.0 y v0.4.0 del adaptador, con 600 prompts por build, decodificación greedy y límite de 128 tokens, sobre MLX en Apple Silicon:

| Check | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 221 / 507 | 224 / 507 | +3 |
| Identificadores | 72 / 96 | 74 / 96 | +2 |
| Hechos soportados | 23 / 144 | 25 / 144 | +2 |
| Errores de parseo (menor es mejor) | 2 / 244 | 3 / 244 | +1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona además una comparación de desarrollo con 2.096 casos Go puntuados para el modelo MLX 8-bit de 1,5B, pero no incluye la tabla de resultados en el extracto disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El base tiene 1,5B parámetros; en BF16 ocuparía aproximadamente 3 GB de pesos, y las variantes MLX 8-bit y 4-bit reducen ese requisito.
- GPU recomendadas: no se especifican. El adaptador se evaluó con MLX en Apple Silicon; el ejemplo de código usa `torch.bfloat16` con transformers y PEFT, compatible con GPU NVIDIA.
- GPU consumer: por el tamaño del base (1,5B), es previsible que quepa en GPU consumer de gama media y alta, aunque la información proporcionada no lo confirma con cifras.
- Opciones de despliegue: transformers + PEFT (ejemplo oficial), oMLX en Apple Silicon (con el adaptador adjunto al base), y variantes GGUF para llama.cpp/Ollama. La model card también menciona un servidor local con endpoint `/v1` y plantilla `qwen`.
- Latencia y throughput: no disponibles. La evaluación usó decodificación greedy con límite de 128 tokens, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B LoRA (v0.4.0) | Adaptador sobre base de 1,5B | No disponible | FIM para Go | Apache 2.0 | Hugging Face (LoRA, BF16, MLX 8/4-bit, GGUF) |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1,5B | No disponible en esta ficha | Modelo de código generalista | Apache 2.0 | Hugging Face |
| OpenInline Go FIM 7B | Adaptador sobre base de 7B | No disponible | FIM para Go | No disponible | Hugging Face (colección OpenInline, en v0.3.0) |

La comparación con otros modelos de autocompletado FIM para Go no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en código: la model card advierte de que el modelo ofreció texto en los 432 casos en que faltaba información requerida, y que puede repetir una expresión o insertar código en una sentencia ya correcta.
- Verificación obligatoria: hay que comprobar nombres, condiciones y argumentos contra el código circundante antes de aceptar una sugerencia; se observaron un argumento extra en una llamada de logging de eventos y una expresión repetida en una sentencia completa.
- Riesgo en ajustes de seguridad: en un prompt de OpenID Connect, tanto esta versión como la anterior añadieron `SkipClientIDCheck: true` sin que se pidiera; deben revisarse los ajustes de seguridad y las direcciones de servicio.
- Errores de parseo: la v0.4.0 produce un error de parseo más que la v0.3.0 (3 frente a 2 sobre 244), aunque también acierta tres inserciones exactas más.
- Carga del adaptador: debe cargarse una sola vez sobre el base original; apilarlo con el adaptador Go anterior altera el modelo.
- Alcance limitado: el adaptador está especializado en Go y en inserciones cortas; no se documentan capacidades multilingües, de razonamiento general ni de tool calling.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene revisar también las condiciones del modelo base Qwen2.5-Coder-1.5B.
- Datos ausentes: no hay información sobre longitud de contexto, idiomas soportados, sesgos conocidos ni requisitos de hardware detallados.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Colección OpenInline Go FIM 7B: https://huggingface.co/collections/OpenInline/openinline-go-fim-7b-6b1dde33d5c4f52b0228a924
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Documentación: https://docs.openinline.dev/
- Guía de oMLX con LoRA: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- Guía de inicio: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento: https://github.com/OpenInline/training/
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/blob/main/SHA256SUMS
