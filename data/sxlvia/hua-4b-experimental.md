# sxlvia/Hua-4B-Experimental

## Resumen

Hua-4B-Experimental es un modelo de lenguaje de 4.000 millones de parámetros derivado de Qwen/Qwen3.5-4B mediante un proceso de "looping" recurrente y atención híbrida, orientado a tareas de código y flujos agénticos. Lo desarrolla el autor independiente sxlvia (qt715) y se publica bajo licencia Apache 2.0. La versión etiquetada como v14.7 combina 24 capas Gated DeltaNet con 8 capas de atención completa (32 capas en total) y un núcleo recurrente que itera las capas 8 a 23 hasta cinco veces (T=1..5, por defecto T=3), de modo que incrementa la profundidad de razonamiento sin aumentar el número de parámetros.

La propuesta técnica se apoya en tres piezas: una atención block-sparse aprendida (QSA) con índice y LoRA de rango bajo, una cuantización W4A16 de dos etapas (Hessian-GPTQ más destilación CKA-QAD) que mantiene la coherencia entre el modo T=1 y T=3, y una pirámide de memoria de contexto neuronal (NCM) con módulos opcionales de visión, audio y Text-to-LoRA. El modelo se distribuye con un motor de inferencia nativo en Rust y CUDA llamado warpd, con el que el autor reporta 296 tok/s en decodificación simple y 907 tok/s en lote de 16 sobre una RTX 5090.

Es relevante ahora porque ejemplifica una línea de investigación activa: reutilizar capas mediante recurrencia para ganar capacidad de razonamiento en modelos pequeños, y acompañarlo de un stack de cuantización y serving propio que reduce el peso servible a unos 4,5 GiB. No obstante, se trata de un experimento con cero descargas y cero likes en el momento de la consulta, sin evaluación en benchmarks estándar publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet + 8 capas de atención completa (32 capas); núcleo recurrente con bucle en capas 8-23 (T=1..5, por defecto T=3); atención block-sparse QSA |
| Parámetros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (max_ctx en warpd) |
| Tipos de cuantización | W4A16 Group-128 (QAD); pesos BF16 completos disponibles para re-cuantizar |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (W4A16, QSA, NCM, BF16, LoRA); tokenizer en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y sustituye parte de su pila por un esquema híbrido: 24 capas Gated DeltaNet (atención lineal con estado recurrente) y 8 capas de atención completa. Sobre esa base se añade un núcleo recurrente que itera las capas 8 a 23 con estados recurrentes DeltaNet aislados por iteración y una caché KV paginada compartida en Q4 (TurboQuant FWHT con escalado RMS KVarN). El número de iteraciones es configurable en inferencia (T=1 a T=5), lo que permite intercambiar cómputo por profundidad de razonamiento sin cambiar el recuento de parámetros.

El entrenamiento incluye una atención block-sparse aprendida (QSA) con indexador y LoRA de rango bajo (top_k=256), que según el autor alcanza KL=0,0056 y 96,71 % de acuerdo Top-1 frente a atención densa. La cuantización W4A16 se hace en dos etapas: Hessian-GPTQ seguido de destilación CKA más KL conjunta para T=1 y T=3, con la que se recupera KL=0,0492 en T=3 (91,18 % Top-1 frente a BF16). Se incluyen además una pirámide de memoria de contexto neuronal (RVQ multiescala) y módulos opcionales multimodales. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset; el autor remite al informe técnico para las ablaciones de las ejecuciones 1 a 14.7.

## Capacidades

- Generación de texto en inglés con modo de razonamiento multi-paso ampliable mediante el parámetro de bucles T.
- Codificación y tareas agénticas: el autor reporta mejoras en un sandbox multi-turno de 28 tareas de código y medios.
- Tool calling y uso de herramientas en contexto agéntico (evaluación específica de tool-use en validación).
- Razonamiento multi-paso profundo gracias a la recurrencia en capas 8-23.
- Capacidades multimodales opcionales (visión, audio y Text-to-LoRA) mediante los módulos del directorio `multimodal/`.
- Memoria de contexto neuronal (NCM) para recuperación en contextos largos; el autor reporta coincidencia exacta en una prueba needle a 62K tokens.
- Soporte de contexto largo de hasta 131.072 tokens en el motor warpd.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión, generación y corrección de parches, apoyándose en su entrenamiento específico de coding y en el soporte de tool calling.
- Agentes autónomos de múltiples pasos: el bucle configurable (T=1..5) permite aumentar la profundidad de razonamiento en tareas que requieren planificación encadenada, a costa de latencia.
- Servicio de chat con contexto largo: con 131.072 tokens de ventana puede mantener conversaciones multi-turno extensas o procesar documentos completos sin truncar.
- Procesamiento de repositorios y documentación técnica: la ventana larga y la memoria NCM facilitan la recuperación de información en bases de código o manuales extensos.
- Automatización de tareas con herramientas externas: la validación de tool-use y el formato de chat incluido permiten conectarlo a APIs y funciones definidas por el desarrollador.
- Despliegue en hardware de consumo: el bundle W4A16 de unos 4,5 GiB y el motor warpd con CUDA Graphs permiten servir el modelo en una única GPU de gama alta de consumo (el autor cita RTX 5090).
- Prototipado multimodal experimental: los módulos opcionales de visión y audio permiten probar flujos que combinen texto con otras modalidades, siempre con carácter experimental.

