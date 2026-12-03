# tomas123123/Dongfangshuo-NSFW-Novel-27B-Q4-ninfer-v3

## Resumen

Dongfangshuo-NSFW-Novel-27B-Q4-ninfer-v3 es un contenedor de pesos cuantizados en formato propietario NInfer v3, publicado por el usuario tomas123123, que convierte a Q4 el modelo Dongfangshuo-Qwen3.8-27B-NSFW-Novel del autor dongfangshuo. No se trata de un modelo reentrenado: el repositorio solo contiene la conversión de formato y la validación en hardware real, sin nuevos pesos, sin motor de inferencia y sin scripts de arranque. El objetivo declarado es permitir que un modelo de 27.320.697.856 parámetros quepa íntegramente en una única GPU de 24 GB con una ventana de contexto lógica de 262.144 tokens.

El modelo subyacente es un transformer híbrido basado en la arquitectura Qwen3.5-27B: 64 capas compuestas por 16 capas de atención completa y 48 capas de atención lineal GDN, con un intervalo de atención completa de 4, hidden de 5120, 24 cabezas de atención y 4 cabezas KV, y un vocabulario de 248.320 tokens. Sobre esa base se ha aplicado un proceso de eliminación de rechazo (abliteración) mediante Huihui-Qwen3.8-27B-abliterated y un ajuste fino orientado a novela adulta en chino. El contenedor Q4 añade además una cabeza MTP (multi-token prediction) de aproximadamente 0,42 B de parámetros procedente de un repositorio externo, ya que el modelo original no la incluye.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización nativa a 5,14 bits por parámetro con asignación de precisión por tipo de tensor, que consigue mantener 206.336 tokens de caché KV en memoria de vídeo en una RTX 3090; por otro, ejemplifica el ecosistema de modelos sin censura orientados a nichos muy concretos, con las implicaciones legales y de seguridad que ello conlleva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-27B híbrida: 64 capas (16 de atención completa + 48 de atención lineal GDN), hidden 5120, 24 cabezas / 4 KV |
| Parámetros totales | 27.320.697.856 (27,32 B), incluida la cabeza MTP de ~0,42 B |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens lógicos; pool KV residente en GPU de 206.336 tokens |
| Tipos de cuantización | Contenedor nativo NInfer v3 con mezcla q4_g64_fp16 (128 tensores), q5_g64_fp16 (192), q8_g32_fp16 (7), bf16 (360) y fp32 (96); 5,14 bits/parámetro efectivos |
| Idiomas soportados | Chino (principal) e inglés (capacidad heredada de la base) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3, magia `NINFER` + 0x00 + 0x03, 787 objetos); no compatible con safetensors, GGUF ni otros formatos estándar |
| Tamaño del archivo | 17.556.095.488 bytes (16,35 GiB) |
| Componentes | `text` + `mtp`; sin torre visual (no procesa imágenes) |
| SHA256 del archivo principal | `aa23486f5d41a689ac9d2d62b4f8b60025d3d1275ac2587a7f1a12a2c0315b7b` |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5-27B, un transformer híbrido que intercala capas de atención completa con capas de atención lineal GDN (gated delta network) según un patrón de intervalo 4: una capa de atención completa por cada cuatro capas lineales. Esta combinación reduce el coste de cómputo y memoria del contexto largo frente a un transformer denso convencional, manteniendo la capacidad de recuperación de información a distancia. La ventana lógica es de 262.144 posiciones.

El proceso de entrenamiento del modelo base no está documentado en la información disponible: no se especifica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Lo que sí se detalla es la cadena de derivación: Qwen3.5-27B → Huihui-Qwen3.8-27B-abliterated (eliminación de rechazo, 27,78 B con torre visual) → Dongfangshuo-Qwen3.8-27B-NSFW-Novel (ajuste fino para novela adulta en chino, publicado en BF16 safetensors en 7 fragmentos, 50,1 GiB, más LoRA y GGUF). El contenedor Q4 se obtiene por conversión 1:1 de los tensores BF16, sin nuevos datos, sin microajuste, sin alineación de instrucciones y sin remedición de la tasa de rechazo.

