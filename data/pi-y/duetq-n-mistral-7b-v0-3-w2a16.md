# Pi-y/DuetQ-N-Mistral-7B-v0.3-W2A16

## Resumen

DuetQ-N · Mistral-7B-v0.3 · W2A16 es un checkpoint cuantizado a 2 bits por canal de salida del modelo base Mistral-7B-v0.3, publicado por el autor Pi-y. Se trata de un modelo de lenguaje base para generacion y completado de texto, entrenado originalmente por Mistral AI y transformado mediante la tecnica de cuantizacion DuetQ-N, que combina indices empaquetados con codebooks escalares no uniformes aprendidos de forma independiente.

El checkpoint reduce el peso de los pesos de 13,500 GiB en FP16 a 2,136 GiB, lo que supone una compresion de 6,32x, manteniendo las activaciones en 16 bits (W2A16). Todas las 224 proyecciones de atencion y MLP estan cuantizadas, mientras que los embeddings, los parametros de normalizacion y la cabeza de salida permanecen en FP16. Es relevante porque demuestra que una cuantizacion agresiva a 2 bits por canal puede conservar una precision media de 65,20% en seis tareas estandar, superando a lineas base externas como GuidedQuant + LNQ (62,56%) y con una perplejidad de 8,615 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral-7B-v0.3) con cuantizacion W2A16 por canal de salida |
| Parametros totales | 7,3 mil millones (modelo base Mistral-7B-v0.3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Mistral-7B-v0.3) |
| Tipos de cuantizacion | W2A16 por canal de salida (indices empaquetados de 2 bits y codebooks escalares no uniformes en FP16); comparativas publicadas con G128 a 2 y 3 bits |
| Idiomas soportados | ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints empaquetados; requiere `unpack.py` / `unpack.load_model`) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer denso de aproximadamente 7,3 mil millones de parametros con soporte para contexto de 32.768 tokens. Sobre ese modelo base se aplica la cuantizacion DuetQ-N a 2 bits por canal de salida: las 224 proyecciones de atencion y MLP usan indices empaquetados junto a codebooks escalares no uniformes aprendidos independientemente para cada nivel, en lugar de niveles equiespaciados. Los embeddings, los parametros de normalizacion y la cabeza de salida se mantienen en FP16.

La cuantizacion se calibra con 128 secuencias de C4 de 2.048 tokens cada una y activaciones FP16. Las proyecciones down de la MLP requieren una transformada de Hadamard en linea, por lo que la carga debe hacerse con `unpack.load_model`; un cargador estandar de Transformers omitiria dicha transformada. El repositorio incluye el tokenizer y los pesos retenidos en FP16. Tanto el metodo como el checkpoint se distribuyen bajo Apache 2.0. No se detalla en la informacion disponible si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion y completado de texto en ingles como modelo base.
- Razonamiento y respuesta a preguntas evaluados en seis tareas estandar (ARC-E, ARC-C, HellaSwag, PIQA, WinoGrande y BoolQ).
- Capacidad de ejecucion con activaciones en 16 bits y pesos en 2 bits por canal, con compresion de 6,32x respecto a FP16.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta; el modelo es base, sin modo thinking).
- Capacidades multilingues: solo ingles etiquetado; no se documenta soporte de otros idiomas.
- Capacidades especiales: ninguna adicional documentada (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Experimentacion en cuantizacion de precision extrema: el checkpoint permite investigar el impacto de W2A16 por canal con codebooks no uniformes frente a FP16 y frente a W3A16 G128, usando las metricas publicadas de perplejidad y de las seis tareas como referencia.
- Despliegue con restricciones severas de almacenamiento: con 2,136 GiB de pesos frente a 13,500 GiB en FP16, el modelo cabe en entornos con disco y memoria limitados, siempre que se use el cargador empaquetado y no se expandan los pesos a FP16.
- Evaluacion comparativa de metodos de cuantizacion: el repositorio incluye resultados frente a GPTQ, ResComp, ADMM-Q, SignRound, DuetQ-A y GuidedQuant + LNQ, lo que permite reproducir y contrastar lineas base sobre Mistral-7B-v0.3.
- Servicio de generacion de texto en ingles para prototipos: el modelo base puede usarse para completado de texto con el tokenizer incluido, aunque la caida de precision frente a FP16 debe valorarse antes de produccion.
- Investigacion sobre transformadas de Hadamard en cuantizacion: las proyecciones down de la MLP exigen una transformada de Hadamard en linea, lo que lo convierte en un caso de estudio para implementar y validar kernels personalizados.
- Validacion de pipelines de carga personalizados: sirve para probar el flujo `unpack.py` / `load_model` o el uso directo del directorio empaquetado con `path="."`, midiendo requisitos de disco (al menos 14 GiB adicionales para la expansion) y de memoria pico.

## Benchmarks y rendimiento

Resultados de precisión y perplejidad publicados para la configuración W2A16 por canal, junto a las comparativas de referencia:

| Configuracion | Peso (GiB) | Compresion | WikiText-2 PPL ↓ | C4 PPL ↓ | Media 6 tareas (%) ↑ |
|---|---:|---:|---:|---:|---:|
| FP16 original | 13,500 | 1,00x | 5,352 | 7,962 | 74,87 |
| W2A16 por canal (incluido) | 2,136 | 6,32x | 8,615 | 11,181 | 65,20 |
| W2A16 G128 (comparativa) | 2,532 | 5,33x | 8,043 | 10,624 | 65,86 |
| W3A16 G128 (comparativa) | 3,750 | 3,60x | 5,583 | 8,233 | 73,57 |

Comparativa con metodos externos en W2A16 por canal (mismo calibrado: 128 secuencias de C4 de 2.048 tokens, activaciones FP16):

| Metodo | WikiText-2 PPL ↓ | C4 PPL ↓ | Media 6 tareas (%) ↑ |
|---|---:|---:|---:|
| GPTQ | 2803,353 | 1626,243 | 37,64 |
| ResComp | 40,659 | 14,847 | 58,74 |
| ADMM-Q | 16,757 | 15,765 | 57,53 |
| SignRound | 38,252 | 23,648 | 52,93 |
| DuetQ-A | 8,837 | 11,277 | 64,29 |
| GuidedQuant + LNQ | 9,447 | 12,221 | 62,56 |
| DuetQ-N | 8,615 | 11,181 | 65,20 |

Desglose por tarea de la configuracion W2A16 por canal frente a FP16:

| Tarea | FP16 | W2A16 por canal | W2A16 G128 | W3A16 G128 |
|---|---:|---:|---:|---:|
| ARC-E | 78,24 | 64,73 | 67,34 | 77,65 |
| ARC-C | 52,30 | 37,88 | 39,25 | 50,85 |
| HellaSwag | 80,43 | 67,05 | 68,37 | 78,68 |
| PIQA | 82,26 | 76,28 | 76,17 | 81,34 |
| WinoGrande | 73,88 | 68,03 | 67,72 | 71,11 |
| BoolQ | 82,08 | 77,25 | 76,33 | 81,77 |

## Requisitos de hardware

- Almacenamiento: los pesos empaquetados ocupan 2,136 GiB; la expansion a FP16 necesita al menos 14 GiB adicionales de disco y genera cuatro shards densos en FP16.
- VRAM estimada para inferencia: no disponible de forma explicita; el cargador de referencia expande los pesos en memoria, por lo que no ofrece el ahorro de memoria pico de una inferencia CUDA empaquetada.
- GPU recomendadas: no disponibles en la model card; el ejemplo de despliegue apunta a Linux con Python 3.11, PyTorch 2.5.1 con CUDA 12.4 y GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; si se carga expandido a FP16, el requisito de memoria se acerca al de Mistral-7B-v0.3 en FP16.
- Opciones de despliegue: el repositorio indicado es `unpack.py` / `unpack.load_model` con Transformers 4.57.6, tokenizers 0.22.2 y safetensors 0.4.5; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y se advierte que un cargador estandar de Transformers omitiria la transformada de Hadamard de las proyecciones down.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media 6 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuetQ-N Mistral-7B-v0.3 W2A16 | 7,3 mil millones (2 bits/canal) | 32.768 | 65,20% (2,136 GiB) | Apache 2.0 | disponible en Hugging Face |
| Mistral-7B-v0.3 FP16 (base) | 7,3 mil millones | 32.768 | 74,87% (13,500 GiB) | Apache 2.0 | disponible |
| W2A16 G128 (misma familia) | 7,3 mil millones (2 bits/grupo 128) | 32.768 | 65,86% (2,532 GiB) | no disponible | no descargable en este repositorio |
| W3A16 G128 (misma familia) | 7,3 mil millones (3 bits/grupo 128) | 32.768 | 73,57% (3,750 GiB) | no disponible | no descargable en este repositorio |

## Limitaciones y advertencias

- Caida de precision notable frente a FP16: la media de seis tareas baja de 74,87% a 65,20% y la perplejidad de WikiText-2 sube de 5,352 a 8,615; en ARC-C se pierde mas de 14 puntos.
- Carga no estandar: es obligatorio usar `unpack.load_model` para las carpetas empaquetadas y expandidas; un cargador ordinario de Transformers omitiria la transformada de Hadamard en linea de las proyecciones down de la MLP.
- El cargador de referencia expande los pesos en memoria, por lo que no proporciona el ahorro de memoria pico que se obtendria con una inferencia CUDA empaquetada.
- Solo ingles etiquetado; no hay datos de rendimiento en otros idiomas.
- Modelo base sin ajuste instructivo documentado: no hay evidencia de soporte de tool calling, agentes ni modo de razonamiento.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones al respecto; siendo un modelo base de 7B cuantizado a 2 bits, cabe esperar mayor degradacion en tareas de conocimiento.
- Solo se publica la configuracion W2A16 por canal; las configuraciones G128 comparativas no son descargables.
- Uso comercial permitido por Apache 2.0, pero conviene validar el rendimiento real en la tarea objetivo antes de llevarlo a produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pi-y/DuetQ-N-Mistral-7B-v0.3-W2A16
- Modelo base Mistral-7B-v0.3: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Revision concreta del modelo base citada en la model card: https://huggingface.co/mistralai/Mistral-7B-v0.3/tree/caa1feb0e54d415e2df31207e5f4e273e33509b1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
