# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit es un checkpoint cuantizado a 8 bits en formato MLX del modelo Qwen2.5-Coder-1.5B, especializado en fill-in-the-middle (FIM) para codigo Java. Lo publica OpenInline, un proyecto que desarrolla una extension de VS Code para autocompletado inline local. El modelo deriva de un ajuste fino con LoRA sobre Qwen2.5-Coder-1.5B, orientado a predecir la insercion en el cursor a partir del codigo Java que lo precede y lo sigue.

La relevancia practica esta en que permite autocompletado de codigo Java completamente local en Apple silicon, sin servicios en la nube ni suscripciones. La cuantizacion MLX de 8 bits con grupos afines de 64 pesos reduce el peso a 1,64 GB, lo que facilita ejecutarlo en portatiles y equipos de sobremesa con chip Apple. La version v0.2.0 introduce mejoras medibles frente a v0.1.0 en decisiones correctas de editor sobre un conjunto historico de 1.099 casos.

El modelo no esta pensado como chatbot general ni como asistente conversacional: su uso previsto es la generacion FIM con tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`, sin plantilla de chat, y con decodificacion greedy para resultados deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con LoRA para FIM en Java |
| Parametros totales | 1,5B (modelo base Qwen2.5-Coder-1.5B); recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, cuantizacion afín en grupos de 64 pesos (MLX) |
| Idiomas soportados | Java (codigo); idiomas naturales no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existe tambien GGUF, BF16 y MLX-4bit en otros repos |
| Tamano del repo | 3,3 GB (pesos del checkpoint: 1,64 GB en `model.safetensors`) |
| Libreria | mlx |
| Dataset de ajuste | OpenInline/OpenInline-FIM |
| Modelo base | OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2 con 1,5 mil millones de parametros. Sobre esa base se ha aplicado un ajuste fino con LoRA para la tarea de fill-in-the-middle en Java, usando el dataset OpenInline/OpenInline-FIM. El resultado se publica en varias variantes: LoRA, BF16, MLX-8bit, MLX-4bit y GGUF; este repositorio contiene la variante MLX-8bit con el adaptador ya fusionado en los pesos.

La cuantizacion es afín en grupos de 64 pesos, un esquema habitual en MLX que reduce el peso a 1,64 GB manteniendo precision razonable para tareas de autocompletado. El prompt debe construirse con los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`, sin plantilla de chat, y se recomienda decodificacion greedy (`temp=0.0`) con un limite de 128 tokens en los experimentos publicados. El ejemplo de la model card advierte que algunos decodificadores en streaming eliminan el espacio inicial, por lo que conviene decodificar juntos los IDs generados para preservar el espacio en blanco de la insercion.

## Capacidades

- Generacion de codigo Java mediante fill-in-the-middle: recibe prefijo y sufijo y devuelve la insercion en el cursor.
- Tareas de completado en linea para editores: continuaciones, identificadores cortos, expresiones y fixtures.
- Capacidad de decidir no ofrecer sugerencia cuando falta informacion o la insercion no aporta valor.
- Modo de generacion determinista con decodificacion greedy, adecuado para integracion en herramientas.
- Sin soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso documentado.
- Capacidades multilingues: solo Java como lenguaje de codigo; idiomas naturales no disponibles.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se conecta a un servidor local (por ejemplo oMLX en Apple silicon) y la extension OpenInline envia prefijo y sufijo para devolver la insercion en el cursor. Es el caso de uso principal y para el que fue entrenado.
- Edicion asistida en entornos con requisitos de privacidad: al ejecutarse en local sobre Apple silicon, el codigo Java no sale de la maquina, lo que encaja en entornos con politicas estrictas de confidencialidad.
- Completado de expresiones y argumentos repetitivos: el modelo completa expresiones como sumas de dos argumentos o llamadas a constructores, util en tareas de relleno de firmas y literales.
- Generacion de fixtures de pruebas en Java: el modelo puede completar bloques de codigo de prueba a partir de un esqueleto, aunque conviene revisar los literales generados.
- Integracion en pipelines de revision de codigo: como paso previo a la compilacion, se puede usar para proponer inserciones y luego validar con el compilador Java y la bateria de tests del proyecto.
- Prototipado docente o de formacion: sirve para demostrar autocompletado local en un aula o taller, con coste cero de API y sin dependencia de la nube.
- Evaluacion de tecnicas FIM: el checkpoint y sus variantes (LoRA, BF16, MLX-4bit, GGUF) permiten comparar cuantizaciones y adaptadores sobre el mismo dataset.

