# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all

## Resumen

Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all es un artefacto de inferencia para el motor NInfer-all, preparado por WaveCut, que empaqueta en un único fichero `.ninfer` una versión cuantizada en NVFP4 del modelo Tess-4.5-26B-A3B-Prime-heretic. Este modelo es un ajuste derivado de Duckets/Tess-4.5-26B-A3B-Prime, basado a su vez en Tess-4.5-26B-A3B con el LoRA de nokeep ("Prime") fusionado, y que ha sido "descensurado" (eliminación de restricciones de contenido) en la variante heretic.

La arquitectura es un transformer en bucle (looped transformer) con mezcla de expertos (MoE), concretamente el modelo base Inkling 2 Mini, con 26,4B de parámetros totales y 3,4B activos por token. Incorpora además una torre de visión, dos "drafters" para decodificación especulativa (DSpark y DFlash2) y soporte de tool calling, razonamiento y entrada imagen-texto. El único idioma declarado es el inglés.

Es relevante como ejemplo de despliegue altamente optimizado: todas las piezas en un solo fichero de 17,7 GiB, con mezcla de formatos de cuantización (NVFP4, Q8_0, Q8_G32, IQ4_NL, BF16, FP32) para reducir requisitos de memoria manteniendo la torre de visión y los modelos de borrador para acelerar la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped-transformer) con mezcla de expertos, más torre de visión y dos drafters de decodificación especulativa |
| Parametros totales | 26,4B (26.400 millones, modelo base Inkling 2 Mini) |
| Parametros activos | 3,4B por token (MoE) |
| Longitud de contexto | 65.536 tokens (según uso declarado `--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0, MXFP8/Q8_G32, IQ4_NL con cuantización ponderada por entrada, BF16, FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefacto NInfer v3; un fichero de 18.995.885.056 bytes, 17,7 GiB) |

Capas almacenadas: 24 capas, ejecutadas como 48 visitas (las capas centrales 6-17 se recorren tres veces). El fichero contiene 1.241 objetos convertidos: 856 en FP32, 246 en Q8_0, 48 en BF16, 40 en NVFP4, 36 en Q8_G32 y 15 en IQ4_NL.

## Arquitectura y entrenamiento

El modelo base es un transformer en bucle con MoE: 24 capas almacenadas que se ejecutan en 48 visitas, recorriendo las capas centrales (6-17) tres veces. Los expertos enrutados de las capas 0-19 conservan los valores NVFP4 tal cual del checkpoint original; el resto (atención, cabeza, tabla de tokens y expertos de las capas 20-23) se ofrece en Q8_0, mientras que router, convoluciones, controladores de bucle y normalizaciones quedan en FP32. El tamaño total es de 26,4B de parámetros con 3,4B activos.

El artefacto incluye, además del modelo principal, tres componentes auxiliares empaquetados: una torre de visión Q8_0 (346 MB) derivada de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org, un drafter DSpark en IQ4_NL con tablas de Markov en BF16 (373 MB) y un drafter DFlash2 de incoai (`Inkling-2-Mini-DFlash2`) con proyecciones Q8_G32 y convoluciones/codebooks en BF16. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO. El proceso de "decensurado heretic" y la fusión del LoRA Prime se mencionan como parte del linaje del modelo, sin detalles técnicos publicados en la información disponible.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 65.536 tokens.
- Razonamiento y modo de razonamiento (tag `reasoning`).
- Entrada imagen-texto (pipeline `image-text-to-text`) mediante torre de visión dedicada.
- Tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso (según tags `tool-calling` y `reasoning`).
- Decodificación especulativa acelerada mediante dos drafters (DSpark y DFlash2).
- Variante sin censura ("uncensored"/"decensored"), sin filtros de contenido en la respuesta.

No se declaran capacidades de audio ni de otros idiomas distintos del inglés.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de forma extensa gracias a su ventana de 65.536 tokens y su soporte de tool calling, lo que permite consultar sistemas externos (pedidos, inventario) durante la conversación.
- Generación de código en producción: su soporte de function calling y razonamiento lo hace adecuado para integrarse en pipelines de CI/CD como asistente de revisión o generación de parches, con la ventaja de su tamaño activo reducido (3,4B) para latencia contenida.
- Asistentes multimodales con imagen: la torre de visión integrada permite tareas de image-text-to-text, como descripción de capturas o extracción de información de documentos escaneados.
- Agentes autónomos multi-paso: con 65k de contexto y tool calling puede orquestar cadenas de herramientas y mantener estado en tareas largas.
- Investigación sobre inferencia cuantizada: el artefacto es un caso de estudio de cuantización híbrida NVFP4/Q8_0/IQ4_NL combinada con decodificación especulativa, útil para medir impacto de cada técnica.
- Despliegue en una sola GPU de consumo/equipo de gama profesional: al empaquetar modelo, torre de visión y drafters en un solo fichero de 17,7 GiB y ejecutarse sobre NInfer-all, reduce la complejidad de montaje en entornos locales.
- Generación creativa sin restricciones de contenido: la variante heretic (uncensored) está pensada para casos donde se requiere texto sin filtros de seguridad, únicamente en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única referencia de rendimiento es una imagen (`assets/speed-memory.png`) mencionada en la model card sobre velocidad de decodificación y memoria, sin cifras textuales en la información proporcionada.

## Requisitos de hardware

- Memoria para pesos: el fichero `.ninfer` ocupa 17,7 GiB (18.995.885.056 bytes), por lo que se necesita al menos esa cantidad de memoria de GPU o un mecanismo de descarga a RAM/CPU.
- GPU recomendadas: tarjetas NVIDIA con soporte para las versiones CUDA indicadas (imagen Docker `cuda13.4`, o `cuda12.9` para Pascal y Volta, incluida Tesla V100). No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo con CUDA 13.4 y ≥18 GiB de VRAM (por ejemplo RTX 4090/5090 con 24 GB) según el tamaño del artefacto, aunque no se confirma explícitamente en la model card.
- Opciones de despliegue: NInfer-all (rama `master` de `iamwavecut/ninfer-all`, release `2026-12-05.6` o posterior) servido con `ninfer-serve`, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` en Pascal/Volta). El NInfer estándar rechaza el fichero.
- Plataformas: Linux y Windows con GPUs NVIDIA.
- Latencia y throughput: no se proporcionan cifras numéricas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic (base, sin cuantizar) | 26,4B totales / 3,4B activos | No disponible en la ficha | Apache 2.0 (heredado) | Hugging Face |
| WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | Hugging Face (artefacto NVFP4 similar) |
| Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer.all (este) | 26,4B totales / 3,4B activos | 65.536 tokens | Apache 2.0 | Hugging Face, solo NInfer-all |

