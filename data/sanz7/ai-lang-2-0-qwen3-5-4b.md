# sanz7/ai-lang-2.0-qwen3.5-4b

## Resumen

AI-Lang 2.0 es un adaptador de razonamiento de tipo PEFT (LoRA ortogonal plegado, denominado OPLoRA) construido sobre el modelo base Qwen/Qwen3.5-4B en cuantizacion 4-bit NF4. Lo desarrolla el proyecto AI-Lang Open Research Project (publicado bajo el identificador sanz7) y su proposito no es tanto competir en precision bruta como explorar un protocolo de razonamiento "nativo de maquina": un lenguaje intermedio compuesto por primitivas discretas (espacio producto Op(16) x Role(8) = 24 slots, tokens [248100..248123]) intercaladas con anclas simbolicas de registro dentro de etiquetas Z. La idea central es reducir el numero de tokens necesarios para resolver problemas matematicos y logicos manteniendo la capacidad general del modelo base.

El adaptador incorpora ademas una capa de enrutamiento dual (modo "ai_lang" para matematicas y logica, modo "text" para QA general) y un mecanismo de evolucion de "macro-operaciones" entre generaciones. Segun la model card, el modelo logra una compresion de 9,16x en MATH-500 nivel 5 y una relacion sublineal entre tokens del lenguaje AI y tokens en ingles (exponente 0,497). El objetivo declarado es el "cero olvido" de inteligencia general, con una mejora de +7,22 puntos porcentuales en la media macro frente al modelo base.

Es relevante ahora porque propone una via distinta al razonamiento de cadena de pensamiento en lenguaje natural: en lugar de generar mas tokens de texto, aprende un vocabulario compacto de primitivas y lo combina con anclas simbolicas, lo que abre lineas de investigacion en interpretabilidad mecanistica, eficiencia en test-time compute y destilacion de razonamiento. El modelo base Qwen3.5-4B aporta la arquitectura transformer y el conocimiento general; el adaptador anade el protocolo AI-Lang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con adaptador PEFT OPLoRA ortogonal plegado |
| Parametros totales | 4B (modelo base); adaptador LoRA con r=32, alpha=64 sobre 128 capas del decodificador de texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (cuantizacion del modelo base); pesos del adaptador en safetensors |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, dual_track_overlay.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer decoder-only, mediante LoRA ortogonal plegado (OPLoRA) con rango 32 y alpha 64 sobre 128 capas del decodificador de texto, sin claves visuales. El plegado ortogonal reporta un error maximo de 2,20e-15 (por debajo de 1e-6), lo que indica que la transformacion de los pesos es numericamente estable. Ademas del adaptador, se incluye un overlay dual-track de embeddings y filas de LM-head en FP32 de forma [28, 2560] para los tokens [248096..248123], que anade el vocabulario de primitivas AI-Lang al tokenizador original.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) sobre un protocolo de razonamiento dual-track: primitivas discretas de producto (Op x Role) combinadas con anclas de registro simbolicas dentro de etiquetas Z. Los datasets citados son openai/gsm8k, DigitalLearningGmbH/MATH-lighteval y google-research-datasets/mbpp. La innovacion tecnica destacable es el escalado sublineal de tokens en test-time (exponente 0,497, kappa 0,503) y la evolucion de macro-operaciones entre generaciones (Gen 0 a Gen 1), con 4 de 4 macro-ops cross-domain promovidas y 8 de 24 atomos activos compartidos entre matematicas y codigo (80% de reutilizacion de primitivas matematicas en codigo). Tambien se incluye un modo de enrutamiento automatico que decide entre "ai_lang" y "text" segun el tipo de consulta.

## Capacidades

- Generacion de texto general en ingles y coreano (idiomas declarados).
- Razonamiento matematico y logico mediante el protocolo AI-Lang con primitivas discretas y anclas simbolicas.
- Razonamiento multi-hop (tarea 1B Multi-Hop con 100% de acierto en N=120).
- Generacion de codigo (evaluado en MBPP, con 45% de acierto y 1,60x de speedup).
- Enrutamiento dual automatico entre modo AI-Lang (matematicas/logica) y modo texto (QA general).
- Traza interpretable: el resultado expone trace_pretty con la secuencia de primitivas y anclas de registro.
- Soporte de evolucion de macro-operaciones entre generaciones del protocolo.
- Capacidad de auditoria causal de 4 vias (ablacion y cross-swap) para interpretabilidad mecanistica.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el adaptador expone trazas de primitivas y anclas simbolicas, lo que permite auditar que componentes del razonamiento son causalmente responsables mediante los scripts de auditoria de 4 vias incluidos en el repositorio.
- Razonamiento matematico de bajo coste en test-time: para problemas de GSM8K y MATH-500 donde la latencia importa, el modelo resuelve en 53,9 y 89,2 tokens de media respectivamente, con speedups de 4,68x y 4,23x frente a EN-1024, lo que lo hace adecuado para entornos con presupuesto de computo ajustado.
- Razonamiento multi-hop en pipelines de agentes: con 100% de acierto en la tarea 1B Multi-Hop y 3,30x de speedup, puede integrarse como subcomponente de razonamiento en sistemas que encadenan consultas logicas.
- Experimentacion academica con protocolos de lenguaje nativo de maquina: sirve como banco de pruebas para estudiar escalado sublineal de tokens y destilacion de razonamiento a vocabularios compactos.
- Generacion de codigo asistida con restricciones de latencia: en MBPP logra 1,60x de speedup (1.333,6 ms frente a 2.127,7 ms), util en entornos interactivos donde el tiempo de respuesta es critico, aceptando el trade-off de precision.
- Despliegue en GPU de consumo: con un pico de VRAM de 6,89 GB en una RTX 5080, es viable en estaciones de trabajo con GPUs consumer de 8 GB o mas, lo que facilita prototipado local sin infraestructura de datacenter.
- Evaluacion de "cero olvido": util para investigadores que quieran reproducir la auditoria de no-olvido (MMLU, ARC-Challenge, BBH) sobre un adaptador PEFT y comparar con el modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card (single-pass, RTX 5080, pico de VRAM 6,89 GB):

