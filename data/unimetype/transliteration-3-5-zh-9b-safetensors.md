# UnimeType/Transliteration-3.5-zh-9B-Safetensors

## Resumen
UnimeType Transliteration 3.5 `zh-en` 9B es un modelo especializado en transliteracion de Pinyin a chino con ingles embebido, disenado como motor de metodo de entrada (IME) que se ejecuta en el dispositivo. Lo desarrolla UnimeType y parte de un ajuste fino completo (SFT de todos los parametros) sobre `Qwen/Qwen3.5-9B` en precision BF16 sin cuantizar, con 8.953.803.264 parametros y pesos publicados en safetensors (17,9 GB en el repositorio).

El modelo resuelve un problema concreto de productividad: permitir escribir en ASCII limpio y convertir borradores de Pinyin a caracteres chinos sin abandonar el teclado, preservando terminos en ingles, identificadores de codigo, numeros, rutas y URL. Frente a IMEs basados en reglas o en modelos en la nube, apuesta por una inferencia determinista local (`temperature = 0`) y por un protocolo propio, `unimetype-convert-short-v3`, sin tokens de system prompt.

Su relevancia ahora radica en que compite directamente con servicios en la nube: el autor reporta un 87,2% (231/265) en `product-v2/chinese`, por encima del 84,5% declarado para `DeepSeek V4.1 Flash`, ademas de un entrenamiento con cuantizacion consciente (QAT) en 6 bits que reduce el coste de despliegue en Apple Silicon y GGUF manteniendo la fidelidad del BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo texto (tag `qwen3_5_text`), ajuste fino completo del base `Qwen/Qwen3.5-9B` |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenado con QAT de 6 bits (`g=64`, 248 capas lineales); publicados BF16 safetensors, MLX 6-bit y GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Chino (simplificado) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX 6-bit |

## Arquitectura y entrenamiento
Se trata de un transformer de la familia Qwen 3.5 (9B) dedicado exclusivamente a texto y especializado mediante un ajuste fino SFT de todos los parametros sobre el modelo base no cuantizado. El autor denota que el 100% de la capacidad del modelo se dedica al par chino simplificado + ingles, con cobertura de Pinyin difuso (confusion nasal `n/ng`, retroflejo `z/zh`, transposiciones tipicas de escritura rapida) y sin deriva hacia caracteres tradicionales u otros alfabetos.

El entrenamiento incorpora QAT de 6 bits con destilacion KL sobre las 248 capas lineales, de modo que las variantes MLX 6-bit y GGUF de 4 y 8 bits preservan la fidelidad BF16 con una diferencia de NLL de `<= 0.0007`. Ademas, se aplico una tasa de dropout de sugerencias de lattice del 31-34% para que funcione tanto con clientes de escritorio que aportan segmentacion (`seg`) y lattice de palabras `v4` como en clientes moviles sin sugerencias. El protocolo `unimetype-convert-short-v3` usa 0 tokens de system prompt y admite `reconvert` (rechazo de salidas previas via `rejected_outputs`, devolviendo `UNIMETYPE_NO_ALTERNATIVE`) y un `lexicon` personal por usuario.

## Capacidades
- Transliteracion Pinyin a chino simplificado sobre borradores escritos en ASCII, con conversion de frases completas.
- Preservacion de terminos en ingles, identificadores de codigo, numeros, rutas, URL, `@handles` y fragmentos protegidos (`[[UNIMETYPE_PROTECTED_*]]`).
- Espaciado correcto CJK-ASCII/numeros y proteccion de listas ordenadas en Markdown, por ejemplo `1. 确认接口字段`.
- Manejo de Pinyin difuso y errores tipicos de tecleo rapido.
- `reconvert`: reconversion de una frase completa rechazando salidas previas.
- `lexicon` personal: el modelo respeta pistas de vocabulario por usuario.
- Funciona con o sin sugerencias de lattice del cliente (entrenado con dropout del 31-34%).
- Entrada/salida determinista (`temperature = 0`) y sin tokens de system prompt.
- No se indica soporte de tool calling, de agentes ni de capacidades multimodales en la informacion disponible.

