# xiaozhang79/COMPACT

## Resumen

COMPACT es un proyecto de investigacion publicado por Xiao Zhang y colaboradores (Zeng Wang, Sheng Jin, Yunzhe Liu, Wentao Liu, Chen Qian y Shichao Kan) bajo el titulo "Beyond Heuristics: Learning to Compress Visual Tokens for Video Large Language Models" (arXiv:2611.36139, 2026). El trabajo aborda la compresion de tokens visuales en modelos de lenguaje y vision aplicados a video, un cuello de botella habitual porque los videos generan secuencias de tokens visuales muy largas que consumen contexto y computo.

El repositorio de Hugging Face `xiaozhang79/COMPACT` actua como punto de distribucion del proyecto, enlazando al paper en arXiv y a un repositorio de codigo en GitHub. No obstante, el repositorio tiene un tamano de 0.0 GB, no registra descargas ni likes y no incluye pesos, ficha de modelo detallada ni especificaciones tecnicas en la informacion disponible.

Por tanto, esta ficha describe el proyecto a nivel de investigacion, pero no es posible confirmar arquitectura, parametros, contexto ni rendimiento a partir de los datos disponibles. Quien necesite evaluar el modelo en produccion deberia consultar directamente el paper y el repositorio de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paper trata compresion de tokens visuales para video-LLMs) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio de Hugging Face no contiene pesos, 0.0 GB) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, datos de entrenamiento, composicion del dataset ni metodologia de alineacion (RLHF, DPO u otras) en la informacion disponible. El titulo del paper indica que el trabajo propone una aproximacion aprendida ("Learning to Compress Visual Tokens") para la compresion de tokens visuales en video-LLMs, en contraste con heuristicas preexistentes ("Beyond Heuristics"), pero no se especifican los mecanismos concretos, el numero de tokens de entrenamiento ni los modelos base empleados.

El repositorio de Hugging Face no contiene ficheros de pesos ni configuracion, por lo que no es posible verificar el tamano del modelo ni si se trata de un modelo completo o de un modulo de compresion que se acopla a otros video-LLMs.

## Capacidades

- No disponible. La informacion proporcionada no detalla capacidades especificas del modelo mas alla de su enfoque general en video y modelos de lenguaje y vision.
- No se confirma soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se confirma modo de razonamiento extendido, vision, audio ni otras capacidades especiales.

## Casos de uso

Los casos de uso concretos no pueden confirmarse con la informacion disponible. A nivel de investigacion, el trabajo apunta a escenarios propios de video-LLMs donde la compresion de tokens visuales resulta critica, pero no se dispone de detalles operativos para describirlos con rigor:

- Analisis de video de larga duracion: el enfoque de compresion de tokens visuales apunta a reducir el coste de contexto en tareas de comprension de video, pero no se dispone de datos concretos de latencia, ahorro de tokens ni calidad.
- Integracion en pipelines de video-LLM existentes: el repositorio de codigo en GitHub sugiere que el metodo podria aplicarse como modulo, aunque no se confirma compatibilidad con modelos base especificos.
- Investigacion academica sobre compresion de tokens visuales: el paper proporciona una referencia metodologica para comparar heuristicas frente a compresion aprendida.
- Resto de casos de uso: no disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No disponible. Al no haber pesos publicados en el repositorio de Hugging Face (0.0 GB), no es posible estimar VRAM, GPU recomendadas ni opciones de despliegue concretas.
- No se confirma compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otras herramientas de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos ni configuracion (0.0 GB), por lo que no es un artefacto desplegable tal cual.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos ni documentacion tecnica asociada en Hugging Face, no puede verificarse el alcance real del proyecto.
- El modelo o metodo se encuentra en fase de publicacion cientifica (arXiv 2611.36139, diciembre de 2026) y no se constatan despliegues en produccion.
- Para cualquier uso en produccion, es imprescindible revisar el paper y el codigo en GitHub antes de evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/xiaozhang79/COMPACT
- Paper (arXiv): https://arxiv.org/abs/2611.36139
- Codigo (GitHub): https://github.com/xiaozhang79/COMPACT
