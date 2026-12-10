# Zual/Triolet-1.7B

## Resumen

Triolet 1.7B es un modelo de razonamiento de 1.728 millones de parametros cuyos pesos estan cuantizados en ternario (valores -1, 0 y +1, lo que se conoce como 1.58 bits por peso). Lo desarrolla Luc Pommeret en el LISN (Laboratoire Interdisciplinaire des Sciences du Numerique) de la Universite Paris-Saclay, partiendo del modelo LiquidAI/LFM3-1.7B mediante quantizacion con entrenamiento consciente (QAT) y destilacion. El resultado es un checkpoint de solo 354,5 MB de pesos que cabe en un navegador web y funciona sin servidor ni conexion.

El modelo resuelve un problema concreto: llevar razonamiento de calidad aceptable a entornos con recursos muy limitados (moviles, navegador, edge, sistemas air-gapped). Con 20,7 tokens/s en un iPhone 11 de 2019 y unos 500 MB de memoria en el navegador, demuestra que un modelo ternario puede mantener capacidades de matematicas escolares, seguimiento de instrucciones y generacion de codigo basica sin GPU dedicada.

Es relevante por su combinacion de tamano extremo, licencia heredada de LFM (lfm1.0) y soporte nativo en llama.cpp, Ollama, Transformers, vLLM y MLX, ademas de WebAssembly y WebGPU. Habla frances e ingles y esta pensado explicitamente como modelo pequeno: el propio autor advierte que no es un asistente de frontera y que alucina hechos sin herramientas de busqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de LFM3 (LiquidAI), con pesos ternarios -1/0/+1 y QAT |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario nativo (1.58 bits); GGUF Q2_0 (497 MB, ternario completo); pesos safetensors ternarios |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1.700 millones de parametros, y se convierte a pesos ternarios mediante quantizacion con entrenamiento consciente (QAT) combinada con destilacion desde el modelo profesor. La tecnica de transformada de Hadamard aparece entre las etiquetas del autor, lo que sugiere su uso para reducir el error de cuantizacion en las activaciones o en la rotacion de pesos antes de la proyeccion ternaria. El checkpoint final ocupa 354,5 MB de pesos mas 3,9 MB de tokenizer, aproximadamente una decima parte del original de 3,46 GB.

El entrenamiento combina un conjunto amplio de datasets de razonamiento, matematicas, codigo e instrucciones: OpenScienceReasoning-2, OpenCodeInstruct, OpenMathInstruct-2, NuminaMath-CoT, Magicoder (Evol y OSS), smoltalk y smoltalk2, orca-math, IF_multi_constraints, SynLogic, Nemotron Post-Training v2 y RL de instruction following, tulu-3-sft-personas, billsum, eur-lex-sum, french_instruct, hendrycks_math, TACO, code_contests, ropes y Luth-2 (SFT y RL). Hay una mezcla clara de datos en frances (PleIAs/SYNTH, french_instruct, eur-lex-sum) e ingles, con foco en instrucciones y matematicas. El pipeline incluye fases de SFT y RL, segun los datasets de post-entrenamiento referenciados.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento paso a paso y aritmetica de nivel escolar (GSM8K 90,1%).
- Matematicas de nivel competitivo moderado (MATH-500 83,6%).
- Generacion de codigo basica (LiveCodeBench v6 pass@1 27,4%).
- Seguimiento estricto de instrucciones y formato (IFEval 92,1%).
- Instrucciones multi-turno y multi-restriccion (Multi-IF 88,1%, IFBench 55,7%).
- Razonamiento simbolico y multi-paso (MuSR 59,7%).
- Capacidad de ejecucion en navegador con WebAssembly y WebGPU (chips Apple).
- Integracion con busqueda en Wikipedia y calculadora exacta en la demo oficial (herramientas externas, no nativas del modelo).
- No dispone de vision, audio ni tool calling nativo documentado.

## Casos de uso

