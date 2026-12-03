# tomas123123/Dongfangshuo-NSFW-Novel-27B-Q6-ninfer-v3

## Resumen

Dongfangshuo-NSFW-Novel-27B-Q6-ninfer-v3 es un contenedor de cuantización nativa en formato NInfer v3 del modelo Dongfangshuo-Qwen3.8-27B-NSFW-Novel, un ajuste fino de 27.320.697.856 parámetros especializado en novela adulta en chino y roleplay, derivado de la base abliterated Huihui-Qwen3.8-27B-abliterated. El autor del contenedor es tomas123123, que no ha reentrenado ni modificado los pesos: solo ha convertido 1:1 los tensores BF16 del repositorio original a un formato empaquetado con precisiones mixtas por tensor, verificado en una única tarjeta RTX 3090 (sm_86).

El modelo subyacente emplea la arquitectura híbrida de Qwen3.5-27B: 64 capas, de las que 16 son de atención completa y 48 son GDN (atención lineal), con 5120 dimensiones ocultas, 24 cabezas de consulta y 4 cabezas KV. La ventana lógica de contexto es de 262.144 tokens, aunque en esta cuantización Q6 el autor solo garantiza 114.688 tokens (112K) residentes en VRAM en una GPU de 24 GB. Se le ha añadido externamente una cabeza MTP (multi-token prediction) de una capa y unos 0,42 B de parámetros para decodificación especulativa.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de cuantización nativa por tensor con precisiones heterogéneas (q4/q5/q6/q8) que logra 5,97 bits por parámetro y 19,01 GiB de peso total; por otro, expone las limitaciones de un modelo de nicho sin alineación de seguridad, con soporte real solo en chino, sin componente de visión y con un bug conocido en el modo de razonamiento que obliga a desactivarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-27B híbrida: 64 capas (16 de atención completa + 48 GDN de atención lineal), hidden 5120, 24 cabezas / 4 KV, `full_attention_interval=4` |
| Parametros totales | 27.320.697.856 (27,32 B), incluyendo ~0,42 B de la cabeza MTP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 lógica; 114.688 (112K) residente en VRAM en RTX 3090 con esta cuantización |
| Tipos de cuantizacion | Contenedor con precisiones mixtas: q6_g64_fp16, q5_g64_fp16, q8_g32_fp16, q4_g64_fp16, bf16 y fp32; 5,97 bit/parámetro efectivos |
| Idiomas soportados | Chino (principal) e inglés (capacidad de la base) |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`, magia `NINFER` + 0x00 + 0x03, 787 objetos); no es safetensors ni GGUF |
| Tamano del archivo | 20.408.222.208 bytes (19,01 GiB) |
| Modelo base | dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-Novel (BF16 safetensors, 50,1 GiB) |
| Componentes | `text` + `mtp`; sin componente de visión |
| Libreria / motor | NInfer v3; servidor `ninfer-serve-86.exe` v0.11.0 (kvmem, sm_86) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5-27B, un transformer híbrido que alterna capas de atención completa con capas GDN (atención lineal con estado recurrente). De las 64 capas, 16 usan atención completa y 48 usan GDN, siguiendo un patrón de intervalo de 4. Incorpora 24 cabezas de consulta y 4 cabezas KV, vocabulario de 248.320 entradas y capacidad posicional de 262.144 tokens. La cadena de derivación es: Qwen3.5-27B (base) → Huihui-Qwen3.8-27B-abliterated (eliminación de rechazos) → Dongfangshuo-Qwen3.8-27B-NSFW-Novel (ajuste fino para novela adulta) → este contenedor Q6.

El contenedor no introduce ningún entrenamiento nuevo: no hay datos adicionales, ni microajuste, ni alineación por instrucciones, ni medición de tasas de rechazo. La conversión reasigna precisiones por tipo de tensor según una receta declarada (`recipe-dongfangshuo-novel-q6-native-mtp.py`): las proyecciones gate-up del MLP (11,409 B de parámetros) van en q6_g64; las salidas de atención, down del MLP y salidas GDN (11,325 B) en q5_g64; el vocabulario, la cabeza de salida y la cabeza MTP (2,967 B) en q8_g32; las proyecciones de entrada de GDN y atención (1,594 B) en q4_g64; y todas las normas, `A_log`, `dt_bias` y convoluciones GDN se mantienen en bf16 o fp32. La única diferencia respecto al contenedor Q4 de la misma serie es la precisión de las gate-up del MLP (q6 frente a q4). La cabeza MTP se toma de un repositorio externo (HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-FastMTP-32K.gguf, 903.453.952 bytes) porque el modelo original no la incluye.

## Capacidades

- Generación de texto narrativo en chino: especialización declarada en novela larga, web novel y continuación de texto con coherencia de estilo.
- Roleplay conversacional multi-turno en chino e inglés.
- Escritura creativa para adultos sin censura (modelo abliterated y ajustado para contenido NSFW).
- Decodificación especulativa mediante cabeza MTP externa, con tasas de aceptación medidas de hasta el 92,6 % en continuación de texto con n-gramas disponibles.
- Razonamiento en modo thinking: técnicamente presente en la arquitectura, pero con un bug conocido en esta variante Novel que desaconseja su uso.
- Capacidad multilingüe limitada a chino e inglés; no se declaran otros idiomas.
- Sin soporte de visión: el contenedor no incluye el `mmproj` del repositorio original.
- Sin soporte declarado de tool calling ni function calling en la model card.
- Sin soporte declarado de uso como agente multi-paso.

## Casos de uso

- Continuación de novela larga en chino: el modelo mantiene contexto de hasta 112K tokens residentes en una RTX 3090, suficiente para arrastrar decenas de capítulos y conservar personajes, tramas y estilo. Es el caso de uso principal declarado por el autor.
- Generación de web novel por capítulos: con decodificación a 176,7 t/s en continuación con contexto de 1.080 tokens, permite producir capítulos de más de mil caracteres en pocos segundos, adecuado para flujos de publicación seriada.
- Roleplay adulto conversacional: la ventana larga y la ausencia de rechazos permiten mantener sesiones de角色 con memoria extensa; requiere cliente compatible con la API OpenAI (`/v1`).
- Prototipado de motores de inferencia: el contenedor sirve como banco de pruebas para NInfer v3, decodificación especulativa MTP y gestión de KV en VRAM (KVMem), con cifras de prefill y decode publicadas.
- Investigación sobre cuantización por tensor: la asignación de precisión documentada (q4/q5/q6/q8 por tipo de tensor) y el peso de 5,97 bit/parámetro permiten estudiar el compromiso calidad/tamaño en arquitecturas híbridas con atención lineal.
- Evaluación de seguridad y alineación: al ser un modelo sin alineación, sirve como referencia para medir tasas de rechazo, sesgos y contenido dañino en pipelines de red teaming, siempre dentro de marcos legales y éticos.
- Despliegue local en una sola GPU de consumo: con 19,01 GiB de pesos y 3,72 GiB de runtime para 112K de contexto, cabe en tarjetas de 24 GB, lo que facilita entornos de investigación sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo proporciona métricas de inferencia medidas en una RTX 3090 de 24 GB con `--no-thinking`, MTP draft 8 y modo adaptativo:

| Carga | Decode | Notas |
|---|---|---|
| Continuación con 1.080 tokens de contexto, 1.030 caracteres generados | 176,7 t/s | Aceptación especulativa del 92,6 % (n-gramas 904/930, 62 rondas) |
| Arranque en frío con 90 tokens de contexto | 21–24 t/s | Aceptación especulativa del 16–25 % |
| Prefill con 1.080 tokens de contexto | 703 t/s | Inferior al bloque Q5 GGUF (1.020 t/s) por las gate-up en Q6 |
| Prefill con 40.699 tokens de contexto | 707 t/s | Medido en ventana de 64K |

Comparación directa del autor: el mismo peso en formato Q5_K_M GGUF con llama.cpp rinde 40,7 t/s en la misma tarea de continuación, frente a los 176,7 t/s de este contenedor.

## Requisitos de hardware

- VRAM para pesos: 19,01 GiB (20.408.222.208 bytes) solo para el archivo; con runtime y KV se necesita una GPU de 24 GB para la ventana de 112K.
- GPU validadas: únicamente RTX 3090 (sm_86) en una sola tarjeta. Ada (sm_89) y Blackwell (sm_100) no están verificadas por el autor.
- Ventanas medidas en RTX 3090 de 24 GB con KV k8v4 y MTP activo: 65.536 tokens (runtime 3,49 GiB, 1,45 GiB libres, estable con 40.699 tokens reales), 81.920 (2,92 GiB, requiere `--cuda-graph-allowance-mib 320`), 98.304 (3,34 GiB, 626 MiB libres), 114.688 (3,72 GiB, 240 MiB libres, configuración actual). 122.880 y 131.072 no arrancan por falta de 143–350 MiB.
- La cuantización Q8 de la misma serie (~27 GiB) no cabe en 24 GB. Para contextos de 200K residentes hay que usar el contenedor Q4 de la serie (16,35 GiB).
- Despliegue: exclusivamente mediante el servidor NInfer (`ninfer-serve-86.exe` v0.11.0), disponible en el repositorio Ambolio/ninfer-4090-windows. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- La cabeza MTP consume unos 1,9 GiB adicionales de runtime de dispositivo, lo que impide abrir pools de 200K en 24 GB.
- Flags sin beneficio medido en este contenedor: `--lm-head-q4`, `--embedding-q4`, `--mlp-a8-decode` (rinden 24–32 t/s, peor que la configuración por defecto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Este contenedor (Q6 NInfer v3) | 27,32 B | 262.144 lógica; 112K residente en 24 GB | NInfer v3, Apache-2.0 | Hugging Face, 39 descargas, 0 likes |
| Dongfangshuo-NSFW-Novel-27B-Q4-ninfer-v3 | 27,32 B (misma base) | 262.144 lógica; 200K residente en 24 GB | NInfer v3, Apache-2.0 | Hugging Face, mismo autor |
| Dongfangshuo-Qwen3.8-27B-NSFW-Novel (BF16) | 27,32 B | 262.144 | Safetensors BF16 (50,1 GiB) + LoRA + GGUF, Apache-2.0 | Hugging Face, repositorio original |
| Huihui-Qwen3.8-27B-abliterated | 27,78 B (incluye torre de visión) | 262.144 | Safetensors, licencia no indicada en la información disponible | Hugging Face |
| Qwen3.5-27B (base) | ~27 B | 262.144 | Safetensors, licencia no indicada en la información disponible | Hugging Face |

No se dispone de comparativas de calidad (benchmarks) frente a estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, formato y disponibilidad.

## Limitaciones y advertencias

- Contenido NSFW: modelo para adultos (18+), restringido a usos legales según la jurisdicción del usuario; prohibido para contenido con menores o cualquier fin ilícito.
- Sin alineación de seguridad: es un modelo abliterated y ajustado sin medición de tasas de rechazo; no debe desplegarse en aplicaciones de cara al público sin filtros externos.
- Bug conocido en modo thinking: la variante Novel no cierra correctamente las etiquetas think y puede volcar el cuerpo del texto dentro del bloque de razonamiento, dejando la respuesta vacía; en 9 reproducciones el autor observó varios retornos de 0 caracteres. Se recomienda desactivar el modo thinking.
- Idiomas: solo chino e inglés; el rendimiento en castellano no está evaluado y previsiblemente será deficiente.
- Sin visión: el contenedor no incluye el `mmproj` del modelo original, aunque el repositorio base sí lo tenga.
- Hardware no validado fuera de sm_86: Ada y Blackwell no han sido probadas; el motor es específico de la arquitectura y no hay alternativa de despliegue.
- Calidad de la cuantización no medida: no se ha calculado la diferencia de distribución (rel_l2) frente al BF16 original; solo se garantiza la recodificación 1:1 de tensores.
- Contexto efectivo limitado en la práctica: aunque la ventana lógica es de 262.144, en 24 GB solo caben 112K residentes; usar KVMem para superarlo implica tráfico PCIe por token y una caída de velocidad de un orden de magnitud.
- Repetición y estilo: el motor no soporta `repeat_penalty`; se sustituye por presencia 0,35 y frecuencia 0,3, lo que puede alterar el estilo respecto a la receta original del autor (1,10–1,15).
- Licencia Apache-2.0 declarada, pero el uso comercial de contenido NSFW puede contravenir términos de plataformas y legislaciones locales; revisar antes de producción.
- Advertencia de procedencia: el autor del contenedor no es el autor del modelo base y declara el producto "AS IS", sin garantías.

## Enlaces

- Repositorio Hugging Face de este contenedor: https://huggingface.co/tomas123123/Dongfangshuo-NSFW-Novel-27B-Q6-ninfer-v3
- Contenedor Q4 de la misma serie: https://huggingface.co/tomas123123/Dongfangshuo-NSFW-Novel-27B-Q4-ninfer-v3
- Modelo base (Dongfangshuo-Qwen3.8-27B-NSFW-Novel): https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-Novel
- Base abliterated (Huihui-Qwen3.8-27B-abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Arquitectura base (Qwen3.5-27B): https://huggingface.co/Qwen/Qwen3.5-27B
- Cabeza MTP externa (HauhauCS FastMTP-32K): https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-FastMTP-32K.gguf
- Motor NInfer para Windows/sm_86: https://github.com/Ambolio/ninfer-4090-windows
