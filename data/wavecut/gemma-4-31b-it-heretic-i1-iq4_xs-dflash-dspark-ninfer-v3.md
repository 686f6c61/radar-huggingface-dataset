# WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3

## Resumen

Artefacto de inferencia empaquetado para NInfer v3 (y su fork NInfer-all) que combina el modelo Gemma 4 31B instruct en su variante "heretic" (decensurada por abliteración) de coder3101, cuantizado a IQ4_XS por mradermacher, junto con dos drafters para decodificación especulativa: DFlash (entrenado específicamente para esta variante heretic) y DSpark (entrenado para el Gemma 4 31B original de Google). El paquete lo publica WaveCut y está pensado para ejecutarse en GPUs de consumo como la RTX 3090.

El modelo base es Gemma 4 31B instruct, con 60 bloques de anchura 5376 (50 de atención de ventana deslizante y 10 de atención completa) y MLP GeGLU denso de anchura 21.504. La cuantización IQ4_XS reduce el peso a unos 20,3 GB, y los drafters añaden decodificación especulativa por bloques de 16 posiciones para acelerar la generación. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google.

Su relevancia radica en que ofrece una alternativa sin filtros de seguridad (elimina la mayoría de rechazos mediante abliteración) con aceleración especulativa integrada, orientada a despliegues locales en hardware de gama alta de consumo. No obstante, requiere un fork concreto de NInfer y no es compatible con el NInfer upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (60 bloques: 50 sliding-window, 10 full-attention), MLP GeGLU |
| Parametros totales | 31B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (sliding-window de 2.048 posiciones en los drafters; contexto del modelo base no especificado) |
| Tipos de cuantizacion | IQ4_XS (bloques del modelo); Q6_K (token table y tied head); FP32 (normas y escalares); Q8_G32 (proyecciones de los drafters) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a términos de licencia de Gemma 4) |
| Formato de pesos | GGUF (librería ninfer) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 60 bloques con anchura 5376. De esos bloques, 50 usan atención de ventana deslizante y 10 usan atención completa. El MLP es un GeGLU denso de anchura 21.504. El token table y el tied head están en Q6_K, mientras que las normas y escalares de capa están en FP32. Cada matriz del modelo conserva los bloques del GGUF i1-IQ4_XS byte a byte, por lo que no hay recuantización adicional.

La variante "heretic" se obtiene por abliteración sobre Gemma 4 31B instruct de Google, eliminando la mayoría de rechazos. La model card reporta, para el tune BF16 de coder3101, 15 rechazos de 100 prompts de prueba frente a 99 de 100 del modelo de Google, con una divergencia KL de 0,0434 respecto al original. Esos números no se volvieron a medir en este fichero.

El artefacto incluye dos drafters de decodificación especulativa. DFlash tiene cinco capas de anchura 5376 (cuatro de ventana deslizante sobre 2.048 posiciones y una de atención completa), MLP de anchura 10.752 y 64 cabezas de consulta sobre 8 cabezas KV de 128. Lee los estados ocultos del modelo tras los bloques 1, 12, 23, 35, 46 y 57 y redacta un bloque de 16 posiciones (el último token más tokens de máscara) en una pasada por el tied head con soft cap de 30. Sus proyecciones están en Q8_G32 (8 bits, grupos de 32, escalas FP16) y sus normas en BF16. DSpark comparte backbone, fue reentrenado por Hikari07jp a partir del DFlash de z-lab, y añade una cabeza Markov de rango 256 con dos tablas BF16 de 262.144 × 256 que condicionan cada borrador al anterior.

## Capacidades

