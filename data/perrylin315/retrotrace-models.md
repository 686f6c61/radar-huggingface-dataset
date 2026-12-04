# perrylin315/RetroTrace-models

## Resumen

RetroTrace es un paquete de activos congelados (no un modelo unico listo para cargar) que acompana al articulo "Evaluating Search Allocation and Generation Policies in LLM-Based Multistep Retrosynthesis". Lo publica el usuario de Hugging Face perrylin315 y esta orientado a la retrosintesis quimica multietapa, es decir, al problema de encontrar rutas de reaccion que lleven de moleculas comerciales a un producto objetivo. El repositorio no contiene pesos de un transformer completo, sino cuatro componentes especificos del proyecto: un predictor de grafos, dos adaptadores LoRA (Edit y Product) y un reranker de respaldo.

El modelo base sobre el que se montan los adaptadores es deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.000 millones de parametros derivado de Qwen2.5 y destilado con razonamiento de DeepSeek-R1. RetroTrace no lo redistribuye: el usuario debe obtenerlo por su cuenta. El interes del paquete es la reproducibilidad: incluye resultados por objetivo, rutas guardadas, metricas de entrenamiento, auditorias de datos, manifiestos con checksums SHA-256 y una instantanea del codigo fuente bajo licencia MIT.

La relevancia es acotada pero clara para el nicho de retrosintesis asistida por LLM: aporta una evaluacion comparativa de politicas de busqueda (Weighted A*, adaptacion tipo MEEA*, Retro*-0 y MCTS) bajo una cobertura computacional fija de 500 expansiones, con cifras concretas de cobertura y un conjunto de auditorias que documentan resultados negativos. No es un modelo de proposito general ni un checkpoint de Transformers cargable con `from_pretrained`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-componente: predictor de grafos con 4 bloques de paso de mensajes (hidden 256), dos adaptadores LoRA sobre DeepSeek-R1-Distill-Qwen-7B y un reranker de respaldo |
| Parametros totales | No disponible para el paquete; el modelo base es de 7.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en el repositorio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT para pesos y codigo del proyecto; terminos de DeepSeek/Qwen aplicables al modelo base; corpus ORD procesado bajo CC BY-SA 4.0 |
| Formato de pesos | Archivos comprimidos `.tar.gz` y `.zip` con los activos; adaptadores LoRA exportados (compatibles con PEFT), no safetensors sueltos ni GGUF |

## Arquitectura y entrenamiento

El componente de grafos es una red neuronal de mensajes con cuatro bloques y dimension oculta 256, entrenada durante 30 epocas; la validacion por coincidencia completa de ediciones tipadas selecciono la epoca 29. Los dos adaptadores LoRA se entrenaron una sola epoca con rango 16, alpha 32, dropout 0,05, tasa de aprendizaje 0,0002, tamano de lote 8, acumulacion de gradiente 2, weight decay 0,01, 100 pasos de calentamiento y BF16. Ambos adaptadores exportados usan el checkpoint del paso 2.500. El entorno registrado incluye Python 3.10.20, torch 2.4.0+cu121, Transformers 5.5.3 y PEFT 0.18.1.

No se documenta el volumen de tokens de entrenamiento ni la composicion exacta del dataset en la model card; los datos procesados se alojan aparte en el dataset RetroTrace-ORD-50K. La innovacion metodologica principal no es arquitectonica sino de evaluacion: comparar politicas de asignacion de busqueda bajo un presupuesto computacional comun, con un endpoint que exige cierre de inventario y una compuerta necesaria de fuente de atomos por elemento. El paquete incluye tambien una revision de topologia de siete casos y dos rutas.

## Capacidades

