# sdpuffy/pycodelm-125m-fim

## Resumen

pycodelm-125m-fim es un modelo de lenguaje especializado en codigo Python, desarrollado por el usuario sdpuffy como proyecto de investigacion de tipo hackathon. Se trata de un transformer decoder-only de 124,3 millones de parametros entrenado desde cero sobre The Stack v2 (deduplicado) con soporte nativo de fill-in-the-middle (FIM), lo que le permite completar huecos en el codigo existente ademas de generar texto a partir de un prefijo.

El modelo resuelve un problema concreto: disponer de una linea base pequena y reproducible para investigacion en infilling de codigo, con un pipeline de datos documentado, decontaminacion frente a HumanEval y MBPP, y evaluacion detallada. No esta pensado como asistente de programacion en produccion: resuelve aproximadamente entre el 3% y el 8% de HumanEval y acierta una linea faltante completa aproximadamente una de cada tres veces.

Es relevante ahora porque su model card incluye todos los detalles tecnicos del entrenamiento (datos, hiperparametros, particiones por repositorio, resultados de evaluacion) y porque la version actual mejora sustancialmente las metricas de infilling respecto a la version anterior gracias al entrenamiento continuado con datos FIM alineados por lineas. Su licencia Apache 2.0 y su tamano reducido lo hacen util como referencia academica y como base para experimentos de FIM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (14 capas, ancho 768, 12 cabezas, RoPE, RMSNorm, SwiGLU, sin sesgos, embeddings de entrada y salida atados) |
| Parametros totales | 124.278.528 (99,1 M sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Codigo (Python exclusivamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, 249 MB; la cabeza de salida esta atada al embedding y no se almacena) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only personalizado con 14 capas, dimension de modelo 768, 12 cabezas de atencion, RoPE, RMSNorm, activacion SwiGLU, sin terminos de sesgo y con embeddings de entrada y salida atados. El tokenizador es un BPE a nivel de byte de 32.768 tokens en formato Hugging Face `tokenizers`. La arquitectura es propia, por lo que no se carga con `transformers` sino con el codigo del repositorio del autor.

Los datos proceden de archivos Python de The Stack v2 (deduplicado), solo con licencias permisivas, con un tope de 20 GB de contenido bruto. Se filtraron errores de sintaxis, codigo autogenerado y vendored, exportaciones de notebooks, lineas excesivamente largas y ratios de comentarios extremos; se eliminaron duplicados exactos y casi duplicados por MinHash. Se decontamino eliminando 289 archivos que compartian un 13-grama con HumanEval o MBPP. La particion se hizo por repositorio (80/10/10): 2,72 M archivos de entrenamiento y 3,44 B tokens.

El entrenamiento consta de dos fases. La primera, de preentrenamiento, uso 2,0 B tokens (3.814 pasos de 524.288 tokens) con AdamW, LR pico de 6e-4 con decaimiento coseno, fp16 y 2 GPU T4, aproximadamente 21,5 horas de sesiones de Kaggle; la mitad de los documentos se transformaron a FIM en posiciones de caracter aleatorias. La segunda, de preentrenamiento continuado (esta version), anadio 1,4 B tokens (2.670 pasos) sobre todos los archivos de entrenamiento, con LR re-elevado a 3e-4 y decaido hasta 3e-5, aproximadamente 13 horas en 2 T4; la mitad de los documentos se transformaron a FIM y el 70% de esos con huecos alineados a lineas (una linea o un bloque de 2 a 15 lineas) para que el modelo aprenda a detenerse tras un hueco corto. La version anterior era el modelo preentrenado mas un ajuste FIM de 250 M tokens. El formato FIM es PSM: `<|fim_prefix|>{prefix}<|fim_suffix|>{suffix}<|fim_middle|>`, terminando el hueco en `<|endoftext|>`.

## Capacidades

- Generacion de texto de codigo Python a partir de un prefijo (`complete`).
- Relleno de huecos en codigo existente (`infill`) mediante formato FIM PSM, con mejor rendimiento cuando el hueco es de una o varias lineas completas y el prefijo termina en salto de linea.
- Aprendizaje de parada tras un hueco corto: el 86% de los rellenos de una linea del modelo ocupan exactamente una linea.
- Generacion de funciones y fragmentos Python de sintaxis plausible (calidad limitada, ver limitaciones).
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo Python.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion academica sobre FIM: el modelo sirve como linea base reproducible de 124 M parametros con pipeline de datos, decontaminacion y evaluacion documentados, util para comparar tecnicas de infilling o de entrenamiento continuado en modelos pequenos.
- Generacion de esqueletos de codigo en entornos de prototipado: dado un prefijo como `def fib(n):`, el modelo completa una implementacion plausible que el desarrollador revisa y corrige, adecuado por su bajo coste de inferencia en CPU o GPU consumer.
- Relleno de lineas faltantes en fragmentos de ejercicios o tests: con huecos alineados a lineas y prefijo terminado en salto de linea, acierta exactamente aproximadamente el 27,5% de los casos de una linea en HumanEval, suficiente para asistir en tareas de estudio con revision humana.
- Experimentos de destilacion o inicializacion: al ser un checkpoint Apache 2.0 con arquitectura sencilla y pesos en fp16 (249 MB), puede usarse como punto de partida para ajuste fino en tareas especificas de Python o para investigar tecnicas de FIM en modelos pequenos.
- Evaluacion de pipelines de datos de codigo: el repositorio del autor documenta el proceso completo (filtrado, MinHash, decontaminacion por 13-gramas, particion por repositorio), reutilizable como referencia metodologica para construir datasets de codigo limpios.
- Docencia y demostraciones de modelos de lenguaje de codigo: su tamano reducido permite ejecutarlo en 2 GPU T4 o en CPU para ilustrar como funciona el preentrenamiento, el FIM y la evaluacion de modelos de codigo sin infraestructura pesada.
- Pruebas de integracion de inferencia personalizada: al requerir el codigo del repositorio (`pip install -e .` y `safetensors`) en lugar de `transformers`, sirve para validar flujos de despliegue de arquitecturas no estandar en pipelines propios.

## Benchmarks y rendimiento

Los datos de evaluacion provienen de la model card. Val corresponde a repositorios reservados (65,5 M tokens); la perdida se mide en nats por token y los bits por byte sobre UTF-8. El muestreo usa T=0,8 con n=20.

| Metrica | Base (preentrenado) | Anterior (ajuste FIM) | Este modelo |
|---|---|---|---|
| Val loss / bits per byte | 1,337 / 0,541 | 1,333 / 0,539 | 1,286 / 0,520 |
| HumanEval pass@1 greedy | 3,66% (6/164) | 3,05% (5/164) | 3,05% (5/164) |
| HumanEval pass@1 / pass@10 (muestreo) | 1,65% / 5,82% | 1,62% / 5,98% | 2,10% / 7,57% |
| MBPP pass@1 / pass@10 (muestreo) | 0,49% / 4,27% | 0,39% / 3,07% | 0,66% / 4,82% |
| HumanEval infilling de una linea, exact / pass@1 | 0,10% / 0,58% | 16,2% / 19,8% | 27,5% / 35,0% |
| HumanEval infilling multi-linea, exact / pass@1 | 0,02% / 0,12% | 3,1% / 4,4% | 5,5% / 8,2% |
| HumanEval infilling de tramo aleatorio, pass@1 | 0% | 0% | 1,2% |

No se han publicado resultados de benchmarks frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 (pesos de 249 MB mas activaciones y cache KV para contexto de 2.048 tokens); en CPU fp32, aproximadamente 0,5 GB de pesos.
- GPU recomendadas: el autor entreno en 2 GPU T4; cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) es sobrada para inferencia en fp16.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU.
- Opciones de despliegue: no compatible con vLLM, TGI ni llama.cpp por su arquitectura personalizada y formato de pesos safetensors sin soporte en `transformers`; el despliegue se realiza con el codigo del repositorio del autor (`python -m lm.infer` o las funciones `load`, `complete` e `infill` del modulo `lm.infer`), con `safetensors` como dependencia. Compatibilidad con Ollama: no disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada. A modo de referencia estructural (sin cifras de rendimiento comparadas):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pycodelm-125m-fim | 124,3 M | 2.048 tokens | Apache 2.0 | Hugging Face (safetensors, codigo propio) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo pequeno entrenado con 3,4 B tokens: la mayoria de las funciones generadas son incorrectas y la salida greedy cae a menudo en bucles de repeticion.
- Solo Python; no soporta otros lenguajes.
- Entrenado con codigo publico de GitHub: puede reproducir bugs, patrones inseguros y APIs obsoletas presentes en los datos. No ejecutar su salida sin revisarla.
- El infilling de tramos aleatorios (huecos que empiezan o terminan a mitad de linea) falla casi siempre (1,2% pass@1).
- El rendimiento en HumanEval (3,05% pass@1 greedy) y MBPP (0,66% pass@1 muestreado) es muy bajo; no es adecuado como asistente de programacion en produccion.
- El codigo generado puede parecerse a archivos de entrenamiento; los datos provienen de The Stack v2 y los archivos originales conservan sus propias licencias, que deben consultarse.
- La arquitectura es personalizada: no se carga con `transformers`, lo que limita la compatibilidad con herramientas estandar de despliegue.
- Restricciones de licencia: los pesos y el codigo del repositorio se publican bajo Apache 2.0, pero el codigo generado puede reproducir fragmentos con licencias distintas de los archivos originales de The Stack v2.
- No dispone de tool calling, modo agente ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdpuffy/pycodelm-125m-fim
- Repositorio de codigo, pipeline de datos e informe: https://github.com/sdpuffy/LM-python
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/the-stack-v2-dedup