## Casos de uso
- **Escritura bilingue en escritorio:** el usuario teclea en ASCII y el modelo convierte Pinyin a chino conservando terminos en ingles y marcado Markdown, lo que encaja con clientes de escritorio que usan `seg` y lattice de palabras `v4`.
- **Edicion de codigo y terminal:** al mantener intactos identificadores, rutas y URL, permite escribir comentarios o cadenas en chino sin romper comandos ni referencias de codigo en IDEs y shells.
- **Entrada movil sin sugerencias:** el dropout de lattice del 31-34% habilita clientes Android o personalizados que no aportan contexto de segmentacion (`--no-hints`).
- **Correccion iterativa de salidas:** con `reconvert` y `rejected_outputs` se puede ofrecer al usuario alternativas secuenciales a una conversion previa, devolviendo `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan.
- **Vocabulario personalizado:** el `lexicon` permite incluir nombres propios, jerga interna o terminologia de producto sin reentrenar el modelo.
- **Aplicaciones creativas con atajos ASCII:** el autor cita Figma, Blender, Photoshop, Overleaf (LaTeX) y juegos con controles WASD, escenarios donde el chino se introduce sin cambiar de teclado.
- **Mensajeria multiproceso:** alternar entre Slack, Mail, WhatsApp o WeChat manteniendo el mismo teclado y convirtiendo solo los borradores Pinyin.

## Benchmarks y rendimiento
Los datos publicados en la model card son evaluaciones deterministas (`temperature = 0`, protocolo `unimetype-convert-short-v3` con `seg` y lattice `v4`) ejecutadas en Apple M5 Pro con MLX 6-bit (`g=64`). La tabla completa aparece truncada en la informacion disponible; se recogen las cifras que el autor menciona en el texto:

| Metrica | Resultado declarado |
|---|---|
| `product-v2/chinese` | 87,2% (231/265), 0 danados |
| Holdout ciego de 268 frases | 89,2% / 89,9% |
| `reconvert` sobre frase completa | 93,2% |
| `lexicon` personal | 92,3% |
| `Qwen3.5-9B` base, umbral de dano en `keep` (/10) | 0 danados declarados por el autor |
| Delta NLL BF16 frente a cuantizado | <= 0,0007 |

Comparacion citada por el autor: supera al servicio en la nube `DeepSeek V4.1 Flash`, con un 84,5% en `product-v2/chinese` frente al 87,2% del modelo. No se han publicado resultados de MMLU, HumanEval ni GSM8K para este modelo en la informacion disponible.

## Requisitos de hardware
- **VRAM para BF16 safetensors:** al tratarse de pesos BF16 de 8.953.803.264 parametros (repositorio de 17,9 GB), la inferencia en BF16 requiere aproximadamente 18 GB de memoria de video mas la sobrecarga de cache KV; encaja con holgura en H100 (80 GB) y A100 (80 GB) y queda ajustada en A100 de 40 GB.
- **Cuantizado:** la variante MLX 6-bit se cifra en 5,7-7,3 GB, y las GGUF Q4_K_M y Q8_0 se distribuyen en el repositorio hermano. El modelo 4B de la misma familia ocupa 2,7-3,4 GB.
- **GPU de consumo:** en BF16 no cabe en tarjetas de 24 GB si se suma la cache KV; para equipos con RTX 4090 (24 GB) resulta mas adecuado el GGUF Q4_K_M o Q8_0. En Apple Silicon se recomienda MLX 6-bit, con latencia P50 declarada de 401 ms en M5 Pro.
- **Opciones de despliegue:** `transformers` (este repositorio), vLLM para safetensors, MLX para Apple Silicon y `llama.cpp` / Ollama / LM Studio con las GGUF. El autor publica un toolkit de inferencia local y Modelfiles de Ollama en GitHub.
- **Latencia:** P50 de 401 ms para el 9B en M5 Pro con MLX 6-bit; la variante 4B declara 197 ms en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formatos |
|---|---|---|---|---|---|
| Transliteration 3.5 zh-en 9B (este) | 8,95B | no disponible | 87,2% en `product-v2/chinese` | Apache 2.0 | safetensors, GGUF, MLX |
| Transliteration 3.5 zh-en 4B | no disponible | no disponible | 2x mas rapido, 0 danados, P50 197 ms en M5 Pro | Apache 2.0 | safetensors, GGUF, MLX |
| Transliteration 3.4 4B (12 idiomas) | no disponible | no disponible | 74,0%, 0 danados | Apache 2.0 | safetensors, GGUF, MLX |
| Transliteration 3.0 (2B / 0.8B, 12 idiomas) | 2B / 0,8B | no disponible | no disponible | Apache 2.0 | safetensors, GGUF, MLX |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | no disponible | safetensors |

## Limitaciones y advertencias
- Cobertura bilingue restringida a chino simplificado e ingles; para japones, hindi, arabe, ruso, griego, vietnamita o diacriticos europeos el autor recomienda la familia 3.0 o 3.4.
- No se documenta la longitud de contexto soportada, algo critico para frases largas o conversaciones multipaso.
- El modelo es determinista y esta disenado para tareas de transliteracion; no se documentan capacidades de razonamiento general, generacion abierta, tool calling o agentes, por lo que no conviene reutilizarlo fuera de su dominio.
- Las cifras de rendimiento proceden del propio autor y se midieron en Apple M5 Pro con MLX 6-bit; el repositorio no detalla una evaluacion independente en BF16 ni en GGUF.
- Las sugerencias de lattice del cliente mejoran la conversion; aunque existe entrenamiento sin sugerencias (dropout 31-34%), el autor no publica cifras detalladas del comportamiento sin hints.
- Licencia Apache 2.0 permite uso comercial, pero el base `Qwen/Qwen3.5-9B` debe verificarse por separado en cuanto a sus condiciones.
- Riesgo de alucinacion o sustitucion indebida de terminos en ingles no documentado; para entornos sensibles conviene aplicar listas de proteccion (`[[UNIMETYPE_PROTECTED_*]]`).

## Enlaces
- Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local y spec short-v3 (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo (Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicacion: https://unimetype.com/download
- Web del autor: https://unimetype.com/
- Variante MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Variante 4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Familia 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B