- Prediccion de ediciones quimicas tipadas sobre moleculas mediante el predictor de grafos.
- Generacion de propuestas de precursores y productos mediante los adaptadores LoRA Edit y Product sobre el modelo base DeepSeek-R1-Distill-Qwen-7B.
- Planificacion de rutas de retrosintesis multietapa con busqueda configurable (Weighted A*, MEEA*, Retro*-0, MCTS).
- Reranking de respaldo para candidatos descartados por el planificador principal.
- Cierre de inventario contra el catalogo de moleculas comerciales disponible (eMolecules, no incluido).
- Reproduccion exacta de resultados mediante checksums y manifiestos de artefactos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el paquete declara solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion academica de politicas de busqueda en retrosintesis: el paquete permite reproducir las comparaciones entre Weighted A*, MEEA*, Retro*-0 y MCTS bajo el mismo presupuesto de 500 expansiones, con resultados por objetivo guardados.
- Auditoria de reproducibilidad de articulos cientificos: los manifiestos `models_checksums.json` y `archive_manifest.json` permiten verificar la identidad exacta de cada artefacto antes de ejecutar el planificador.
- Desarrollo de planificadores de sintesis asistida: sirve como referencia congelada para comparar una implementacion propia contra las cifras publicadas (cobertura fija de 59,2 % para Weighted A*, 55,4 % para MEEA*, 49,0 % para Retro*-0 y 41,2 % para MCTS).
- Estudio de estrategias de generacion de candidatos: la comparacion entre Product-only-10 (62,0 %), Dual-5+5 (59,2 %) y Edit-only-10 (34,4 %) permite analizar el equilibrio entre propuestas de producto y de edicion.
- Formacion de investigadores en quimica computacional: el paquete incluye auditorias de datos, metricas de entrenamiento y registros de seleccion de checkpoints que documentan el proceso completo, incluidos resultados negativos.
- Extension a otros catalogos de moleculas: el codigo fuente MIT permite sustituir el inventario de eMolecules por otro catalogo, siempre que se respeten los terminos de las fuentes de datos.
- Punto de partida para adaptar LoRA a dominios quimicos especificos: los hiperparametros de entrenamiento documentados (rango 16, alpha 32, una epoca) sirven como configuracion base reproducible.

## Benchmarks y rendimiento

Los datos publicados son de cobertura computacional bajo un presupuesto fijo de 500 expansiones, no de benchmarks estandar de LLM:

| Politica o configuracion | Cobertura |
|---|---|
| Weighted A* | 59,2 % |
| MEEA*-style | 55,4 % |
| Retro*-0 | 49,0 % |
| MCTS (primera solucion) | 41,2 % |
| Product-only-10 | 62,0 % |
| Dual-5+5 | 59,2 % |
| Edit-only-10 | 34,4 % |
| Stage 1 completa (n=5) | 68,51 % |
| Fallback con presupuesto adicional | 74,86 % |
| ChEMBL-1000 | 69,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el paquete; el modelo base de 7.000 millones de parametros requiere aproximadamente 14-16 GB en BF16 y 5-6 GB en cuantizacion de 4 bits, segun estimaciones habituales para ese tamano.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano del modelo base, una A100, H100 o RTX 4090 serian adecuadas, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente si, en funcion de la cuantizacion del modelo base, aunque no esta documentado.
- Opciones de despliegue: el paquete no es un modelo Transformers cargable; requiere el codigo fuente del repositorio GitHub y el modelo base obtenido por separado. Los adaptadores LoRA son compatibles con PEFT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetroTrace | Paquete multi-componente sobre base de 7B | No disponible | Retrosintesis multietapa con busqueda y LoRA | MIT (proyecto) | Hugging Face, requiere modelo base aparte |
| DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible | Razonamiento general destilado | Terminos DeepSeek/Qwen | Hugging Face, descarga directa |
| Modelos de retrosintesis dedicados (p. ej. basados en transformers quimicos) | Variable | Variable | Prediccion de reacciones o rutas | Variable | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo unico cargable: es un paquete de activos congelados que exige el codigo fuente y el modelo base por separado.
- El endpoint del planificador exige cierre de inventario y una compuerta de fuente de atomos, pero no certifica viabilidad quimica experimental.
- La ventaja de la politica Dual sobre Product-only no quedo establecida segun la propia model card.
- El inventario completo de eMolecules y los pesos del modelo base de 7B no se incluyen en el repositorio.
- Los terminos de DeepSeek/Qwen siguen aplicandose al modelo base aunque el proyecto sea MIT; el corpus ORD procesado mantiene CC BY-SA 4.0 y los datos derivados de benchmarks conservan sus terminos originales (PaRoutes, ChEMBL).
- Solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un contexto quimico, las rutas propuestas no deben tratarse como validadas sin revision experimental.
- Sesgos conocidos: no documentados.
- Los registros de ingenieria etiquetados como "smoke" estan incluidos en los resultados y deben distinguirse de los resultados finales.
- No se reclama DOI; la citacion debe hacerse con la revision exacta del repositorio, el commit del codigo y los SHA-256 de los artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/perrylin315/RetroTrace-models
- Codigo fuente: https://github.com/zeldaxlove94/RetroTrace
- Dataset de entrenamiento procesado: https://huggingface.co/datasets/perrylin315/RetroTrace-ORD-50K
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
