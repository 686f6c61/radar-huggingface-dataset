# OhRats/Qwen3.5-0.8B-Water

## Resumen

OhRats/Qwen3.5-0.8B-Water es un paquete de cuantizaciones del modelo Qwen/Qwen3.5-0.8B, un modelo de lenguaje de 0,8 mil millones de parámetros desarrollado por Qwen (Alibaba) y modificado por el usuario OhRats para ser ejecutado con la herramienta Water. El repositorio no contiene un modelo nuevo entrenado desde cero, sino versiones cuantizadas del modelo base que reducen el peso de las matrices, embeddings y cabeza de salida mediante error feedback calculado sobre las activaciones del propio modelo.

El objetivo es hacer viable la inferencia del modelo base en GPUs NVIDIA con un consumo de memoria muy reducido: los paquetes ocupan entre 0,61 GiB y 1,1 GiB según el nivel de cuantización, frente a los aproximadamente 5,7 GB del repositorio completo. Cada nivel de cuantización viene acompañado de métricas de fidelidad respecto al modelo original (Top-1 y KL), lo que permite elegir el equilibrio entre tamaño y calidad.

Es relevante porque muestra un enfoque de cuantización post-entrenamiento empaquetada (pack) orientado a un runtime específico (Water), con métricas explícitas de degradación por nivel. La información pública disponible es escasa: no hay licencia declarada, ni idiomas, ni pipeline, ni detalles del entrenamiento del modelo base en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0,8 mil millones (segun el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | paquetes Water: 4.0b, 5.0b, 6.0b y 8.0b (0,61 / 0,67 / 0,73 / 1,1 GiB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | paquetes Water (libreria `water`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros cuyo detalle arquitectónico no se especifica en la información disponible. Sobre ese modelo base, OhRats aplica un proceso de cuantización empaquetada con la librería Water: las matrices, los embeddings de tokens y la cabeza de salida se empaquetan con error feedback derivado de las activaciones del propio modelo.

La model card reporta métricas de fidelidad frente al modelo original en tokens de WikiText-2: Top-1 (coincidencia en la predicción del siguiente token) y distancia KL. Los niveles 4.0b, 5.0b y 6.0b se midieron sobre 2.046 tokens, y el 8.0b sobre 4.088. No se detalla el dataset de calibración, el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y predicción del siguiente token, heredadas del modelo base Qwen3.5-0.8B.
- Ejecución en NVIDIA GPUs mediante el runtime Water, con cuatro niveles de cuantización seleccionables (4.0b, 5.0b, 6.0b y 8.0b).
- Fidelidad medible respecto al modelo original: Top-1 de 90,8% a 97,8% y KL de 0,042 a 0,002 según el nivel.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Prototipado local en GPU de gama media: el paquete 4.0b ocupa 0,61 GiB, lo que permite cargar el modelo en tarjetas con poca VRAM y validar ideas rápidamente.
- Servicio de generación de texto de bajo coste: el nivel 8.0b (1,1 GiB) mantiene un Top-1 del 97,8% respecto al original, adecuado para tareas donde la fidelidad importa pero el presupuesto de memoria es limitado.
- Evaluación comparativa de cuantizaciones: las métricas Top-1 y KL permiten medir la degradación de cada nivel y elegir el punto de equilibrio para una aplicación concreta.
- Inferencia en entornos con restricciones de memoria: al reducir el peso a entre 0,61 y 1,1 GiB, el modelo puede convivir con otros procesos en la misma GPU.
- Pruebas de integración del runtime Water: el repositorio sirve como caso de referencia para validar el flujo de instalación y arranque (`water start qwen3.5-0.8b:4.0b`).
- Experimentación educativa sobre cuantización con error feedback: la documentación de tamaños, Top-1 y KL ofrece un ejemplo concreto de cómo se mide la pérdida de calidad al cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad frente al modelo original en tokens de WikiText-2:

| Nivel | Tamano | Top-1 | KL | Tokens de evaluacion |
|---|---:|---:|---:|---:|
| 4.0b | 0,61 GiB | 90,8% | 0,042 | 2.046 |
| 5.0b | 0,67 GiB | 93,1% | 0,018 | 2.046 |
| 6.0b | 0,73 GiB | 94,7% | 0,008 | 2.046 |
| 8.0b | 1,1 GiB | 97,8% | 0,002 | 4.088 |

Top-1 mide la coincidencia del siguiente token predicho con el modelo original; KL es la distancia entre las distribuciones de predicción, donde un valor menor indica mayor fidelidad.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,61 GiB (4.0b) y 1,1 GiB (8.0b) solo para los pesos empaquetados; hay que añadir los estados de activación y la caché KV, que no se cuantifican en estos paquetes.
- El runtime Water funciona en NVIDIA GPUs (así lo indica la model card); no se especifican modelos concretos ni requisitos mínimos de memoria.
- Por el tamaño de los paquetes, cabe con holgura en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, aunque la model card no lo confirma de forma explícita.
- Opciones de despliegue: únicamente Water (`water start qwen3.5-0.8b:4.0b`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de instalación: si se instaló Water antes del 26 de diciembre de 2026, hay que ejecutar `water update` primero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OhRats/Qwen3.5-0.8B-Water | 0,8B (base) | no disponible | no disponible | Hugging Face + runtime Water |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas cuantizadas del mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para una comparativa de rendimiento frente a terceros; la única referencia directa es el propio Qwen/Qwen3.5-0.8B, del que este repositorio es una versión cuantizada con métricas de fidelidad reportadas.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; no es posible confirmar si se permite uso comercial. Debe consultarse la licencia del modelo base Qwen/Qwen3.5-0.8B antes de desplegarlo.
- La cuantización introduce degradación medible: incluso el nivel 8.0b pierde un 2,2% de Top-1 respecto al original, y el 4.0b llega al 90,8%.
- Las métricas de fidelidad se evaluaron sobre un número reducido de tokens (2.046 y 4.088 de WikiText-2); pueden no representar el comportamiento en dominios distintos a texto estándar.
- El runtime es específico de NVIDIA GPUs y de la herramienta Water; no hay soporte documentado para CPU ni para otros formatos como GGUF.
- No hay información sobre sesgos, riesgos de alucinación, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes, y se creó el 21 de diciembre de 2026; se trata de un artefacto muy reciente y sin validación externa.
- El paquete 8.0b se evaluó con un conjunto de tokens distinto (4.088) al de los demás niveles (2.046), por lo que las cifras no son estrictamente comparables entre sí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OhRats/Qwen3.5-0.8B-Water
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio Water: https://github.com/OhRats-Technologies/water
- Instalador: https://water.ohrats.party/install.sh