La innovación técnica del contenedor es la asignación de precisión por tipo de tensor: las proyecciones gate-up del MLP y las proyecciones de entrada de GDN y atención se codifican a q4_g64_fp16 (13,002 B en 6,433 GiB); las salidas de atención, las proyecciones down del MLP y las salidas GDN a q5_g64_fp16 (11,325 B en 6,921 GiB); el vocabulario, la cabeza de salida y la cabeza MTP a q8_g32_fp16 (2,967 B en 2,936 GiB); y todas las normas, los parámetros `A_log`, `dt_bias` y convoluciones GDN se mantienen en bf16 o fp32. La cabeza MTP se toma de un GGUF externo de 903.453.952 bytes con sha256 `115e618e…b8968b` y se usa para decodificación especulativa con 8 tokens de borrador.

## Capacidades

- Generación de texto narrativo en chino, orientada a novela larga, web novel y roleplay adulto.
- Continuación de texto con contexto muy largo: la ventana lógica de 262.144 tokens permite mantener arcos narrativos completos en memoria.
- Decodificación especulativa mediante cabeza MTP con 8 tokens de borrador, que acelera la generación en el motor NInfer.
- Conversación multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Capacidad de inglés heredada de la base Qwen, sin ajuste específico documentado.
- Sin capacidades de visión: el contenedor no incluye torre visual aunque el modelo ascendente la tenga.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de razonamiento multi-paso o modo agente.
- Modo de razonamiento (etiquetas think) presente en la arquitectura pero desaconsejado: el autor indica que la versión Novel tiene un fallo conocido con CoT activado.

## Casos de uso

- Continuación de novela adulta en chino: el modelo está ajustado específicamente para este dominio y el pool de 206.336 tokens residente en GPU permite mantener capítulos completos y tramas anteriores en contexto sin fragmentar la narración.
- Roleplay conversacional de larga duración: la ventana lógica de 262.144 tokens y el modo sin razonamiento permiten respuestas directas en personaje, con latencia de 31,3 t/s en decodificación sobre una RTX 3090.
- Generación de ficción serializada en producción editorial: el contenedor cabe en una sola GPU de 24 GB, lo que abarata el despliegue en estaciones de trabajo frente a alternativas BF16 que requieren 50 GiB o más.
- Prototipado de motores de inferencia propietarios: sirve como banco de pruebas para el motor NInfer v3 y su formato de contenedor, con provenance verificable en la cabecera JSON.
- Investigación sobre cuantización mixta: la asignación documentada por tipo de tensor y el dato de 5,14 bits/parámetro permiten estudiar el impacto de distintas precisiones en la calidad narrativa.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse íntegramente en una GPU consumer y con pesos locales, el contenido generado no sale del equipo.
- Evaluación comparativa de formatos: la existencia de una variante Q6 del mismo modelo permite contrastar calidad y velocidad frente a la Q4 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia realizadas por el autor en una RTX 3090 de 24 GB con KV k8v4, modo sin razonamiento y MTP con 8 tokens de borrador:

| Métrica | Valor medido |
|---|---|
| Pool KV residente en GPU | 206.336 tokens (3.224 páginas) |
| Ventana lógica | 262.144 tokens |
| Memoria de runtime | 6,05 GiB; libres 608 MiB |
| VRAM total ocupada | 23.238 MiB (GPU1, lado limpio) |
| Decodificación (90 tokens de contexto, 484 caracteres) | 31,3 t/s |
| Prefill en contexto corto | 147 t/s |
| Prefill con 20.370 tokens de contexto | 1.098 t/s |
| Comportamiento en contexto largo | respuesta normal, sin errores 429 ni truncamiento |

## Requisitos de hardware

