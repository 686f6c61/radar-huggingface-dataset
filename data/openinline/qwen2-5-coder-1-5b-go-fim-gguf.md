# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF

## Resumen

OpenInline Go FIM 1.5B GGUF es la distribucion cuantizada en formato GGUF de un modelo especializado en autocompletado de codigo Go mediante relleno en medio (fill-in-the-middle, FIM). Lo desarrolla OpenInline, un proyecto que publica modelos y una extension de VS Code para completado inline local. El modelo parte de Qwen2.5-Coder-1.5B, al que se ha aplicado un ajuste fino con LoRA ya fusionado en los pesos, entrenado sobre los datasets OpenInline-FIM y sumpterc/go-fix-sft.

La tarea concreta del modelo no es generar codigo completo, sino predecir una insercion corta de Go a partir del texto que rodea un cursor, usando las etiquetas especiales de FIM. Con 1.543.714.304 parametros y un contexto no documentado en la ficha, esta pensado para ejecutarse en local con llama.cpp y servir como backend de autocompletado en editores, sin depender de servicios en la nube.

Su relevancia practica esta en que ofrece dos niveles de cuantizacion (Q4_K_M de 986,0 MB y Q8_0 de 1,65 GB) con evaluaciones comparativas publicadas frente a la version anterior y frente al modelo base sin adaptar, lo que permite medir el compromiso entre memoria y calidad antes de desplegarlo. La version actual es la v0.4.0, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-1.5B) con adaptador LoRA fusionado |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (986,0 MB) y Q8_0 (1,65 GB) |
| Idiomas soportados | No disponible (especializado en codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existen BF16, MLX-8bit, MLX-4bit y LoRA en repos separados) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Qwen2.5-Coder-1.5B, un transformer decoder-only denso de 1,5B parametros. Sobre la base se ha entrenado un adaptador LoRA que ya esta fusionado en los pesos publicados, de modo que los ficheros GGUF son autocontenidos y no requieren cargar el adaptador por separado. El ajuste se ha orientado a la tarea FIM: el modelo recibe un prefijo y un sufijo delimitados por las etiquetas especiales `fim_prefix`, `fim_suffix` y `fim_middle`, y devuelve la insercion que falta entre ambos.

Los datos de entrenamiento provienen de dos fuentes declaradas en la model card: OpenInline/OpenInline-FIM y sumpterc/go-fix-sft. No se especifica el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO. La model card documenta una evaluacion propia (OpenInline Quality Score v0.1) sobre 2.096 casos Go para la variante MLX 8-bit y 600 prompts por build para los GGUF, con decodificacion greedy y limite de 128 tokens. En la comparativa de desarrollo se menciona que el modelo base Q4_K_M sin adaptar acerto 199 de 507 huecos soportados y produjo 39 errores de parseo en 244 comprobaciones, frente a 219 y 6 respectivamente en la version adaptada Q4_K_M v0.4.0.

## Capacidades

- Generacion de texto en modo FIM: predice inserciones cortas de Go a partir del prefijo y el sufijo del cursor.
- Autocompletado inline en editores: disenado para integrarse en VS Code mediante la extension OpenInline y un servidor llama.cpp local.
- Relleno de huecos en codigo Go: funciones, expresiones, identificadores, literales y condiciones.
- Soporte de plantilla conversacional: la model card indica el uso de la plantilla `qwen` al conectar con el endpoint `/v1`.
- Compatibilidad con endpoints: el repositorio esta marcado como `endpoints_compatible` y `conversational`.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso; el modelo esta orientado exclusivamente a completado de codigo.

## Casos de uso

- Autocompletado en el editor para proyectos Go: el modelo se conecta a llama-server y la extension OpenInline lo consulta en cada pausa de escritura para sugerir la expresion o sentencia que falta, manteniendo el codigo en local.
- Relleno de funciones incompletas: dado un esqueleto con firma y cuerpo parcial, el modelo completa la logica intermedia usando las etiquetas FIM, util para generar stubs o completar funciones a medio escribir.
- Correccion asistida de codigo: con el dataset go-fix-sft en el entrenamiento, el modelo puede proponer arreglos locales en expresiones y condiciones, siempre con revision humana antes de aceptar.
- Integracion en pipelines de CI/CD para comprobaciones de estilo: el modelo puede generar candidatos de insercion que un script valide con `gofmt` o `go vet` antes de aplicarlos, descartando sugerencias con errores de parseo.
- Despliegue en entornos sin conexion: al ejecutarse con llama.cpp en local y con ficheros de menos de 2 GB, es adecuado para equipos de desarrollo con requisitos de privacidad o sin acceso a servicios en la nube.
- Prototipado de asistentes de codigo especializados: sirve como base para experimentar con tecnicas FIM y evaluar su calidad con el conjunto de pruebas publicado por el autor.
- Generacion de tests unitarios basicos en Go: el modelo puede completar llamadas y aserciones dentro de funciones de test ya iniciadas, aunque requiere revision por su tasa de errores de parseo.

