# VisualInference/Soma-1X-lite-MLX-6bit

## Resumen

Soma-1X-lite-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon del modelo vision-lenguaje Soma-1X-lite de AminiTech, un fine-tune de Qwen3.5-2B orientado especificamente al parseo de documentos. El modelo convierte la imagen de una pagina en bloques de layout en orden de lectura, con etiquetas, cajas delimitadoras, tablas en HTML y ecuaciones en LaTeX. Esta build, publicada por VisualInference, usa el formato mlx-vlm y esta pensada para ejecutarse en cualquier Mac con 8 GB de memoria o mas.

El modelo base tiene 2.213.241.664 parametros (aproximadamente 2,2 mil millones) y una licencia Apache 2.0. La cuantizacion afecta solo al modelo de lenguaje (6 bits afines, grupos de 64), mientras que la torre de vision se mantiene en bf16 porque la lectura de texto pequeno depende de ella. El resultado son 2,04 GiB de pesos y un rendimiento, segun el autor, identico caracter por caracter al bf16 en las nueve paginas de prueba.

La relevancia de esta build es practica: permite ejecutar un modelo de OCR y analisis de layout con calidad cercana al original en hardware de consumo Apple, sin GPU dedicada, con una huella de memoria de 3,39 GiB en el peor caso medido (una pagina A4 completa). Ademas incorpora soporte para varias lenguas africanas ademas del ingles, frances y espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-2B (transformer multimodal con torre de vision) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines, grupos de 64 (solo modelo de lenguaje); torre de vision en bf16 |
| Idiomas soportados | en, fr, es, sw, yo, ha, wo, ln, xh, af, rw, ny, sg |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato mlx-vlm (MLX) |

## Arquitectura y entrenamiento

El modelo base Soma-1X-lite es un fine-tune de Qwen3.5-2B, un transformer multimodal con una torre de vision que procesa la imagen de la pagina y un modelo de lenguaje que genera la secuencia de bloques. La salida sigue un formato estructurado: un elemento `<block label="..." box="x0 y0 x1 y1">texto</block>` por cada elemento de la pagina, con coordenadas en una rejilla de 0 a 1000 sobre la imagen. El modelo fue entrenado con un system prompt y una instruccion concretos que se distribuyen sin modificar en este repositorio.

En esta build de cuantizacion, el modelo de lenguaje se comprime a 6 bits afines con grupos de 64, mientras que la torre de vision permanece en bf16. El autor reporta que en nueve paginas de prueba (prosa en ingles, frances, swahili, afrikaans y yoruba, una factura, resultados de laboratorio y tablas con cinco tipografias) la salida greedy es identica caracter por caracter a la del bf16, con diferencias de perdida de +0,0009 ± 0,0014 nats por token frente al original. No se menciona en la informacion disponible el detalle del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Parseo de documentos: convierte una imagen de pagina en bloques de layout en orden de lectura, con etiquetas y cajas delimitadoras.
- OCR y transcripcion de texto impreso y manuscrito.
- Reconocimiento de tablas y salida en HTML.
- Reconocimiento de ecuaciones y salida en LaTeX.
- Analisis de layout (cabeceras, titulos, parrafos, numeros de pagina).
- Comprension de imagen general (lectura y descripcion de contenido visual simple).
- Soporte multilingue en 13 idiomas, con enfasis en lenguas africanas (swahili, yoruba, hausa, wolof, lingala, xhosa, afrikaans, kinyarwanda, chichewa, sango).
- Capacidad de razonamiento opcional mediante etiquetas think en la plantilla de chat, aunque el autor recomienda desactivarla.
- No soporta tool calling ni function calling segun la informacion disponible.
- El modelo rechaza peticiones de codigo o chat general y solicita una pagina como entrada.

## Casos de uso

- Digitalizacion de archivos administrativos: el modelo convierte facturas, formularios y expedientes escaneados en bloques estructurados con coordenadas, lo que permite indexar y buscar el contenido sin OCR tradicional.
- Extraccion de tablas financieras: reconoce tablas y las devuelve en HTML, adecuado para pipelines de contabilidad o auditoria que necesitan datos tabulares estructurados a partir de PDF renderizados.
- Procesamiento de documentacion cientifica: convierte ecuaciones a LaTeX y preserva el orden de lectura, util para alimentar repositorios de articulos o bases de conocimiento tecnicas.
- Digitalizacion de material multilingue africano: al cubrir swahili, yoruba, hausa y otras lenguas, sirve para proyectos de preservacion documental en regiones donde el OCR comercial rinde mal.
- Lectura de manuscritos y notas: la torre de vision en bf16 mantiene la calidad de lectura de texto pequeno y caligrafia, util en archivos historicos o entornos sanitarios.
- Automatizacion local en Mac: al caber en 8 GB de memoria y ejecutarse con mlx-vlm, permite montar un servicio de parseo de documentos en un portatil Apple sin depender de la nube, con 197 tok/s de decodificacion medidos.
- Preprocesado para RAG documental: la salida en bloques con cajas permite trocear paginas de forma semantica antes de generar embeddings, mejorando la recuperacion en sistemas de preguntas y respuestas sobre documentos.

## Benchmarks y rendimiento

El autor publica comparativas entre builds de cuantizacion medidas en un MacBook Pro (M5 Max, 36 GB) con mlx 0.32.5 y decodificacion greedy sobre una pagina A4 sintetica de 1240 x 1754 (3.297 tokens de prompt, unos 320 de salida).

| Build | Pesos | Bits por peso (LM) | Decodificacion | Prompt | Memoria pico (una A4) | Perdida vs bf16 (nats/token) | Texto vs bf16 |
|---|---|---|---|---|---|---|---|
| original bf16 | 4,12 GiB | 16 | 99 tok/s | 3.366 tok/s | 5,24 GiB | referencia (0,0364) | referencia |
| 4bit | 1,60 GiB | 4,5 | 249 tok/s | 4.822 tok/s | 3,04 GiB | +0,021 ± 0,008 | 0,34 % de caracteres difieren |
| 6bit (esta build) | 2,04 GiB | 6,5 | 197 tok/s | 5.099 tok/s | 3,39 GiB | +0,0009 ± 0,0014 | identico |
| 8bit | 2,48 GiB | 8,5 | 161 tok/s | 5.124 tok/s | 3,82 GiB | +0,0002 ± 0,0008 | identico |

No se han publicado resultados de olmOCR-Bench, OmniParse-Bench ni del conjunto CER en lenguas africanas para estas builds; el autor indica que estan pendientes.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,39 GiB de pico para una pagina A4 completa; 2,04 GiB de pesos.
- Hardware recomendado: cualquier Mac con Apple Silicon y 8 GB de memoria o mas (la guia de 8 GB se deriva del pico medido, aunque no se probo en una maquina de 8 GB).
- Medido en: MacBook Pro con M5 Max y 36 GB.
- No esta pensado para GPU NVIDIA; el formato es MLX y requiere Apple Silicon.
- Despliegue: mlx-vlm (libreria mlx), con CLI `mlx_vlm.generate` o API de Python.
- Rendimiento medido: 197 tok/s de decodificacion y 5.099 tok/s de procesamiento de prompt en la build 6bit.
- No hay drafter de decodificacion especulativa porque el modelo original no incluye pesos de prediccion multi-token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soma-1X-lite-MLX-6bit | 2,2 B | no disponible | Parseo de documentos, OCR, layout | Apache 2.0 | Hugging Face (MLX) |
| Soma-1X-lite-MLX-4bit | 2,2 B | no disponible | Igual, menor calidad (0,34 % de caracteres difieren) | Apache 2.0 | Hugging Face (MLX) |
| Soma-1X-lite-MLX-8bit | 2,2 B | no disponible | Igual, calidad identica a bf16, mas lento y pesado | Apache 2.0 | Hugging Face (MLX) |
| Soma-1X-lite (bf16) | 2,2 B | no disponible | Modelo original sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de OCR de otros fabricantes (por ejemplo, variantes de Qwen-VL o modelos especializados de document parsing); esos datos no estan disponibles.

## Limitaciones y advertencias

- Solo procesa documentos: ante peticiones de codigo o chat general, el modelo declina y pide una pagina.
- El formato de bloques no esta garantizado si no se usan el system prompt y la instruccion originales incluidos en el repositorio.
- Riesgo de errores en caracteres especiales: en la prueba con hausa, todas las builds (incluida bf16) pierden las letras con gancho ɓ y ƙ en esa tipografia concreta; es una limitacion del modelo, no de la cuantizacion.
- Las coordenadas de las cajas pueden desplazarse una o dos unidades en la rejilla 0-1000 respecto al bf16.
- El rendimiento y la memoria crecen con el numero de pixeles de la pagina; el autor recomienda renderizar con 1.792 pixeles de lado largo para reproducir los benchmarks.
- Solo se probo en una maquina (M5 Max, 36 GB); la idoneidad en Macs de 8 GB no se verifico empiricamente.
- No hay pesos de prediccion multi-token, por lo que no se puede aplicar decodificacion especulativa.
- No se han publicado resultados en olmOCR-Bench ni OmniParse-Bench para esta build.
- Como todo modelo generativo, puede alucinar contenido o inventar texto en paginas de baja calidad o con tipografias poco comunes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-6bit
- Modelo base: https://huggingface.co/AminiTech/Soma-1X-lite
- Build 4bit: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-4bit
- Build 8bit: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-8bit
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
