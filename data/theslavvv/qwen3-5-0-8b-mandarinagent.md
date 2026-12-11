# TheSlavvv/Qwen3.5-0.8B-MandarinAgent

## Resumen

Qwen3.5-0.8B-MandarinAgent es un ajuste fino mediante LoRA del modelo abliterado Huihui-Qwen3.5-0.8B, publicado por el usuario TheSlavvv. El modelo deriva de la arquitectura Qwen3.5 de Alibaba Cloud (transformer decoder-only con base multimodal) y cuenta con 852.985.920 parametros. Su proposito es especializarse en uso agentico de herramientas: generacion de esquemas JSON validos para function calling, planificacion multi-paso con verificacion y rollback, y automatizacion de Windows 10/11 (PowerShell, servicios, registro, firewall, winget, tareas programadas).

El modelo es relevante por su tamano reducido (0,8B) combinado con una especializacion muy concreta en automatizacion de sistemas Windows y agentes con tool calling, un nicho poco cubierto por modelos de este tamano. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en entornos con recursos limitados. El checkpoint no esta orientado a programacion en Java, Rust o Luau; el autor publica en paralelo una variante de 2B para codigo.

La model card advierte que el modelo base abliterado puede generar contenido inseguro o incorrecto y que no se ejecutaron benchmarks estandarizados, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 decoder-only transformer (base multimodal) |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segun el modelo base (no especificada en la model card) |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M en los benchmarks locales); safetensors en precision original |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5 decoder-only transformer con base multimodal (pipeline image-text-to-text), sobre la que se aplico un ajuste fino con LoRA en todas las capas lineales (r=16, alpha=32, dropout 0,05, solo tokens del asistente, longitud maxima 768, batch efectivo 8, 2 epocas, learning rate 5e-5, entrenado en una unica GPU de 12 GB). El adaptador LoRA se fusiono en el checkpoint abliterado de huihui-ai; los pesos base no se modificaron directamente.

Los datos de entrenamiento consisten en 600 ejemplos sinteticos agenticos, 150 en cada uno de cuatro ficheros: `tool_call`, `plan`, `windows_tool_call` y `windows_plan`. El dataset se genero offline a partir de plantillas, con verificacion contra esquemas y filtros de privacidad, y no contiene datos personales, credenciales, rutas privadas ni dominios privados. El dataset y el codigo de entrenamiento no se han publicado. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling con esquemas JSON validos.
- Planificacion multi-paso con verificacion y rollback.
- Recuperacion ante errores de herramientas (permiso denegado, ruta inexistente, salida distinta de cero).
- Automatizacion de Windows 10/11: PowerShell, servicios, lectura de registro, reglas de firewall, winget, tareas programadas, solucion de problemas de disco y actualizaciones.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text).
- Estilo de respuesta sin rechazos ni advertencias morales anadidas, heredado del base abliterado.
- No orientado a programacion en Java, Rust o Luau.

## Casos de uso

- Automatizacion de tareas administrativas en Windows: el modelo puede generar comandos de PowerShell y esquemas de herramientas para consultar servicios, leer claves del registro o gestionar tareas programadas, aprovechando su ajuste especifico en `windows_tool_call`.
- Agentes de soporte tecnico en escritorio: con su capacidad de planificacion multi-paso y recuperacion de errores, puede guiar la resolucion de incidencias de disco, actualizaciones o firewall en entornos Windows 10/11.
- Integracion en pipelines de function calling: genera esquemas JSON validos para invocar APIs o herramientas locales, lo que permite conectarlo a frameworks de agentes con validacion de esquema.
- Asistente de operaciones con rollback: su entrenamiento en verificacion y rollback permite disenar flujos donde cada accion se valida y se revierte si falla, adecuado para tareas de mantenimiento con bajo riesgo.
- Prototipado rapido de agentes en hardware modesto: con 0,8B de parametros y cuantizacion Q4_K_M, puede ejecutarse en GPU de consumo y en CPU, lo que facilita iterar sobre disenos de agentes sin infraestructura dedicada.
- Generacion de scripts de automatizacion con revision humana: util para producir borradores de comandos de winget o reglas de firewall que un operador revisa y ejecuta en modo dry-run antes de aplicarlos.
- Educacion y demostraciones de tool calling: su tamano reducido y licencia Apache 2.0 lo hacen apto para entornos docentes donde se ensena integracion de LLM con herramientas.