- Generación de texto en modo instruct (variante it del modelo base).
- Razonamiento y respuesta a instrucciones, presumiblemente con las capacidades heredadas de Gemma 4 31B instruct (no detalladas en la información disponible).
- Sin filtros de seguridad efectivos: responde peticiones que el modelo de Google rechaza, gracias a la abliteración.
- Decodificación especulativa por bloques de 16 posiciones mediante DFlash o DSpark, con carga de un solo drafter por ejecución.
- Compatible con cuantización IQ4_XS y con token table/tied head en Q6_K.
- Capacidades multilingües: no disponible.
- Tool calling, function calling y soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterado frente al original, comparando tasas de rechazo (15/100 frente a 99/100 reportadas) y divergencia KL (0,0434).
- Evaluación de decodificación especulativa: sirve para medir la aceleración que aportan DFlash y DSpark sobre un modelo de 31B en IQ4_XS, comparando throughput con decodificación plana en una RTX 3090.
- Generación de texto sin restricciones de contenido en entornos controlados: útil para pruebas de red teaming o generación de contenido que el modelo de Google rechazaría, siempre con salvaguardas propias delante.
- Desarrollo de pipelines de inferencia local en hardware de consumo: el tamaño de 20,3 GB en IQ4_XS permite cargar el modelo en GPUs con 24 GB de VRAM, como la RTX 3090, usando NInfer-all.
- Experimentación con arquitecturas de drafters: el artefacto incluye dos drafters distintos (DFlash entrenado para la variante heretic y DSpark para el original), lo que permite comparar su comportamiento en la misma carga.
- Benchmarking de cuantización: al conservar los bloques del GGUF byte a byte, es adecuado para evaluar el impacto de IQ4_XS frente a otras cuantizaciones sin recuantización adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta las métricas de abliteración del tune BF16 de coder3101 (15 rechazos de 100 prompts frente a 99 de 100 del modelo de Google, con KL de 0,0434), que no se volvieron a medir en este fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,3 GB en IQ4_XS, por lo que se necesita una GPU con al menos 24 GB de VRAM para cargar el modelo completo con margen para el contexto.
- GPU recomendadas: RTX 3090 (etiqueta explícita del autor), y por extensión GPUs de 24 GB o más como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 (24 GB).
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama master), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no soporta este artefacto.
- Latencia y throughput estimados: no disponible. Los drafters requieren NInfer-all desde el commit `3516fe5e` (PR #517); builds anteriores de master ejecutan el fichero solo con decodificación plana y fallan al arrancar con `--spec dflash` o `--spec dspark`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3 | 31B (denso) | No disponible | Sin benchmarks publicados; 15/100 rechazos (abliteración) | Apache 2.0 (enlace a Gemma 4) | Solo NInfer-all |
| coder3101/gemma-4-31B-it-heretic | 31B (denso) | No disponible | 15/100 rechazos, KL 0,0434 (BF16) | No disponible | Hugging Face |
| google/gemma-4-31B-it | 31B (denso) | No disponible | 99/100 rechazos | Términos Gemma 4 | Hugging Face |
| mradermacher/gemma-4-31B-it-heretic-i1-GGUF | 31B (denso) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (GGUF) |

## Limitaciones y advertencias

- El modelo está abliterado: elimina la mayoría de rechazos y responde peticiones que el modelo de Google rechaza. Es imprescindible colocar salvaguardas propias delante en cualquier despliegue.
- Las métricas de abliteración (15/100 rechazos, KL 0,0434) proceden del tune BF16 de coder3101 y no se volvieron a medir en este fichero IQ4_XS.
- Dependencia estricta de NInfer-all: el NInfer upstream no soporta el artefacto. Los drafters exigen el commit `3516fe5e` o posterior; builds anteriores solo ejecutan decodificación plana y fallan con `--spec dflash` o `--spec dspark`.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a los términos de Gemma 4 de Google; conviene verificar las restricciones de uso comercial aplicables al modelo base.
- La longitud de contexto del modelo base no está especificada en la información disponible; los drafters usan ventana deslizante de 2.048 posiciones.
- Los idiomas soportados no están disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- El autor solicita patrocinio para costear los alquileres de GPU de NInfer-all, lo que indica que el mantenimiento del fork depende de financiación externa.
- El artefacto tiene 222 descargas y 1 like, lo que sugiere una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-i1-GGUF
- Tune heretic de coder3101: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Gemma 4 31B it de Google: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/manateelazycat/Gemma-4-31B-IT-Heretic-Draft-DFlash
- Drafter DSpark: https://huggingface.co/Hikari07jp/DSpark-Gemma-4-31B-draft
- Drafter DFlash de z-lab: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit requerido para drafters: https://github.com/iamwavecut/ninfer-all/commit/3516fe5e3e262c3d3733d5ad1a6222a5e669747a
- PR #517 de NInfer-all: https://github.com/iamwavecut/ninfer-all/pull/517
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Contacto del autor: https://selit.ski/#contact
