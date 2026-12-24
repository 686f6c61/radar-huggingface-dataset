# Three34562020/ira-ncm-4b-v8

## Resumen

IRA-NCM v9 es un repositorio de investigación publicado por el usuario Three34562020 en Hugging Face que contiene **código, no pesos entrenados**. Implementa un esquema experimental de modelado de lenguaje basado en "next-concept modeling": un códec de texto (codificador contextual + cuantización vectorial residual multiescala) y un generador autorregresivo sobre conceptos discretos, ambos entrenados desde inicialización aleatoria.

El objetivo declarado es explorar una alternativa a la predicción token a token: en lugar de predecir un token por paso, el generador produce todos los códigos de un nivel en una sola pasada, condicionado a la reconstrucción de los niveles más gruesos. La escalera de tamaños incluye configuraciones de códec de 53 M a 487 M de parámetros y generadores de 211,5 M a 4,05 B, siendo esta última la que da nombre al repositorio ("4b") y que, por ahora, no ha sido entrenada ni evaluada.

Es relevante como artefacto de investigación reproducible: incluye 87 pruebas que pasan en CPU, utilidades de entrenamiento y un script de publicación (`tools/publish.py`) que actúa como puerta de calidad antes de liberar checkpoints. No obstante, no existe ningún checkpoint v9, ni tokenizador entrenado, ni informe de evaluación, por lo que el repositorio no puede codificar ni generar texto tal como se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de texto (encoder contextual + VQ residual multiescala) y generador transformer autorregresivo sobre conceptos; entrenamiento desde inicialización aleatoria |
| Parametros totales | Generador preset 4b: 4,05 B (d=3072, 40 capas, GQA 24/8); generador xl: 1,50 B; generador base: 211,5 M. Códec small: 53,0 M; base: 192,7 M; large: 487,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el códec small usa ventana L=512 y 14 niveles, pero no se documenta contexto efectivo del generador) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos ni se documentan formatos cuantizados) |
| Idiomas soportados | Inglés (en) e hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (los checkpoints que se generen al entrenar; el repositorio actual no contiene ninguno: 0 safetensors) |

## Arquitectura y entrenamiento

El diseño sigue el trabajo Next-Concept Modeling (Kumbong et al., arXiv 2610.14162, código oficial en `HazyResearch/ncm`), con correcciones documentadas en `docs/CHANGES_FROM_RECHECK.md` y ampliaciones en `docs/RESEARCH.md`. Se compone de dos etapas entrenadas desde inicialización aleatoria, sin fine-tuning sobre checkpoints publicados:

- **Códec de conceptos** (`ira_ncm/codec.py`): transforma tokens en un codificador contextual, aplica cuantización vectorial residual multiescala (l_1 < ... < l_K = window códigos por nivel) y decodifica de vuelta a tokens. El preset small tiene d=512, 4 capas de encoder y 8 de decoder, L=512, 14 niveles y 8192 códigos por nivel.
- **Generador de siguiente concepto** (`ira_ncm/generator.py`): predice todos los códigos de un nivel en una única pasada, condicionado a la reconstrucción de los niveles más gruesos, de grueso a fino. Una ventana cuesta K pasadas en lugar de una por token.

El vocabulario por defecto es de 24576 identificadores (ficheros `.npy` o `uint16` crudo, con `pad_id=0` reservado). El entrenamiento con AdamW en precisión mixta requiere unos 16 bytes por parámetro antes de activaciones (aproximadamente 65 GB para el generador de 4b), por lo que debe hacerse con sharding; los scripts `train_*.py` son de proceso único y el sharding no está incluido ni probado.

Lo verificado se limita a la implementación: importa, dimensiona sobre meta device, y sus 87 pruebas pasan en CPU en unos 30 segundos. Con un corpus de juguete, la precisión de tokens del códec pasa de 0,08 a ~1,0 en 300 pasos de CPU y el generador produce un 60 % de bigramas válidos frente al 9 % de tokens aleatorios. No hay ejecución en GPU, corpus real, comparación de calidad ni entrenamiento distribuido con FSDP.

## Capacidades

- No puede codificar ni generar texto en su estado actual: no hay checkpoint v9 ni tokenizador entrenado.
- Implementación funcional de códec de texto con cuantización vectorial residual multiescala.
- Implementación funcional de generador autorregresivo sobre conceptos con predicción por nivel.
- Entrenamiento desde cero de ambas etapas mediante scripts de línea de comandos (`train_codec`, `train_generator`, `eval`).
- Evaluación reproducible con semilla fija y puerta de publicación (`tools/publish.py`) que exige informe de evaluación y procedencia desde cero.
- Suite de regresión de 87 pruebas que detecta 11 de 12 errores inyectados deliberadamente.
- Cálculo exacto de conteos de parámetros sin asignar pesos (`python -m ira_ncm.sizes`).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo razonamiento.

## Casos de uso