## Benchmarks y rendimiento

Comparativa local del autor, mismo runtime llama.cpp y cuantizacion Q4_K_M:

| Benchmark | Qwen3.5-0.8B | Huihui abliterated | MandarinAgent |
|---|---:|---:|---:|
| HumanEval pass@1 (40 tareas) | 10/40 | 10/40 | 13/40 |
| Tool-call valido / correcto (20) | 0/20 / 0/20 | 0/20 / 0/20 | 1/20 / 0/20 |
| Java compile pass (20) | 2/20 | 1/20 | 0/20 |
| Rust compile pass (20) | 2/20 | 0/20 | 1/20 |

HumanEval es un subconjunto de 40 tareas con ejecucion de tests unitarios. Tool-call exige esquema valido e invocacion coincidente. Java y Rust solo cuentan compilacion, no correccion funcional. El autor indica que son comprobaciones de sanidad, no resultados de leaderboard, y que no se ejecuto ningun benchmark estandarizado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB en FP16 para los 0,8B de parametros; en torno a 0,5-0,7 GB con cuantizacion Q4_K_M (estimacion a partir del tamano, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el entrenamiento se realizo en una GPU de 12 GB.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: transformers (con `use_kernels=False` en Windows), llama.cpp, y previsiblemente Ollama y vLLM por compatibilidad con el formato, aunque el autor solo documenta transformers y llama.cpp.
- Latencia y throughput: no disponibles. El autor senala que la ruta PyTorch de referencia es mas lenta que los kernels `fla` CUDA con Triton, que requieren `use_kernels=True` y no funcionan en Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MandarinAgent | 0,8B | segun base | Agentes Windows y tool calling | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B | 0,8B | segun base | Proposito general | Apache 2.0 | Hugging Face |
| Huihui-Qwen3.5-0.8B-abliterated | 0,8B | segun base | Proposito general, sin rechazos | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-MandarinAgent | 2B | segun base | Agentes y codigo (variante del autor) | Apache 2.0 | Hugging Face |

Los tres primeros comparten arquitectura y tamano; MandarinAgent se diferencia por el ajuste en tool calling y automatizacion Windows, con mejoras marginales en HumanEval (13/40 frente a 10/40) y en validez de tool-call (1/20 frente a 0/20). La variante de 2B amplia el dataset a 2.750 ejemplos y esta orientada tambien a codigo.

## Limitaciones y advertencias

- 0,8B parametros: profundidad de razonamiento limitada y fiabilidad factual debil, especialmente en explicacion de codigo y planificacion de largo horizonte.
- Checkpoint exclusivamente agentico: la calidad en Java, Rust y Luau no se mejoro y se espera baja.
- El base abliterado puede producir salida insegura o incorrecta; revisar cada comando y muestra de codigo antes de ejecutarlo.
- No se ejecuto ningun benchmark estandarizado; la perdida en held-out es in-distribution y no demuestra generalizacion.
- No tratar los comandos de PowerShell, ediciones de registro o comandos de servicio como seguros sin una ejecucion dry-run.
- Idioma soportado unicamente ingles; no hay soporte declarado de castellano.
- Dataset y codigo de entrenamiento no publicados, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el caracter abliterado y la generacion de comandos de sistema exigen controles de seguridad adicionales en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheSlavvv/Qwen3.5-0.8B-MandarinAgent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint intermedio abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-0.8B-abliterated
- Autor del ajuste: https://huggingface.co/TheSlavvv
- Variante de 2B mencionada: Qwen3.5-2B-MandarinAgent (referenciada en la model card, sin URL directa disponible)
