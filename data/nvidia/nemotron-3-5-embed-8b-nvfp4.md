# nvidia/Nemotron-3.5-Embed-8B-NVFP4

## Resumen

Nemotron-3.5-Embed-8B-NVFP4 es la version cuantizada en NVFP4 del modelo de embeddings multimodales Nemotron-3.5-Embed-8B-BF16, desarrollado por NVIDIA. Se trata de un bi-encoder disenado para recuperacion de informacion (retrieval) multimodal y multilingue: convierte en vectores densos tanto texto como imagenes de paginas de documento, permitiendo busqueda semantica y flujos de RAG sobre corpus que mezclan contenido textual y visual (tablas, graficos, infografias). El modelo parte del instruct model Ministral-3-8B-Instruct-2512-BF16 de Mistral AI como torre de lenguaje.

La arquitectura combina un encoder de vision basado en Pixtral con una torre de lenguaje Ministral3 bidireccional, sumando 8.381.155.328 parametros totales. Soporta un contexto maximo de 32.768 tokens y entrada de imagen con un `longest_edge` por defecto de 1.120 pixeles, ampliable hasta 1.540. La version NVFP4 aplica cuantizacion de 4 bits a pesos y activaciones de las capas lineales del modelo de lenguaje y del encoder de vision, lo que reduce el peso del repositorio a 11 GB y acelera la inferencia en hardware Blackwell.

Su relevancia actual radica en que unifica retrieval de texto e imagen en un unico espacio de embeddings con soporte para 34 idiomas en texto y 18 en imagen, y en que la cuantizacion NVFP4 permite desplegar un modelo de 8B con calidad cercana a BF16 en GPUs con menos memoria. La licencia OpenMDW-1.1 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de vision Pixtral + torre de lenguaje Ministral3 bidireccional) |
| Parametros totales | 8.381.155.328 (8,38B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en pesos y activaciones de capas lineales, formato compressed-tensors; existe version BF16 |
| Idiomas soportados | 34 en texto (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, hinglish, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi); 18 en imagen |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-8B bajo Apache 2.0) |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |
| Entrada | Texto (string) e imagen (RGB); queries solo texto, documentos imagen, texto o imagen + texto |
| Salida | Embedding denso de dimension fija (vector 1D por entrada) |
| Resolucion de imagen | `longest_edge` 1.120 px por defecto, hasta 1.540 px |
| Tamano del repositorio | 11,0 GB |
| Pipeline | visual-document-retrieval |

## Arquitectura y entrenamiento

El modelo es un bi-encoder multimodal: un encoder de vision de tipo Pixtral procesa la imagen de la pagina del documento y una torre de lenguaje Ministral3 con atencion bidireccional genera la representacion densa. La version NVFP4 no altera la arquitectura, solo cuantiza a 4 bits los pesos y activaciones de las capas lineales del modelo de lenguaje y del encoder de vision, manteniendo el mismo espacio de embeddings que la version BF16 (NVIDIA indica que ambas versiones pueden usarse de forma intercambiable, aunque recomienda validar la calidad de retrieval sobre una muestra representativa antes de cambiar).

El modelo se deriva del instruct model Ministral-3-8B-Instruct-2512-BF16, sobre el que se realiza el entrenamiento de retrieval contrastivo para alinear queries textuales con documentos en texto e imagen. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset; esa informacion se remite al informe tecnico (arXiv:2612.02850). La evaluacion cubre 34 idiomas en texto y 18 en imagen, lo que sugiere un dataset de entrenamiento multilingue amplio, aunque no se especifican los porcentajes por idioma ni si hubo etapas de RLHF o DPO (no disponible).

## Capacidades

- Generacion de embeddings densos para retrieval multimodal: texto, imagen de pagina y combinacion imagen + texto.
- Recuperacion de documentos visuales con tablas, graficos e infografias (pipeline `visual-document-retrieval`).
- Busqueda semantica multilingue en 34 idiomas para texto y 18 para imagen.
- Soporte de RAG y flujos de RAG agentico sobre corpus heterogeneos (texto + paginas escaneadas).
- Compatibilidad con vLLM y transformers para servir embeddings a escala.
- Interoperabilidad de embeddings entre la version NVFP4 y la BF16 (mismo espacio vectorial).
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso; su salida es exclusivamente un vector por entrada.

## Casos de uso

- RAG sobre documentacion corporativa escaneada: se vectorizan las paginas como imagen y el usuario consulta en texto; el modelo recupera la pagina relevante sin necesidad de OCR previo, gracias al encoder de vision Pixtral.
- Busqueda semantica en bases de conocimiento multilingues: con soporte para 34 idiomas en texto, un mismo indice vectorial sirve consultas en espanol, arabe o japones sobre documentos en otros idiomas.
- Atencion al cliente con base de conocimiento visual: recuperacion de fragmentos de manuales, facturas o capturas de pantalla para alimentar un LLM generativo en un pipeline RAG de dos etapas.
- Analisis de informes financieros: las tablas y graficos de los PDFs se indexan como imagen y se recuperan por similitud semantica con la consulta del analista, sin depender de parsers de tablas fragiles.
- Motor de busqueda interno para intranets: indexacion de wikis, presentaciones y PDFs mixtos en un unico espacio de embeddings, con despliegue en vLLM sobre GPUs Blackwell para baja latencia.
- Deduplicacion y clustering de documentos: los embeddings permiten agrupar paginas o secciones semanticamente equivalentes en corpus grandes, incluyendo contenido visual.
- Filtrado previo en pipelines de agentes: como etapa de retrieval barata antes de invocar un LLM mayor, reduciendo coste por consulta en sistemas de pregunta-respuesta sobre corpus extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico (arXiv:2612.02850) para los detalles de evaluacion, pero no incluye tablas de metricas (nDCG, Recall@k, etc.) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 11 GB en disco; en memoria se requiere espacio adicional para activaciones y el encoder de vision, por lo que se recomienda un minimo de 16-24 GB de VRAM para servir el modelo con comodidad.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50xx) para aprovechar el tipo de dato NVFP4 de forma nativa; en GPUs Hopper (H100) o Ada (RTX 4090) la cuantizacion puede ejecutarse pero sin la aceleracion completa del formato.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con margen ajustado; la version BF16 requiere bastante mas memoria.
- Opciones de despliegue: transformers, vLLM (soporte explicito en los tags) y ecosistema compressed-tensors; llama.cpp y Ollama no estan indicados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-8B-NVFP4 | 8,38B | 32.768 | Texto + imagen | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| Nemotron-3.5-Embed-8B-BF16 | 8,38B | 32.768 | Texto + imagen | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| Nemotron-3.5-Embed-1B-NVFP4 | 1B (aprox.) | no disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| Nemotron-3.5-Embed-1B-BF16 | 1B (aprox.) | no disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face (NVIDIA) |

La model card solo referencia las variantes de la propia familia Nemotron 3.5 Embed (1B y 8B, en BF16 y NVFP4); no se proporcionan datos de rendimiento frente a modelos de otros fabricantes, por lo que la comparacion cuantitativa con alternativas externas no esta disponible.

## Limitaciones y advertencias

- Las queries solo admiten entrada de texto; no se pueden lanzar consultas basadas en imagen.
- La resolucion de imagen esta limitada a 1.540 px en el lado mayor; documentos de muy alta resolucion pueden perder detalle.
- El contexto maximo es de 32.768 tokens, insuficiente para documentos muy extensos sin troceado previo.
- Los idiomas evaluados son 34 en texto y 18 en imagen; el rendimiento fuera de esas listas no esta garantizado.
- Riesgo de sesgo heredado de los datos de entrenamiento del modelo base Ministral-3-8B y del corpus de retrieval; la model card no detalla analisis de sesgos.
- La cuantizacion NVFP4 puede degradar ligeramente la calidad de retrieval frente a BF16; NVIDIA recomienda validar sobre una muestra representativa antes de sustituir una version por otra.
- Licencia OpenMDW-1.1 para el modelo y Apache 2.0 para el modelo base; conviene revisar los terminos de OpenMDW-1.1 antes de un despliegue comercial.
- No es un modelo generativo: no debe usarse para responder preguntas directamente, solo para recuperar.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Version BF16 8B: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Version NVFP4 1B: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-NVFP4
- Version BF16 1B: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Informe tecnico: https://arxiv.org/abs/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