- VRAM estimada: 23.238 MiB medidos en RTX 3090 para el pool completo de 206.336 tokens; el archivo pesa 16,35 GiB y el runtime consume 6,05 GiB adicionales.
- GPU validadas: únicamente RTX 3090 (sm_86) en configuración de una sola tarjeta. Arquitecturas Ada (sm_89) y Blackwell (sm_100) no están verificadas.
- Cabe en GPU consumer de 24 GB: sí, con el margen justo (608 MiB libres) y siempre que se reserve el flag `--cuda-graph-allowance-mib 320`, que libera unos 180 MiB adicionales necesarios para arrancar el pool de 200K.
- Alternativa con menos VRAM: reducir `--kv-capacity` por debajo de 206.336, a costa de perder contexto residente.
- Motor de despliegue: exclusivamente NInfer v3, binario `ninfer-serve-86.exe` v0.11.0 (kvmem, sm_86), disponible en el repositorio Ambolio/ninfer-4090-windows. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Endpoint: servidor compatible con la API de OpenAI en `http://127.0.0.1:19200/v1`, modelo `dongfangshuo-novel-q4`.
- Throughput y latencia: 31,3 t/s de decodificación y 1.098 t/s de prefill con 20.370 tokens de contexto, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongfangshuo-NSFW-Novel-27B-Q4-ninfer-v3 (este) | 27,32 B | 262.144 lógicos / 206.336 residentes | `.ninfer` (NInfer v3) | Apache 2.0 | Hugging Face, 39 descargas |
| Dongfangshuo-NSFW-Novel-27B-Q6-ninfer-v3 | 27,32 B | 112K residentes constantes | `.ninfer` (NInfer v3) | Apache 2.0 | Hugging Face, mismo autor de conversión |
| dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-Novel (original) | 27,78 B con torre visual | 262.144 | safetensors BF16 (50,1 GiB) + LoRA + GGUF | no disponible en la información | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated (base) | 27,78 B | 262.144 | safetensors | no disponible en la información | Hugging Face |

La comparación con modelos de propósito general de tamaño similar no está disponible en la información proporcionada, ya que este contenedor está especializado en un dominio muy concreto y su formato propietario impide la ejecución en los motores estándar usados habitualmente para comparar.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está entrenado para generar material NSFW y su uso debe restringirse a mayores de 18 años y a jurisdicciones donde ese contenido sea legal. No debe emplearse para material con menores ni para fines ilícitos.
- Sesgos: no se ha realizado ninguna evaluación de sesgos, toxicidad ni tasas de rechazo. Al ser un modelo abliterado, carece de las capas de rechazo del modelo original.
- Alucinación: no se han publicado mediciones de veracidad factual; en un modelo de ficción el riesgo es estructural y debe asumirse en cualquier uso que requiera precisión.
- Fallo conocido con razonamiento activado: la versión Novel presenta etiquetas think sin cerrar y puede escribir el cuerpo del texto dentro del bloque de razonamiento, dejando la respuesta visible vacía. El autor recomienda desactivar el modo de razonamiento.
- Dependencia de un motor propietario: los pesos solo se ejecutan con NInfer v3. No hay conversión a GGUF ni a safetensors en este repositorio, lo que limita la portabilidad y la integración con herramientas estándar.
- Validación de hardware incompleta: solo se ha probado en RTX 3090 (sm_86) de una sola tarjeta; no hay datos para GPUs Ada o Blackwell.
- Diferencia de distribución no medida: el autor no ha cuantificado la divergencia entre el contenedor Q4 y los pesos BF16 originales (no se ha calculado rel_l2); solo garantiza la recodificación 1:1 de los tensores.
- Parámetros de muestreo adaptados: el motor no soporta `repeat_penalty`, por lo que se sustituye por `presence_penalty 0.35` y `frequency_penalty 0.3`. La receta original pedía 1,10–1,15; los valores 0,9/0,5 son más agresivos contra la repetición pero degradan el estilo.
- Licencia: Apache 2.0 permite uso comercial, pero el autor del modelo ascendente no participa en esta conversión y no asume responsabilidad sobre las salidas. El contenido generado puede estar sujeto a obligaciones legales adicionales según la jurisdicción.
- Idiomas: el ajuste está orientado al chino; el rendimiento en castellano no está documentado y previsiblemente será inferior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tomas123123/Dongfangshuo-NSFW-Novel-27B-Q4-ninfer-v3
- Variante Q6 del mismo autor de conversión: https://huggingface.co/tomas123123/Dongfangshuo-NSFW-Novel-27B-Q6-ninfer-v3
- Modelo original: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-Novel
- Base abliterada: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Arquitectura base: https://huggingface.co/Qwen/Qwen3.5-27B
- Origen de la cabeza MTP: https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-FastMTP-32K.gguf
- Motor NInfer (Apache 2.0): https://github.com/Ambolio/ninfer-4090-windows