No se dispone de comparación de benchmarks con modelos equivalentes de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no se declaran capacidades multilingües.
- Sesgos: no se documentan sesgos conocidos en la model card, pero al ser un modelo descensurado/uncensored eliminando restricciones de contenido, es probable que no filtre salidas inapropiadas o dañinas; requiere control de seguridad en producción.
- Riesgo de alucinación: no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Restricciones de licencia: Apache 2.0, por lo que se permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Dependencia crítica del motor: el fichero solo es compatible con NInfer-all (fork de NInfer); las builds estándar de NInfer lo rechazan. Migrar a otras herramientas (llama.cpp, vLLM, TGI) no se indica como posible y, en todo caso, requeriría reempaquetar el modelo.
- El artefacto es experimental (género v3 de NInfer) y el autor advierte de que la rama/release concreta (`2026-12-05.6`) es un requisito mínimo; versiones anteriores no se han probado.
- No se detallan los datos de entrenamiento ni evaluaciones de calidad, por lo que la fiabilidad en tareas críticas no está acreditada.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-all
- Modelo base cuantizado: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo original (Tess-4.5-26B-A3B-Prime): https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Artefacto NVFP4 de referencia: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release concreta: https://github.com/iamwavecut/ninfer-all/tree/2026-12-05.6
- Contacto del autor (patrocinio): https://selit.ski/#contact