## Benchmarks y rendimiento

La model card publica comprobaciones propias sobre 600 prompts por build, con decodificacion greedy y limite de 128 tokens. Los resultados de Q8_0 y Q4_K_M en la version v0.4.0 frente a v0.3.0 son:

| Comprobacion | Q8_0 v0.3.0 | Q8_0 v0.4.0 | Q4_K_M v0.3.0 | Q4_K_M v0.4.0 |
|---|---:|---:|---:|---:|
| Inserciones exactas | 223 / 507 | 227 / 507 | 217 / 507 | 219 / 507 |
| Identificadores | 73 / 96 | 73 / 96 | 70 / 96 | 69 / 96 |
| Hechos soportados | 23 / 144 | 26 / 144 | 17 / 144 | 24 / 144 |
| Errores de parseo (menor es mejor) | 3 / 244 | 3 / 244 | 3 / 243 | 6 / 244 |

Como referencia, el modelo base Q4_K_M sin adaptar acerto 199 de 507 huecos soportados y produjo 39 errores de parseo en 244 comprobaciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M (986,0 MB de pesos) y aproximadamente 1,7 GB para Q8_0 (1,65 GB de pesos), mas la memoria de contexto y el overhead de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-server y llama-completion), con integracion documentada en VS Code mediante la extension OpenInline. Existen variantes MLX-8bit y MLX-4bit para Apple Silicon en repos separados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B GGUF (v0.4.0) | 1,5B | No disponible | FIM especializado en Go | Apache 2.0 | GGUF, BF16, MLX, LoRA |
| Qwen2.5-Coder-1.5B (base) | 1,5B | No disponible en esta ficha | Generacion de codigo general | Apache 2.0 | Multiples formatos |
| Linea OpenInline Go FIM 7B (v0.3.0) | 7B | No disponible | FIM especializado en Go | No disponible en esta ficha | Repositorio de coleccion del autor |

El modelo base Qwen2.5-Coder-1.5B sin adaptar obtuvo 199 de 507 huecos soportados y 39 errores de parseo en las pruebas del autor, frente a 219 y 6 en la version adaptada Q4_K_M, lo que muestra la mejora del ajuste FIM para la tarea concreta. La linea de 7B del mismo autor permanece en v0.3.0 y ofrece mayor capacidad a cambio de mas memoria.

## Limitaciones y advertencias

- Riesgo de alucinacion en codigo: la model card advierte de que el modelo de 1,5B MLX 8-bit ofrecio texto en los 432 casos en que faltaba informacion requerida, y que puede repetir expresiones o insertar codigo en sentencias ya correctas.
- Errores de parseo: Q4_K_M v0.4.0 produjo 6 errores de parseo en 244 comprobaciones frente a 3 en v0.3.0; a veces pierde un delimitador de cierre o cambia un argumento.
- Riesgo en configuracion de seguridad: en un prompt de OpenID Connect, Q8_0 anadio `SkipClientIDCheck: true` y Q4_K_M invento una URL de emisor ausente en el prompt; hay que revisar ajustes de autenticacion antes de aceptar inserciones.
- La cuantizacion afecta a la eleccion de identificadores y literales; se recomienda Q8_0 cuando la memoria lo permita.
- El modelo esta especializado en Go y FIM; no se documentan capacidades multilingues ni de proposito general.
- La longitud de contexto no esta documentada en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso en produccion requiere validacion humana de las sugerencias por la tasa de errores observada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- LoRA v0.4.0: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.4.0
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/tree/v0.4.0
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/tree/v0.4.0
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/blob/main/SHA256SUMS
- Version anterior v0.3.0: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.3.0
- Coleccion 7B: https://huggingface.co/collections/OpenInline/openinline-go-fim-7b-6b1dde33d5c4f52b0228a924
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Documentacion: https://docs.openinline.dev/
- Proveedor llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- GitHub: https://github.com/OpenInline/OpenInline
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft
