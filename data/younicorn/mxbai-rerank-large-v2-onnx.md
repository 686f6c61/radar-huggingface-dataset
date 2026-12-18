# Younicorn/mxbai-rerank-large-v2-ONNX

## Resumen

`Younicorn/mxbai-rerank-large-v2-ONNX` es una exportación a ONNX del modelo de reranking `mixedbread-ai/mxbai-rerank-large-v2` de Mixedbread, publicada por el usuario Younicorn. El repositorio empaqueta todas las precisiones disponibles en un único espacio (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM en navegador) puede cargarlas directamente sin depender de PyTorch.

El modelo base es un transformer de la familia Qwen2 orientado a ranking de texto (`pipeline_tag: text-ranking`), que puntúa pares consulta-documento para reordenar resultados de búsqueda. La exportación incluye tres precisiones: `fp16` (3.090 MB, GPU), `q4f16` (1.206 MB, GPU, pesos de 4 bits con cómputo fp16) y `q4` (1.632 MB, CPU y WASM, pesos de 4 bits con cómputo fp32). La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual radica en que permite desplegar un reranker de calidad cercana a float32 en entornos sin GPU (CPU/WASM) y en el navegador, con una huella de memoria inferior a 1,6 GB y una fidelidad medida frente al grafo float32 de referencia superior al 96 % en NDCG@10 sobre SQuAD en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16 (4 bits, computo fp16), q4 (4 bits, computo fp32) |
| Idiomas soportados | 100+ idiomas (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, ff, fi, fr, fy, ga, gd, gl, gn, gu, ha, he, hi, hr, ht, hu, hy, id, ig, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lg, li, ln, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, ns, om, or, pa, pl, ps, pt, qu, rm, ro, ru, sa, sc, sd, si, sk, sl, so, sq, sr, ss, su, sv, sw, ta, te, th, tl, tn, tr, ug, uk, ur, uz, vi, wo, xh, yi, yo, zh, zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `mixedbread-ai/mxbai-rerank-large-v2` emplea una arquitectura transformer de la familia Qwen2, tal como indican las etiquetas del repositorio (`qwen2`). Se trata de un modelo de reranking cross-encoder: recibe una consulta y un documento y produce una puntuación de relevancia, en lugar de generar texto libre. El repositorio derivado no aporta información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; todos esos datos figuran como no disponibles en la información proporcionada.

La innovación técnica de esta exportación es la ingeniería de cuantización y empaquetado en ONNX: se publican grafos que conservan la fidelidad respecto al grafo float32 de referencia (que no se publica) y se eliminan las variantes que perdían calidad o no aportaban ventaja. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para las precisiones de CPU, usando ONNX Runtime 1.29; para navegador se requiere onnxruntime-web 1.30 o superior.

## Capacidades

- Reranking de texto: puntuación de pares consulta-documento para reordenar resultados de búsqueda.
- Multilingüe: cubre más de 100 idiomas según la lista de etiquetas del repositorio.
- Ejecución en múltiples entornos: Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatible con `text-embeddings-inference` y con endpoints compatibles según las etiquetas del repositorio.
- Cuantización de 4 bits con fidelidad medida frente a float32: NDCG@10 de 100,00 % en bitext-fr-en y 96,88-97,32 % en squad-en según la precisión.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Búsqueda empresarial en CPU: desplegar la precisión `q4` en servidores sin GPU para reordenar los resultados de un motor de búsqueda léxico o vectorial, con una huella de memoria de 1.597 MB y fidelidad superior al 96 % en NDCG@10 respecto a float32.
- Reranking en el navegador: integrar el grafo `q4` con onnxruntime-web 1.30 o superior (WASM o WebGPU) para reordenar resultados de búsqueda local sin enviar datos a un servidor.
- RAG en producción: usar la precisión `q4f16` en GPU para reordenar los fragmentos recuperados antes de pasarlos al modelo generador, con 1.206 MB de pesos y 3,0 queries/s en una RTX 4070 Ti.
- Búsqueda multilingüe: aprovechar la cobertura de más de 100 idiomas para reordenar resultados en aplicaciones con usuarios de distintos idiomas sin desplegar un modelo por idioma.
- Aplicaciones de escritorio y embebidas: cargar el grafo ONNX desde C++ o C# en aplicaciones nativas que no incluyen un runtime de PyTorch.
- Filtrado de candidatos en pipelines de datos: puntuar pares consulta-documento en procesos por lotes para priorizar revisión humana o alimentar etapas posteriores de un pipeline de recuperación.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card corresponden a mediciones propias de la exportación, no a benchmarks estándar del modelo base:

| Precision | Tamano | Entorno | NDCG@10 bitext-fr-en | NDCG@10 squad-en | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 3.090 MB | GPU (RTX 4070 Ti) | 100,00 % | 96,90 % | 3,3 queries/s | 3.467 MB |
| q4f16 | 1.206 MB | GPU (RTX 4070 Ti) | 100,00 % | 97,32 % | 3,0 queries/s | 1.569 MB |
| q4 | 1.632 MB | CPU (i7-8700K) | 100,00 % | 96,88 % | 0,014 queries/s | 1.597 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 de referencia sobre entradas reales (1 = idéntico). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3.467 MB con `fp16` y 1.569 MB con `q4f16` en GPU (medido en una RTX 4070 Ti de 12 GB con carga ligera).
- CPU: `q4` funciona en CPU con 1.597 MB de memoria en un Intel i7-8700K.
- GPU recomendadas: la medición de referencia se hizo en una NVIDIA RTX 4070 Ti; no se publican datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, las precisiones `fp16` y `q4f16` caben en una RTX 4070 Ti de 12 GB con amplio margen.
- Despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o superior (WASM y WebGPU), transformers.js y `text-embeddings-inference`.
- Latencia y throughput: 3,3 queries/s (`fp16`) y 3,0 queries/s (`q4f16`) en GPU; 0,014 queries/s (`q4`) en CPU. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/mxbai-rerank-large-v2-ONNX | no disponible | no disponible | NDCG@10 96,88-100 % frente a float32 (medición propia) | Apache 2.0 | Hugging Face, formatos ONNX fp16/q4f16/q4 |
| mixedbread-ai/mxbai-rerank-large-v2 | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (modelo base) |
| mixedbread-ai/mxbai-rerank-large-v1 | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (versión anterior) |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a licencia, disponibilidad y formato de distribución.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de puntuación, pero las puntuaciones pueden ser poco fiables en dominios fuera de la distribución de entrenamiento, dato no disponible.
- Longitud de contexto: no disponible; no se especifica el máximo de tokens por par consulta-documento.
- Idiomas: la lista de etiquetas incluye más de 100 idiomas, pero no se publican métricas de calidad por idioma.
- Licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base.
- Caveats de producción: el grafo float32 de referencia no se publica; las variantes que perdían calidad o no aportaban ventaja fueron eliminadas; la precisión `q4` en CPU es muy lenta (0,014 queries/s); en navegador se requiere onnxruntime-web 1.30 o superior; el repositorio ocupa 7,8 GB al contener todas las precisiones.
- El repositorio tiene 82 descargas y 0 likes en el momento de la consulta, y está publicado por un usuario tercero (Younicorn), no por Mixedbread.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/mxbai-rerank-large-v2-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-large-v2
- Versión anterior del modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-large-v1
- Repositorio GitHub de Mixedbread: https://github.com/mixedbread-ai/mxbai-rerank
- Código del reranker v2: https://github.com/mixedbread-ai/mxbai-rerank/blob/main/mxbai_rerank/mxbai_rerank_v2.py
- Paquete PyPI: https://pypi.org/project/mxbai-rerank/