- Asistente offline en navegador: la demo oficial descarga 354,5 MB una vez y responde sin conexion; util para entornos air-gapped, aulas o kioscos sin red.
- Aplicaciones moviles de matematicas escolares: con GSM8K al 90,1% y 20,7 tokens/s en un iPhone 11, puede resolver problemas paso a paso en el propio dispositivo sin enviar datos a la nube.
- Procesamiento de documentos legales o administrativos en frances: los datasets eur-lex-sum y billsum indican entrenamiento en resumen de textos legislativos; util para resumir normativa en local.
- Filtrado y formateo de texto en pipelines de bajo consumo: IFEval al 92,1% permite usarlo como normalizador de formatos, extraccion de campos o validacion de estructuras en servidores sin GPU.
- Prototipado rapido en edge con Ollama o llama.cpp: el archivo Q2_0 de 497 MB se ejecuta en CPU y facilita pruebas de concepto antes de escalar a modelos mayores.
- Educacion en programacion: con LiveCodeBench al 27,4% sirve para explicar fragmentos de codigo y generar ejemplos simples en ingles o frances, no para produccion critica.
- Traduccion y asistencia bilingue fr-en en dispositivos sin conectividad, aprovechando el entrenamiento en ambos idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Triolet 1.7B | LFM3-1.7B (profesor) | Ternary-Bonsai-2-2B |
|---|---|---|---|---|
| IFEval | Prompt-level strict (%) | 92,1 | no disponible | no disponible |
| IFBench | Prompt-level strict (%) | 55,7 | no disponible | no disponible |
| Multi-IF (turn 1) | Strict accuracy (%) | 88,1 | no disponible | no disponible |
| GSM8K | Accuracy (%) | 90,1 | no disponible | no disponible |
| MATH-500 | Accuracy (%) | 83,6 | no disponible | no disponible |
| MMLU-Redux | Accuracy (%) | 70,2 | no disponible | no disponible |
| MuSR | Accuracy (%) | 59,7 | no disponible | no disponible |
| GPQA Diamond | Accuracy (%) | 38,9 | no disponible | no disponible |
| LiveCodeBench v6 | Pass@1 (%) | 27,4 | no disponible | no disponible |
| Media de nueve benchmarks | Primera pasada de muestreo (%) | 67,3 | 78,8 | 62,3 |

El autor reporta una media agregada del 67,3% frente al 78,8% del profesor LFM3-1.7B y el 62,3% de Ternary-Bonsai-2-2B. La caida respecto al profesor es de 11,5 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 500 MB en navegador; el archivo GGUF Q2_0 ocupa 497 MB, por lo que cabe en cualquier GPU con 1 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En navegador usa WebGPU en chips Apple y WebAssembly en el resto.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) e incluso en moviles.
- Opciones de despliegue: llama.cpp (build b12887 o posterior), Ollama (`ollama run hf.co/Zual/Triolet-1.7B:Q2_0`), Transformers, vLLM y MLX.
- Latencia y throughput: 20,7 tokens/s en un iPhone 11 (2019) en navegador; el resto de cifras no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triolet 1.7B | 1,73 B (ternario) | no disponible | 67,3% (9 benchmarks) | lfm1.0 | HF, Ollama, llama.cpp, navegador |
| LFM3-1.7B (profesor) | 1,7 B | no disponible | 78,8% (9 benchmarks) | lfm1.0 | HF |
| Ternary-Bonsai-2-2B | 2 B (ternario) | no disponible | 62,3% (9 benchmarks) | no disponible | no disponible |

La comparativa se limita a los datos publicados por el autor. No hay informacion sobre contexto, licencia ni disponibilidad de Ternary-Bonsai-2-2B en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo pequeno: el autor advierte que conoce muchos menos hechos que un asistente de frontera y que, sin herramienta de busqueda, a menudo afirma datos erroneos con seguridad. La demo oficial incorpora busqueda en Wikipedia por este motivo.
- GPQA Diamond al 38,9% y MuSR al 59,7% indican razonamiento limitado en dominios cientificos y multi-paso complejo.
- LiveCodeBench v6 al 27,4% lo desaconseja para generacion de codigo en produccion.
- Solo soporta frances e ingles; no hay soporte documentado de castellano.
- La licencia lfm1.0 impone condiciones de uso comercial que deben revisarse antes de desplegar en producto.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con entradas largas.
- La cuantizacion ternaria introduce perdida de calidad medible (11,5 puntos frente al profesor).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zual/Triolet-1.7B
- Demo en navegador: https://triolet.pages.lisn.upsaclay.fr/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Zual/Triolet-1.7B-demo
- Articulo en ingles: https://triolet.pages.lisn.upsaclay.fr/triolet-en.html
- Articulo en frances: https://triolet.pages.lisn.upsaclay.fr/triolet.html
- Codigo del motor y la pagina: https://gitlab.lisn.upsaclay.fr/triolet/triolet.pages.lisn.upsaclay.fr
- Detalles tecnicos: TECHNICAL.md (en el repositorio del modelo)
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33387
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
