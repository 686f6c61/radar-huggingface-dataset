# ParshvPatel10/gpt2-surprise-web

## Resumen

GPT-2 surprise web es una version cuantizada y empaquetada de GPT-2 small de OpenAI, publicada por ParshvPatel10 el 27 de diciembre de 2026. Su proposito no es generar texto, sino calcular la perplejidad (el grado de "sorpresa") de GPT-2 ante cada token de una secuencia: recibe IDs de token y devuelve unicamente la sorpresa por token. El modelo esta disenado para ejecutarse en el navegador del lector, dentro de una entrada de blog sobre deteccion de texto generado por IA.

La relevancia de esta publicacion es practica: demuestra como comprimir GPT-2 small (124 millones de parametros) en un unico fichero de 130 MB con pesos de 8 bits y escala por columna, manteniendo la precision del detector original (variacion maxima de 0,0048 en las puntuaciones finales sobre 53 textos en ingles, sin cambios de etiqueta). El modelo hereda la arquitectura GPT-2 y la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small) |
| Parametros totales | 124 millones (modelo base GPT-2 small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto de GPT-2 small; no se indica modificacion) |
| Tipos de cuantizacion | Pesos de 8 bits con una escala por columna |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Contenedor propio (no ONNX estandar): grafo ONNX, pesos de 8 bits con escala por columna y lista de merges del tokenizador; fichero unico de 130 MB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de GPT-2 small de OpenAI (124 millones de parametros, transformer decoder-only con atencion causal y contexto de 1024 tokens). No se ha reentrenado ni ajustado: la model card indica que es una relacion de tipo "quantized" respecto a `openai-community/gpt2`. La cuantizacion es de 8 bits por columna, lo que reduce el espacio de pesos manteniendo una precision casi identica a la del modelo original.

El artefacto se empaqueta en un contenedor personalizado que incluye el grafo ONNX, los pesos cuantizados con sus escalas y la lista de merges del tokenizador. El script `export_gpt2.py` del repositorio Provenance documenta el formato y permite recrear el fichero. La verificacion realizada por el autor sobre 53 textos en ingles mostra una desviacion maxima de 0,0048 en las puntuaciones del detector Provenance y ningun cambio de etiqueta. No se dispone de datos sobre el dataset de entrenamiento original de GPT-2 en esta informacion.

## Capacidades

- Calculo de perplejidad por token (sorpresa) a partir de IDs de token.
- No genera texto: la salida se limita a la medida de sorpresa de cada siguiente token.
- Ejecucion en navegador (inferencia en el dispositivo del usuario via ONNX).
- Cuantizacion de 8 bits por columna para reducir el tamano del artefacto.
- Tokenizacion incluida en el contenedor (lista de merges).
- Sin soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- Solo ingles.

## Casos de uso

- Deteccion de texto generado por IA en el navegador: el modelo calcula la perplejidad de un texto del lector sin enviar datos a un servidor, lo que permite ofrecer una comprobacion local de "sorpresa" en una web.
- Analisis de estilo de escritura: comparar la perplejidad por token de distintos parrafos para identificar fragmentos inusualmente predecibles o atipicos.
- Educacion sobre deteccion de IA: mostrar en tiempo real como la perplejidad varia a lo largo de un texto y por que la escritura cuidadosa tambien es predecible.
- Evaluacion de corpus en local: calcular metricas de perplejidad sobre pequenos textos en ingles sin infraestructura GPU, gracias al fichero de 130 MB.
- Integracion en pipelines de moderacion o analisis editorial que necesiten una senal de perplejidad rapida y offline.
- Prototipado de detectives de IA: usar el modelo como componente base del detector Provenance o de variantes propias, ya que el formato y el script de exportacion son abiertos (MIT).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la verificacion del autor: en 53 textos en ingles, las puntuaciones finales del detector Provenance variaron como maximo 0,0048 y ninguna etiqueta cambio respecto al modelo sin cuantizar.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta pensado para ejecutarse en el navegador del lector; no requiere GPU.
- VRAM estimada: no aplica en inferencia CPU; el contenedor ocupa 130 MB, por lo que la memoria de trabajo es del orden de cientos de MB.
- GPU recomendadas: no disponibles; no se especifican.
- Cabe en cualquier equipo de consumo, incluidos moviles, al ejecutarse via ONNX en el navegador.
- Opciones de despliegue: el contenedor propio con ONNX; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| GPT-2 surprise web (este) | 124 M | 1024 tokens | 8 bits por columna | MIT | Perplejidad por token en navegador |
| openai-community/gpt2 | 124 M | 1024 tokens | FP32/FP16 | MIT | Modelo base generativo |
| GPT-2 small cuantizado estandar (GGUF/ONNX) | 124 M | 1024 tokens | 8 bits / 4 bits | MIT | Inferencia generativa local |

La comparativa se limita al mismo modelo base; no se dispone de informacion sobre otros detectores de IA comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- No genera texto; solo devuelve la sorpresa por token. No puede usarse como modelo conversacional ni de codigo.
- Solo ingles: los textos en otros idiomas no son comparables.
- La perplejidad no es prueba de uso de IA: la model card advierte explicitamente de que la escritura clara y cuidadosa tambien es predecible.
- El formato de pesos es un contenedor propio, no un estandar ONNX; requiere el script de exportacion o el codigo del blog para cargarlo.
- El modelo no se ha reentrenado: hereda los sesgos de GPT-2 small.
- Riesgo de alucinacion no aplica a la salida (no genera texto), pero la metrica de perplejidad puede inducir falsos positivos en un detector.
- Licencia MIT, sin restricciones de uso comercial conocidas; se debe conservar el aviso de copyright.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ParshvPatel10/gpt2-surprise-web)
- [Entrada de blog con la demo](https://parshvpatel.com/writing/ai-writing-detector-false-accusations)
- [Repositorio Provenance (GitHub)](https://github.com/ParshvCrafts/Provenance)
- [Script de exportacion](https://github.com/ParshvCrafts/Provenance/blob/main/browser/export_gpt2.py)
- [Modelo base openai-community/gpt2](https://huggingface.co/openai-community/gpt2)
