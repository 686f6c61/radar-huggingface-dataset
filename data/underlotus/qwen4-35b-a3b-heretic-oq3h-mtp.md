# underlotus/Qwen4-35B-A3B-Heretic-oQ3h-mtp

## Resumen

Qwen4-35B-A3B-Heretic-oQ3h-mtp es una cuantizacion de precision mixta en formato oQh v2 (trellis con rotacion de Hadamard) del modelo darrellbest/Qwen4-35B-A3B-Heretic, una variante "Heretic" (sin censura, etiquetada como uncensored/ARA) del Qwen4-35B-A3B de Qwen. La publica el usuario underlotus y esta pensada para ejecutarse en Apple Silicon mediante la libreria oMLX, no siendo compatible con mlx-lm ni mlx-vlm.

El modelo conserva la torre de vision, la cabeza MTP (multi-token prediction) y una tabla N-gram PLE de 20.480B parametros cuantizada a 4 bits. El conjunto suma 56.823B parametros almacenados en 28.738 GiB (30.86 GB), de los cuales el backbone de lenguaje (35.038B) ocupa 15.527 GiB. Su relevancia radica en permitir ejecutar un MoE de 35B con vision y decodificacion especulativa en memoria unificada de Apple Silicon, a cambio de requerir un runtime especifico (oMLX con soporte oQh v2) y de asumir los sesgos de una variante sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de vision y cabeza MTP; cuantizacion trellis oQh v2 |
| Parametros totales | 56.823B almacenados (35.038B en el backbone de lenguaje, 20.480B en la tabla N-gram PLE, 0.447B vision, 0.859B MTP) |
| Parametros activos | no disponible (el nombre indica A3B, pero la model card no detalla el recuento activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis oQh v2 (t3, t3p5, t4, t6); affine 4/6/8-bit (grupo 32, 64 y 128); BF16; N-gram PLE affine 4-bit grupo 32 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (formato oQh v2 de oMLX; no compatible con mlx-lm ni mlx-vlm) |

## Arquitectura y entrenamiento

Se trata de un transformer MoE de la familia Qwen4 (etiqueta qwen4_moe) con torre de vision y cabeza MTP para decodificacion especulativa. La cuantizacion se realizo con oMLX v0.8.7 usando el formato oQh v2, que emplea codigos trellis con rotacion de Hadamard. Se codificaron 302 tensores trellis fusionados (131.45M tiles) repartidos en t3 (8.053B params, 3.03 bits/param), t3p5 (16.106B, 3.53 bits), t4 (8.053B, 4.03 bits) y t6 (1.439B, 6.02 bits). El resto se almacena en affine 4/6/8-bit y BF16. La calibracion se hizo con oqe_code_multilingual en modo streaming, 640 x 512 tokens, 788 entradas de imatrix y sensibilidad Fisher en streaming.

La tabla N-gram PLE (20.480B parametros, 36.042% del total) se mantiene en affine 4-bit con grupo 32 (5.00 bits/param efectivos, 11.921 GiB). El modelo base es darrellbest/Qwen4-35B-A3B-Heretic, una variante "Heretic" derivada de Qwen/Qwen4-35B-A3B; la model card no documenta los datos de entrenamiento originales ni si hubo RLHF o DPO. El esfuerzo de razonamiento por defecto se restauro a "high" en encoding_qwen4.py y en tokenizer-compat/chat_template.jinja, frente al "xhigh" del upstream.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable: reasoning_effort admite xhigh, high, low y off, y enable_thinking=False desactiva el razonamiento.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con torre de vision conservada.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).
- Soporte multilingue limitado a ingles y chino.
- Variante "Heretic" sin censura (uncensored/ARA), orientada a respuestas sin filtros de seguridad.
- No se documenta soporte de tool calling ni de agentes en la model card.
- Requiere Trust Remote Code por el tokenizer y processor personalizados de Qwen4.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta disenado para ejecutarse con oMLX en Macs con memoria unificada; con 28.74 GiB de huella, encaja en equipos de 36 GB o superiores.
- Analisis de imagenes y documentos con texto: al conservar la torre de vision, permite describir imagenes o extraer informacion de capturas y diagramas junto a una respuesta textual.
- Generacion de codigo sin filtros: la calibracion con oqe_code_multilingual y la naturaleza Heretic lo orientan a tareas de programacion donde se evitan rechazos de contenido.
- Razonamiento multi-paso con control de esfuerzo: el parametro reasoning_effort permite bajar a low u off para reducir latencia en tareas sencillas y subir a high para problemas complejos.
- Decodificacion especulativa para reducir latencia: la cabeza MTP acelera la generacion en cargas interactivas donde la latencia por token es critica.
- Experimentacion en investigacion sobre cuantizacion trellis: el repo documenta la distribucion de bits por tensor, lo que sirve para evaluar el impacto de oQh v2 frente a affine 4-bit o BF16.
- Chat en ingles y chino: util para asistencia conversacional bilingue en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 16.82 GiB (18.06 GB) para backbone + vision + MTP, mas 11.92 GiB (12.80 GB) para la tabla N-gram PLE; total 28.74 GiB (30.86 GB).
- GPU recomendadas: no disponible; el formato oQh v2 esta orientado a Apple Silicon (memoria unificada), no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no se documenta; en Apple Silicon se necesita un equipo con al menos 32 GB de memoria unificada para cargar los 28.74 GiB.
- Opciones de despliegue: exclusivamente oMLX (v0.8.7 o superior con soporte oQh v2); no es compatible con mlx-lm ni mlx-vlm. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requiere activar Trust Remote Code para cargar el tokenizer y processor personalizados.

## Comparativa con modelos similares

| Modelo | Parametros almacenados | Contexto | Formato | Licencia | Memoria | Disponibilidad |
|---|---|---|---|---|---|---|
| underlotus/Qwen4-35B-A3B-Heretic-oQ3h-mtp | 56.823B | no disponible | oQh v2 (oMLX) | Apache 2.0 | 28.74 GiB | Hugging Face, solo oMLX |
| underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp | no disponible | no disponible | oQ4e (oMLX) | Apache 2.0 | 32.80 GiB | Hugging Face, solo oMLX |
| darrellbest/Qwen4-35B-A3B-Heretic | no disponible | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La variante Heretic esta etiquetada como uncensored/ARA: no aplica filtros de seguridad, con el riesgo de generar contenido inapropiado o danino en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas limitados a ingles y chino; no se documenta soporte de espanol.
- Restriccion tecnica fuerte: solo funciona en oMLX con soporte oQh v2; no es portable a mlx-lm, mlx-vlm, llama.cpp, vLLM ni Ollama.
- Requiere Trust Remote Code, lo que implica ejecutar codigo del repositorio al cargar el modelo.
- La cuantizacion trellis a 3-4 bits puede degradar la calidad respecto al modelo en BF16; no se aportan datos de evaluacion.
- Licencia Apache 2.0 heredada del upstream, pero el uso comercial de una variante sin censura puede tener implicaciones legales y de responsabilidad que conviene revisar.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/underlotus/Qwen4-35B-A3B-Heretic-oQ3h-mtp
- Variante oQ4e: https://huggingface.co/underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Modelo upstream (Heretic): https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oMLX (runtime): https://github.com/jundot/omlx
