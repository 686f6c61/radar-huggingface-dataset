# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA

## Resumen

OpenInline Go FIM 1.5B LoRA es un adaptador PEFT (LoRA) de 73,9 MB que se aplica sobre el modelo base Qwen/Qwen2.5-Coder-1.5B para especializarlo en autocompletado de codigo Go en modalidad fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto que publica extension para VS Code y servidores locales de inferencia orientados a completado inline. La version documentada es la v0.4.0.

El adaptador permite activar y desactivar el comportamiento de completado Go sin modificar los pesos del modelo base: se carga el Qwen2.5-Coder-1.5B original y se le superpone el LoRA. El modelo predice una insercion corta de codigo a partir del texto que rodea al cursor, usando las etiquetas especiales FIM del tokenizador de Qwen.

Su relevancia practica es que ofrece completado de codigo Go de forma local y sin coste de API, con un peso muy reducido (73,9 MB de adaptador sobre un base de 1.5B parametros), lo que facilita ejecutarlo en portatiles con GPU de consumo o Apple silicon. El autor advierte explicitamente de que las sugerencias deben revisarse antes de aceptarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-Coder-1.5B, transformer causal decoder-only |
| Parametros totales | 1.5B en el modelo base; adaptador LoRA de 73,9 MB (parametros exactos del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el autor publica variantes del modelo completo en BF16, MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | No disponibles (orientado a codigo Go; el base Qwen2.5-Coder soporta multiples lenguajes naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 73,9 MB); variantes BF16, MLX-8bit, MLX-4bit y GGUF en repos separados |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se monta sobre Qwen2.5-Coder-1.5B, un transformer causal decoder-only de 1.5B parametros. El adaptador no modifica el modelo base: se carga con PEFT y se aplica en tiempo de inferencia. El prompt FIM utiliza las etiquetas especiales del tokenizador de Qwen: `fim_prefix`, `fim_suffix` y `fim_middle`, que dividen el codigo en prefijo (antes del cursor) y sufijo (despues del cursor) para que el modelo genere la insercion intermedia.

El entrenamiento se realizo sobre dos datasets: OpenInline/OpenInline-FIM y sumpterc/go-fix-sft. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO. El autor indica que el adaptador incluye el "warm-up" y que no debe apilarse con el adaptador Go anterior, porque cambiaría el comportamiento del modelo. La linea de 1.5B avanza a la v0.4.0, mientras que la linea de 7B permanece en la v0.3.0.

## Capacidades

- Generacion de codigo Go en modalidad fill-in-the-middle: predice una insercion corta a partir del texto a ambos lados del cursor.
- Completado inline para editores: disenado especificamente para sugerencias de autocompletado en VS Code mediante la extension OpenInline.
- Activacion y desactivacion del comportamiento Go sin modificar el modelo base: el LoRA se puede cargar o descargar segun se necesite.
- Inferencia local: funciona con servidor local (por ejemplo oMLX en Apple silicon) sin servicio en la nube.
- Compatibilidad con plantilla de chat de Qwen (`qwen`) para conectar con el endpoint `/v1` del servidor.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado de codigo Go en el editor: el adaptador predice la expresion o sentencia que falta entre el prefijo y el sufijo del cursor, integrándose en VS Code mediante la extension OpenInline y un servidor local.
- Relleno de argumentos y expresiones en funciones: por ejemplo, completar `return a + b` a partir de un prefijo que termina en `return a +` y un sufijo con la llave de cierre, como muestra el ejemplo oficial.
- Desarrollo en entornos sin conexion o con requisitos de privacidad: al ejecutarse en local con oMLX o llama.cpp, las peticiones de completado no salen de la maquina y no requieren suscripcion ni API en la nube.
- Asistencia en refactorizaciones pequenas de Go: el modelo puede sugerir inserciones en funciones ya existentes, aunque el autor advierte de que puede repetir expresiones o insertar codigo en sentencias ya correctas.
- Prototipado rapido en portatiles con Apple silicon: la variante MLX-8bit o MLX-4bit permite ejecutar el modelo en equipos con memoria unificada limitada.
- Integracion en pipelines de edicion asistida: el adaptador se puede cargar con PEFT y transformers en scripts Python para generar sugerencias FIM por lotes sobre ficheros Go.
- Evaluacion de calidad de completado en proyectos Go: el autor publica un conjunto de comprobaciones con 600 prompts y 507 huecos soportados que puede servir como referencia para validar el comportamiento.

## Benchmarks y rendimiento

El autor publica comprobaciones propias sobre 600 prompts por build con decodificacion greedy y limite de 128 tokens, comparando la v0.3.0 con la v0.4.0 en MLX sobre Apple silicon. No son benchmarks estandar (MMLU, HumanEval, etc.), sino metricas internas de completado Go.

| Check | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 221 / 507 | 224 / 507 | +3 |
| Identificadores | 72 / 96 | 74 / 96 | +2 |
| Hechos soportados | 23 / 144 | 25 / 144 | +2 |
| Errores de parseo (menor es mejor) | 2 / 244 | 3 / 244 | +1 |

El autor indica tambien que la comparativa de desarrollo de 1.5B MLX 8-bit se realizo sobre 2.096 casos Go puntuados, y que la calidad de los resultados LoRA se detalla en la seccion de comprobaciones. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 73,9 MB; el modelo base Qwen2.5-Coder-1.5B en BF16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 8 bits o 4 bits baja a alrededor de 1,5-2 GB y 1 GB respectivamente (estimacion a partir del tamano del base; no confirmada en la informacion).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para BF16, o 2 GB para cuantizacion 8-bit; el autor menciona ejecucion en Apple silicon con MLX.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y en equipos Apple silicon con memoria unificada.
- Opciones de despliegue: PEFT con transformers en Python, oMLX en Apple silicon, llama.cpp y Ollama mediante las variantes GGUF publicadas por el autor, y servidor local con endpoint `/v1` compatible con la extension OpenInline.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B LoRA | 1.5B base + 73,9 MB LoRA | No disponible | FIM para Go | Apache 2.0 | Hugging Face, VS Code, oMLX |
| OpenInline Go FIM 7B | 7B base + LoRA | No disponible | FIM para Go | No disponible | Coleccion OpenInline en Hugging Face (v0.3.0) |
| Qwen2.5-Coder-1.5B (base) | 1.5B | No disponible | Generacion de codigo general | Apache 2.0 | Hugging Face |

El modelo base Qwen2.5-Coder-1.5B es la alternativa natural cuando no se necesita especializacion en Go: ofrece generacion de codigo general y es el mismo modelo sobre el que se monta este adaptador. La linea de 7B de OpenInline es la alternativa del mismo proyecto para mayor capacidad, aunque permanece en la v0.3.0. No se dispone de datos de otros adaptadores FIM comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en codigo: el autor indica que el modelo MLX 8-bit de 1.5B ofrecio texto en los 432 casos en los que faltaba informacion requerida, y que puede repetir una expresion o insertar codigo en una sentencia ya correcta.
- Verificacion obligatoria: hay que comprobar nombres y condiciones contra el codigo circundante antes de aceptar una sugerencia.
- Argumentos incorrectos: se observo un argumento extra en una llamada de logging de eventos y una expresion repetida dentro de una sentencia completa.
- Riesgo de seguridad: en un prompt de OpenID Connect, tanto esta build como la anterior anadieron `SkipClientIDCheck: true` sin que se pidiera; hay que verificar ajustes de seguridad y direcciones de servicio contra el proyecto.
- No apilar con el adaptador Go anterior: el autor advierte de que hacerlo cambia el modelo.
- Cargar el adaptador una sola vez sobre el base original: incluye el warm-up.
- Los errores de parseo aumentaron de 2/244 a 3/244 respecto a la v0.3.0.
- Un parseo correcto no garantiza la correccion del codigo generado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen2.5-Coder-1.5B.
- Idiomas soportados no documentados; el adaptador esta orientado a codigo Go.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Revision v0.4.0 del adaptador: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.4.0
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/blob/main/SHA256SUMS
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16/tree/v0.4.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/tree/v0.4.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/tree/v0.4.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.4.0
- Coleccion Go FIM 7B: https://huggingface.co/collections/OpenInline/openinline-go-fim-7b-6b1dde33d5c4f52b0228a924
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Documentacion: https://docs.openinline.dev/
- Guia de oMLX: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft
