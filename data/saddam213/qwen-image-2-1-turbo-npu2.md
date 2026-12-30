# saddam213/Qwen-Image-2.1-Turbo-NPU2

## Resumen
Qwen-Image-2.1-Turbo-NPU2 es una conversion del modelo de generacion de imagenes Qwen/Qwen-Image-2.1-Turbo, publicada por el usuario saddam213, cuyos pesos han sido reempaquetados en formatos de bloque que pueden leer los kernels del NPU AMD XDNA2. El objetivo es ejecutar text-to-image en las unidades NPU integradas en los procesadores AMD Ryzen AI 300 y posteriores mediante el paquete .NET `TensorStack.FastFlowLM`. No se trata de un modelo nuevo ni reentrenado: es el mismo modelo base con los pesos del codificador de texto y del decodificador adaptados al formato que esperan los kernels del NPU. Su relevancia radica en que permite inferencia de un modelo de difusion de gran tamano en hardware de consumo con NPU dedicada, sin depender de GPU, y en que el repositorio es autocontenido (9 archivos, 16,5 GB). El acceso esta restringido geograficamente: la model card prohibe su descarga o uso desde California (EE. UU.) y el Reino Unido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen-Image-2.1-Turbo; los pesos se reempaquetan en formatos de bloque para kernels AMD XDNA2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se presentan en formatos de bloque especificos del NPU; no se detalla el esquema numerico) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (no comercial), etiquetada como `other` / `qwen-research` |
| Formato de pesos | formatos de bloque propietarios para NPU XDNA2, junto con `model.config` y tokenizer (se descarta safetensors/GGUF) |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura interna del modelo base Qwen-Image-2.1-Turbo en la documentacion proporcionada mas alla de que es un modelo text-to-image de Qwen. La contribucion de este repositorio no es de entrenamiento sino de conversion: los pesos se reempaquetan en los formatos de bloque que consumen los kernels del NPU AMD XDNA2, incluyendo el codificador de texto y el decodificador que se ejecutan junto a los pesos principales. El modelo no funciona en otros runtimes distintos de `TensorStack.FastFlowLM`. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas especificas.

## Capacidades
- Generacion de imagenes a partir de prompts de texto (text-to-image).
- Ejecucion sobre NPU integrada AMD XDNA2 (Ryzen AI 300 y posteriores).
- Integracion mediante el paquete .NET `TensorStack.FastFlowLM`, configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`.
- Modelo autocontenido: incluye pesos, `model.config` y tokenizer en un unico directorio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Generacion de imagenes en portatiles y equipos de sobremesa con Ryzen AI 300: el modelo permite crear imagenes a partir de prompts de texto sin GPU dedicada, aprovechando la NPU integrada y liberando la CPU para otras tareas.
- Prototipado de pipelines text-to-image en aplicaciones .NET: al integrarse mediante `TensorStack.FastFlowLM` con `FastFlowLMOptions.ModelPath`, se puede incorporar generacion de imagenes en aplicaciones de escritorio .NET sin infraestructura de servidor.
- Investigacion academica sobre inferencia en NPU: el repositorio sirve de referencia para estudiar el reempaquetado de pesos de modelos de difusion en formatos de bloque para XDNA2 y comparar rendimiento frente a GPU.
- Generacion de ilustraciones y bocetos en flujos creativos locales: al ejecutarse en hardware de consumo, permite iteracion rapida sin latencia de red ni costes por llamada a API.
- Diseno de datos sinteticos a pequena escala: en entornos de investigacion con equipos Ryzen AI se pueden generar conjuntos de imagenes para tareas de vision artificial sin depender de servicios externos.
- Validacion de compatibilidad de runtimes: util para equipos que evaluan `TensorStack.FastFlowLM` y quieren comprobar que la conversion de pesos y los kernels del NPU producen resultados correctos frente al modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamano del repositorio: 17,7 GB (9 archivos, 16,5 GB segun la model card), que condicionan los requisitos de almacenamiento y memoria.
- Hardware objetivo: NPU AMD XDNA2, presente en AMD Ryzen AI 300 y posteriores.
- VRAM estimada para inferencia: no disponible (la ejecucion se delega en la NPU, no en GPU).
- GPU recomendadas: no aplica; la conversion no funciona en otros runtimes ni, segun la documentacion, fuera del NPU y `TensorStack.FastFlowLM`.
- Despliegue: paquete .NET `TensorStack.FastFlowLM` con la carpeta del repositorio como `FastFlowLMOptions.ModelPath`.
- Opciones alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para esta conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-NPU2 (este) | no disponible | no disponible | no disponible | Qwen Research (no comercial) | Hugging Face; restringido en California y Reino Unido |
| Qwen/Qwen-Image-2.1-Turbo | no disponible | no disponible | no disponible | Qwen Research (no comercial) | Hugging Face, modelo base original |
| Otras conversiones para NPU XDNA2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Uso exclusivamente no comercial: la Qwen Research License limita el uso a investigacion.
- Restriccion geografica explicita: prohibido su descarga, acceso o uso desde California (EE. UU.) o el Reino Unido, segun la model card (por normativa de gobernanza de IA, AB 853 y SB 1000).
- Portabilidad nula: los pesos reempaquetados solo funcionan con `TensorStack.FastFlowLM` en NPU AMD XDNA2; no funcionan en otros runtimes ni en GPU.
- No es un modelo nuevo: cualquier limitacion, sesgo o riesgo de alucinacion visual heredado del modelo base aplica igualmente, aunque los detalles del modelo base no estan documentados aqui.
- Sin benchmarks publicados ni informacion sobre cuantizacion, contexto o idiomas: la evaluacion tecnica queda condicionada a pruebas propias.
- Repositorio sin descargas ni likes en el momento de la consulta; sin pipeline declarado, lo que reduce el respaldo comunitario y la trazabilidad del resultado.
- El autor no detalla la composicion del dataset ni politicas de mitigacion de sesgos; en produccion seria necesario evaluar sesgos de generacion de personas y contenido sensible con el modelo base.

## Enlaces
- [Repositorio Hugging Face de Qwen-Image-2.1-Turbo-NPU2](https://huggingface.co/saddam213/Qwen-Image-2.1-Turbo-NPU2)
- [Modelo base Qwen/Qwen-Image-2.1-Turbo](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo)
- [Licencia Qwen Research License](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/blob/main/LICENSE)