## Benchmarks y rendimiento

| Benchmark / Métrica | Baseline / Etapa 1 | Final (v14.7) |
|---|---|---|
| NLL de validación en tool-use agéntico (held-out) | 1,1954 | 0,8977 (base_anchor_kl = 0,1129) |
| Sandbox multi-turno de código/medios, 28 tareas (Pass@1 a 2 turnos) | 17,9 % (mean_rew 0,342) | 25,0 % (mean_rew 0,457) |
| QSA block-sparse zero-shot (top_k=256) | NLL densa 1,5649 | NLL sparse 1,5482; KL 0,0056; Top-1 96,71 %; recall@top-k 92,43 % |
| Cuantización W4A16, T=3 (KL / Top-1 frente a BF16) | GPTQ 0,0654 / 90,71 % | CKA-QAD 0,0492 / 91,18 % (4,618 GB) |
| Cuantización W4A16, T=1 (KL / Top-1 frente a BF16) | GPTQ 0,0692 / 90,30 % | CKA-QAD 0,0529 / 90,74 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el autor reporta 10,57 GiB de VRAM en arranque en frío con max_ctx=131072 y 10,58 GiB en la prueba needle a 62K; el bundle servible W4A16 ocupa unos 4,5 GiB en disco.
- GPU recomendadas: RTX 5090 (referencia del autor, arquitectura CUDA 120); no se documentan pruebas en A100, H100 ni otras GPU.
- GPU de consumo: sí, cabe en una RTX 5090 según las mediciones del autor; no hay datos para GPUs con menos VRAM.
- Opciones de despliegue: motor nativo warpd (Rust + CUDA, compilado con `WARPD_CUDA_ARCH=120`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput (1x RTX 5090): decodificación C=1, T=1 a 296,4 tok/s con 20,9 ms de TTFT; C=1, T=3 a 169,1 tok/s con 35,7 ms de TTFT (152,7 tok/s a 23K de contexto); C=16, T=3 a 907,4 tok/s sostenidos (957 tok/s con temp=0,6); prefill por chunks de 6,8K a 8.164,9 tok/s con 851 ms de TTFT; arranque en frío 0,77 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hua-4B-Experimental | 4B | 131.072 | Apache 2.0 | Hugging Face + warpd | Experimental, sin benchmarks estándar publicados |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible en la información | no disponible en la información | Hugging Face | Base directa; sin bucle recurrente ni QSA |
| Alternativas de 4B de la familia Qwen | 4B | no disponible | no disponible | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de benchmarks de terceros para establecer una comparación cuantitativa con modelos similares; la única referencia directa es el modelo base Qwen3.5-4B.

## Limitaciones y advertencias

- Modelo experimental (v14.7) sin descargas ni validación comunitaria en el momento de la consulta; no debe tratarse como listo para producción sin evaluación propia.
- Solo soporta inglés; no se documentan capacidades multilingües.
- No hay resultados publicados en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que las afirmaciones de rendimiento provienen únicamente del autor.
- El modo recurrente T=3 reduce el throughput frente a T=1 (169,1 frente a 296,4 tok/s) y añade latencia; el equilibrio cómputo/calidad debe validarse por caso de uso.
- La cuantización W4A16 introduce degradación medible (KL 0,0492 en T=3, 91,18 % Top-1 frente a BF16); para tareas sensibles a la precisión conviene usar los pesos BF16.
- El despliegue depende de un motor propio (warpd) compilado para CUDA 120; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Los módulos multimodales son opcionales y experimentales; no se detallan sus métricas de calidad.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar las condiciones del modelo base y de los datasets de entrenamiento.
- El repositorio ocupa 16,7 GB; la descarga selectiva del bundle de serving (~4,5 GiB) es necesaria para un despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sxlvia/Hua-4B-Experimental
- Motor de inferencia warpd (Rust + CUDA): https://github.com/qt715/warpd
- Código de entrenamiento, cuantización e investigación: https://github.com/qt715/hua-4b-experimental
- Informe técnico: https://huggingface.co/sxlvia/Hua-4B-Experimental/blob/main/TECHNICAL_REPORT.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencias citadas en la model card: arXiv:2604.15804, arXiv:2412.06464, arXiv:2605.11011, arXiv:2510.25741, arXiv:2605.07721, arXiv:2603.15031, arXiv:2611.17309, arXiv:2507.02092, arXiv:2612.04683, arXiv:2612.05810, arXiv:2610.14162, arXiv:2504.19874, arXiv:2606.03458, arXiv:2210.17323, arXiv:1905.00414, arXiv:2106.09685, arXiv:2402.03300, arXiv:2507.18071, arXiv:2405.14734, arXiv:2506.10943, arXiv:2602.06036, arXiv:2611.18482, arXiv:2406.11717
