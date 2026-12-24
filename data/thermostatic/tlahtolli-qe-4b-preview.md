# Thermostatic/tlahtolli-qe-4b-preview

## Resumen

Tlahtolli-QE-4B (preview) es un modelo de estimación de calidad de traducción (*Quality Estimation*, QE) sin referencia, de estilo COMET, desarrollado por Thermostatic para el par de idiomas espanol-nahuatl y ingles-nahuatl. Se construye sobre el backbone `Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview` (4B parametros de la familia Qwen3.5) mediante un adaptador (`adapter_4b.safetensors`) y una cabeza de regresion (`qe_head.pt`) que produce un logit escalar de adecuacion y fluidez.

El modelo resuelve un problema concreto en el ecosistema del nahuatl vivo de Mexico: disponer de un evaluador fiable que puntue traducciones sin necesidad de una referencia humana, lo que permite filtrar corpus paralelos ruidosos (se usaron 28.131 filas descartadas al construir el corpus Mix v4) y reordenar multiples borradores candidatos (`SEL32`), incluso de modelos de otra familia como ByT5-Large.

Es relevante ahora por su sensibilidad a contrafactuales semanticos (99,47 % en el test 2x2 de intercambio semantico sobre 756 grupos) y su inmunidad a ataques de recompensa como copia exacta, bucles de repeticion o copia hibrida (0 % de engaño). La version recomendada es `v1.5 S125`, en la raiz del repositorio, mientras que `v1_s500/` se conserva por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 4B (transformer) con adaptador + cabeza de regresion `qe_head.pt` sobre ultimo token oculto |
| Parametros totales | 4B en el backbone base (archivo de adaptador); parametros exactos del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nah (nahuatl), nhe, azz, nlv (variantes de nahuatl), es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_4b.safetensors`) y PyTorch (`qe_head.pt`) |

## Arquitectura y entrenamiento

El modelo no es un generador de texto sino un estimador de calidad de traduccion. Se apoya en el backbone Qwen3.5 de 4B parametros (adaptador sobre `Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview`) al que se le aplica un LoRA/adaptador (`adapter_4b.safetensors`) y se extrae el estado oculto del ultimo token (con padding a la izquierda) para pasarlo por una cabeza de regresion (`qe_head.pt`). La salida es un logit escalar: mayor valor indica mayor adecuacion y fluidez de la hipotesis.

El entrenamiento se realizo sobre corpus nahuan vivos auditados, con 0 % de objetivos nahuatl sinteticos y 0 % de fuga de benchmark (verificado con `LeakGuardV4`, deduplicacion NFKD + INALI frente a todos los splits de desarrollo, test y contraste). No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO para este modelo. El formato de entrada es `SRC ({src_lang}, {variant}): {src}\nTGT ({tgt_lang}, {variant}): {hyp}`.

## Capacidades

- Puntuacion de calidad de traduccion sin referencia (`ES↔NAH`, `EN↔NAH`) mediante logit escalar.
- Filtrado de corpus paralelos ruidosos (utilizado para descartar 28.131 filas ruidosas en Mix v4).
- Reordenacion (*reranking*) de multiples borradores candidatos (`SEL32`).
- Reranking entre familias distintas de modelos (generaliza zero-shot a ByT5-Large).
- Deteccion de intercambios semanticos en fuente y traduccion simultaneamente.
- Deteccion de contrafactuales minimos: negacion, entidad, numero y verbo.
- Resistencia a ataques de recompensa (copia exacta, bucles de repeticion, copia hibrida).
- Soporte de multiples variantes dialectales de nahuatl (nah, nhe, azz, nlv).
- No soporta generacion de texto, tool calling, agentes, vision ni audio (es un clasificador/regresor).

## Casos de uso

- Filtrado de corpus paralelos para traduccion automatica: dado un corpus de millones de pares espanol-nahuatl, el modelo puntua cada par y permite descartar las entradas por debajo de un umbral, como se hizo con las 28.131 filas eliminadas en Mix v4.
- Reordenacion de borradores en un pipeline de traduccion neural: si un sistema genera K hipotesis (beam search o multiplos modelos), el QE las puntua y selecciona la mejor sin necesidad de referencia, mejorando +1,22 ChrF sobre la linea base greedy RL11.
- Evaluacion continua de regresion: en un pipeline de CI de un sistema de traduccion, el modelo actua como metrica automatica frente a un conjunto de referencia para detectar degradaciones tras cambios en el modelo o los datos.
- Control de calidad en produccion de subtitulos o documentacion bilingue: aplicado sobre traducciones generadas de espanol a nahuatl, permite marcar manualmente solo los segmentos con logit bajo, reduciendo revision humana.
- Reranking entre familias de modelos: en un entorno donde conviven traductores de distinta arquitectura (por ejemplo Qwen y ByT5-Large), el QE puntua los candidatos de todos ellos y permite seleccionar la mejor salida sin reentrenar.
- Auditoria de corpus de investigacion: al detectar contrafactuales semanticos (negacion, entidades, numeros), sirve para comprobar que un corpus paralelo mantiene la fidelidad semantica en cada par.
- Recoleccion de datos activa: el QE identifica los pares de baja calidad para enviarlos a anotacion humana, priorizando la revision donde aporta mas valor.

## Benchmarks y rendimiento

| Benchmark | Tlahtolli-QE-4B v1.5 | Notas |
|---|---:|---|
| Test 2x2 de intercambio semantico no visto (756 grupos) | 99,47 % (752/756) | Detecta simultaneamente intercambios en fuente y traduccion |
| Precision de inversión de fuente ES→NAH no vista (603 pares) | 99,00 % | Contrafactuales minimos: negacion, entidad, numero, verbo |
| Precision de inversión de hipotesis NAH→ES no vista (603 pares) | 99,17 % | Detecta corrupciones sutiles de significado |
| Stress tests anti-hack (copia exacta, bucle, copia hibrida) | 0 % engaño | Inmune a recompensa por longitud/copia/repyticion |
| Reranking `SEL32_OOF` sobre `Meta BOUQuET test` bloqueado (3.600 frases) | 34,94 ALL (+1,22 sobre RL11 greedy) | CI bootstrap 95 %: [+0,99; +1,40] (30,84 →NAH, 39,05 NAH→) |
| Reranking entre familias sobre ByT5-Large (dev, 2.100 frases) | 29,55 (+0,36 sobre top-1 de ByT5 beam-8) | Generaliza zero-shot a otra familia de modelos |

## Requisitos de hardware

- El backbone es Qwen3.5 de 4B parametros. Con precisión BF16, la inferencia requiere aproximadamente 8-10 GB de VRAM para el modelo y caché activación (estimación a partir del tamaño, no confirmada por el autor).
- Con cuantizacion 4-bit, aproximadamente 2-3 GB de VRAM (estimación orientativa; la model card no publica cuantizaciones).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB. Cabe con holgura en GPUs de consumo de 8 GB o superior con cuantizacion, y en 16 GB en BF16.
- El repositorio ocupa 0,3 GB (adaptador + cabeza + ficheros auxiliares). Es necesario descargar por separado el backbone base `neuraltranslate-nahuatl-qwen3.5-4b-preview` para ejecutarlo.
- Opciones de despliegue: la libreria indicada es `comet`. No se publican instrucciones para vLLM, llama.cpp, Ollama ni TGI. La inferencia consiste en cargar el backbone con el adaptador, extraer el hidden state y aplicar `qe_head.pt`, por lo que es posible usar infraestructura PyTorch estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Proposito | Rendimiento destacado | Licencia |
|---|---:|---|---|---|
| Tlahtolli-QE-4B | 4B (backbone) | QE sin referencia ES↔NAH / EN↔NAH | 99,47 % sensibilidad semantica 2x2; 34,94 ALL rerank | apache-2.0 |
| Tlahtolli-QE-XLM-Large | 560M | QE sin referencia | No detallado en la información | (ecosistema Thermostatic) |
| Tlahtolli-Judge-4B | 4B | Reranking asimetrico por pares | 40,37 dev NAH→ con SEL32+Judge | (ecosistema Thermostatic) |
| ByT5-Large (base) | 1,23B | Traduccion byte-level | 29,07 test; 29,55 tras rerank con QE-4B | no disponible |

## Limitaciones y advertencias

- Es un modelo de QE, no de traduccion: no genera texto ni puede usarse como traductor.
- Version "preview": la nomenclatura indica caracter experimental; el autor no garantiza estabilidad de la API ni de los pesos entre versiones.
- La model card no documenta el contexto maximo, la cuantizacion disponible ni el numero de tokens de entrenamiento, lo que limita la planificacion de despliegues.
- El modelo esta especializado en nahuatl y sus variantes con espanol e ingles; no esta diseñado para otros pares de idiomas.
- Riesgo de sobreajuste en los benchmarks presentados por el autor; las cifras provienen de la propia model card y no de evaluaciones independientes.
- El uso de adaptadores sobre backbone Qwen3.5 implica que hay que mantener el backbone base fijado; actualizaciones del backbone pueden romper la compatibilidad del adaptador.
- Licencia apache-2.0: permite uso comercial, pero los terminos del backbone Qwen3.5 subyacente deben verificarse tambien antes de un despliegue comercial.
- Para produccion, hay que gestionar por separado el par (SRC, TGT) con etiquetas de variante dialectal correctas, tal y como exige el formato de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Modelo base (backbone): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
- Traductor flagship: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Traductor evolutivo: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-evomerge-preview
- Traductor RL: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Traductor RL forward: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-fwd-preview
- Traductor RL reverse: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview
- Baseline 35B MoE: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview
- Baseline ByT5: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-byt5-large-preview
- QE alternativo: https://huggingface.co/Thermostatic/tlahtolli-qe-xlm-large-preview
- Judge 4B: https://huggingface.co/Thermostatic/tlahtolli-judge-4b-preview
- Sintetizador multi-draft: https://huggingface.co/Thermostatic/tlahtolli-synth-4b-preview
- Embedding 4B: https://huggingface.co/Thermostatic/tlahtolli-embed-4b-preview
- Embedding E5: https://huggingface.co/Thermostatic/tlahtolli-embed-e5-large-preview
- Variant ID: https://huggingface.co/Thermostatic/tlahtolli-variant-id-4b-preview