- **Investigación en modelado de lenguaje alternativo**: reproducir el esquema Next-Concept Modeling y comparar la eficiencia de K pasadas por ventana frente a la predicción token a token; el código y las pruebas de regresión sirven como base experimental.
- **Desarrollo de códecs de texto discretos**: usar `ira_ncm/codec.py` como punto de partida para construir tokenizadores de conceptos multiescala con cuantización vectorial residual, ajustando niveles y tamaño de codebook.
- **Integración en pipelines de investigación con control de calidad**: `tools/publish.py` aplica una puerta que rechaza checkpoints sin informe de evaluación o sin procedencia desde cero y genera `manifest.json` con métricas calculadas, útil para equipos que necesitan trazabilidad en liberaciones internas.
- **Pruebas de infraestructura de entrenamiento**: los presets de 211,5 M a 4,05 B permiten dimensionar experimentos y validar sharding (no incluido en el repositorio, por lo que habría que añadirlo) antes de lanzar entrenamientos reales.
- **Experimentos con corpus de juguete en CPU**: la suite y los scripts de entrenamiento permiten validar hipótesis de convergencia en minutos sin GPU, como demuestra el paso de precisión 0,08 a ~1,0 en 300 pasos.
- **Estudio comparativo de arquitecturas**: el repositorio separa explícitamente las correcciones respecto al código de referencia (`docs/CHANGES_FROM_RECHECK.md`) y las ampliaciones (`docs/RESEARCH.md`), lo que facilita analizar el impacto de cada cambio, siempre que se entrene y evalúe localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene ningún `manifest.json`, informe de evaluación ni comparación de calidad; solo se documentan las métricas de las pruebas con corpus de juguete: precisión de tokens del códec de 0,08 a ~1,0 en 300 pasos de CPU y 60 % de bigramas válidos del generador frente al 9 % de tokens aleatorios.

## Requisitos de hardware

- **VRAM para entrenamiento**: AdamW en precisión mixta necesita unos 16 bytes por parámetro antes de activaciones, es decir, ~65 GB para el generador de 4,05 B. Necesariamente requiere sharding (FSDP u otra partición), no incluido en el repositorio.
- **VRAM para inferencia**: no disponible; no hay pesos entrenados ni estimaciones publicadas.
- **GPU recomendadas**: no disponible para ejecución de calidad. El autor documenta que el material de estudio se limpió usando una Tesla T4 de 14,6 GB, lo que no implica que el modelo entre en ella.
- **CPU**: todas las pruebas (87) y los entrenamientos de juguete funcionan en CPU.
- **Opciones de despliegue**: no se documenta vLLM, llama.cpp, Ollama ni TGI; la inferencia se realizaría con el código Python del propio repositorio (`torch>=2.4`, `numpy`, `safetensors`).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IRA-NCM v9 (este) | Generador 211,5 M a 4,05 B; códec 53 a 487 M | No disponible | No evaluado a escala real | Apache-2.0 | Código sí; pesos no |
| NCM de referencia (`HazyResearch/ncm`) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | Código oficial citado |
| Modelos transformer estándar de tamaño equivalente | 4 B aprox. | No disponible | No disponible | Variable | Pesos publicados |

No se dispone de datos comparativos suficientes para establecer una comparación cuantitativa con alternativas de la misma categoría, dado que este repositorio no publica pesos, evaluación ni informe de rendimiento.

## Limitaciones y advertencias

- **Sin pesos ni tokenizador**: el repositorio no contiene ningún checkpoint v9 entrenado; nada de lo que incluye puede codificar ni generar texto hasta que se entrene.
- **Nada verificado a escala real**: no hay ejecución en GPU, corpus real, comparación de calidad ni entrenamiento con FSDP/multi-GPU; los valores por defecto de v9 son sin medir.
- **Sharding no incluido**: los scripts de entrenamiento son de proceso único y no soportan partición, lo que hace inviable entrenar el preset de 4b sin trabajo adicional.
- **Contexto del generador no documentado**: no se especifica la ventana efectiva del generador, solo la del códec small (L=512).
- **Idiomas muy limitados**: solo inglés e hindi declarados; sin capacidades multilingües amplias.
- **Riesgo de alucinación y sesgos**: no evaluables sin pesos ni informes; no se documenta ninguna mitigación.
- **Artefactos v8**: el códec entrenado de v8, su tokenizador e informe no están en la rama principal, sino preservados en la rama `backup-main-v8`; no se han eliminado del historial.
- **Licencia Apache-2.0**: permite uso comercial del código, pero la ausencia de pesos hace que no haya modelo utilizable que licenciar en la práctica.
- **Material de estudio**: el registro de "Study Books" indica que se limpiaron conjuntos de datos de Python y que los pesos solo cambiarían tras ejecutar un entrenamiento; no forma parte de garantías funcionales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Three34562020/ira-ncm-4b-v8
- Artículo de referencia Next-Concept Modeling: arXiv 2610.14162 (Kumbong et al.)
- Código oficial de referencia: `HazyResearch/ncm`
- Documentación interna del repositorio: `docs/CHANGES_FROM_RECHECK.md`, `docs/RESEARCH.md`
- Rama con los artefactos v8: `backup-main-v8`