## Benchmarks y rendimiento

La model card publica una comparativa de desarrollo sobre 2.256 casos Java puntuados con OpenInline Quality Score (OQS) v0.1, que mide decisiones correctas de editor en una escala de 0 a 100. OQS-250 solo cuenta la decision si el editor la completa en menos de 250 ms.

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 50,7 | 50,3 |
| Java v0.1.0 | 51,6 | 51,0 |

La tabla de la model card aparece truncada en la informacion disponible; no se muestran las filas correspondientes a v0.2.0 ni al resto de variantes.

Ademas, se publica una comparacion entre versiones sobre 1.099 casos historicos, con generacion greedy serial y limite de 128 tokens:

| Comprobacion | v0.1.0 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Decisiones correctas | 597 / 1.099 | 632 / 1.099 | +35 |
| Huecos naturales | 78 / 210 | 81 / 210 | +3 |
| Hechos soportados | 24 / 144 | 48 / 144 | +24 |
| Paradas intactas | 61 / 68 | 65 / 68 | +4 |
| Paradas por falta de informacion | 1 / 72 | 0 / 72 | −1 |
| Comprobaciones de tipos | 36 / 36 | 35 / 36 | −1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,64 GB solo para los pesos en 8 bits, mas overhead de contexto y KV cache; el repo ocupa 3,3 GB en disco.
- GPU recomendadas: Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato MLX esta optimizado para Metal. No esta pensado para CUDA.
- Cabe en consumer GPU: si, en cualquier Mac con Apple silicon y memoria unificada de 8 GB o superior; en GPUs NVIDIA no es el formato nativo, aunque existe una variante GGUF para llama.cpp.
- Opciones de despliegue: `mlx-lm` (libreria oficial), servidor oMLX para VS Code, y variante GGUF para llama.cpp u Ollama. Tambien existe MLX-4bit para equipos con menos memoria.
- Latencia y throughput estimados: la model card reporta OQS-250 de 51,0 para Java v0.1.0, lo que indica que una fraccion relevante de decisiones se completa en menos de 250 ms en el entorno de evaluacion; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit | 1,5B | No disponible | FIM en Java, MLX 8-bit | Apache 2.0 | Hugging Face, 39 descargas |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 | 1,5B | No disponible | FIM en Java, BF16 | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit | 1,5B | No disponible | FIM en Java, MLX 4-bit | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF | 1,5B | No disponible | FIM en Java, GGUF | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B (base) | 1,5B | No disponible | Generacion de codigo general | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo ajuste y al modelo base, ya que no se dispone de datos de benchmarks frente a otros modelos de codigo de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiende a adivinar cuando falta informacion: en la comparativa de desarrollo ofrecio texto en 417 de 432 prompts de ese tipo. Hay que revisar supuestos, literales, argumentos repetidos y cambios en codigo ya completo.
- En 120 comprobaciones emparejadas con booleanos, el modelo de 1,5B no acerto ambas respuestas en ningun par, ni siquiera admitiendo expresiones constantes equivalentes.
- Se han observado errores concretos: un bucle sin `return` obligatorio y un argumento de constructor repetido en una expresion corta.
- La version v0.2.0 gano 35 decisiones correctas frente a v0.1.0 pero perdio una comprobacion de tipos (35/36 frente a 36/36).
- El modelo no es un asistente conversacional: no debe usarse con plantilla de chat ni para tareas generales de lenguaje natural.
- Las capacidades multilingues en lenguajes naturales no estan documentadas; solo se declara Java como lenguaje de codigo.
- El formato MLX limita el despliegue a Apple silicon; para otros entornos hay que recurrir a la variante GGUF o BF16.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las obligaciones de atribucion del modelo base Qwen2.5-Coder.
- El recuento de parametros y el tamano de pesos no estan verificados por Hugging Face; las cifras provienen de la model card.
- No se han publicado resultados de benchmarks estandar, por lo que la evaluacion se basa en las metricas internas de OpenInline (OQS).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
