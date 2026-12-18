# piranhap/piranha-dork-1.5b

## Resumen

piranha-dork-1.5b es un ajuste fino (LoRA, 600 iteraciones sobre 16 capas) del modelo Qwen2.5-1.5B-Instruct en su version cuantizada a 4 bits para MLX, desarrollado por el usuario piranhap. Su proposito es especializado y acotado: generar Google dorks, es decir, cadenas de busqueda avanzada con operadores (`site:`, `intext:`, etc.) orientadas a localizar recursos expuestos en la web.

El modelo parte de la arquitectura Qwen2 (transformer denso de 1.5B parametros) y se ha entrenado con 1000 ejemplos sinteticos (760 de entrenamiento y 240 de validacion) en un formato de instruccion plano con etiquetas `### Instruction:` y `### Response:`. La perdida de entrenamiento bajo de 2.5 a 0.16, lo que indica un ajuste muy agresivo sobre un dominio estrecho.

Su relevancia es limitada y de nicho: no es un modelo de proposito general, sino una herramienta pequena y ligera (repo de 0.9 GB en formato MLX) para entornos Apple Silicon que quieran automatizar la generacion de consultas OSINT o de busqueda avanzada. La licencia Apache 2.0 facilita su reutilizacion, aunque el dominio de aplicacion plantea consideraciones eticas y legales importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste LoRA sobre 16 capas |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-1.5B-Instruct: un transformer denso con atencion por grupos de consultas (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). Sobre esa base cuantizada a 4 bits en MLX se aplico un ajuste LoRA durante 600 iteraciones afectando a 16 capas, con el objetivo de especializar la generacion hacia Google dorks.

El conjunto de entrenamiento consta de 1000 ejemplos sinteticos divididos en 760 para entrenamiento y 240 para validacion, formateados como pares `### Instruction:` / `### Response:` sin plantilla de chat. La perdida de entrenamiento paso de 2.5 a 0.16, un descenso muy pronunciado que sugiere un sobreajuste al dominio y al formato. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero de tokens totales vistos durante el entrenamiento.

## Capacidades

- Generacion de Google dorks: cadenas de busqueda con operadores avanzados (`site:`, `intext:`, `filetype:`, etc.) a partir de una instruccion en lenguaje natural.
- Generacion de texto en ingles en el formato especifico de instruccion del ajuste.
- Razonamiento y codigo generales: limitados, ya que el ajuste fino sobre un dominio estrecho puede degradar capacidades generales del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a una unica respuesta corta.
- Capacidades multilingues: solo ingles segun la metadata.
- Capacidades especiales: no se documentan modos de razonamiento, vision ni audio.

## Casos de uso

- Automatizacion de consultas OSINT en investigacion de seguridad: el modelo traduce una descripcion en lenguaje natural (por ejemplo, "encontrar paneles de administracion expuestos") en un dork concreto con operadores, agilizando la fase de reconocimiento de un pentest autorizado.
- Generacion de consultas para auditorias de exposicion de datos: un analista puede pedir dorks para localizar documentos o credenciales filtradas en dominios propios y verificar si su organizacion tiene informacion indexada indebidamente.
- Asistente interno de busqueda avanzada: integrado en una herramienta de escritorio en Apple Silicon, sugiere consultas complejas a usuarios que no dominan la sintaxis de operadores de Google.
- Filtrado y enriquecimiento de pipelines de threat intelligence: como paso previo a un motor de busqueda o crawler, genera consultas candidatas que luego se validan y ejecutan de forma controlada.
- Educacion y formacion en tecnicas de busqueda avanzada: sirve como ejemplo practico de ajuste fino LoRA de bajo coste sobre un modelo pequeno para una tarea muy concreta.
- Prototipado rapido de asistentes de dominio: por su tamano reducido y su despliegue en MLX, es adecuado para probar flujos de generacion de consultas en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento (2.5 a 0.16) y el tamano del conjunto de datos (1000 ejemplos sinteticos).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.5B en 4 bits, el peso ocupa del orden de 0.9 GB (tamano del repo); la memoria total necesaria depende del contexto y del runtime, pero cabe holgadamente en equipos con 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y superiores) es el entorno natural, ya que el modelo esta en formato MLX; no se documenta soporte para CUDA en la informacion disponible.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y en GPUs consumer si se convierte a otro formato, aunque no se documenta esa conversion.
- Opciones de despliegue: libreria `mlx` y `mlx_lm` (carga con `mlx_lm.fuse.load` y generacion con `mlx_lm.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| piranha-dork-1.5b | 1.5B (4-bit) | No disponible | Apache 2.0 | MLX | Ajuste LoRA especializado en Google dorks |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun documentacion publica del modelo base) | Apache 2.0 | Safetensors, GGUF, MLX | Modelo base generalista; el contexto no se confirma en la informacion proporcionada |
| Qwen2.5-1.5B-Instruct-4bit (mlx-community) | 1.5B (4-bit) | No disponible en la informacion | Apache 2.0 | MLX | Version cuantizada del base sin ajuste de dominio |

La comparativa se limita al modelo base y su version cuantizada, ya que no se dispone de datos de rendimiento ni de otros modelos especializados en generacion de dorks en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse con 1000 ejemplos sinteticos generados automaticamente, el modelo puede reproducir patrones sesgados o poco realistas de esos datos.
- Riesgo de alucinacion: alto en un modelo de 1.5B con ajuste agresivo sobre un dominio estrecho; puede generar dorks sintacticamente validos pero inutiles o inapropiados.
- Limitaciones de contexto e idioma: solo ingles y sin longitud de contexto documentada; el formato de instruccion plano (`### Instruction:` / `### Response:`) debe respetarse, ya que no usa plantilla de chat.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de dorks para localizar credenciales o recursos ajenos puede vulnerar legislacion de acceso no autorizado; el usuario asume la responsabilidad legal.
- Caveats para produccion: el modelo esta en formato MLX y orientado a Apple Silicon; no hay benchmarks, no hay soporte documentado de tool calling ni de plantilla de chat, y el sobreajuste (perdida 0.16) sugiere poca generalizacion fuera del dominio entrenado.
- Advertencia etica: la model card menciona ejemplos como localizar claves API o creditos de servicios; su uso debe limitarse a auditorias autorizadas y entornos propios.

## Enlaces

- Hugging Face: https://huggingface.co/piranhap/piranha-dork-1.5b
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx_lm: https://github.com/ml-explore/mlx-lm