| Benchmark | Precision | Tokens medios | Latencia (ms) | Speedup vs baseline | Cross-swap drop |
|---|---:|---:|---:|---|---:|
| Task 1B Multi-Hop (N=120) | 100,0% | 41,5 | 432,7 | 3,30x vs EN-CoT (1,13x Text-CoT) | +97,5 pp |
| GSM8K (N=100) | 75,0% | 53,9 | 659,7 | 4,68x vs EN-1024 (2,20x Text-CoT) | +72,0 pp |
| MATH-500 (N=100, 0/500 leak) | 48,0% | 89,2 | 1.153,5 | 4,23x vs EN-1024 (1,50x Text-CoT) | +42,0 pp |
| v1 P3 Mix (N=60) | 78,3% | 63,0 | 665,2 | 3,70x vs EN-1024 (1,77x Text-CoT) | +76,7 pp |
| MBPP Code (N=100, 0 leak) | 45,0% | 118,4 | 1.333,6 | 1,60x vs MBPP EN-CoT (2.127,7 ms) | +4,0 pp |

Auditoria de cero olvido (modo sin restricciones):

| Benchmark | AI-Lang 2.0 | Base Qwen3.5-4B | Delta | Stray Z |
|---|---:|---:|---:|---:|
| MMLU (200) | 70,0% | 68,5% | +1,5 pp | 0,48% |
| ARC-Challenge (200) | 94,5% | 91,0% | +3,5 pp | 0,00% |
| BBH (150) | 64,7% | 48,0% | +16,7 pp | 0,04% |

Notas adicionales: BBH es 1,89x mas rapido (535,4 ms frente a 1.013,7 ms); el plegado OPLoRA (k=16) se aplica limpiamente en 128 capas con max_rho_k = 2,20e-15; en la evolucion Gen 0 a Gen 1 se promueven 4 de 4 macro-ops cross-domain (validacion 42,5% a 45,0%, +2,5 pp, sin rollback).

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 6,89 GB reportado en la model card con cuantizacion 4-bit NF4; el quickstart indica GPU con 8 GB o mas.
- GPU recomendadas: RTX 5080 (usada en los benchmarks), asi como cualquier GPU consumer con 8 GB o mas de VRAM.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores; no se documentan requisitos para GPUs de datacenter (A100, H100) pero serian sobradamente suficientes.
- Opciones de despliegue: la model card documenta un wrapper propio (v2_hangul.infer.AILangReasoner) con carga en 4-bit; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: latencias por consulta entre 432,7 ms (multi-hop) y 1.333,6 ms (MBPP); no se reporta throughput agregado (tokens/s) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | MBPP | Licencia |
|---|---|---:|---:|---:|---:|---|
| AI-Lang 2.0 (Qwen3.5-4B) | 4B + adaptador LoRA | no disponible | 75,0% | 48,0% | 45,0% | Apache-2.0 |
| Text-CoT LoRA (referencia en model card) | no disponible | no disponible | 80,0% | 52,0% | no disponible | no disponible |
| EN-1024 (baseline en model card) | no disponible | 1.024 tokens | 93,0% | 69,0% | 60,0% | no disponible |
| Base Qwen3.5-4B | 4B | no disponible | no disponible | no disponible | 60,0% (EN-CoT) | no disponible |

La comparativa se limita a las referencias internas de la model card; no se dispone de datos de otros adaptadores publicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Brecha de precision en matematicas: en single-pass, AI-Lang 2.0 queda por detras de Text-CoT LoRA (80,0% / 52,0%) y de EN-1024 (93,0% / 69,0%) en GSM8K y MATH-500 pese a ser entre 1,50x y 4,68x mas rapido; la validez de ecuaciones SymPy en matematicas de competicion nivel 4-5 es solo del 21,1%.
- Precision en codigo: en MBPP obtiene 45,0% frente al 60,0% del baseline EN-CoT (-15,0 pp), y el analisis causal muestra dependencia debil (ablation_drop = -5,0 pp, cross_swap_drop = +4,0 pp) porque los ejemplos de test filtran estructura superficial al decodificador.
- Idiomas: solo se declaran ingles y coreano; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que impide garantizar conversaciones o documentos largos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de tasas de alucinacion; al ser un adaptador de razonamiento sobre un modelo de 4B, el riesgo persiste y debe mitigarse con verificacion externa.
- Sesgos: no se documentan evaluaciones de sesgo en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B, que no se detalla en la informacion disponible.
- Madurez del proyecto: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y depende de un paquete propio (v2_hangul) no estandar; la integracion con stacks convencionales (vLLM, TGI) no esta documentada.
- Fugas de formato: se reportan trazas residuales de etiquetas Z en MMLU (0,48%) y BBH (0,04%), que pueden requerir post-procesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanz7/ai-lang-2.0-qwen3.5-4b
- Repositorio del proyecto (codigo, pipeline de entrenamiento, scripts de auditoria causal y paper v2 de 19 paginas): https://github.com/SYLforge/ai-lang
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-lighteval: https://huggingface.co/datasets/DigitalLearningGmbH/MATH-lighteval
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
